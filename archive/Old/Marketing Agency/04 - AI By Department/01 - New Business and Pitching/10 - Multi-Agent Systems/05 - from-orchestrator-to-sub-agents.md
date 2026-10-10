**Overview**

The four lessons so far have built up the Phase 3 picture for New Business and Pitching: a new surface (the Multi-Agent System), a new architectural pattern (vertical integration through the Pitch to Win Orchestrator), and a new interface (single multi-agent prompting). This closing lesson zooms in on the relationship between the dept's orchestrator and the Sub Agents it calls. The Pitch to Win Orchestrator is not a smarter Sub Agent, it is a different kind of artefact, and the dept that confuses the two ships Phase 3 badly. This lesson explains how the orchestrator delegates to existing Sub Agents, what the contract between them looks like, what the Chief Agent adds on top, and how the dept's six Sub Agents plug into the pattern.

---

**The Pitch to Win Orchestrator Calls Existing Sub Agents, Not New Ones**

The most important point about Phase 3 architecture in this dept is that the orchestrator does not bring new Sub Agents with it. It calls the ones the dept already shipped.

- **Phase 1 Sub Agents.** The first scoped Sub Agents that shipped alongside the Co-Pilot rollout. High HITL, narrow scope, propose-only. Examples: the RFP-summary Sub Agent (extracts deliverables, timeline, fee hints from a long PDF RFP), the deck-slide-draft Sub Agent, the competitive-paragraph Sub Agent, the pricing-scenario Sub Agent.
- **Phase 2 Sub Agents.** The expanded set that reads from the New Business Brain. Same Sub Agents in many cases, now grounded in the dept's corpus. Plus a few new ones the Brain made possible: the RFP Triage Sub Agent (needs the win-pattern signature in the Brain), the Prospect Intel Sub Agent (needs the prior-pitch corpus), the Competitive Teardown Sub Agent (needs the cross-agency awareness layer), the Strategic Territory Sub Agent (needs the Strategy Brain), the Creative Concept Seeding Sub Agent (needs the Creative Brain), the Deck Assembly Sub Agent (needs the template plus the master pitch archive).
- **Phase 3 orchestrator.** The Pitch to Win Orchestrator calls exactly the Sub Agents above. It adds coordination, not new workers.

This matters because it determines the order of investment. The dept does not skip Phase 1 and Phase 2 Sub Agents to ship the orchestrator. The orchestrator is coordination on top of an already-working set. Skip the foundation and the orchestrator has nothing to coordinate, and the first lost holdco pitch will be the moment the partner meeting notices.

---

**The Contract Between the Pitch to Win Orchestrator and Each Sub Agent**

The orchestrator and the Sub Agent talk to each other through a structured contract, not free text. The contract has five parts:

- **Input.** The orchestrator passes a structured payload: the pitch context (prospect, sector, scope, fee hint, timeline), the relevant Brain retrieval (prior similar pitches, win-pattern signature, prior territory and concept history), the scope (which pitch class, which conflict-check matrix applies, which competing-brand walls are in force), the brand-voice corpus reference (the agency's own voice for the deck, the prospect's brand-voice signals where available), and the policy envelope for this step.
- **Task scope.** The orchestrator tells the Sub Agent exactly what step of the pitch workflow it is running. The Sub Agent does not need to know about the whole pitch, only the step. This is what keeps Sub Agents reusable across cascades. The Prospect Intel Sub Agent runs the same way whether it is called from a new pitch cascade or from a quarterly pipeline-coverage refresh.
- **Output.** The Sub Agent returns a structured payload: what it did, what it proposes, what exceptions it raised, and what it learned (which goes back to the New Business Brain for calibration). A territory that the Strategy Lead picked feeds the Strategy Brain's winning-territory corpus; a territory killed in review feeds it too, with the kill rationale.
- **Provenance.** Every Sub Agent output carries a provenance block: which Brain query grounded it, which prior-pitch history was used, which competitive-teardown sources were cited, which template was used, which human approved any decision, when. The orchestrator stitches per-step provenance into the workflow-level audit trail. A holdco AI-use reviewer asking "where did this competitive insight come from" gets a complete, defensible answer.
- **Exception path.** If the Sub Agent cannot complete the step, it returns an exception with enough context for the orchestrator to route to a human or retry under different scope. Exceptions are first-class; they are not failures. An RFP Triage Sub Agent that hits a competing-brand conflict exception is doing its job correctly.

