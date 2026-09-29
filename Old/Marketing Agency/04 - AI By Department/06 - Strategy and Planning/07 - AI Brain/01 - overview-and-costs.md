**Overview**

A Strategy & Planning AI Brain is a department-level intelligence layer your agency queries instead of digging through client decks, planner notes, audience research, brand audits, pitch archives, and category reports by hand. Where the Phase 1 Co-Pilot sits inside individual workflows (one brief, one positioning sprint, one segmentation pass), the Brain sits above the dept and answers cross-cutting questions: which strategic frames have worked for this client's category over 36 months, which planners consistently land insights that survive the room, what audience patterns hold across the work that performed in-market versus the work that died at pretest. This lesson explains what a Strategy Brain is, what it costs, and what the current landscape of tools looks like.

---

**Co-Pilot vs Strategy Brain**

The clearest way to understand the Brain is to contrast it with the Phase 1 Co-Pilot:

- **Co-Pilot (Phase 1).** Chat-driven assistant inside the planner's daily tools. Reads and drafts on demand for one human at a time. Optimised for productivity, not memory.
- **Strategy Brain (Phase 2).** Department-level intelligence layer with persistent memory across briefs, positioning docs, audience studies, segmentation work, brand audits, comms plans, channel architectures, pretest results, and category POVs. Answers strategic and pattern-spotting questions the Co-Pilot cannot, because the Brain has read everything the dept has produced and the Co-Pilot has not.

You build the Co-Pilot first because the trust and connector groundwork is reusable. You build the Brain second because it needs the data infrastructure to exist and the team's calibration on AI-assisted strategy to be in place.

---

**The Landscape Right Now**

There is no single dominant "company AI Brain" product yet - the category is forming. The closest pattern in use today is **Obsidian** plus the AI plugin ecosystem (Smart Connections, the Obsidian Copilot plugin, Khoj, and similar). Obsidian is a markdown-based knowledge tool that pairs cleanly with LLMs: notes are plain text, links are explicit, and AI plugins can read the entire vault and answer questions across it. A growing number of senior planners, heads of strategy, and chief strategy officers run a personal Obsidian vault as their private AI Brain - past positioning work, client audits, segmentation frameworks, jobs-to-be-done libraries, all queryable in natural language.

That works well for a **personal AI Brain** - one planner's knowledge, one person's privacy model. It is less well suited to a **company AI Brain**:

- Obsidian is file-based and per-user; multi-user collaboration is bolted on (Obsidian Sync, self-hosted git), not native.
- No real role-based access control - one planner's vault cannot enforce "this client's pitch strategy is visible to seniors only" or "competitive accounts cannot read each other's positioning work."
- No enterprise audit logs or governance, which means it does not meet the bar an agency needs for client-confidential audits, unproduced positioning, and pitch IP.
- Sync model assumes one user owns the vault, which collides with how Strategy & Planning actually works (cross-disciplinary squads, freelance planners, rotating account staffing).

Conducting AI is building a more enterprise-grade Brain - department-scoped, role-aware, audit-logged, ready for multi-client agency environments. That product is in active development and not yet released. While the enterprise Brain matures, the architecture in this section (vector database plus retrieval-augmented generation, covered in lesson 5) is the pattern most agencies building their own implementation today are using - and it is also the foundation underneath both Obsidian's AI plugins and the future Conducting AI Brain.

---

**What a Strategy & Planning Brain Compresses**

These are the cross-cutting questions a Strategy Brain answers that the Co-Pilot cannot:

- "Pull every positioning project we've done in this client's category over 36 months and surface the three closest in audience, frame, and outcome - including which lines made it to brand expression and which were killed in brand-team review."
- "Which strategic frames have we pitched in challenger fintech over 24 months that didn't make it to launch but tested well at concept stage, and what was the kill reason?"
- "Summarise the segmentation studies the dept has run for QSR clients this year - methodology, segment counts, which segments the client actually adopted, what compounded into the comms architecture."
- "Show me every jobs-to-be-done study we've run for this client's CMO over 18 months and surface the audience patterns she has consistently approved versus flagged."
- "What has the agency learned about Gen-Z DTC positioning this year, drawn from pitch debriefs, retros, and pretest reads?"
- "Which planners on the team have authored the strategy that compounded into award-winning creative versus strategy that the work outgrew - and what's the pattern in their framing?"

Each of these requires the Brain to have read across the dept's full historical corpus and to draw connections - a query no Phase 1 Co-Pilot can answer because the Co-Pilot only sees what the individual planner is looking at right now.

---

**What It Costs**

