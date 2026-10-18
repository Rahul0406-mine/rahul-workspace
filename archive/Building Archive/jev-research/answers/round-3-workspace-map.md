# round-3-workspace-map

Prompt: `probes/ask-round-3.txt`

### 1. Map Our Workspace

*   **(a) Sort incoming request (query vs. task, project, in-scope):** **Jev** (`Choice` for query/task and project; `Noul` for scope) [1-3]. *Pattern:* Intent Routing / Triage (`triage_ticket`) [2, 4]. *Reason:* Fast multi-label classification over incoming user prompt text against fixed categories without generating text [2, 3, 5, 6].
*   **(b) Keep or drop a job title (GTM Engineer only):** **Jev** (`Noul` or `Choice`) [5, 7, 8]. *Pattern:* Lead Generation / Candidate Matching [5, 7]. *Reason:* Workspace tests showed Jev judged 13/14 job titles correctly versus regex's 7/14 [8].
*   **(c) Decide whether two job posts from different boards are the same job:** **Jev** (`Noul` or `Score`) [9-12]. *Pattern:* Knowledge Graph / Entity Alignment [9, 10, 12]. *Reason:* Evaluates candidate record pairs (title, company, description) inside a single state payload [13, 14].
*   **(d) Decide whether a LinkedIn or X post is a real hiring post or commentary:** **Jev** (`Noul` or `Choice`) [3, 5, 7, 15]. *Pattern:* Inquiry / Lead Triage [5-7]. *Reason:* Categorizes raw social post text into structured intent buckets without LLM generation [5, 7, 15].
*   **(e) Score a draft against each de-slop row (AI phrases, false facts, off-voice, readability):** **Jev** (`Score` / `Noul` per row) + **Code** [3, 16-19]. *Pattern:* Composite Scoring / Semantic Lint [17-19]. *Reason:* Jev rates semantic and tone dimensions via atomic rubrics [17-19], while deterministic code must verify exact factual source citations [16, 17].
*   **(f) Pick which of ~430 workspace files to read for a request:** **Code + Jev (Two-Stage / RAG Rerank)** [20-23]. *Pattern:* Re-ranking / Skill Suggestion [21-23]. *Reason:* 430 files exceeds Jev's 255 Choice option limit and Choice's 31–60 accuracy drop limit, so code retrieves a shortlist (BM25/embeddings) and Jev re-ranks [23-26].
*   **(g) Check whether a new decision contradicts one of ~90 past decisions:** **Code + Jev (Two-Stage Noul Fan-out)** [3, 22, 27, 28]. *Pattern:* RAG Passage Filtering / Citation Check [27-29]. *Reason:* Code searches and retrieves candidate decisions, then Jev evaluates parallel contradiction Nouls (`contradicts_query_premise`) [22, 27, 28].
*   **(h) Decide if a chat should be wrapped up:** **Code** (with optional Jev `Noul`) [3, 30, 31]. *Pattern:* Verification / Document Processing [30, 31]. *Reason:* The workspace brief already enforces a deterministic 55-minute idle hook in Python [3], while Jev can optionally evaluate a `ready_to_finish` Noul over transcript state [30].

---

### 2. Small Data

*   **Smallest Labeled Set:** Sources report using labeled validation and test sets as small as **60 filings** [32], **72–81 passages** [27, 33], and **100 labeled stops** [34-36]. A 100-trace set is sufficient to plot ROC/AUROC curves and set cutoffs, though individual threshold steps carry noise [36, 37].
*   **Using Shadow Mode:** `jev-belay` implements a dedicated shadow mode (`JEV_BELAY_SHADOW=1`) that executes the entire extraction, Jev request, and scoring pipeline, logging decisions and stats without blocking or altering agent prompts [38].
*   **Shadow Mode Duration:** Sources advise running shadow mode for **one week** across daily traffic, reviewing decision logs and stats, and activating live blocking only when verdict accuracy is verified [38]. Thresholds should be set to hold false blocks below a target budget (e.g., `< 2%` wrong blocks) [36].

---

### 3. Picking Among Many Files

*   **Option Limits:** Jev Choice limits requests to **255 options** [24, 39, 40], but accuracy drops to chance levels over **31 to 60 options** [26].
*   **Two-Stage Search & Re-ranking:** Code (BM25 or embeddings) selects a shortlist of 12–30 candidates, then Jev scores each candidate pair via `Noul` or `Choice` [20-22, 41].
    *   *Accuracy & Cost:* On 3,565 CLERC legal court opinion passages, BM25 top-30 shortlist + Jev Noul re-ranking raised Top-1 accuracy from **5% to 18%**, Top-5 from **15% to 35%**, and Top-10 from **38% to 62%** [21, 42]. 1,200 Jev calls across 40 queries cost **\$0.0645** (~\$0.0016 per query) [42, 43].
