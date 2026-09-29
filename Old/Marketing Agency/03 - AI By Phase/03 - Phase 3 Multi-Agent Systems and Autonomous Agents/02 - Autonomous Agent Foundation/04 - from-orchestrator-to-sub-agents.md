**Overview**

The four lessons in this foundations section have built up the Phase 3 picture: a new surface (the Multi-Agent System), a new architectural pattern (vertical integration through dept orchestrators), and a new interface (single multi-agent prompting). This closing lesson zooms in on the relationship between the orchestrator and the Sub Agents it calls. The orchestrator is not a smarter Sub Agent, it is a different kind of artefact, and the agencies that confuse the two ship Phase 3 badly. This lesson explains how the orchestrator delegates to existing Sub Agents, what the contract between them looks like, what the Chief Agent adds on top, and how the marketing agency industry's five orchestrators (covered as their own lessons later in this section) plug into the pattern.

---

**The Orchestrator Calls Existing Sub Agents, Not New Ones**

The most important point about Phase 3 architecture is that the orchestrator does not bring new Sub Agents with it. It calls the ones you already shipped.

- **Phase 1 Sub Agents.** The first 4 to 6 scoped Sub Agents per dept that shipped alongside the Co-Pilot rollout. High HITL, narrow scope, propose-only. Examples in a marketing agency: the headline-options Sub Agent, the brief-interrogation Sub Agent, the status-report-draft Sub Agent, the asset-naming-and-tagging Sub Agent, the moodboard Sub Agent, the SOW-template Sub Agent.
- **Phase 2 Sub Agents.** The expanded set that reads from the Brain. Same Sub Agents in many cases, now grounded in the dept's corpus. Plus a few new ones the Brain made possible: the prior-pitch-pattern Sub Agent (needs the New Business Brain), the brand-voice-grounded concept-draft Sub Agent (needs the Creative Brain), the scope-creep early-warning Sub Agent (needs the Account Brain), the vendor-shortlist Sub Agent (needs the Production Brain), the awards-fit Sub Agent (needs the Creative Brain plus awards-history corpus).
- **Phase 3 orchestrators.** The five marketing-agency orchestrators (Pitch-to-Win, Brief-to-Concept, Campaign Production, Account Health, Media Activation) call exactly the Sub Agents listed above. They add coordination, not new workers.

This matters because it determines the order of investment. You do not skip Phase 1 and Phase 2 Sub Agents to ship orchestrators. The orchestrators are coordination on top of an already-working set. Skip the foundation and the orchestrator has nothing to coordinate.

---

**The Contract Between Orchestrator and Sub Agent**

The orchestrator and the Sub Agent talk to each other through a structured contract, not free text. The contract has five parts:

- **Input.** The orchestrator passes a structured payload: the workflow context, the relevant Brain retrieval, the scope (which client, which brief, which campaign, which freelancer), the brand-voice corpus reference, and the policy envelope for this step.
- **Task scope.** The orchestrator tells the Sub Agent exactly what step of the workflow it is running. The Sub Agent does not need to know about the whole workflow, only the step. This is what keeps Sub Agents reusable across orchestrators. The concept-draft Sub Agent runs the same way whether it is called from the Brief-to-Concept Orchestrator or from the Pitch-to-Win Orchestrator.
- **Output.** The Sub Agent returns a structured payload: what it did, what it proposes (if L1), what it actually wrote back (if L2), what exceptions it raised, and what it learned (which goes back to the Brain for calibration). Awards-shortlisted concepts feed the Creative Brain's winning-territory corpus; killed concepts feed it too, with the kill rationale.
- **Provenance.** Every Sub Agent output carries a provenance block: which Brain query grounded it, which brand-voice corpus version was used, which template was used, which human approved any decision, when. The orchestrator stitches per-step provenance into the workflow-level audit trail. A client-procurement reviewer asking "where did this concept come from" gets a complete, defensible answer.
- **Exception path.** If the Sub Agent cannot complete the step, it returns an exception with enough context for the orchestrator to route to a human or retry under different scope. Exceptions are first-class; they are not failures. A moodboard Sub Agent that hits a brand-voice constraint exception is doing its job correctly.

