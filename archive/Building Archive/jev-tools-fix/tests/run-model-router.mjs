// Runs jev-router's own Jev call and policy on the test set, as its proxy does on a new turn.
// Usage: node run-model-router.mjs <out.json>
import { readFileSync, writeFileSync } from "node:fs";
import { pathToFileURL } from "node:url";
const SRC = "C:/Users/DELL/AppData/Local/Microsoft/WinGet/Packages/OpenJS.NodeJS.LTS_Microsoft.Winget.Source_8wekyb3d8bbwe/node-v24.20.0-win-x64/node_modules/jev-router/src/";
const load = (f) => import(pathToFileURL(SRC + f).href);
const { askJev } = await load("router.mjs");
const { decide } = await load("policy.mjs");
const { claudeModels } = await load("proxy.mjs");
const { availableTiers } = await load("config.mjs");

const catalog = [
  { id: "claude-haiku-5-5", display_name: "Claude Haiku 5.5" },
  { id: "claude-sonnet-5-5", display_name: "Claude Sonnet 5.5" },
  { id: "claude-opus-5-5", display_name: "Claude Opus 5.5" },
];
const models = claudeModels(catalog).filter((m) => availableTiers().includes(m.tier));
const available = [...new Set(models.map((m) => m.tier))];
const { cases } = JSON.parse(readFileSync("test-set.json", "utf8"));
const rank = { haiku: 0, sonnet: 1, opus: 2 };
const rows = [];
for (const c of cases) {
  const row = { id: c.id, expected: c.tier };
  for (const [label, ctx] of [["fresh", 5000], ["long", 40000]]) {
    const jev = await askJev({ prompt: c.prompt, current: "claude-opus-5-5", contextTokens: ctx, models });
    const chosen = models.find((m) => m.id === jev?.choice);
    const d = decide({ prompt: c.prompt, jev: jev && { ...jev, choice: chosen?.tier }, current: "opus", available, contextTokens: ctx });
    row[label] = { jev_pick: chosen?.tier ?? null, p: jev?.confidence ?? null, final: d.tier, reason: d.reason, ms: jev?.ms ?? null,
      metrics: jev?.metrics ?? null, response: jev?.response?.answers ?? null };
  }
  const diff = rank[row.fresh.jev_pick] - rank[c.tier];
  row.verdict = Number.isNaN(diff) ? "no-answer" : diff === 0 ? "right" : diff > 0 ? "too-high" : "too-low";
  rows.push(row);
  console.log(c.id, c.tier.padEnd(6), "jev:", String(row.fresh.jev_pick).padEnd(6), (row.fresh.p ?? 0).toFixed(2),
    "| fresh final:", row.fresh.final.padEnd(6), row.fresh.reason, "| long final:", row.long.final, row.long.reason, "|", row.verdict);
}
const count = (v) => rows.filter((r) => r.verdict === v).length;
const finalLongOpus = rows.filter((r) => r.long.final === "opus").length;
const summary = { right: count("right"), too_high: count("too-high"), too_low: count("too-low"), no_answer: count("no-answer"), of: rows.length, long_context_final_opus: finalLongOpus };
console.log(summary);
writeFileSync(process.argv[2] ?? "model-router-results.json", JSON.stringify({ models, summary, rows }, null, 2));
