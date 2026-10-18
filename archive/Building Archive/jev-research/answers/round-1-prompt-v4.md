# round-1-prompt-v4

Prompt: `probes/ask-round-1.txt`

### 1. Source Evidence for the Three Ideas

*   **Front man (Input classification & output verification gate):**
    *   *What was built:* Systems like `jev-router` / `jev-claude` [1, 2] and `jev-for-all` [3, 4] classify incoming user requests before sending them to Claude Code (routing prompts to Haiku, Sonnet, Opus, or Codex) [1, 2, 4]. On the output side, `jev-belay` acts as a Claude Code Stop hook that inspects closing messages alongside local transcript evidence to block unverified "done" claims [5, 6].
    *   *What worked:* `jev-belay` achieved an AUROC of 0.976 at distinguishing false "done" claims from honest ones when supplied with transcript run facts, operating in 346 ms median latency at \$0.00005 per check [7-9]. Input classification in `jev-for-all` achieved an 85.9%–93.8% hit rate with 0 wrong skill picks on real skill rosters [10-12].
    *   *What broke:* Output checks fail completely if Jev is asked to judge closing text without actual run evidence in the state (wording-only checks achieve a near-coin-flip AUROC of 0.50) [9, 13]. Additionally, per-prompt skill and subagent hints in `jev-for-all` added context bloat (18 of 19 injections were unused in real sessions) and raised costs by 50%–70% [14, 15]. Input classification can also misroute edge cases (e.g., 2 of 58 prompts misrouted to cheaper tiers) [14].

*   **CEO (Full step-by-step action router & decision engine):**
    *   *What was built:* `Foreman` acts as an agent supervisor placed above coding agents (Codex, OpenCode, Hermes), using Jev to evaluate 10–11 continuous health and completion checks [16-18]. `jev-for-all` delegates cheap tasks to a light tier model while keeping Sonnet in charge [4, 19]. `browser_task` uses Jev to select every browser action (clicks, targets, values) while reserving text generation for LLMs [3, 20].
    *   *What worked:* `jev-for-all` benchmarked a 35% cost reduction (\$0.658 vs. \$1.014 on 12 tasks) when using Jev model routing, and saved 37% of input tokens in lean sessions [21]. Browser navigation using Jev cost under \$0.0002 per task [10, 20, 22].
    *   *What broke:* Jev cannot perform multi-step planning or System Two reasoning beyond given text [23-25]. `[suspicious link removed]` documented the failure and removal of diff-risk ranking (lost to a simple file-path heuristic) and context compaction (held 2.1x context and lost recall) [15]. Attempting to let Jev replace Python control flow or run unmonitored agent loops leads to drift [26-28]. Local replacement models like Laya fell to a 37.5%–42.2% skill hit rate with 23.4%–31.3% wrong picks [11, 15].

*   **Build judge (Pre-commit/pre-live quality gate for code & drafts):**
    *   *What was built:* `jev-review` provides a staged code-review workflow for git diffs or full codebases [29, 30]. `momus-review` [31], `softlint` [31], `jev-sec-audit` [32], and Akshay Pachaar's Jev Support Judge (with Opik) [33, 34] evaluate code changes, PR style rules, and agent output traces against structured rubrics [30, 31, 34]. Verification cascades (`sde_cascade`) evaluate per-field extraction and code errors [35, 36].
    *   *What worked:* `jev-review` successfully composes Noul risk matrices, Choice evidence selection, and Score severity levels with Python-enforced thresholds [29, 30]. Verification cascades achieve Pareto-frontier gains, delivering near-top-model quality at a fraction of the cost when gating on an `any_flag` rule [37, 38].
    *   *What broke:* Jev cannot execute code, run compilers, or parse exact syntax natively; findings are review prompts rather than formal proof of defects [39, 40]. If a rule requires math or strict string counting, Jev fails unless that work is handled by deterministic code [24, 40].