A Strategy Brain rollout is more expensive than the Co-Pilot, because the data foundation has to be built. Realistic numbers for a 15 - 40 person Strategy & Planning department (typical mid-sized independent or holding-co subsidiary):

- **Data preparation effort.** The largest single cost, typically 60 - 75% of the project. Data lives across project management tools (Asana, Monday, Wrike, Workamajig), knowledge / wiki systems (Notion, Confluence, Coda), file storage (Google Drive, Dropbox, SharePoint), research repositories (Dovetail, EnjoyHQ, Aurelius), pretest / brand-tracking platforms (System1, Kantar Link, Zappi, Latana, Tracksuit), category-data subscriptions (WARC, Mintel, Kantar, Nielsen, GWI, YouGov), survey platforms (Qualtrics, SurveyMonkey, Typeform), Slack / Teams archives, planner notebooks, pitch decks, brand audits, post-mortems. Getting it clean and AI-ingestible takes 4 - 8 weeks of a strategy-ops or planning director's time plus one technical implementer (fractional AI engineer or vendor). Plan $20K - $50K depending on data state.
- **Vector database infrastructure.** $100 - $500 per month for a managed vector database depending on volume. Strategy corpora are text-heavy and lighter than Creative & Content, so multimodal overhead is smaller.
- **LLM API costs.** $300 - $900 per month for a 15 - 40 person dept, depending on usage. Synthesis is the heaviest call (planners ask the Brain to summarise across long retrieval sets), so reasoning-capable models are worth the unit cost.
- **Build / integration.** Implementing the RAG pipeline and connecting it to the dept's data sources. $25K - $60K for the initial build, less if your IT team handles it in-house or if you adopt a packaged offering when Conducting AI's Brain or similar releases.
- **Ongoing maintenance.** Lesson 6 covers this - typically 10 - 18 hours per month of a strategy-ops lead's time plus the infrastructure costs above.

For most 15 - 40 person Strategy & Planning departments, all-in Year 1 cost lands in the $55K - $120K range. Year 2 onwards drops to roughly the ongoing-maintenance line. ROI is harder to measure than the Co-Pilot; the value shows up in faster pitch turnaround, sharper category POVs, less time re-finding past audits, fewer "we already covered that in 2024" gaps, and institutional pattern-recognition that stops walking out the door when senior planners leave.

---

**When to Build the Brain**

Not every agency should build a Strategy Brain in Phase 2. The right pre-conditions:

- The Phase 1 Co-Pilot has been live for 3+ months with measurable adoption (>70% active planners per week).
- The dept's data is reasonably consistent - briefs are filed in one place, audits and positioning docs follow a convention, research repositories are current, pretest reads are captured somewhere queryable.
- The agency has a head of strategy, planning director, or AI Champion with capacity for the project.
- There is at least one high-value strategic question (like the examples above) that nobody can currently answer in under an hour without help.
- Client contracts permit AI ingestion of work product, and panel / syndicated-data licences allow Brain ingestion (this is a tighter scope than creative work - some research vendors explicitly forbid AI re-use).

If those are not in place, defer the Brain. Strengthen the Co-Pilot and the data foundation first.

---

**What This Means For You**

- **For the Chief Strategy Officer / Head of Planning**: strategic infrastructure investment, not a productivity tool. The Brain becomes a competitive moat that compounds with every brief, audit, and pretest the dept adds. Year 1 cost is meaningful ($55K - $120K); the asset value grows every year after, especially given attrition that otherwise walks the agency's pattern-recognition out the door.
- **For the Head of Strategy Operations / IT**: mostly a data project, not an AI project. Most cost and risk lives in getting research repositories, audit archives, and pretest data clean and ingestible. Panel-data licence scoping and competitive-account separation are the biggest design constraints.
- **For Planning Directors and Senior Planners**: the Brain answers questions you have been answering from memory for years - which frame worked for which client, which CMO will and won't approve a sharp insight, which segmentation actually moved budget. Done well it captures and scales your craft. Done badly it confidently makes up answers - which is why lesson 5 and lesson 6 matter.
- **For the Skeptical Veteran Planner**: the Brain does not replace your judgement on what a sharp insight is. It compresses the recall step (pulling the right past audit, surfacing the relevant pretest) so you spend more time on the strategic thinking and less hunting through drives.

---

**Apply It**

Before the next lesson, run a quick readiness check: does your Co-Pilot have 3+ months of measurable adoption, is your dept's data in a reasonably consistent state, do your client contracts and panel-data licences permit AI ingestion (or have you scoped what is in), and is there an owner with capacity for a 3 - 6 month build? If yes, lesson 2 (Data Aggregation & Preparation) is where the project actually starts. If no, defer the Brain until those pre-conditions are met.