*   **Hierarchical Beam Search:** For deep taxonomies, Choice questions walk trees level-by-level using Beam Search (K=3) [40, 44-46].
    *   *Accuracy:* Beam search (K=3) achieved **4 of 4** correct leaf classifications versus 2 of 4 for greedy search [45].
*   **Two-Pass Skill Suggestion (Skim \\(\rightarrow\\) Rerank):** Pass 1 runs a wide Choice over 182 truncated skill descriptions + Noul gate to pick the top 3; Pass 2 runs a Choice over full text + Noul `fits` checks [23, 47-49].
    *   *Accuracy & Cost:* Wrong skill loads fell from **16.8% to 7.3%** (2.3x fewer) and needless loads fell from **9.8% to 4.0%** (2.4x fewer) [50, 51], costing pennies per session (~\$0.00005–\$0.0003 per check) [27, 52, 53].

---

### 4. Failure Handling

*   **Fail Open (Let Action Through):**
    *   For API timeouts, network connection failures, 429/529 overloads, missing API keys, or unparseable payloads, Jev gates **must fail open (exit 0 / pass through)** [37, 54-60].
    *   *Reason:* Sources emphasize that "a hook that blocks by accident costs more trust than one that misses a case" [37]. Production systems (`jev-belay`, `jev-router`, `agentjev_hook`) explicitly fail open on all system errors [54-57].
*   **Fail Closed (Stop/Block Action):**
    *   Fail closed only when a valid Jev evaluation returns a high-confidence risk probability exceeding a safety threshold (e.g., `contains_prompt_injection > 0.70`, destructive database writes, or policy violations) [2, 7, 27, 61].
    *   In custom evaluation harnesses (e.g. Opik trace metrics), an invalid or failing API response must fail the evaluation rather than silently reporting a passing score [62].
*   **Probabilities in the Uncertain Band:**
    *   When Noul probability or Choice top probability falls in the uncertain middle band (e.g., **0.30 to 0.70** or **0.20 to 0.80**, or Choice top probability **< 0.60**), code must **not** auto-execute or auto-block [38, 63-66].
    *   Instead, route to human review/escalation, ask user confirmation, or fall back to Claude Code [2, 63, 65-67]. In moderation and support benchmarks, requiring a top probability of \\(\ge 0.60\\) and sending \\(< 0.60\\) to human review raised policy agreement to **99.2%** [64, 68, 69].

---

💡 Would you like me to build a Python script implementing the **Two-Stage Re-ranking gate** for your 430 workspace files?

## Citations

- 1, 2: A Coding Guide to TypeSafe AI Jev: Typed Decisions, Calibrated Confidence, and Speculative Fan-Out with a System One Model - MarkTechPost
- 3, 8: Workspace brief
- 4, 18: jev-docs-patterns.txt
- 5, 6, 15, 17: Example use cases - TypeSafe AI
- 7, 27: TypeSafe Jev Tutorial: API, Code Examples & 12 Use Cases | Oflight
- 9, 10, 13, 14, 20, 28, 29, 31, 32, 33, 64, 65, 68, 69: jev-docs-cookbooks-1.txt
- 11, 12, 19, 40, 46, 66: jev-docs-primitives.txt
- 16, 62, 67: Akshay 🚀 on X: "https://t.co/XbYTbrX3Ug" / X
- 21, 22, 23, 24, 25, 39, 41, 42, 43, 44, 45, 47, 48, 49, 50, 51, 61: jev-docs-cookbooks-2.txt
- 26: jev-for-all/WHERE-JEV-WINS.md at main · emirbartu/jev-for-all · GitHub
- 30: GitHub - thruwire/foreman: An agent supervisor and software factory foreman powered by TypeSafe's Jev model · GitHub
- 34, 35, 36, 37, 38, 53, 56, 57: GitHub - valentynkit/jev-belay: Claude Code Stop hook that blocks an unverified done: reads the transcript for evidence, asks Jev once, fails open on everything else · GitHub
- 52: GitHub - emirbartu/jev-for-all: Jev for every agentic development workflow — the System One decision model wired into whatever harness an agent codes in: OpenCode today, Claude Code and Hermes adapters next. · GitHub
- 54: GitHub - gargpratyush/jev-router: Route to the cheapest model in claude code for your task using jev-router · GitHub
- 55: GitHub - malevrigns/agent-jev: AgentJev-0.6B - a fast 'System One' decision model for AI Agents: feed it any unstructured state (diffs, traces, logs) and structured questions, get calibrated probability distributions back in one ~50ms forward pass. Zero output-token decoding. · GitHub
- 58: jev-docs-reference.txt
- 59, 60: jev-docs-sdk-python.txt
- 63: How to build with TypeSafe