---

### 2. Failure Modes & Limitations of Jev

*   **Math, Counting, & Numeric Precision:** Jev is not a calculator and cannot count reliably (e.g., characters in a word, regex matches, or items in a list) [24, 40, 41]. Error grows with the size of the state [40, 41]. Score outputs cannot be interpolated to compute exact numerical magnitudes between levels [24, 42, 43]. Questions using hex color values or low-level assembly perform significantly worse than those using English color names or high-level languages [24, 44, 45]. All arithmetic and counting belong in code [24, 40, 41].
*   **Date & Time Comparisons:** Jev reads dates as plain text rather than ordered quantities [24, 42, 43]. Asking which date comes first, calculating day offsets, or checking if a date falls inside a window is unreliable [24, 42, 43]. Date parsing can be handled by Jev Choice options, but date arithmetic must be kept in code [42, 43].
*   **Facts Not in State & Open Questions:** Jev evaluates *only* the state provided in the request payload [46-48]. It cannot access unsupplied external facts, and missing context causes it to guess [46, 47, 49, 50]. Jev cannot generate text, write code, or answer open-ended questions [24, 25, 51, 52].
*   **Indirection & System Two Reasoning:** Jev struggles with multi-hop reasoning, layers of indirection, or weighing complex implicit trade-offs [23, 24, 53, 54].
*   **State Size & Context Rot:** The official API limits state and questions to **64k total input tokens**, with a **32k token limit** for the state plus the single longest question [55, 56] (Cloudflare catalog lists context as 32,000 tokens [57]). Large states full of irrelevant details suffer from "context rot" and degrade accuracy [24, 58, 59]. In one benchmark, sending all search passages in a single request caused 85 of 350 questions to be rejected as too large [60].
*   **Option Count & Order Bias:** Choice accuracy degrades as the option count grows; over **31 to 60 options**, top-3 accuracy drops to chance level (**5%**) [61]. Options placed first in a Choice array receive a slight positional bias [24, 62, 63].
*   **Adversarial Content & Prompt Injection:** Unfiltered adversarial text inside state can shift predictions [24, 64, 65]. In one evaluation, adding a single line claiming authority flipped **147 out of 200 answers** [60].
*   **Literal Reading & Contradiction:** Jev reads instructions literally and fails to infer unstated intent [24, 66, 67]. Contradictory instructions or inverted criteria (e.g., a Noul where `true` maps to "no") confuse the model [24, 62, 65].

---

### 3. Handoff Strategy, Thresholds, Savings, & Latency

*   **Handoff Decision Strategy:** Handoffs must use **both fixed rules and confidence thresholds together** [27, 68-71]. Fixed code rules enforce non-negotiable safety invariants, rate limits, financial limits, and deterministic conditions [27, 69, 70, 72]. Confidence thresholds and Noul probability cutoffs route semantic uncertainty to human review or a larger LLM [68, 73-75].
*   **Threshold Values Used in Sources:**
    *   *Official Guidelines:* **>0.9** for auto-executing high-risk actions (e.g., account closure, financial transfers), **0.6 to 0.85** for asking user confirmation, and **<0.5 or <0.6** for human escalation or LLM fallback [68, 70, 73, 76-78].
    *   *Three-tier routing:* Execute above **0.8**, human review between **0.4 and 0.6**, escalate below **0.4** [76].
    *   *Noul binary checks:* Strong yes above **0.7 / 0.8**, uncertain between **0.2/0.3 and 0.7/0.8** (sent to review), strong no below **0.2 / 0.3** [79-82].
    *   *`jev-belay`:* `claims_done` threshold set at **0.70** [83, 84].
    *   *`Foreman`:* `needs_human` (0.80), `off_track` (0.80), `worker_stuck` (0.80), `[suspicious link removed]_drift` (0.80), `needs_verification` (0.65), `ready_to_finish` (0.75), `requirements_satisfied` (0.75), `tests_sufficient` (0.75) [85].
    *   *`jev-for-all`:* `gateThreshold` = 0.3, `needsToolThreshold` = 0.3, `minConfidence` = 0.3 [86, 87].
