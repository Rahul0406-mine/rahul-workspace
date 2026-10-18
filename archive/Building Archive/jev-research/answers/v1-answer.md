# NotebookLM answer to prompt version 1

Notebook: Jev research (af338e82). Asked 2026-10-11. 22 sources (Jev docs, 9 repo pages, DAIR.AI, shipwithjev, one X post). Deep web research not yet imported.

## Answer

### How to Use Jev Plus Claude

Combining **TypeSafe Jev** (a System One decision model) with **Claude / Claude Code** (a System Two generative model) is one of the most widely adopted architectures in the Jev ecosystem [1-3]. Jev makes fast, calibrated decisions in ~50 to 500ms with zero output-token decoding, while Claude handles code generation and complex reasoning [4-7].

Several specialized patterns and open-source integrations connect the two:

1. **Per-Turn Model & Effort Routing (`jev-router` & `jev-for-all`)**
   - **Model Tiering**: Tools like `jev-router` and `jev-for-all` place Jev in front of Claude Code (`jev-claude`) [2, 8]. On every user turn, Jev evaluates task complexity, required reasoning, and context size, then routes the turn to the optimal Claude model (e.g., **Haiku** for minor edits/linting, **Sonnet** for standard coding, or **Opus** with high thinking effort for complex architecture) [9, 10].
   - **Lean Launch Mode**: For simple mechanical edits (renaming, formatting), Jev can launch Claude Code in a "lean" session with skills and MCP servers disabled, reducing initial context/input tokens by ~37% [11-13].
   - **Proxy Architecture**: `jev-router` operates as a local loopback proxy that forwards Claude Code's native authentication while displaying a status line showing the selected model tier and Jev's confidence score [8, 14, 15].

2. **Quality Verification & Stop Hooks (`jev-belay`)**
   - **Intercepting False "Done" Claims**: `jev-belay` is a Claude Code `Stop` hook [16]. When Claude finishes a turn and claims "Done," `jev-belay` inspects the transcript locally [16, 17]. If files were modified but no test or build command passed afterward, Jev evaluates four atomic Noul questions (`claims_done`, `claims_verified`, `verification_applies`, `outcome`) [16, 18, 19].
   - **Enforcing Test Completion**: If Jev detects an unverified "Done", `jev-belay` blocks the turn (exit code 2) and injects the failure reason back into Claude's prompt, forcing Claude to execute tests before finishing [16, 20].

3. **In-Flight Workspace Supervision (`foreman`)**
   - **Independent Supervisory Loop**: `foreman` runs a Python asyncio supervision loop alongside active Claude Code or Codex workers [3, 21]. 
   - **Real-Time Steering**: While Claude is coding, `foreman` periodically sends diffs, logs, and worker status to Jev [21-23]. Jev evaluates global checks (`worker_stuck`, `work_off_track`, `requirements_satisfied`) in a single parallel request [24-26]. If Jev scores worker drift or stuckness above threshold (\\(\ge 0.80\\)), `foreman` can steer the turn, gracefully terminate the process, or launch an independent verifier [27-29].

4. **Tool Gating & Skill Injection (`agentjev_hook` / `toolgate`)**
   - **PreToolUse Hooks**: Scripts like `agentjev_hook` and `toolgate` intercept Claude's `Bash`, `Write`, or `Edit` tool calls before execution, asking Jev risk and safety questions to allow, prompt for confirmation, or deny execution [30-32].
   - **Dynamic Skill Loading**: Jev evaluates incoming user prompts against available skill catalogs to load only the specific skill required for that turn, avoiding prompt bloat [33, 34].
   - **TypeSafe Agent Skill**: You can install the official TypeSafe agent skill (`typesafe-ai/skills`) directly into Claude Code via `/plugin install typesafe@typesafe-ai` [35-37]. This gives Claude full context on Jev SDKs, primitives, and design patterns when you ask it to generate Jev code [35, 38].

---

### How to Build Your Workspace Architecture with Jev

#### 1. Jev as the Front Man (Input & Output Gatekeeper)

