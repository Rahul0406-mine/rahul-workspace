# round-4-integration

Prompt: `probes/ask-round-4.txt`

### 1. `jev-router` and `jev-for-all` inside Claude Code

* **`jev-router` Integration & Settings**:
  * **Plugging in**: Runs a local loopback proxy (`jev-claude`) that intercepts Claude Code traffic via `ANTHROPIC_BASE_URL` [1]. It registers `Jev Router` in Claude Code's native `/model` picker to toggle between routed and manual modes [1, 2]. It injects a status line showing turn routing (e.g., `⚡ haiku p=0.98`), which can be disabled via `JEV_NO_STATUSLINE=1` [3, 4].
  * **Settings**: Configured via `JEV_API_KEY` (or `TYPESAFE_API_KEY`) in `.env` or `~/.jev-router.env` [4-6].
  * **Routed Labels/Tiers**: Fast (Haiku), Balanced (Sonnet), Strong (Opus), and Long (Fable, disabled unless `JEV_ALLOW_FABLE=1`) [7].
  * **Measured Misroutes & Savings**: **Not in sources** (sources state that `jev-router` publishes no measured quality delta or quota savings) [8].
  * **User Issues**: Prompt text leaves the local machine [9]; older MCP JSON Schema fields required normalization [6]; unsupported fields (e.g., adaptive thinking on Haiku) had to be stripped before forwarding [10]; selecting a model via Enter could overwrite Claude Code's default model setting (restored on exit) [11].

* **`jev-for-all` Integration & Settings**:
  * **Plugging in**: Installed as a Claude Code plugin via `/plugin marketplace` or `bunx jev-for-all@latest init` [12, 13]. Works via a launcher command (`jev-for-all start`) calling OpenRouter's alpha Decisions API (`~typesafe/jev-latest`) on the first prompt [14, 15].
  * **Settings**: Configured via `~/.config/jev-for-all/config.json` and `models.json` [12, 16].
  * **Routed Labels/Tiers**: `light` (Claude Haiku, `max` effort), `standard` (Claude Sonnet, `auto` effort), and `heavy` (Claude Sonnet, min effort `high`) [16, 17].
  * **Measured Misroutes & Savings**: Measured 35% cost savings (\$0.658 vs \$1.014) on 12 coding tasks compared to always Sonnet [18, 19], and 37% input token savings in lean mode [19, 20]. Misroute rate was ~3.4% (sent ~2 of 58 prompts to a cheaper tier when a stronger one was needed) [21].
  * **User Issues**: Model tier is locked on the first prompt and stays on the cheaper model even if session complexity escalates [21]; per-prompt skill/subagent hints increased token costs by 50–70% (adding 18 unused skill suggestions in a session), forcing hints off by default [21, 22]; older versions blocked slash commands like `/loop` [21]; lean mode disables all skills/MCPs for the entire session [21]; added ~0.5s decision delay [21]; prompt text and tool outputs leave the machine [21, 23]; local self-hosted Laya backend suffered poor routing accuracy (37.5%–42.2% skill hit rate) [24].

---

### 2. `jev-belay` Configuration, Logging, and Cost

* **Hook Type**: Plugs into Claude Code's `Stop` hook to catch unverified "done" claims before a turn ends [25, 26].
* **Configuration Switches**:
  * `shadow` (`JEV_BELAY_SHADOW=1`): Runs full evaluation and logs what it would block, but lets the turn finish without blocking [27, 28].
  * `threshold` (`JEV_BELAY_THRESHOLD`): Sets the `claims_done` cutoff threshold (shipped default is 0.70) [27, 29, 30].
  * `caps`: Enforces safety caps of 1 block per prompt, no block within 60 seconds of the last, and maximum 3 blocks per session [31, 32].
* **Logging**: When `log` / `JEV_BELAY_LOG=1` is enabled, it appends structured JSONL decisions to `~/.claude/belay/decisions.jsonl` [27, 31]. Logs include 4 question scores (`claims_done`, `claims_verified`, `verification_applies`, `outcome`), file change counts, checks run/passed, latency, cost, and verdicts [29, 31, 33, 34].
* **Cost Per Session**:
  * Per evaluated stop: \$0.00005 per call (1 request, 4 questions, ~1,222 median tokens) [25, 35].
  * Overall session cost: **Not in sources** as a fixed total (depends on total stops, though 1,000 evaluated checks cost \$0.05) [25, 35]. Only 17.7% of stops reach Jev (the rest are checked locally for free) [35, 36].