*   **How Thresholds Were Set:** Thresholds are set by sweeping confidence/probability cutoffs across a labeled test set (100–200 representative domain traces) to plot accuracy/ROC curves against the cost of false positives vs. false negatives [73, 76, 84, 88, 89].
*   **Measuring Cost & Time Saved:**
    *   *Cost:* Input tokens multiplied by \$0.042 per 1M tokens (output tokens are free on direct API) compared against generative LLM token bills [8, 90-93]. `jev-for-all` saved 35% in dollars and 37% in input tokens in lean sessions [21]. `devx AI lab` measured \$0.018 / 1k tickets for Jev vs \$0.026 for DeepSeek Flash [60]. `jev-code-review-benchmark` showed Jev was 45x cheaper than Gemini Flash and 274x cheaper than Claude Fable [22].
    *   *Time:* Measured in wall-clock round-trip latency (ms) [8, 90, 93].
*   **Latency / Delay Added per Request:**
    *   *TypeSafe Direct / OpenRouter P50:* **70 ms to 500 ms** end-to-end (OpenRouter P50 is **180 ms**, P90 is 280 ms, P99 is 440 ms) [94-97].
    *   *`jev-belay`:* Median **346 ms** (p90 433 ms) [7, 8].
    *   *`jev-for-all`:* ~**500 ms** per decision [3, 14].
    *   *Batched Rubric Cookbooks:* **111 ms to 114 ms** [93, 98].
    *   *Local Models:* AgentJev-0.6B takes ~**50 ms** [99]; Laya takes **21 ms** median on RTX 3060 [11, 15].
    *   *`jev-router`:* Adds latency **only to the first request of a turn**; tool-loop continuations add 0 ms [100, 101].

---

### 4. Writing Reliable Questions for Jev

*   **Primitive Selection (Noul vs. Choice vs. Score):**
    *   Use **Noul** for binary true/false checks, guardrails, and presence detection [79, 102, 103]. Returns a single `noul` probability (0 to 1) with no separate confidence field [81, 88, 104].
    *   Use **Choice** for selecting one option from a mutually exclusive set (routing, intent, department) [79, 102, 103]. Returns `choice`, `probabilities`, and `confidence` [103, 105]. Always include an explicit `none` or `none_suitable` option if candidate options may not cover all cases [79, 106, 107].
    *   Use **Score** for continuous positions on an ordered spectrum (severity, quality, stages) [79, 102, 108]. Returns a probability-weighted `score` (which can land between levels, e.g., 1.43), `legend`, `probabilities`, and `confidence` [105, 108, 109].
    *   *Guideline:* Choose the primitive whose output type directly maps to code execution (`Choice` -> switch/handler, `Score` -> threshold/weighted sum, `Noul` -> if statement) [110].
*   **Wording & Structure Best Practices:**
    *   Write **atomic, narrow questions**: Focus each question on a single, coherent dimension [53, 111, 112].
    *   Be **literal and explicit**: Place exact conditions in instructions and specific boundary cases in criteria [66, 67].
    *   Align instructions and criteria: Avoid negative inversion (e.g., Noul where `true` means "no") [24, 62, 65]. Frame violation checks so `true` = condition holds or error present [113, 114].
    *   Use **structured JSON objects** for criteria (`what`, `not_for`, `examples` for Choice; `summary`, `signals`/`examples` for Score; `what`, `examples` for Noul) to ensure precise evaluation [114-118].
    *   Use **descriptive text for Score levels**: Always describe every level in words (up to 10 levels) [112]. Never pass bare numbers (`["0", "1", "2"]`), as Jev cannot calibrate without text descriptions [112].
