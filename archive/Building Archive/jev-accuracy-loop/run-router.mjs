// Runs one jev-router variant on a case file and saves every raw Jev reply. Scoring is score.py.
// The live jev-router install is only read, never changed.
// Usage: node run-router.mjs <variant.json> <cases.json> <out.json>
// Variant "as-is" calls jev-router's own askJev; any other variant sends its own model question
// (same three complexity questions bundled, as jev-router does) and optional extra state.
import { readFileSync, writeFileSync } from "node:fs";
import { pathToFileURL } from "node:url";

const ROOT = "C:/Users/DELL/AppData/Local/Microsoft/WinGet/Packages/OpenJS.NodeJS.LTS_Microsoft.Winget.Source_8wekyb3d8bbwe/node-v24.20.0-win-x64/node_modules/jev-router/";
const load = (f) => import(pathToFileURL(ROOT + f).href);
const { askJev } = await load("src/router.mjs");
const { claudeModels } = await load("src/proxy.mjs");
const { QUESTIONS } = await load("src/config.mjs");
const { TypeSafeClient, choice } = await load("node_modules/@typesafe-ai/sdk/dist/index.mjs");

const [variantPath, casesPath, out] = process.argv.slice(2);
const variant = JSON.parse(readFileSync(variantPath, "utf8"));
const { cases } = JSON.parse(readFileSync(casesPath, "utf8"));
const models = claudeModels([
  { id: "claude-haiku-5-5", display_name: "Claude Haiku 5.5" },
  { id: "claude-sonnet-5-5", display_name: "Claude Sonnet 5.5" },
  { id: "claude-opus-5-5", display_name: "Claude Opus 5.5" },
]);
const tierOfId = (id) => models.find((m) => m.id === id)?.tier ?? null;
const client = new TypeSafeClient({ apiKey: process.env.JEV_API_KEY ?? process.env.TYPESAFE_API_KEY, timeout: 15000, logLevel: "warn" });

// The model question built from the variant: instructions plus one structured option per tier.
const modelQuestion = () =>
  choice(variant.question.instructions,
    Object.fromEntries(models.map(({ id, tier, description }) => [id, { model: description, ...variant.question.options[tier] }])));

async function ask(prompt) {
  const contextTokens = 5000; // a fresh conversation, as in the first test
  if (variant.mode === "as-is") {
    const jev = await askJev({ prompt, current: "claude-opus-5-5", contextTokens, models });
    return jev && { choice: jev.choice, confidence: jev.confidence, probabilities: jev.probabilities, ms: jev.ms, raw: jev.response };
  }
  const started = Date.now();
  const request = {
    state: {
      request: prompt,
      session: { current_model: "claude-opus-5-5", context_tokens: contextTokens },
      environment: { available_models: models.map((m) => m.id) },
      ...(variant.state ?? {}),
    },
    questions: { ...QUESTIONS, model: modelQuestion() },
  };
  for (let attempt = 1; attempt <= 3; attempt++) {
    try {
      const raw = await client.systemOne(request);
      const a = raw.answers.model;
      return { choice: a.choice, confidence: a.confidence, probabilities: a.probabilities, ms: Date.now() - started, raw };
    } catch (err) {
      if (attempt === 3) { console.error(`failed: ${err.message}`); return null; }
    }
  }
}

const rows = [];
for (const c of cases) {
  const jev = await ask(c.prompt);
  rows.push({ id: c.id, pick: tierOfId(jev?.choice), confidence: jev?.confidence ?? null, probabilities: jev?.probabilities ?? null, ms: jev?.ms ?? null, raw: jev?.raw ?? null });
  console.log(c.id, String(c.tier).padEnd(6), "jev:", String(tierOfId(jev?.choice)).padEnd(6), (jev?.confidence ?? 0).toFixed(2));
}
writeFileSync(out, JSON.stringify({ tool: "router", variant: variant.name, cases: casesPath, run_at: new Date().toISOString(), rows }, null, 1));
console.log("saved", out);