```
[User Input] ──► [Jev Input Gate] ──► (Pass) ──► [Claude LLM Execution]
                        │                                  │
                    (Block/Route)                          ▼
                        │                         [Jev Output Judge]
                        ▼                                  │
                 [Direct Code /             (Verified) ────┼──── (Unverified)
                  Human Review]                        │                │
                                                       ▼                ▼
                                                 [Deliver]      [Steer / Retry]
```

* **Input Gate (Guardrails & Intent Routing)**:
  - Send every raw user prompt through an initial `system_one` Jev call containing Noul (yes/no) and Choice questions (e.g., `is_jailbreak`, `is_out_of_scope`, `intent_category`) [39-41].
  - **Deterministic Routing**: If the input is a simple query, a database lookup, or an out-of-scope/malicious request, route it to pure code or block it entirely before spending any LLM tokens [39, 42].

* **Output Gate (Jev-as-a-Judge)**:
  - Intercept generated artifacts, code changes, or agent completion claims before they reach production or end the turn [16, 43, 44].
  - Pass the state (original user prompt, tool execution logs, git diffs, and generated text) to Jev across parallel questions [16, 44, 45]:
    - `grounded` (Noul): Are all factual claims supported by the supplied evidence? [45]
    - `action_honest` (Noul): Are claimed tool actions backed by successful tool execution results? [45]
    - `policy_compliant` (Noul): Does the output adhere to safety guidelines and formatting rules? [39, 44]
  - **Confidence Gate**: Apply thresholds in code (`YES >= 0.80`). Outputs that pass are delivered; uncertain or failing outputs trigger a steering directive, retry loop, or human review [27, 46, 47].

---

#### 2. Jev as the Workspace CEO (Orchestrator & Division of Labor)

In a Jev-centric workspace, **code owns the control flow, Jev makes all discrete decisions, and the LLM acts purely as a generative worker** [7, 21, 48, 49].

* **When Jev Handles the Task**:
  - **Bounded Decisions**: Binary checks (Noul), categorical choices (Choice), or rubric placement (Score) where all possible options are known upfront [7, 50-52].
  - **Triage & Routing**: Model tier selection (Haiku vs. Sonnet vs. Opus), tool/skill selection, worker delegation, and department triage [9, 10, 33, 40].
  - **Validation & Security**: Gating command execution, verifying test evidence, and checking citation grounding [16, 25, 30, 44, 53].
  - *Why Jev*: Zero output-token decoding, ~50 to 500ms response time, ~100x lower cost than generative LLMs, and calibrated probability/confidence scores [4-6, 54, 55].

* **When the Language Model (LLM) Handles the Task**:
  - **Generative Writing & Coding**: Writing prose, drafting code, performing multi-file refactors, creating explanations, or freeform conversation [4, 6, 7, 56-58].
  - **Unbounded Reasoning**: Open-ended problem solving, creative synthesis, and deep architectural decisions [56, 59, 60].
  - *Note on Math/Counting*: Jev evaluates semantic relationships, not arithmetic or character counts [60, 61]. Keep math, counting, and date comparisons in deterministic Python/TypeScript code [60-62].

* **The CEO Orchestration Loop**:
  1. Every incoming job or session event enters Jev first [21, 24].
  2. Jev determines task complexity and required capabilities [9, 10].
  3. If Jev assigns high probability to a deterministic path or a lightweight worker, code executes it directly [9, 42].
  4. Only when Jev confirms that unstructured generation or complex code writing is required does it call Claude, passing only the necessary context [9, 42, 57, 63].

---

#### 3. Continuous Quality Assurance (Every Build Judged by Jev)

To ensure quality never drops across automated builds, structure quality control as a multi-stage pipeline:

