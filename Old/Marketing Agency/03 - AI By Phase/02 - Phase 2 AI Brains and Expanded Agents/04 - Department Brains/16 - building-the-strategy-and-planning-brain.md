**Overview**

This lesson sits in the by-phase view of the rollout. You are no longer asking "what is a Strategy Brain in principle"; the by-department view covers that. You are asking the operational question: with the Phase 1 Co-Pilot established and the team calibrated, what does building the Strategy & Planning Brain actually look like, what does the dept need to commit to, and what changes the day the Brain goes live. Architecture and cost detail lives in the Overview & Costs lesson in the by-department view. This lesson is the synthesis and navigation layer.

---

**Where The Brain Sits In The Rollout**

The Brain is the second product surface in the rollout sequence.

- **Phase 1 was the Co-Pilot.** Chat assistant inside the planner's daily tools that drafts briefs, sharpens positioning lines, summarises a single audit transcript, runs a desk-research pull. Heavy human-in-the-loop. Phase 1 launched four to six Sub Agents into the dept (Brief Drafter, Positioning Sharpener, Audit Synthesiser, Category Desk Researcher, Pretest Interpreter), each gated by a Planning Director or Senior Strategist.
- **Phase 2 is the Brain.** Department-level memory plus retrieval layer that answers cross-cutting strategic questions no individual Co-Pilot session can. The same Phase 1 Sub Agents keep running but now read from the Brain when they need history. New Brain-reading Sub Agents come online (Cross-Client Pattern Reader, Per-Client CMO Pattern Reader, Pitch Category Pull, Post-Launch Knowledge Extractor).
- **Phase 3 will be the Multi-Agent System.** Orchestrated agent chains that compose Brain-reading Sub Agents under a single human approval gate. Worth naming so the Brain build does not get scoped to do Phase 3's job.

Sub Agent is a cross-phase axis, not a Phase 3 label. A Sub Agent might start in Phase 1, gain Brain access in Phase 2, then join a Phase 3 orchestrator chain. The Brain build is when the dept's Sub Agents stop being individually clever and start being collectively knowledgeable.

---

**What Building The Brain Actually Looks Like For Strategy & Planning**

Compressed view of the build, in the order the work happens. The full mechanics are covered lesson by lesson in the by-department view; this is the navigation layer.

- **Readiness gate (week zero).** Confirm Co-Pilot live 3+ months, weekly active planner usage above 70%, an owner with capacity (Head of Strategy Operations or a Planning Director acting as AI Champion), Master Service Agreements audited for AI clauses on the top 10 clients, syndicated-data licences (WARC, Mintel, Kantar, Nielsen, GWI, YouGov, System1, Tracksuit) read for ingestion permissibility.
- **Static data capture (weeks 1 to 4).** Agency identity layer, planner profiles, strategic playbook, dept KPIs, per-client brand systems for the top 15 to 25 clients. See the Static Data lesson in the by-department view.
- **Dynamic data pipelines (weeks 3 to 8, overlapping).** Connectors to Workamajig or Asana or Monday for project structure, Dovetail or EnjoyHQ for research, System1 or Kantar Link or Zappi or Latana or Tracksuit for pretest and brand-tracking, Granola or Otter or Read or Fireflies for transcripts, Slack for in-flight chatter, drives for deliverables.
- **RAG architecture build (weeks 4 to 8, overlapping).** Five components plus three highest-impact design decisions (chunking, metadata schema, retrieval scoring) plus access control at the retriever. See the RAG Architecture lesson in the by-department view.
- **Sub Agent rebuild (weeks 6 to 10).** Phase 1 Sub Agents get re-pointed at the Brain. New Brain-reading Sub Agents come online for cross-corpus retrieval workflows. Lesson 3 in this section has the compact list.
- **Maintenance discipline (week 10 onward, forever).** Refresh cadences, drift checks, eval set, freshness alarms, retirement of superseded content. The build is not done when the Brain ships; it is done when the maintenance loop is running.

Realistic timeline for a 15 to 40 person Strategy & Planning dept: 10 to 14 weeks from readiness gate to first live workflow, then 6 to 8 weeks to scale across the dept.

---

**What The Department Has To Commit To**

The Brain is a commitment the dept makes about how it operates from this point forward.

- **The metadata habit.** Every audit, positioning deck, segmentation, pretest read, JTBD library entry, comms architecture, and post-launch retro gets tagged at creation: client, project, year, deliverable type, audience, methodology, stage, status, planner lead, access level. Without it the Brain degrades to "kind of similar past work" within a quarter.
- **The transcript habit.** Audit interviews, positioning workshops, pretest debriefs, brand-team presentations, post-launch retros, pitch rehearsals all captured by Granola or Otter or Read or Fireflies with explicit client consent where the Master Service Agreement requires it. The reasoning the decks never capture lives here.
- **The competitive-account discipline.** When the agency holds competing accounts (Coca-Cola and Pepsi, two challenger fintechs, competing healthcare brands), access tags on every chunk stop a planner on one from retrieving the other. The retriever filter is the technical mechanism; tagging discipline is the human one. One unintentional cross-account leak can end a relationship.
- **The PII and panel-licence discipline.** Respondent transcripts, audit consents, panel subscriptions all carry contractual constraints. PII stripping at ingest is non-negotiable. Panel-licence tags (internal-analysis-only, vector-DB-permitted, no-AI-ingestion) get applied per platform.
- **The Sub Agent review gate.** Brain-reading Sub Agents are still human-gated in Phase 2. The Pitch Category Pull drafts; a Senior Strategist signs. The Per-Client CMO Pattern Reader proposes a stance; a Planning Director signs. Autonomy expands in Phase 3, not here.

