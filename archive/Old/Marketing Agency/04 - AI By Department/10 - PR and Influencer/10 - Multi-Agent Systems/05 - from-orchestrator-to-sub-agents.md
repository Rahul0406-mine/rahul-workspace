**Overview**

The four lessons before this one built up the Phase 3 picture for PR & Influencer: a new surface (the Multi-Agent System), a new architectural pattern (vertical integration through dept orchestrators), and a new interface (single multi-agent prompting). This closing foundation lesson zooms in on the relationship between the PR & Influencer dept orchestrator and the Sub Agents it calls. The orchestrator is not a smarter Sub Agent; it is a different kind of artefact, and the depts that confuse the two ship Phase 3 badly. This lesson explains how the dept orchestrator delegates to existing Sub Agents, what the contract between them looks like, what the Chief Agent adds on top, and how the dept's specific orchestrators (Press Pitch, Influencer Campaign, and the later PR Crisis Response) plug into the pattern.

---

**The Dept Orchestrator Calls Existing PR & Influencer Sub Agents**

The most important point about Phase 3 architecture inside PR & Influencer is that the dept orchestrator does not bring new Sub Agents with it. It calls the ones you already shipped.

- **Phase 1 Sub Agents.** The first 4 to 6 scoped Sub Agents that shipped alongside Co-Pilot. High HITL, narrow scope, propose-only. Examples: journalist-list builder, pitch-draft, talking-points, influencer-vetting, coverage-clip puller, disclosure-language reference.
- **Phase 2 Sub Agents.** The expanded set that reads from the PR & Influencer Brain. Same Sub Agents now grounded in the dept's corpus, plus a few the Brain made possible: journalist-relationship-signal, per-journalist-personalised pitch-draft, influencer-performance-grounded shortlist, disclosure-compliance audit, sentiment-read.
- **Phase 3 orchestrators.** Press Pitch and Influencer Campaign (year one) and PR Crisis Response (year two) call exactly the Sub Agents above. They add coordination, not new workers.

You do not skip Phase 1 and Phase 2 Sub Agents to ship orchestrators. Skip the foundation and the orchestrator has nothing to coordinate.

---

**The Contract Between Orchestrator and Sub Agent**

The orchestrator and the Sub Agent talk through a structured contract, not free text. Five parts:

- **Input.** Structured payload: workflow context, relevant Brain retrieval (journalist relationships for a pitch step, disclosure language for a creator brief, spokesperson list for talking points), scope (client, campaign, embargo window, region), policy envelope.
- **Task scope.** The orchestrator tells the Sub Agent exactly what step it is running. The Sub Agent does not need to know the whole workflow. The disclosure-language Sub Agent runs the same way whether called from Influencer Campaign for a creator brief or Press Pitch for a paid-promotion clarification.
- **Output.** Structured payload: what it did, what it proposes (L1) or wrote back (L2), exceptions raised, learnings for the Brain. A pitch that landed tier-1 coverage feeds the winning-angle corpus; one that died in inbox feeds it too with the kill rationale.
- **Provenance.** Every output carries a provenance block: which Brain query grounded it, which journalist-relationship record was used, which disclosure-language reference was applied, which human approved, when. An FTC inquiry asking "where did this disclosure language come from" gets a defensible answer.
- **Exception path.** A pitch-draft Sub Agent that hits a journalist do-not-contact flag is doing its job correctly. A disclosure-language Sub Agent that cannot find a label for a new platform-region combination is doing its job correctly.

---

**The Chief Agent Sits Above PR & Influencer's Orchestrators**

Most cross-dept PR work crosses depts. A launch needs Creative for assets, PR for press, Media for paid, and Account for client-side coordination. The Chief Agent threads it.

- **One Chief Agent per agency.** Routes cross-dept asks and queries every dept Brain.
- **Cross-dept routing.** "Show me the three retainers most at risk" routes the PR portion to the PR & Influencer Brain (coverage tone, spokesperson availability, relationship signals), combined with Account, Creative, and Production Brains.
- **Cross-dept policy enforcement.** Inherits PR & Influencer's policies, including Chinese walls between competitor accounts.
- **Conductor of conductors.** The Chief Agent calls Press Pitch or Influencer Campaign, which call their Sub Agents. Never bypasses the dept orchestrators.