The clean version of this contract lets the dept swap a Sub Agent implementation (new model, new vendor, new prompt) without touching the orchestrator. The messy version has the orchestrator parsing free-text Sub Agent responses, which is brittle and unauditable.

---

**The Chief Agent Sits Above the Pitch to Win Orchestrator**

A 25-person independent agency may run Phase 3 with just the Pitch to Win Orchestrator and the other dept orchestrators, with no Chief Agent. A 200-person holdco shop or independent past 80 people needs the Chief Agent to coordinate cross-dept work that the pitch dept triggers.

- **One Chief Agent per agency.** Not per dept, not per pitch class. The Chief Agent's job is to route cross-dept asks the pitch dept triggers, and to query every dept Brain on behalf of authorised users.
- **Cross-dept routing from the pitch dept.** When the Pitch to Win Orchestrator's Triage Sub Agent flags a competing-brand conflict that needs Account Management's MSA exclusivity context plus the MD's approval, the Chief Agent routes that. When a holdco pitch needs Creative concept seeds plus Production feasibility plus Talent chemistry-team availability plus Finance margin shape in one cascade, the Chief Agent routes that.
- **Cross-dept policy enforcement.** The Chief Agent inherits every dept's access boundary, including competing-brand walls between client and prospect accounts, and freelancer NDA scopes when a chemistry-meeting team includes freelance creative. It cannot widen scope past what the requesting user is allowed to see. The Acme pitch team's prep remains invisible to the Acme-competitor pitch team's Chief-Agent queries.
- **The conductor of conductors.** The Pitch to Win Orchestrator conducts its six Sub Agents. The Chief Agent conducts the Pitch to Win Orchestrator alongside the Creative, Production, Talent, and Finance orchestrators when a pitch cascade crosses dept boundaries. The Chief Agent does not call the pitch dept's Sub Agents directly; it calls the orchestrator, which calls its Sub Agents.

This is why the section heading uses "Multi-Agent System" rather than "Autonomous Agent." The unit of Phase 3 for the pitch dept is the system: the six Sub Agents, the Pitch to Win Orchestrator, the Chief Agent above, the New Business Brain plus cross-dept Brains, the policy envelope and conflict-check matrix that constrain them, and the audit boundary that makes the whole thing defensible.

---

**How the Dept's Six Sub Agents Plug Into the Pattern**

Each pitch-dept Sub Agent has a clear role in the orchestrator-Sub Agent contract:

- **RFP Triage Sub Agent.** Receives the inbound RFP plus the win-pattern Brain context. Outputs a structured go or no-go recommendation with conflict-check status. Exception path: competing-brand conflict, MSA exclusivity hit, scope-vs-fee mismatch beyond threshold.
- **Prospect Intel Sub Agent.** Receives the approved pursuit plus the prospect identity. Outputs the prospect's commercial picture grounded in the Brain plus external sources. Exception path: insufficient public information, ambiguous prospect identity, suspected data-residency issue.
- **Competitive Teardown Sub Agent.** Receives the prospect and sector context. Outputs the likely incumbent, likely competing pitching agencies, their recent adjacent-client work, and patterns the prospect would have seen. Exception path: insufficient cross-agency awareness data, ambiguous competing-agency signal.
- **Strategic Territory Sub Agent.** Receives the intel plus teardown plus Strategy Brain context. Outputs 3 to 5 territory options with rationale per option. Exception path: insufficient category insight, conflicting cultural-tension signals, brand-voice grounding gap.
- **Creative Concept Seeding Sub Agent.** Receives the approved territories plus the Creative Brain plus the prospect's brand-voice signals. Outputs 2 to 3 concept directions per territory. Exception path: brand-voice constraint hit, insufficient reference grounding, ECD calibration disagreement.
- **Deck Assembly Sub Agent.** Receives the approved concepts plus intel plus teardown plus team-shape plus pricing scaffold. Outputs the pitch deck in the agency's master template with full per-slide provenance. Exception path: missing required slide content, template version mismatch, provenance gap on a cited stat.

Every Sub Agent follows the same shape: a step it owns, a Brain it reads, a contract it returns, an exception path. The shape is reusable, which is why adding a seventh Sub Agent later (the post-pitch follow-up Sub Agent, for example) is 30 to 50 percent cheaper than building the first.

---

**What Stays the Same and What Changes Across Phases for This Dept**

The cross-phase view on one page for New Business and Pitching:

