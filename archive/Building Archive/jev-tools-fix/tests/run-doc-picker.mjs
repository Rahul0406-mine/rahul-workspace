// Runs jev-rules' own prompt hook on the test set against a project folder's .claude/jev-map.
// Usage: node run-doc-picker.mjs <projectDir> <out.json>
import { mkdtempSync, readFileSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";
import { pathToFileURL } from "node:url";
const LIB = "C:/Users/DELL/.claude/plugins/cache/jev-rules/jev-rules/0.5.0/hooks/lib/";
const { run } = await import(pathToFileURL(LIB + "run.mjs").href);
const [projectDir = "E:/Workspace", out = "doc-picker-results.json"] = process.argv.slice(2);
const sandbox = mkdtempSync(join(tmpdir(), "jev-doc-test-"));
const { cases } = JSON.parse(readFileSync("test-set.json", "utf8"));
const rows = [];
let hit = 0, miss = 0, extra = 0, need = 0, exact = 0;
for (const c of cases) {
  const out = await run({ prompt: c.prompt, session_id: `test-${c.id}-${Date.now()}`, cwd: projectDir },
    { env: { ...process.env, JEV_DEBUG: "1" }, home: sandbox, stateDir: join(sandbox, "state"), cwd: projectDir, dataDir: join(sandbox, "data") });
  const picked = [...(out ?? "").matchAll(/^## (\S+)$/gm)].map((m) => m[1]);
  const missed = c.docs.filter((d) => !picked.includes(d));
  const extras = picked.filter((d) => !c.docs.includes(d) && !c.ok.includes(d));
  need += c.docs.length; hit += c.docs.length - missed.length; miss += missed.length; extra += extras.length;
  if (!missed.length && !extras.length) exact++;
  rows.push({ id: c.id, expected: c.docs, ok: c.ok, picked, missed, extras });
  console.log(c.id, "want", JSON.stringify(c.docs).padEnd(28), "got", JSON.stringify(picked).padEnd(40), missed.length ? "MISS " + missed : "", extras.length ? "EXTRA " + extras : "");
}
const log = readFileSync(join(sandbox, ".jev-rules.log"), "utf8");
const summary = { cases_fully_right: exact, of: cases.length, needed_docs: need, found: hit, missed: miss, extra_picks: extra };
console.log(summary);
writeFileSync(out, JSON.stringify({ projectDir, summary, rows, log }, null, 2));
