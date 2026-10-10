**Overview**

The previous lessons built the Phase 3 picture for this dept: a new surface (Multi-Agent System), a new pattern (vertical integration through the dept orchestrator), a new interface (single multi-agent prompting). This lesson zooms in on the relationship between the Strategy & Planning orchestrator and the planning Sub Agents it calls. The orchestrator is not a smarter Sub Agent; it is a different kind of artefact. This lesson explains how the orchestrator delegates to existing Sub Agents, what the contract looks like, where the Chief Agent sits above on cross-dept work, and how the dept's footprint plugs into the wider agency pattern.

---

**The Orchestrator Calls Existing Planning Sub Agents**

The orchestrator does not bring new Sub Agents. It calls the ones the dept already shipped.

- **Phase 1 planning Sub Agents.** The first 4 to 6 scoped Sub Agents alongside the Co-Pilot rollout. High HITL, narrow scope, propose-only. Earnings-summary, audience-persona-draft, competitor-snapshot, framework-fit, workshop-pre-read.
- **Phase 2 planning Sub Agents.** Same Sub Agents now grounded in the dept Brain. Plus new ones the Brain made possible: Client Context Refresher (Account Management Brain + dept Brain), Brand Audit Synthesiser (Creative & Content Brain + brand-voice corpus), Market Scanner (dept Brain + category corpus), Strategy Hypothesis Generator (framework library), Strategy Brief Drafter (house-strategy voice corpus).
- **Phase 3 dept orchestrator.** The Brand Strategy Cycle Orchestrator calls exactly the Sub Agents above. The orchestrator adds coordination, not new workers.

This determines the order of investment. The orchestrator is coordination on top of an already-working set. Skip the foundation and the orchestrator has nothing to coordinate.

---

**The Contract Between Orchestrator and Each Sub Agent**

A structured contract, not free text. Five parts:

- **Input.** Structured payload: workflow context (cycle / pitch / off-cycle event), Brain retrieval (which framework, prior client cycle, brand-voice corpus version), scope (client, cycle, RFP), policy envelope (L1 or L2).
- **Task scope.** Exactly what step is running. Sub Agent does not need to know the whole cycle. Keeps Sub Agents reusable. The Market Scanner runs the same way from the annual cycle or the pitch-territory build.
- **Output.** Structured payload: what it did, what it proposes (L1), what it wrote back (L2), exceptions raised, what it learned. Awards-shortlisted hypotheses feed the Brain's winning-territory corpus; killed hypotheses feed it with kill rationale.
- **Provenance.** Every output carries a provenance block: which Brain query grounded it, which framework anchored the hypothesis, which brand-voice corpus version, which client-context dossier, which human approved, when. A client-procurement reviewer asking "where did this strategy come from" gets a complete answer.
- **Exception path.** If the Sub Agent cannot complete, it returns an exception with context. A Market Scanner that hits a freshness-threshold exception (no category move in 90 days) is doing its job; the orchestrator flags to the Strategy Lead rather than running a stale scan.

A clean contract lets the dept swap a Sub Agent implementation without touching the orchestrator. A messy version has the orchestrator parsing free-text responses, which is brittle and unauditable on strategic work.

---

**The Chief Agent Sits Above**

A 25-person independent may run Phase 3 with just the dept orchestrator. A 200-person holdco shop needs the Chief Agent to coordinate work crossing dept boundaries.

- **One Chief Agent per agency.** Routes cross-dept asks and queries every dept Brain on behalf of authorised users.
- **Cross-dept routing into Strategy & Planning.** When the MD asks "show me the three retainers most at risk and the strategic posture the planning team would recommend," the Chief Agent routes to the Account Management Brain (at-risk signals) and the Strategy & Planning orchestrator (posture recommendation), then synthesises.
- **Cross-dept routing out of Strategy & Planning.** A pitch territory built by this dept's orchestrator hands to the Pitch-to-Win cross-dept orchestrator, which routes to Creative (concept), Production (feasibility), Finance (margin).
- **Cross-dept policy enforcement.** The Chief Agent inherits every dept's access boundary including Chinese walls between competitor accounts.

The section heading uses "Multi-Agent System" not "Autonomous Agent" for this reason. The unit of Phase 3 in this dept is the system: planning Sub Agents, dept orchestrator, Chief Agent on cross-dept work, dept Brain, framework library, policy envelopes, audit boundary.

---

**How This Dept's Footprint Plugs Into the Agency Pattern**