- **The New Business Brain is the substrate.** Grew in Phase 2, refreshed across Phase 3, the layer every Sub Agent and the orchestrator reads from. Cross-dept queries reach the Creative, Strategy, Production, Talent, and Finance Brains.
- **Sub Agents are the workers.** Exist in all three phases. What changes is autonomy level (L1 in Phase 1, L1 to L2 in Phase 2, L1 to L2 with occasional L3 in Phase 3 for internal-only triage scoring and competitive-scan refresh) and the orchestration above them.
- **The Co-Pilot is the senior pitch lead's daily assistant.** Still ships, still gets used inside ChatGPT or Claude, inside the deck tool, inside the CRM, inside Slack. Phase 3 does not replace it.
- **The Pitch to Win Orchestrator is the Phase 3 addition.** Coordinates the dept's Sub Agents into the end-to-end pitch workflow. One per dept.
- **The Chief Agent is the cross-dept conductor.** One per agency. Coordinates the Pitch to Win Orchestrator alongside other dept orchestrators when a pitch cascade crosses boundaries (concept seeding, production feasibility, chemistry-team availability, margin shape, competing-brand conflict).
- **Policy envelopes, brand-voice grounding, the conflict-check matrix, and HITL gates make it shippable.** Without them, autonomous agents in the pitch dept are a lost-holdco-pitch risk and a holdco audit problem. With them, they are a compounding asset that the agency owns and the holdco cannot easily replicate.

Dept that absorbs the whole picture and executes methodically over 12 to 18 months ships Phase 3 cleanly. The one that leaps to the Chief Agent before the orchestrator is stable, or to the orchestrator before Sub Agents are reliable, or to Sub Agents before the New Business Brain is trustworthy, ends up retrofitting the substrate while a cascade is already running, often during a live holdco pitch week.

---

**What This Means For You**

- **For the Managing Director.** The Phase 3 footprint for the pitch dept at a healthy mid-sized agency is roughly: 1 Pitch to Win Orchestrator, 6 Sub Agents underneath, the New Business Brain plus cross-dept access to 5 to 6 other Brains, a Chief Agent above for cross-dept cascades. That is the shape that compounds. The capital question is the order you build them in and who owns each. The acquisition question is whether the agency's win-pattern signature and the orchestrator workflow would survive a change of ownership intact, which is exactly what a holdco buys for.
- **For the Head of New Business.** The Pitch to Win Orchestrator owns one workflow. Get the six Sub Agents you call ready before the orchestrator ships: they should already be running at L1 in Phase 2 with the pitch team's confidence. The orchestrator is then a coordination layer, not a from-scratch build. The win-pattern signature in the Brain is your craft lever; insist that every Triage call references it and that every cascade preserves the provenance back to it.
- **For the Studio Operations Lead / Firm Risk.** Phase 3 audit for the pitch dept is workflow-level. Per-orchestrator policy envelope, per-step HITL gate, per-cascade provenance, per-cascade conflict-check pass. Build the policy template once, version it, and apply it across pitch classes. The Chief Agent inherits and respects every dept's access boundary; verify the competing-brand walls on day one of any Chief Agent rollout, and run the test again every quarter.
- **For the AI Champion.** Your job through Phase 3 is to keep the architecture clean: Sub Agents under the Pitch to Win Orchestrator, orchestrator under the Chief Agent, the New Business Brain (plus cross-dept Brain access) underneath, policy and audit threaded through every layer, brand-voice grounding on every prospect-facing draft. Resist any shortcut that bypasses the Brain or the conflict-check matrix; both will cost more to retrofit than to do right the first time, and both will surface in the first holdco AI-use review.
- **For the Strategy Lead, Senior Strategist, or pitch-team Account Director.** The orchestrator is what makes your pitch week feel different in Phase 3. The Sub Agents you already worked with in Phase 1 and Phase 2 keep showing up, now coordinated. The Chief Agent is what makes the single-prompt-runs-the-pitch experience possible for cross-dept cascades. Your skill set evolves toward briefing the cascade, reviewing exceptions, and spending the freed-up time on the chemistry-meeting craft, the pricing call, and the room judgement that holds the agency's win-rate.

---

**Apply It**

Sketch the Phase 3 footprint the pitch dept would have when it is fully in place: which Brains the orchestrator reads, which Sub Agents it calls, whether the agency runs a Chief Agent for cross-dept cascades, where the conflict-check matrix lives. Mark the parts you have already shipped (Brain, Sub Agent by Sub Agent), the parts you are mid-build, and the orchestrator that is next. That sketch is the pitch dept's Phase 3 roadmap. The next two lessons in this section cover the dept's role in cross-dept coordination and the strategic-analysis decisions the orchestrator unlocks.