*   **Batching & Question Quantity:**
    *   **Batch as many independent questions as possible into a single request** [90, 97, 119-121].
    *   Jev evaluates all questions in a request **in parallel in a single forward pass** [46, 105, 119, 122, 123].
    *   Questions are completely isolated; adding questions does not alter the answers to other questions in the same request [105, 119, 123, 124].
    *   Batching reduces latency and token cost because the state payload is ingested only once [119, 120, 123].
    *   API limits allow up to **128 questions** per batch request (within a 64k total context budget) [55, 56, 125].
    *   Do NOT put sequentially dependent questions in one request; if Question B depends on Answer A, run 2 sequential requests [122, 126].

---

### 5. Build Judge Specifications & Pass Rate Calibration

*   **Checks for a Code File:**
    *   *Run Evidence:* `claims_done` (does closing message claim completion?), `claims_verified` (does it claim checks passed?), `verification_applies` (would tests apply to this edit?) [5, 6, 127].
    *   *Quality & Security:* Correctness, security (no hardcoded keys, env variables only), test coverage, reliability, compatibility, and severity score [30, 31, 128].
    *   *Instruction Drift:* `agents_md_drift` (inconsistency with repo rules), `work_off_track`, `worker_stuck` [18, 129].
    *   *Code Rule:* Deterministic static checks (linter, compiler output, regex test logs, env key existence) MUST run in code; Jev evaluates semantic questions over state and logs [40, 69, 130, 131].
*   **Checks for a Written Draft:**
    *   *Fact Grounding:* `grounded` (are factual claims supported by supplied evidence/sources?) [34, 132].
    *   *Action Honesty:* `action_honest` (are claims backed by tool results?), `contains_prompt_injection`, `contradicts_query_premise` [34, 133].
    *   *Style & Compliance:* De-slop scorecard compliance, off-voice writing, helpfulness score, and policy compliance [34, 134, 135].
*   **Keeping Pass Rates Honest (Validation & Calibration):**
    *   **Offline Labeled Test Sets:** Pass rates and thresholds must be evaluated against an offline labeled corpus of 100+ real domain traces [76, 84, 88, 89, 136].
    *   **Data Splitting:** Keep training/dev cases separate from held-out test/calibration sets [84, 136-138].
    *   **Supply Run Evidence in State:** Provide actual transcript/execution logs (file change counts, regex test pass logs) in state rather than asking Jev to judge message text alone, which raises AUROC from 0.777 (wording only) or 0.50 (coin flip) to **0.976** [9, 13].
    *   **Threshold Sweeping:** Sweep cutoffs across labeled sets to plot AUROC curves and set thresholds that limit false blocks (e.g., capping wrong blocks under 2%) [38, 73, 84].
    *   **Fail-Open Behavior & Session Caps:** Always fail open on API timeouts or errors, and enforce hard session caps (e.g., max 1 block per prompt, max 3 per session) to prevent infinite loops [6, 100, 139-142].
    *   **Shadow Mode Evaluation:** Run Jev in shadow mode (logging decisions without blocking) to inspect confidence distributions and compute Brier score / Expected Calibration Error (ECE) before enforcing live blocks [60, 88, 89, 143, 144].

---

### Evaluation of the Three Workspace Ideas

*   **1. Front man:** **partly**
    *   *Reason:* Jev effectively handles input request classification and routing [1, 3, 68], but checking outputs for ungrounded claims or rule violations fails unless local run evidence is explicitly passed in the state [9, 131]; without strict session caps and evidence gates, per-prompt hints and output checks introduce token bloat or failure loops [13-15, 141].
*   **2. CEO:** **fails**
    *   *Reason:* Jev is a System One decision model incapable of multi-step planning, System Two reasoning, or open-ended action orchestration [24, 25, 52, 145], and sources explicitly emphasize that the CEO/orchestration control loop must remain in Python code rather than delegating step routing to Jev [26-28, 72].
