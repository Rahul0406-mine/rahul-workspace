// Runs jev-rules' own prompt hook on a case file and saves each pick with every pointer's probability.
// Scoring is score.py. The cut-off comes from JEV_RULES_THRESHOLD (default 0.6), as in the live plugin.
// Usage: node run-docs.mjs <projectDir with .claude/jev-map> <cases.json> <out.json> [variant name]
import { existsSync, mkdtempSync, readFileSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";
import { pathToFileURL } from "node:url";

const LIB = "C:/Users/DELL/.claude/plugins/cache/jev-rules/jev-rules/0.5.0/hooks/lib/";
const { run } = await import(pathToFileURL(LIB + "run.mjs").href);
const [projectDir, casesPath, out, name = "as-is"] = process.argv.slice(2);
const sandbox = mkdtempSync(join(tmpdir(), "jev-doc-loop-"));
const logPath = join(sandbox, ".jev-rules.log");
const { cases } = JSON.parse(readFileSync(casesPath, "utf8"));
const env = { ...process.env, JEV_DEBUG: "1" };
const rows = [];
for (const c of cases) {
  const before = existsSync(logPath) ? readFileSync(logPath, "utf8").length : 0;
  const text = await run({ prompt: c.prompt, session_id: `loop-${c.id}-${Date.now()}`, cwd: projectDir },
    { env, home: sandbox, stateDir: join(sandbox, "state"), cwd: projectDir, dataDir: join(sandbox, "data") });
  const log = existsSync(logPath) ? readFileSync(logPath, "utf8").slice(before) : "";
  const p = Object.fromEntries([...log.matchAll(/map:(\S+) p=([\d.]+)/g)].map((m) => [m[1], Number(m[2])]));
  const picked = [...(text ?? "").matchAll(/^## (\S+)$/gm)].map((m) => m[1]);
  rows.push({ id: c.id, picked, p, outcome: /outcome=(\S+)/.exec(log)?.[1] ?? null });
  console.log(c.id, "want", JSON.stringify(c.docs).padEnd(28), "got", JSON.stringify(picked));
}
writeFileSync(out, JSON.stringify({ tool: "docs", variant: name, threshold: Number(env.JEV_RULES_THRESHOLD ?? 0.6), projectDir, cases: casesPath, run_at: new Date().toISOString(), rows }, null, 1));
console.log("saved", out);