The Strategy & Planning orchestrator is one of five named dept orchestrators in a typical marketing-agency Phase 3 footprint.

- **Strategy & Planning's Brand Strategy Cycle Orchestrator.** Calls the five planning Sub Agents. Reads Strategy & Planning, Account Management, and Creative & Content Brains. Hard HITL gates at hypothesis sign-off and brief sign-off. Hands territories upstream to the Pitch-to-Win cross-dept orchestrator and downstream to Creative's Brief-to-Concept on retained-account cycles.
- **Creative's Brief-to-Concept Orchestrator.** Brief-interrogation, reference-pull, moodboard, concept-draft. Owned by ECD. Receives this dept's brief as input.
- **Production's Campaign Production Orchestrator.** SOW, vendor-shortlist, schedule, budget-tracking, asset-routing. L2 with budget gates.
- **Account Management's Account Health Orchestrator.** Scope-creep, status-cadence, satisfaction-signal, retainer-renewal. Hands at-risk signals into this dept's orchestrator when an off-cycle refresh is the right response.
- **Media's Media Activation Orchestrator.** Plan-build, trafficking, in-flight-pacing, post-campaign-reporting. Receives this dept's measurement frame as a constraint.

Each follows the same shape. This dept's particular shape is the cycle-driven trigger, the two hard HITL gates, and the heavy reliance on the framework library as the IP grounding.

---

**What Stays the Same and What Changes Across Phases**

- **The Strategy & Planning Brain is the substrate.** Grows in Phase 2, refreshed across Phase 3. Holds the framework library, prior strategy work per client, audience research, category memory, posture signed off across prior cycles.
- **Planning Sub Agents are the workers.** In all three phases. What changes is autonomy (L1 in Phase 1, L1-L2 in Phase 2 and 3) and orchestration above.
- **The Co-Pilot is the daily assistant.** Still gets used in ChatGPT, Claude, Perplexity, Otter, Granola for one-off audience truths and discovery calls. Phase 3 does not replace it.
- **The dept orchestrator is the Phase 3 addition.** Coordinates Sub Agents into the cycle workflow. One orchestrator at most agencies, two at pitch-heavy shops.
- **The Chief Agent above is the cross-dept conductor.** Coordinates this dept with Creative, Account, Production, Media when work crosses boundaries.
- **Framework grounding, hypothesis sign-off, brief sign-off make Phase 3 shippable.** Without them, autonomous strategy work is a client-incident risk. With them, a compounding asset.

Agencies that execute methodically over 12 to 18 months ship Phase 3 cleanly. Those that leap to the Chief Agent before the dept orchestrator is stable end up retrofitting during live cycles.

---

**What This Means For You**

- **For the Strategy Lead / Head of Planning.** Phase 3 footprint for this dept: 1 orchestrator (sometimes 2), 5 to 7 planning Sub Agents, 3 Brains the orchestrator reads from, Chief Agent above for cross-dept. Capital question: who owns the orchestrator (you). Acquisition question: would the framework library and orchestrated cycle survive a change of ownership intact.
- **For the Senior Planner.** Your orchestrator owns the cycle workflow. Get Sub Agents ready before it ships; they should be running at L1 in Phase 2 with your confidence. Framework grounding is your craft lever; insist every hypothesis step calls the library and every cascade preserves provenance.
- **For the Account Planner.** The Sub Agents you worked with one at a time keep showing up, now coordinated. Skill set evolves toward briefing the cascade, reviewing exceptions, spending freed-up hours on account-context interpretation Brain retrievals cannot give.
- **For the Studio Operations Lead.** Audit is workflow-level. Per-orchestrator policy, per-step HITL gate, per-cycle provenance. Build the policy template once. Chinese-wall config on competitor accounts is the highest-risk surface; verify day one and every quarter.
- **For the AI Champion.** Keep the architecture clean: Sub Agents under orchestrator, orchestrator under Chief Agent on cross-dept work, Brain underneath all, framework grounding on every hypothesis step. Resist shortcuts that bypass Brain or policy; both surface in the first client-procurement review.

---

**Apply It**

Sketch the Phase 3 footprint for this dept when fully in place: which Brains it queries, which Sub Agents under the orchestrator, one orchestrator or two, where cross-dept hand-offs into Creative, Account Management, and Pitch-to-Win sit. Mark what is shipped, what is in build, what is next. That sketch is the dept's roadmap.