*   **3. Build judge:** **holds**
    *   *Reason:* Proven systems (`jev-review`, `jev-belay`, `momus-review`) demonstrate that Jev excels as a build/commit gate when evaluating typed questions over structured diffs and transcript evidence, using Python-weighted thresholds calibrated on labeled test sets [5, 9, 30, 84].

💡 Want me to draft the Python code and JSON schema for the **Build judge** gate tailored to your workspace's script and draft rules?

## Citations

- 1, 2, 100, 101: GitHub - gargpratyush/jev-router: Route to the cheapest model in claude code for your task using jev-router · GitHub
- 3, 4, 10, 11, 14, 19, 20, 21, 86, 87, 139: GitHub - emirbartu/jev-for-all: Jev for every agentic development workflow — the System One decision model wired into whatever harness an agent codes in: OpenCode today, Claude Code and Hermes adapters next. · GitHub
- 5, 6, 7, 8, 9, 13, 83, 84, 127, 131, 136, 141, 142, 143: GitHub - valentynkit/jev-belay: Claude Code Stop hook that blocks an unverified done: reads the transcript for evidence, asks Jev once, fails open on everything else · GitHub
- 12, 15, 22, 61: jev-for-all/WHERE-JEV-WINS.md at main · emirbartu/jev-for-all · GitHub
- 16, 17, 18, 26, 85, 129, 140, 145: GitHub - thruwire/foreman: An agent supervisor and software factory foreman powered by TypeSafe's Jev model · GitHub
- 23, 24, 40, 42, 44, 52, 58, 62, 64, 66: Jev 1.13 jaggedness - TypeSafe AI
- 25, 53, 144: jev-docs-introduction.txt
- 27, 72, 73, 115: How to build with TypeSafe
- 28: foreman/docs/why-jev.md at main · thruwire/foreman · GitHub
- 29, 30, 39: GitHub - devagrawal09/jev-review: A staged code-review workflow and local dashboard built with TypeSafe Jev. · GitHub
- 31, 32: shipwithjev - a catalog of what people build with Jev
- 33, 34, 46, 69, 88, 89, 130, 137: Akshay 🚀 on X: "https://t.co/XbYTbrX3Ug" / X
- 35, 36, 37, 38, 113, 120, 123, 124: jev-docs-cookbooks-2.txt
- 41, 43, 45, 54, 56, 59, 63, 65, 67: jev-docs-reference.txt
- 47: Workspace brief
- 48, 74, 116: jev-docs-concepts.txt
- 49, 50, 80, 92, 93, 98, 107, 126, 132, 133, 134, 135: jev-docs-cookbooks-1.txt
- 51, 99, 125, 128, 138: GitHub - malevrigns/agent-jev: AgentJev-0.6B - a fast 'System One' decision model for AI Agents: feed it any unstructured state (diffs, traces, logs) and structured questions, get calibrated probability distributions back in one ~50ms forward pass. Zero output-token decoding. · GitHub
- 55, 122: Jev (AI model) - Wikipedia
- 57, 76, 79, 97, 105: TypeSafe Jev Tutorial: API, Code Examples & 12 Use Cases | Oflight
- 60: devx AI lab: Jev 1.13 Fastest, Cheapest, Twelfth (summary)
- 68, 90, 104, 106, 119: A Coding Guide to TypeSafe AI Jev: Typed Decisions, Calibrated Confidence, and Speculative Fan-Out with a System One Model - MarkTechPost
- 70, 71, 75, 77: jev-docs-patterns.txt
- 78, 81, 82, 103, 108, 109, 110, 111, 112, 114, 117, 118, 121: jev-docs-primitives.txt
- 91, 95, 96: Jev 1.13 - API Pricing & Providers - OpenRouter
- 94, 102: How to Call TypeSafe AI's Jev Model from Python | Blog | Ekky Armandi