---

**How PR & Influencer's Orchestrators Plug Into the Pattern**

- **Press Pitch orchestrator.** Calls journalist-list builder, pitch-draft, embargo-tracking, follow-up-cadence, coverage-monitoring. Reads journalist relationship corpus, past coverage, spokesperson list. L1 on journalist-facing drafts; L2 on internal monitoring. Owner: PR Director.
- **Influencer Campaign orchestrator.** Calls influencer-shortlist, contract-and-rate-card, disclosure-language, brief-pack, content-review, post-campaign-reporting. Reads creator roster, performance corpus, disclosure-language library, brand-category exclusivity register. L1 on creator-facing comms; L2 on tracking. Owner: Influencer Lead.
- **PR Crisis Response orchestrator (year two).** Calls issue-detection, stakeholder-map, holding-statement-draft, Q\&A-rehearsal. Reads crisis-protocol documents. L1 throughout. Owner: PR Director with MD on escalation.

Each follows the same shape: workflow owned end-to-end, Sub Agents called, Brain read, policy envelope enforced, audit trail produced. Influencer Campaign is 30 to 50 percent cheaper to ship than Press Pitch; Crisis Response cheaper again.

---

**What Stays the Same and What Changes Across Phases**

- **The PR & Influencer Brain is the substrate.** Journalist relationships, influencer roster, disclosure language, spokesperson lists, embargo rules, coverage history.
- **Sub Agents are the workers.** Exist in all three phases. Autonomy level grows (L1 in Phase 1, L1 to L2 in Phase 2, L1 to L2 with rare L3 in Phase 3).
- **The Co-Pilot is the daily assistant.** Still gets used inside ChatGPT, Claude, Muck Rack, Cision, Meltwater, Tagger, CreatorIQ.
- **The dept orchestrator is the Phase 3 addition.** Two in year one (Press Pitch, Influencer Campaign), with PR Crisis Response in year two.
- **The Chief Agent is the cross-dept conductor.** One per agency.
- **Policy envelopes, journalist-relationship grounding, disclosure-language enforcement, and HITL gates make it shippable.** Without them, autonomous PR agents are a client-incident risk.

---

**What This Means For You**

- **For the PR Director / Head of PR.** The dept's Phase 3 footprint is 2 orchestrators in year one (Press Pitch, Influencer Campaign), 10 to 15 Sub Agents underneath, the PR & Influencer Brain underneath those, 1 Chief Agent shared with the agency. Year two adds PR Crisis Response.
- **For the Influencer Lead.** Influencer Campaign owns one workflow. Get influencer-vetting, contract-and-rate-card, disclosure-language, brief-pack, content-review running at L1 in Phase 2 with your Senior Influencer Managers' confidence first. The disclosure-language grounding is your craft lever.
- **For the Studio Operations Lead.** Phase 3 audit is workflow-level. Verify Chinese walls between competitor accounts on day one of any Chief Agent rollout, and re-test every quarter.
- **For the AI Champion.** Keep the architecture clean: Sub Agents under orchestrators, orchestrators under the Chief Agent, the PR & Influencer Brain underneath, journalist-relationship and disclosure-language grounding on every external draft.
- **For the Senior PR Account Manager and Influencer Coordinator.** The Sub Agents you already worked with in Phase 1 and 2 keep showing up, now coordinated. Your skill set evolves toward briefing the cascade, reviewing exceptions, and spending the freed-up time on journalist coffees and awards-PR craft.

---

**Apply It**

Sketch the Phase 3 footprint your dept would have when fully in place: which Sub Agents (10 to 15 typical), which orchestrators (2 in year one, 3 by year two), how you plug into the agency's Chief Agent. Mark what you have shipped, what you are mid-build, and what is next. That sketch is your dept's Phase 3 roadmap.