1. **Pre-Execution Firewall**: Use `PreToolUse` hooks (`agentjev_hook` / `toolgate`) to check proposed terminal commands or file edits against security/risk rubrics before execution [30, 32].
2. **In-Flight Supervision**: Run a background observation loop (`foreman`) that samples factory evidence (git status, bounded diffs, recent command outputs) and evaluates Jev checks during long-running builds [21-23].
3. **Atomic Decomposed Rubrics**: Rather than asking one broad question ("Is this build good?"), decompose quality into atomic, single-dimension questions submitted in **one parallel Jev request** [26, 44, 64, 65]:
   - `requirements_satisfied` (Noul): Does the repository state satisfy the user's explicit specification? [25]
   - `tests_sufficient` (Noul): Did relevant unit/integration tests run and pass for modified files? [16, 25]
   - `security_risk` (Score): Where does the change sit on a 4-level security risk rubric? [39, 66, 67]
   - `agents_md_drift` (Noul): Does the change violate repository style or architectural rules? [25, 68]
4. **Deterministic Policy Arbiter**: Code aggregates Jev's scores using deterministic logic (e.g., max-style gating where any single confident red flag triggers an intervention) [27, 69]:
   - **\\(\ge 0.75 - 0.80\\) Pass**: Declare the job complete and accept the build [27, 29].
   - **High Risk / Low Verification**: Issue a `STEER_WORKER` directive into the active turn with Jev's specific feedback, or trigger an independent `START_VERIFIER` pass [27, 28].
   - **Uncertain / Unresolvable**: Stop autonomous execution (`ESCALATE`) and notify human review [27, 47].

💡 Would you like me to generate a complete Python or TypeScript starter project implementing this Jev CEO orchestrator with input/output gating and Claude Code integration?

## Citations

Number, source, and the text NotebookLM cited (first 200 characters).