---

### 3. Jev Anti-Patterns & Workspace Application

* **What Sources Say Jev Should Never Be Used For**:
  1. *Text / prose / code generation*: Cannot generate free-form text, write code, or draft replies [37-40].
  2. *Math, arithmetic, & counting*: Cannot do math or count items, words, or characters reliably [38, 41-43].
  3. *Date/time comparisons*: Cannot compare date ordering, perform date math, or evaluate time windows [38, 42, 44, 45].
  4. *Numeric closeness*: Cannot judge closeness of hex/RGB values or raw assembly/binary [38, 42, 46, 47].
  5. *Multi-hop indirection*: Fails on System Two multi-step reasoning or indirect properties [38, 48-50].
  6. *Probability math across questions*: Noul/Choice/Score values are not directly comparable [38, 42, 44, 45, 51].
  7. *Adversarial inputs without explicit criteria*: Sensitive to adversarial framing/injections unless bound by strict criteria [38, 51-53].
  8. *Unfiltered large states*: Suffer from context rot when state contains excessive irrelevant detail [38, 49, 53, 54].
  9. *Sole authority over actions*: Must act as a hint or code-validated check, never as sole authority [55-57].

* **Application to Workspace Components**:
  * **Job Radar**: Writing digest summaries is forbidden (Jev cannot generate text) [38-40, 58]; calculating posting ages/dates belongs in Python [38, 44, 45]; passing raw article text dumps into state causes context rot and requires pre-filtering in code [38, 49, 53].
  * **Lead Pipeline**: Counting leads or duplicate tallies belongs in Python [38, 41, 43]; generating lead tables cannot use Jev [38-40]; recency/date math must stay in code [38, 44, 45].
  * **Post Drafts**: Generating or rewriting post drafts and humanizing text requires a generative LLM, not Jev [37-40]; word/character counting for de-slop scorecards belongs in Python [38, 41, 43].
  * **Agent Rule Files (`[suspicious link removed]`)**: Executing multi-step System Two agent workflows directly cannot be done by Jev [38, 48, 49, 59]; Jev cannot act as sole authority over rule enforcement without code-level gate logic [55-57].

---

💡 **Next Step**: Would you like to draft a Python script or Claude Code hook configuration to integrate Jev as a gate for one of your workspace pipelines?

## Citations

- 1, 2, 3, 4, 5, 6, 7, 9, 10, 11: GitHub - gargpratyush/jev-router: Route to the cheapest model in claude code for your task using jev-router · GitHub
- 8, 22, 57: jev-for-all/WHERE-JEV-WINS.md at main · emirbartu/jev-for-all · GitHub
- 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 23, 24: GitHub - emirbartu/jev-for-all: Jev for every agentic development workflow — the System One decision model wired into whatever harness an agent codes in: OpenCode today, Claude Code and Hermes adapters next. · GitHub
- 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36: GitHub - valentynkit/jev-belay: Claude Code Stop hook that blocks an unverified done: reads the transcript for evidence, asks Jev once, fails open on everything else · GitHub
- 37: How to Call TypeSafe AI's Jev Model from Python | Blog | Ekky Armandi
- 38, 39, 41, 44, 46, 48, 49, 52, 54: Jev 1.13 jaggedness - TypeSafe AI
- 40, 59: jev-docs-introduction.txt
- 42: TypeSafe Jev Tutorial: API, Code Examples & 12 Use Cases | Oflight
- 43, 45, 47, 50, 53: jev-docs-reference.txt
- 51: devx AI lab: Jev 1.13 Fastest, Cheapest, Twelfth (summary)
- 55: GitHub - thruwire/foreman: An agent supervisor and software factory foreman powered by TypeSafe's Jev model · GitHub
- 56: foreman/docs/why-jev.md at main · thruwire/foreman · GitHub
- 58: Workspace brief