The clean version of this contract lets you swap a Sub Agent implementation (new model, new vendor, new prompt) without touching the orchestrator. The messy version has the orchestrator parsing free-text Sub Agent responses, which is brittle and unauditable.

---

**The Chief Agent Sits Above the Dept Orchestrators**

A 25-person independent agency may run Phase 3 with just dept orchestrators and no Chief Agent. A 200-person holdco shop or independent past 80 people needs the Chief Agent to coordinate cross-dept work.

- **One Chief Agent per agency.** Not per dept, not per discipline. The Chief Agent's job is to route cross-dept asks and query every dept Brain on behalf of authorised users.
- **Cross-dept routing.** When the Managing Director asks "show me the three retainers most at risk this quarter, the campaigns most over-budget inside them, and the senior craft people best placed to lead a save," the Chief Agent routes that to the Account Brain, the Production Brain, and the Talent Brain, then synthesises. No dept orchestrator could answer alone.
- **Cross-dept policy enforcement.** The Chief Agent inherits every dept's access boundary, including Chinese walls between competitor accounts and freelancer NDA scopes. It cannot widen scope past what the requesting user is allowed to see. The Toyota team's chemistry-meeting work remains invisible to the Honda team's Chief-Agent queries.
- **The conductor of conductors.** The dept orchestrators conduct their Sub Agents. The Chief Agent conducts the dept orchestrators when a workflow crosses depts (a pitch that needs New Business plus Creative plus Production plus Media, a campaign post-mortem that needs Account plus Production plus Media plus Creative). The Chief Agent does not call Sub Agents directly; it calls dept orchestrators, which call their Sub Agents.

This is why the section heading uses "Multi-Agent System" rather than "Autonomous Agent." The unit of Phase 3 is the system: Sub Agents, dept orchestrators, the Chief Agent, the Brains they read, the brand-voice corpora they ground against, the policy envelopes that constrain them, and the audit boundary that makes the whole thing defensible.

---

**How the Marketing Agency's Five Orchestrators Plug Into the Pattern**

Each marketing-agency Phase 3 orchestrator is covered as its own lesson later in this section. Here is how each plugs into the orchestrator-Sub Agent contract:

- **Pitch-to-Win Orchestrator (New Business).** Calls the RFP-analysis, prior-pitch-pattern, creative-territory, team-shape, and chemistry-prep Sub Agents. Reads the New Business Brain plus the Creative Brain. L1 throughout because the pitch is craft. Owner: Managing Director or Head of New Business.
- **Brief-to-Concept Orchestrator (Creative).** Calls the brief-interrogation, reference-pull, moodboard, and concept-draft Sub Agents. Reads the Creative Brain plus the client's brand-voice corpus. Human approval gate at concept review before client share. Owner: ECD or Creative Director.
- **Campaign Production Orchestrator (Production / Studio Ops).** Calls the SOW, vendor-shortlist, schedule, budget-tracking, and asset-routing Sub Agents. Reads the Production Brain plus the Talent Brain. L2 with policy gates on budget thresholds and vendor approval. Owner: Executive Producer or Studio Operations Lead.
- **Account Health Orchestrator (Account Management).** Calls the scope-creep, status-cadence, satisfaction-signal, and retainer-renewal Sub Agents. Reads the Account Brain. L1 outbound, L2 internal. Owner: Account Director or Head of Accounts.
- **Media Activation Orchestrator (Media).** Calls the plan-build, vendor-IO, trafficking, in-flight-pacing, and post-campaign-reporting Sub Agents. Reads the Media Brain. L2 within approved media-buy thresholds, L1 on creative changes and budget re-allocation past threshold. Owner: Media Director.

Each orchestrator follows the same shape: a workflow it owns end-to-end, a set of Sub Agents it calls, a Brain it reads from, a brand-voice or policy envelope it enforces, and an audit trail it produces. The shape is reusable, which is why the second and third orchestrators are 30 to 50 percent cheaper than the first.

---

**What Stays the Same and What Changes Across Phases**

The clearest way to close the foundations section is the cross-phase view on one page:

