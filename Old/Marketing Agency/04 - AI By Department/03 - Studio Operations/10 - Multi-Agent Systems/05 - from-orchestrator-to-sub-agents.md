**Overview**

The four lessons before this one have built up Studio Operations's Phase 3 picture: a new surface, a new architectural pattern (vertical integration), and a new interface (single multi-agent prompting). This closing foundations lesson zooms in on the relationship between the orchestrator and the Sub Agents it calls. The orchestrator is not a smarter Sub Agent; it is a different artefact. This lesson explains how the Studio Resource Planning orchestrator delegates to existing Sub Agents, what the contract between them looks like, what the dept contributes when the Chief Agent calls, and how the co-ownership of Concept to Production fits the same pattern.

---

**The Orchestrator Calls Existing Sub Agents, Not New Ones**

The most important point about Studio Operations's Phase 3 is that the orchestrator does not bring new Sub Agents with it. It calls the ones the dept already shipped:

- **Phase 1 Sub Agents.** The first scoped Sub Agents that shipped alongside the Co-Pilot rollout. High HITL, narrow scope, propose-only. The Capacity Read Sub Agent reading from Workamajig or Float, the Asset Naming Sub Agent inside Bynder, the Status and Timeline Sub Agent drafting the weekly studio note.
- **Phase 2 Sub Agents.** The expanded set that reads from the Studio Operations Brain. Same Sub Agents in many cases, now grounded in the dept's full corpus. Plus the new ones the Brain made possible: the NDA and Conflict Check Sub Agent, the Booking Proposal Sub Agent, the Burnout and Ramp Signal Sub Agent, the DAM Tagging Sub Agent.
- **Phase 3 orchestrator.** The Studio Resource Planning orchestrator calls exactly those Sub Agents. It adds coordination, not new workers.

This determines the order of investment. The dept does not skip Phase 1 and Phase 2 Sub Agents to ship the orchestrator. The orchestrator is coordination on top of an already-working set; skip the foundation and there is nothing to coordinate.

---

**The Contract Between Orchestrator and Sub Agent**

The orchestrator and each Sub Agent talk through a structured contract, not free text:

- **Input.** The orchestrator passes a structured payload: workflow context, relevant Brain retrieval, scope (this week, this client, this brief, this freelancer), the conflict-wall and NDA register snapshot, and the policy envelope for the step.
- **Task scope.** The orchestrator tells the Sub Agent exactly which step it is running. The Booking Proposal Sub Agent does not need to know about onboarding or burnout; it gets the capacity output and the conflict screen and proposes bookings. The narrow scope is what keeps the Sub Agent reusable - the same Sub Agent runs the same way whether called from Studio Resource Planning or from Concept to Production.
- **Output.** The Sub Agent returns a structured payload: what it did, what it proposes (L1) or actually wrote (L2), exceptions raised, what it learned (which goes back to the Brain for calibration).
- **Provenance.** Every Sub Agent output carries a provenance block: which Brain query grounded it, which NDA register version, which roster version, which capacity snapshot, which human approved, when. A holdco reviewer asking "where did this booking come from" gets a complete, defensible answer.
- **Exception path.** If the Sub Agent cannot complete the step (a freelancer hits a fresh conflict mid-cascade, an NDA expires between the read and the booking write), it returns an exception with enough context for the orchestrator to escalate or retry. Exceptions are first-class; a Booking Proposal Sub Agent that refuses to propose a now-walled freelancer is doing its job.

The clean contract lets the dept swap Sub Agent implementations (new model, new vendor, new prompt) without touching the orchestrator.

---

**The Studio Operations Side of Concept to Production**

The Executive Producer owns the Concept to Production orchestrator. Studio Operations co-owns it through three legs:

- **Schedule.** Once a concept is approved, the orchestrator calls the Studio Operations Capacity Read Sub Agent to surface the studio's bookable hours and the Scheduling Sub Agent to draft the shoot timeline. The Studio Producer reviews; the Traffic Manager approves any capacity overrides.
- **Vendor and freelancer coordination.** The orchestrator calls the NDA and Conflict Check Sub Agent before any vendor or freelancer is shortlisted, then the Vendor Shortlist Sub Agent the EP owns.
- **DAM and post-shoot routing.** Once shoot assets land in Frame.io, the orchestrator calls the Asset Naming and DAM Tagging Sub Agent to route into Bynder against the taxonomy. The DAM Coordinator approves L1 routes on anything client-facing; L2 routes flow on internal-only assets.

