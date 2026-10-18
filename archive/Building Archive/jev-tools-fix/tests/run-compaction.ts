// Runs claude-jev's own compaction selection on one real transcript and checks what survives.
// Usage: node --experimental-strip-types run-compaction.ts <transcript.jsonl> <phrase to find>...
import { writeFileSync } from "node:fs";
const S = "file:///C:/Users/DELL/.claude/plugins/cache/claude-jev/claude-jev/0.29.2/src/compact/strategy.ts";
const { transcriptBlocks, selectBlocks } = await import(S);
const [path, ...phrases] = process.argv.slice(2);
const blocks = transcriptBlocks(path);
const [kept, stats] = await selectBlocks(blocks, "E:/Workspace");
const text = JSON.stringify(kept);
const lastUser = [...blocks].reverse().find((b: any) => b.role === "user");
const result = {
  blocks: blocks.length,
  kept: kept.length,
  kept_chars: kept.reduce((n: number, k: any) => n + String(k.text ?? "").length, 0),
  stats,
  last_user_prompt_kept: lastUser ? text.includes(String(lastUser.text).slice(0, 60).replace(/"/g, '\\"')) : null,
  phrases: Object.fromEntries(phrases.map((p) => [p, text.toLowerCase().includes(p.toLowerCase())])),
};
console.log(JSON.stringify(result, null, 2));
writeFileSync("compaction-results.json", JSON.stringify({ ...result, kept }, null, 2));