- **The Brain is the substrate.** Grows in Phase 2, refreshed across Phase 3, the layer every Sub Agent and orchestrator reads from. The Creative Brain, the Account Brain, the Strategy Brain, the Production Brain, the Media Brain, the New Business Brain, the Talent Brain.
- **Sub Agents are the workers.** Exist in all three phases. What changes is autonomy level (L1 in Phase 1, L1 to L2 in Phase 2, L1 to L2 with occasional L3 in Phase 3) and the orchestration above them.
- **The Co-Pilot is the senior craft person's daily assistant.** Still ships, still gets used inside ChatGPT or Claude, inside Midjourney and Firefly, inside Asana, Monday, Wrike, Frame.io, Adobe CC. Phase 3 does not replace it.
- **The orchestrator is the Phase 3 addition.** Coordinates Sub Agents into end-to-end workflows. One per high-leverage workflow per dept. Five is a typical marketing-agency footprint.
- **The Chief Agent is the cross-dept conductor.** One per agency. Coordinates dept orchestrators when work crosses boundaries. Inherits every access policy underneath it, including Chinese walls between competitor accounts.
- **Policy envelopes, brand-voice grounding, and HITL gates make it shippable.** Without them, autonomous agents in a marketing agency are a client-incident risk and a holdco audit problem. With them, they are a compounding asset that the agency owns and the holdco cannot easily replicate.

Agencies that absorb the whole picture and execute methodically over 12 to 18 months ship Phase 3 cleanly. The ones that leap to the Chief Agent before dept orchestrators are stable, or to orchestrators before Sub Agents are reliable, or to Sub Agents before the Brain is trustworthy, end up retrofitting the substrate while the cascade is already running, often during a live pitch or a renewal cycle.

---

**What This Means For You**

- **For the Managing Director / Agency Owner.** The Phase 3 footprint at a healthy mid-sized agency is roughly: 5 dept orchestrators, 20 to 30 Sub Agents underneath them, 6 to 8 Brains underneath those, 1 Chief Agent above. That is the shape that compounds. The capital question is the order you build them in and who owns each. The cultural question is whether the dept heads and the Studio Operations Lead are leading the orchestrator design rather than IT bolting it on. The acquisition question is whether the brand-voice corpora and orchestrator workflows would survive a change of ownership intact, which is exactly what a holdco buys for.
- **For the ECD / Creative Director.** Your orchestrator owns one workflow. Get the Sub Agents you call ready before the orchestrator ships: they should already be running at L1 in Phase 2 with your senior writers' and designers' confidence. The orchestrator is then a coordination layer, not a from-scratch build. The brand-voice grounding is your craft lever; insist that every concept-draft Sub Agent calls the corpus and that every cascade preserves the provenance back to it.
- **For the COO / Studio Operations Lead / Firm Risk.** Phase 3 audit is workflow-level. Per-orchestrator policy envelope, per-step HITL gate, per-cascade provenance. Build the policy template once, version it, and apply it across orchestrators. The Chief Agent inherits and respects every dept's access boundary; verify the Chinese walls between competitor accounts on day one of any Chief Agent rollout, and run the test again every quarter.
- **For the AI Champion.** Your job through Phase 3 is to keep the architecture clean: Sub Agents under orchestrators, orchestrators under the Chief Agent, Brains underneath all of them, policy and audit threaded through every layer, brand-voice corpus grounding every client-facing draft. Resist any shortcut that bypasses the Brain or the policy envelope; both will cost more to retrofit than to do right the first time, and both will surface in the first client-procurement review on AI use.
- **For a Senior Writer, Designer, Producer, or Account Manager.** The orchestrator is what makes your day feel different in Phase 3. The Sub Agents you already worked with in Phase 1 and Phase 2 keep showing up, now coordinated. The Chief Agent is what makes the single-prompt-runs-the-workflow experience possible. Your skill set evolves toward briefing the cascade, reviewing exceptions, and spending the freed-up time on the human work that wins awards, holds chemistry meetings, and renews retainers.

---

**Apply It**

Sketch the Phase 3 footprint your agency would have when it is fully in place: which Brains, which Sub Agents, which orchestrators per dept, whether you would run a Chief Agent. Mark the parts you have already shipped (Brain by Brain, Sub Agent by Sub Agent), the parts you are mid-build, and the orchestrators that are next. That sketch is your Phase 3 roadmap. The rest of this section walks through the five marketing-agency orchestrators one by one, in the order most agencies build them.