The contract between the two dept owners is what makes the orchestrator hold together. The Studio Operations Lead and Executive Producer agree the policy bands, the orchestrator runs them, the two operators (Studio Producer and EP's Production Manager) split the review queue.

---

**What Studio Operations Contributes When the Chief Agent Calls**

When the Chief Agent exists, Studio Operations is one of the most-queried Brains:

- **Capacity for cross-dept forecasting.** When the MD asks "do we have studio capacity for the Toyota retainer expansion," the Chief Agent reads Studio Operations's capacity, freelancer roster, and burnout signal alongside New Business's pipeline.
- **Conflict-wall integrity for cross-account decisions.** When the Chief Agent stages a pitch decision on a brand that overlaps with an existing retainer, Studio Operations's NDA register is the source of truth.
- **DAM provenance for compliance queries.** When the Chief Agent assembles the quarterly compliance pack, Studio Operations's DAM provenance trail backs every AI-assisted asset claim.
- **Burnout patterns for talent strategy.** When the Chief Agent stages a hiring or restructuring brief, Studio Operations's 90-day utilisation pattern informs the headcount recommendation.

The Chief Agent does not call Studio Operations's Sub Agents directly; it calls the orchestrator, which calls the Sub Agents. The orchestrator is the API the dept exposes to the rest of the agency.

---

**The Dept's Phase 3 Footprint**

A representative agency past 50 people runs Studio Operations Phase 3 with this footprint:

- **1 dept orchestrator owned.** Studio Resource Planning, owned by the Studio Operations Lead, operated by the Resource Manager and Traffic Manager.
- **1 dept orchestrator co-owned.** Concept to Production, primary owner is the EP, Studio Operations contributes the schedule, conflict, and DAM legs. Operator on Studio Operations's side is the Studio Producer.
- **6 active Sub Agents.** Capacity Read, NDA and Conflict Check, Booking Proposal, Asset Naming and DAM Tagging, Freelancer Onboarding Pack, Burnout and Ramp Signal.
- **1 Brain underneath.** The Studio Operations Brain (which the Talent and Production Brain may sit alongside in some agency structures).
- **Chief Agent inputs.** Capacity, conflict-wall integrity, DAM provenance, burnout signals.

That is the dept's whole Phase 3 shape. More than that and the dept is over-orchestrating; less and it is under-coordinating.

---

**What Stays the Same and What Changes Across Phases**

- **The Studio Operations Brain is the substrate.** Grows in Phase 2, refreshed across Phase 3.
- **Sub Agents are the workers.** Same six throughout. What changes is autonomy level and the orchestration above them.
- **The Co-Pilot is the daily assistant.** Still inside Workamajig, Asana, Monday, Wrike, Float, Bynder, Frame.io, Adobe CC, ChatGPT, Claude.
- **The orchestrator is the Phase 3 addition.** Coordinates Sub Agents into one end-to-end weekly workflow.
- **The Chief Agent (when it exists) is the cross-dept conductor.** Inherits every dept policy underneath it.
- **Policy envelopes, conflict-wall enforcement, and HITL gates make it shippable.**

---

**What This Means For You**

- **For the Studio Operations Lead.** The dept's Phase 3 footprint is one owned orchestrator, one co-owned orchestrator, six Sub Agents, one Brain. Ship Capacity Read and NDA reliably first, then Booking Proposal and Burnout Signal, then the full orchestrator. The cultural question is whether the Resource Manager and Traffic Manager are designing the orchestrator with you, or whether IT is bolting it on; the orchestrator that operators design holds in production.
- **For the Resource Manager.** The Sub Agents you already work with stay. What changes is they now run under coordination, and the orchestrator passes context between them. Your daily review queue shrinks; your decision quality grows because the context is already assembled.
- **For the Traffic Manager.** Policy ownership at the orchestrator level is your highest-leverage work. Write the policy bands clearly enough that a freelancer who joins the dept in six months can run the orchestrator without a side-conversation.
- **For the Studio Producer.** Your seat at the Concept to Production co-ownership is what stops the orchestrator becoming an EP-only artefact. Insist that the schedule and conflict legs are owned by Studio Operations operators.
- **For the DAM Coordinator.** Provenance preservation is your governance object. Run a weekly spot-check; if the block is missing on any client-facing asset, the orchestrator goes back into L1 on DAM routing until it is fixed.
- **For the AI Champion.** Resist any shortcut that bypasses the Brain or the conflict-wall gate. Both will cost more to retrofit than to do right the first time.

---

**Apply It**

Sketch the Phase 3 footprint Studio Operations would have when fully in place: which Sub Agents, which orchestrator owned, which co-owned, where the Chief Agent reads from. Mark the parts already shipped, the parts mid-build, and the gaps. That sketch is the dept's Phase 3 roadmap. The next two lessons close out the section: the dept's role inside the Chief Agent's cross-dept coordination, and the specific Studio Operations use cases that make the orchestrator earn its keep.