The payoff is that the dept's pattern-recognition stops walking out the door with every senior departure, and pitch prep that took 25 to 35 hours of senior planner trawling collapses to a Brain-drafted brief the planner sharpens in three.

---

**What Changes The Day The Brain Goes Live**

Several things change at once.

- **Pitch prep starts differently.** A new-business RFP triggers the Pitch Category Pull, which surfaces winning frames, killed frames, the agency's distinct point of view, and 5 to 8 reference projects across 36 months. The Senior Strategist starts from a draft, not a blank deck.
- **Brief stress-tests become per-client.** The Brief Stress-Test reads the draft against the per-client brand system, recent audit transcripts, brand-tracking baselines, and the CMO's approve and kill patterns. Generic best-practice flags get replaced by client-specific ones.
- **Audit synthesis stops losing insights to volume.** After 22 stakeholder interviews and 30 consumer conversations, the Audit Synthesis Sub Agent drafts ranked insight candidates with verbatim evidence and shift-over-time against the prior audit. The lead planner refines.
- **Pretest debriefs land in client context.** When a System1 score lands, the Pretest Interpretation Sub Agent reads the client's pretest history and the CMO's weighting (Spike over Star, or the inverse) and drafts the interpretation. Generic benchmarks replaced by per-client context.
- **The Head of Strategy Operations runs weekly traffic and capacity off Brain output.** Project Risk Surfacing combines project management cycle times, Slack signals, pretest results, and historical patterns into a ranked list. The conversation shifts from "where are we" to "what do we do about these five."
- **Senior planner attrition stops costing the dept its pattern memory.** Per-client tribal knowledge, frame-pattern recognition, and CMO-specific instincts stay in the Brain when a planner leaves. In an industry with 20 to 30 percent annual planning turnover, this matters.

The dept's day-to-day surface area does not change overnight; work still gets briefed, audited, positioned, pretested, and post-mortemed. What changes is the recall step at the start and the synthesis step in the middle. Strategic thinking stays human. Retrieval stops being human.

---

**Where The Rest Of This Section Goes**

Two more lessons in this view round out the picture: lesson 2 is the data inventory (named tools, exports, owners, cadences, sensitivity tags); lesson 3 is the compact workflows with which three to pilot first. For depth on any single mechanism, the by-department view is the source of truth.

---

**What This Means For You**

- **For the Chief Strategy Officer / Managing Director**: this is the moment the agency decides whether to invest in compounding institutional pattern-memory. Year 1 cost is meaningful; the asset grows every year after. Greenlight the build only if the dept can commit to the metadata, transcript, and access-tag disciplines above.
- **For the Strategy Director / Head of Planning**: you are the named owner of the build or the executive sponsor for whoever is. The 10 to 14 week build needs uninterrupted ownership. See the Building lesson in the by-department view for the readiness checklist.
- **For the Planning Directors and Senior Planners**: the metadata habit and the transcript habit are yours. The Brain only stays sharp if your work is tagged and your workshops are transcribed.
- **For the Head of Strategy Operations / AI Champion**: you run the connector and infrastructure side. Workamajig or Asana or Monday, Dovetail or EnjoyHQ, System1 or Kantar Link or Zappi or Latana or Tracksuit, Otter or Granola or Read, Slack, drives. Owners and refresh cadences are in lesson 2.
- **For the Group Account Directors and Account Directors**: client consent on transcription, Master Service Agreement carve-outs, and competitive-account access discipline run through you. The retriever filter is technical; the client trust is yours to hold.
- **For the Skeptical Veteran Planner**: the Brain does not decide what a sharp insight is. It compresses the trawl-the-drives step. Your judgement stays where it has always been.
- **For the Head of New Business**: pitch prep is where the payback lands fastest. Workflow 1 in lesson 3 is yours.

---

**Apply It**

Walk the readiness gate this week with the Head of Strategy Operations and the Strategy Director. Confirm Phase 1 Co-Pilot adoption, the Master Service Agreement audit, the syndicated-data licence read, and the named owner with capacity. If green on all four, schedule the static-data capture window and the connector build window. Lesson 2 in this section names the specific tools, exports, owners, refresh cadences, and sensitivity tags to populate the data inventory. Lesson 3 names the workflows the Brain will run first.