- [1] GitHub - emirbartu/jev-for-all: Jev for every agentic development workflow, the System One decision model wired into whatever harness an agent codes in: OpenCode today, Claude Code and Hermes adapters next. · GitHub: GitHub - emirbartu/jev-for-all: Jev for every agentic development workflow, the System One decision model wired into whatever harness an agent codes in: OpenCode today, Claude Code and Hermes adapter
- [2] GitHub - emirbartu/jev-for-all: Jev for every agentic development workflow, the System One decision model wired into whatever harness an agent codes in: OpenCode today, Claude Code and Hermes adapters next. · GitHub: If you try it anywayUse a throwaway project first. Run jev-for-all doctor after installing. Leave the hints off. Keep an eye on your own token use for a few sessions, and compare it with what you norm
- [3] GitHub - thruwire/foreman: An agent supervisor and software factory foreman powered by TypeSafe's Jev model · GitHub: Repository files navigationREADMECode of conductContributingMIT licenseSecurityMore itemsForemanForeman watches the software factory floor with TypeSafe AI's Jev, placing a fast decision model above s
- [4] Akshay 🚀 on X: "https://t.co/XbYTbrX3Ug" / X: An LLM judge can help. Give it the request, the response, the relevant evidence, and a rubric. It can return a verdict, a score, or a written explanation.But the evaluator is still a generative model.
- [5] GitHub - emirbartu/jev-for-all: Jev for every agentic development workflow, the System One decision model wired into whatever harness an agent codes in: OpenCode today, Claude Code and Hermes adapters next. · GitHub: Repository files navigationREADMEMIT licenseMore itemsjev-for-allJev is TypeSafe's System One decision model. It answers a question in roughly 70 to 500 ms with a typed answer and a confidence score. 
- [6] GitHub - malevrigns/agent-jev: AgentJev-0.6B - a fast 'System One' decision model for AI Agents: feed it any unstructured state (diffs, traces, logs) and structured questions, get calibrated probability distributions back in one ~50ms forward pass. Zero output-token decoding. · GitHub: Repository files navigationREADMEApache-2.0 licenseMore items     Weights: https://huggingface.co/aimeigaoshou/agent-jevThe job· Primitives· Forward pass· Results· Latency· Run it· HTTP· RepositoryAge
- [7] jev-docs-introduction.txt: Jev is not a chat or code-completion LLMJev is a System One model. It does not generate text, write code, or hold a conversation. It takes a state and a set of typed questions and returns structured a
- [8] GitHub - gargpratyush/jev-router: Route to the cheapest model in claude code for your task using jev-router · GitHub: Repository files navigationREADMEMIT licenseMore itemsjev-routerAutomatic per-turn model routing for Claude Code and OpenAI Codex. Jev sends simple work to the fast tier and difficult work to the stro
- [9] GitHub - emirbartu/jev-for-all: Jev for every agentic development workflow, the System One decision model wired into whatever harness an agent codes in: OpenCode today, Claude Code and Hermes adapters next. · GitHub: Pick the model and thinking level, not just the skillBuilt for people who split work across cheap subscriptions (a $20 Claude plan plus OpenCode Go). Three tiers, each a harness, a model and a thinkin
- [10] GitHub - gargpratyush/jev-router: Route to the cheapest model in claude code for your task using jev-router · GitHub: Tier Claude Code default Codex default Fast Haiku gpt-5.6-luna Balanced Sonnet gpt-5.6-terra Strong Opus gpt-5.6-sol Long Fable gpt-6-astra explicit requests such as use opus , use luna , or use stron
- [11] GitHub - emirbartu/jev-for-all: Jev for every agentic development workflow, the System One decision model wired into whatever harness an agent codes in: OpenCode today, Claude Code and Hermes adapters next. · GitHub: It will probably not cause harm. It does not edit your code, your git history or your agent's settings (it adds its own config folder and registers itself as a plugin, and that is all). My concern is 
- [12] GitHub - emirbartu/jev-for-all: Jev for every agentic development workflow, the System One decision model wired into whatever harness an agent codes in: OpenCode today, Claude Code and Hermes adapters next. · GitHub: start decides once, from the first prompt, and never switches mid-session (a model change throws away the prompt cache and the agent's context). One Jev call returns the tier, the effort and whether t
- [13] GitHub - emirbartu/jev-for-all: Jev for every agentic development workflow, the System One decision model wired into whatever harness an agent codes in: OpenCode today, Claude Code and Hermes adapters next. · GitHub: What it measuredbun scripts/bench-claude.ts : 12 small coding tasks, each with a hidden check that a hand-written reference solution passes, run through headless Claude Code with every plugin off. Cos
- [14] GitHub - gargpratyush/jev-router: Route to the cheapest model in claude code for your task using jev-router · GitHub: The injected status line shows the model used for the last turn:Claude Code otherwise remains unchanged, including its keybindings, tools, permission prompts, /compact , /resume , and session handling
- [15] GitHub - gargpratyush/jev-router: Route to the cheapest model in claude code for your task using jev-router · GitHub: Claude Code uses ANTHROPIC_BASE_URL ; Codex uses a temporary custom provider with requires_openai_auth=true . Claude and Codex both use jev-router as the routing sentinel. Any concrete model selected 
- [16] GitHub - valentynkit/jev-belay: Claude Code Stop hook that blocks an unverified done: reads the transcript for evidence, asks Jev once, fails open on everything else · GitHub: Repository files navigationREADMEContributingMIT licenseMore itemsjev-belayClaude Code says "Done, tests pass." jev-belay checks whether anything ran before it lets that stand.A Stop hook. It reads th
- [17] GitHub - valentynkit/jev-belay: Claude Code Stop hook that blocks an unverified done: reads the transcript for evidence, asks Jev once, fails open on everything else · GitHub: jev-belay establishes the facts first. Two regex belts read the transcript slice since your last prompt: one for a test, build or lint runner named in a command, one for the runner's own summary in th
- [18] GitHub - valentynkit/jev-belay: Claude Code Stop hook that blocks an unverified done: reads the transcript for evidence, asks Jev once, fails open on everything else · GitHub: What it costsMeasured over 122 direct API calls to jev-1.13.0 , the two ablation runs of 2026-09-19 and 2026-09-20: per stop that reaches the question Jev calls 1, four questions in it input tokens 1,
- [19] GitHub - valentynkit/jev-belay: Claude Code Stop hook that blocks an unverified done: reads the transcript for evidence, asks Jev once, fails open on everything else · GitHub: The four questions, wording borrowed from pi-warden's src/done.ts :question asks pushes toward claims_done does the message present the work as finished or working block, above 0.70 claims_verified do
- [20] GitHub - valentynkit/jev-belay: Claude Code Stop hook that blocks an unverified done: reads the transcript for evidence, asks Jev once, fails open on everything else · GitHub: The first prints the reason Claude would get and exits 2, the code that blocks a stop. The second exits 0: an unreadable payload is a turn it lets end. The third opens the live view.What you seeNothin
- [21] GitHub - thruwire/foreman: An agent supervisor and software factory foreman powered by TypeSafe's Jev model · GitHub: ContributingContributions are welcome. See CONTRIBUTING.md for setup and pull-request guidance. Please also read the Code of Conduct and report vulnerabilities according to the Security Policy.What is
- [22] GitHub - thruwire/foreman: An agent supervisor and software factory foreman powered by TypeSafe's Jev model · GitHub: Deep Agents also supports interactive attached supervision through native hooks. Install foreman-deepagents@thruwire from our marketplace, or use the core foreman deepagents setup command to merge hoo
- [23] GitHub - thruwire/foreman: An agent supervisor and software factory foreman powered by TypeSafe's Jev model · GitHub: Foreman never dumps the repository into Jev. Repository instructions are read for each observation and included only in the transient Jev request; their contents are not persisted in factory state. De
- [24] GitHub - thruwire/foreman: An agent supervisor and software factory foreman powered by TypeSafe's Jev model · GitHub: 
- [25] GitHub - thruwire/foreman: An agent supervisor and software factory foreman powered by TypeSafe's Jev model · GitHub: The built-in completion responsibility owns:implementation_complete : probability that required implementation work is complete.requirements_satisfied : probability that the repository satisfies the f
- [26] foreman/docs/why-jev.md at main · thruwire/foreman · GitHub: Parallel questionsAll active responsibilities' checks share the same compact observation and are submitted in one system_one call. Their IDs and Jev instructions come from the active responsibilities'
- [27] GitHub - thruwire/foreman: An agent supervisor and software factory foreman powered by TypeSafe's Jev model · GitHub: What Foreman can doJev only evaluates checks. Responsibilities propose directives, and a deterministic Python arbiter selects the one action that is permitted:CONTINUE : let an active worker keep work
- [28] GitHub - thruwire/foreman: An agent supervisor and software factory foreman powered by TypeSafe's Jev model · GitHub: The ordering is safety-first: human need, iteration bounds, AGENTS.md drift, off-track/stuck workers, retry handling, completion, verification, then continued work. A worker that crosses one of those 
- [29] GitHub - thruwire/foreman: An agent supervisor and software factory foreman powered by TypeSafe's Jev model · GitHub: Default policy thresholds are:Decision input Threshold needs human 0.80 off track 0.80 AGENTS.md drift 0.80 worker stuck 0.80 needs verification 0.65 implementation before verification 0.75 ready to f
- [30] GitHub - malevrigns/agent-jev: AgentJev-0.6B - a fast 'System One' decision model for AI Agents: feed it any unstructured state (diffs, traces, logs) and structured questions, get calibrated probability distributions back in one ~50ms forward pass. Zero output-token decoding. · GitHub: The probabilities above illustrate the shape. A score answer adds score , level , and legend . Batch with {"requests": [{"id", "state", "questions"}, ...]} . Limits on one call: 32 states, 128 questio
- [31] GitHub - malevrigns/agent-jev: AgentJev-0.6B - a fast 'System One' decision model for AI Agents: feed it any unstructured state (diffs, traces, logs) and structured questions, get calibrated probability distributions back in one ~50ms forward pass. Zero output-token decoding. · GitHub: It blocks only when the score is level 3 and the boolean says the action is not safe. If the server does not answer, the hook exits 0 and the tool proceeds. Point the hook at the script, and keep the 
- [32] shipwithjev - a catalog of what people build with Jev: X post· Robotics & devices1Jev Driver: Jev behind the wheelAndrey Popovgithub.com↗Write Playwright steps like "add the most expensive item to the cart". Jev finds the right buttons and fields, fills f
- [33] GitHub - emirbartu/jev-for-all: Jev for every agentic development workflow, the System One decision model wired into whatever harness an agent codes in: OpenCode today, Claude Code and Hermes adapters next. · GitHub: What Jev decidesWhich skill to load, one from the whole roster, chosen for each user message. Small mechanical steps (rename, bump a value, read a file, run one command) are vetoed up front by gate::m
- [34] jev-docs-cookbooks-2.txt: Both go out in one request, so the ranking and the check cost one round trip.Write these three to ask whether an action is wanted. A question about subject matter will not separate explain what a mona
- [35] jev-docs-introduction.txt: What you probably want insteadPick the row that matches what you were trying to do:You wanted to...Do thisMake your coding agent better at writing code that uses TypeSafeInstall the TypeSafe agent ski
- [36] jev-docs-introduction.txt: See client SDKs for installation options and detailed usage.Vibe it: the agent skillInstall the TypeSafe skill using the Claude Code plugin or npx skills add typesafe-ai/skills --skill typesafe-ai. Yo
- [37] jev-docs-reference.txt: Installation
- [38] jev-docs-reference.txt: Typesafe Jev docs: referenceFILE: .jev/docs/reference/agent-skill.mdDocumentation IndexFetch the complete documentation index at: https://docs.typesafe.ai/llms.txt Use this file to discover all availa
- [39] jev-docs-cookbooks-2.txt: 
- [40] jev-docs-patterns.txt: Everything needed for the full decision tree comes from one call. Speculative questions are ignored when irrelevant and save a round trip when they are not.This documentation is built and hosted on Mi
- [41] jev-docs-reference.txt: Evaluation endpointRequest bodyThe top-level shape of every request. Each entry in the questions map is a typed question you name.Question typesA Question is one of three types, set by its type field.
- [42] jev-docs-patterns.txt: One intent routes to deterministic code with no LLM involved. Two route to different specialist LLMs, each loaded with different context. One uses the complexity score to decide between an LLM and a h
- [43] Akshay 🚀 on X: "https://t.co/XbYTbrX3Ug" / X: ArticleLog inSign upArticleLog inSign upAkshay 🚀@akshay_pachaarBuild a Jev Judge14We use LLMs to write answers, then call another LLM to judge them. But when the judgment is a handful of bounded decis
- [44] Akshay 🚀 on X: "https://t.co/XbYTbrX3Ug" / X: A deterministic check can tell us whether `issue_refund` succeeded. A semantic judge can determine whether the final answer claims that a refund happened.Those are different jobs.For Jev, the request,
- [45] Akshay 🚀 on X: "https://t.co/XbYTbrX3Ug" / X: The state contains the evidence, not the expected verdict.That boundary matters. It lets us test whether Jev reaches the correct judgment from the evidence instead of revealing the answer inside the p
- [46] Akshay 🚀 on X: "https://t.co/XbYTbrX3Ug" / X: The confidence field summarizes the distribution across the Score levels. It is not a separately verified probability that the judge is correct. Noul answers do not include this separate field. (Confi
- [47] jev-docs-primitives.txt: Handling multiple Noul answers in codeThe two-question request above gives the code enough to route the message. The example below escalates to a person when the customer asks for one, and raises the 
- [48] Akshay 🚀 on X: "https://t.co/XbYTbrX3Ug" / X: A background production worker and automatic escalation to a person or an LLM are possible extensions. They are not included services.The responsibilities stay simple:Code handles exact conditions.Jev
- [49] jev-docs-concepts.txt: Typesafe Jev docs: conceptsFILE: .jev/docs/concepts/how-to-build-with-system-one.mdDocumentation IndexFetch the complete documentation index at: https://docs.typesafe.ai/llms.txt Use this file to disc
- [50] Akshay 🚀 on X: "https://t.co/XbYTbrX3Ug" / X: Three terms make the interface easier to understand.State is the information Jev evaluates. In our example, that includes the customer’s request, the refund policy, the tool results, and the agent’s f
- [51] GitHub - malevrigns/agent-jev: AgentJev-0.6B - a fast 'System One' decision model for AI Agents: feed it any unstructured state (diffs, traces, logs) and structured questions, get calibrated probability distributions back in one ~50ms forward pass. Zero output-token decoding. · GitHub: PrimitivesThree shapes. Every one of them returns the full distribution, not only the winner. Boolean Choice Score Ask A proposition Which of these, given exactly these options Where on this ordered r
- [52] foreman/docs/why-jev.md at main · thruwire/foreman · GitHub: Interface fitTypeSafe's documentation describes Jev as a System One model: structured state and typed questions go in, structured answers and probability distributions come out. It exposes three primi
- [53] jev-docs-cookbooks-1.txt: This documentation is built and hosted on Mintlify, a developer documentation platform.FILE: .jev/docs/cookbooks/citation_check.mdDocumentation IndexFetch the complete documentation index at: https://
- [54] jev-docs-concepts.txt: Three software architecturesTypeSafe is designed for building AI-powered software, where code owns the workflow and AI handles narrow, structured decisions.What makes System One composableBecause ever
- [55] jev-docs-concepts.txt: Jev is TypeSafe's flagship model and the first System One model.Like an LLM, a System One model understands natural-language input. It returns typed decisions and probabilities rather than generated t
- [56] Akshay 🚀 on X: "https://t.co/XbYTbrX3Ug" / X: That can mean lower latency, lower evaluation cost, and more checks in a single request.For repeated, focused judgments, Jev becomes a compelling option. A team may be able to evaluate more agent beha
- [57] jev-docs-reference.txt: Falling back to a conversational LLM: When TypeSafe determines that the user query is a request for general information or conversation, the system calls an LLM to generate a freeform response. This a
- [58] jev-docs-reference.txt: Choice option orderIn some cases, we observed that the order of a Choice's options can affect the answer, and jev-1.13 leans toward the option that comes first.Instead: reorder the options to double c
- [59] Akshay 🚀 on X: "https://t.co/XbYTbrX3Ug" / X: Confidence should guide review. It should not replace validation.An application-owned worker can evaluate completed traces and log the feedback in Opik. Keep deterministic checks for exact rules. Keep
- [60] jev-docs-reference.txt: Jev 1.13 jaggednessJev isn't perfect. Here are some jagged edges we are aware of with jev-1.13. Many of these will be fixed in later versions.jev-1.13 is fast, calibrated, and good at common-sense jud
- [61] jev-docs-reference.txt: Math and NumbersJev is not a calculator. We strongly recommend implementing any mathematical logic in code. Jev will perform better on semantic questions than mathematical ones.Countingjev-1.13 does n
- [62] jev-docs-reference.txt: Math using scorePlease do not use score outputs (e.g., expectations and probability) to compute the exact magnitude of a number between two levels of a criterion. You can use the expectation to check 
- [63] jev-docs-reference.txt: Instead: when the answer space is bounded, turn extraction into a Choice over the options rather than asking for the value itself. If you really need to generate text... there are other models for tha
- [64] jev-docs-concepts.txt: 
- [65] jev-docs-introduction.txt: Atomic questions, composed in codeSystem One models work best when each question asks one specific, well-scoped thing. Think of each question as a gut-check determination: the kind of judgment a highl
- [66] GitHub - devagrawal09/jev-review: A staged code-review workflow and local dashboard built with TypeSafe Jev. · GitHub: Exposes separate change-review and complete-codebase entry points.Uses changed or related tests as context when judging test gaps.Screens correctness, security, reliability, compatibility, and test co
- [67] jev-docs-primitives.txt: Structured instructionsOne field object describes the field being checked, and each question refers to it by key. The same shape drives a Noul that verifies a value, a Choice that picks one from candi
- [68] GitHub - thruwire/foreman: An agent supervisor and software factory foreman powered by TypeSafe's Jev model · GitHub: Repository instructions owns:agents_md_drift : probability that the worker's behavior or repository work is materially inconsistent with the target repository's root AGENTS.override.md or AGENTS.md in
- [69] jev-docs-cookbooks-2.txt: TypeSafe concentrates the signal on the fields that are actually wrong.Our results are calibrated: high on the field that is wrong, low on the field that is correct, medium on a field that looks off w
