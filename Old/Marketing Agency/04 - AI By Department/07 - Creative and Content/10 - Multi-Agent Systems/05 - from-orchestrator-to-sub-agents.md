**Overview**

The previous lessons built up the Phase 3 picture for Creative & Content: a new surface (the Multi-Agent System), a new architectural pattern (vertical integration through the dept's two orchestrators), and a new interface (single multi-agent prompting). This lesson zooms in on the relationship between the dept's orchestrators and the Sub Agents they call. The orchestrator is not a smarter Sub Agent; it is a different kind of artefact, and teams that confuse the two ship Phase 3 badly. This lesson explains how the orchestrators delegate to existing Sub Agents, what the contract looks like, what the Chief Agent adds on top, and how the dept's two orchestrators plug into the pattern.

---

**The Orchestrator Calls Existing Sub Agents, Not New Ones**

The most important point about Phase 3 architecture inside this dept: the orchestrator does not bring new Sub Agents. It calls the ones the studio already shipped.

- **Phase 1 Sub Agents.** Brief Interrogator, Headline-Options Drafter, early Moodboard Generator, Asset Namer-and-Tagger, Status-Prep Drafter, early Proofing Round Manager. High HITL, propose-only.
- **Phase 2 Sub Agents.** Same set, now grounded in the Creative & Content Brain. Plus new ones the Brain made possible: Brand-Voice-Grounded Copy Drafter, Concept Drafter with manifesto generation, Awards-Fit Scorer, Reference Puller, Killed-Concept Pattern Sub Agent.
- **Phase 3 dept orchestrators.** Brief-to-Concept Orchestrator and Content Production Orchestrator call exactly these Sub Agents. They add coordination, not new workers. The agency-wide Pitch-to-Win Orchestrator also calls Concept Drafter and Manifesto Writer when the cascade reaches the creative-territory step.

This determines investment order. The dept does not skip Phase 1 and Phase 2 Sub Agents to ship orchestrators. Skip the foundation and the orchestrator has nothing to coordinate.

---

**The Contract Between the Orchestrator and a Sub Agent**

The orchestrator and its Sub Agents talk through a structured contract, not free text. Five parts:

- **Input.** Workflow context, relevant Brain retrieval, scope (which client, brief, campaign), voice corpus reference and version, policy envelope for this step.
- **Task scope.** The orchestrator tells the Sub Agent exactly which step it is running. Concept Drafter does not need to know the whole workflow. This keeps Sub Agents reusable: Concept Drafter runs the same from Brief-to-Concept or Pitch-to-Win.
- **Output.** Structured payload: what it did, what it proposes (L1, default for craft), what it wrote back (L2 on cutdowns), exceptions raised, and what it learned (back to the Brain for calibration). Awards-shortlisted concepts feed the winning-territory corpus; killed concepts feed it with kill rationale.
- **Provenance.** Every output carries which Brain query grounded it, which voice corpus version was used, which human approved, when. A client-procurement reviewer asking "where did this concept come from" gets a defensible answer about the voice grounding chain.
- **Exception path.** If the Sub Agent cannot complete, it returns an exception with context for the orchestrator to route to a Senior Writer or ECD. Exceptions are first-class. A Concept Drafter hitting a brand-voice constraint exception is doing its job correctly.

The clean version lets the dept swap a Sub Agent implementation without touching the orchestrator. The messy version has the orchestrator parsing free text, which is brittle and unauditable.

---

**The Chief Agent Sits Above Creative & Content's Orchestrators**

A 25-person independent agency may run Phase 3 with just dept orchestrators and no Chief Agent. A 200-person holdco shop needs the Chief Agent.

- **One Chief Agent per agency.** Routes cross-dept asks that need Creative & Content's input alongside other depts.
- **Cross-dept routing into Creative & Content.** When the MD asks "show me the three retainers most at risk and the senior craft people best placed to lead a save," the Chief Agent routes to the Account Brain, Production Brain, and Creative & Content Brain, then synthesises. Creative & Content's contribution is concept-in-flight status and craft-team-fit signal.
- **Cross-dept policy enforcement.** The Chief Agent inherits every dept's access boundary. The Chinese walls Creative & Content enforces at retrieval are enforced on Chief Agent queries. Toyota work remains invisible to Honda team queries even when the Chief Agent synthesises for the MD.
- **The conductor of conductors.** Brief-to-Concept conducts Creative & Content's Sub Agents. The Chief Agent conducts dept orchestrators when work crosses depts. The Chief Agent does not call Creative & Content Sub Agents directly; it calls the dept orchestrator under the dept's craft policy.

The unit of Phase 3 inside Creative & Content is the system: Sub Agents, dept orchestrators, the Chief Agent above, the Brain underneath, voice corpora grounded against, ECD-signed policy, and the audit boundary that makes the whole thing defensible to the holdco.

---

**How Creative & Content's Two Orchestrators Plug Into the Pattern**

- **Brief-to-Concept Orchestrator.** Calls Brief Interrogator, Reference Puller, Moodboard Generator, Concept Drafter, Manifesto Writer. Reads the Brain plus the client's voice corpus. HITL at Creative Director moodboard review and ECD concept sign-off before client share. Owner: ECD with Creative Director day-to-day.
- **Content Production Orchestrator (joint with Production & Studio).** Calls Brief Interpreter, Asset Planner, Copy Drafter, Design Coordinator, Proofing Round Manager, Version Tracker. Reads the Creative & Content Brain plus Production & Studio Brain plus Account Brain. L2 on cutdown patterns per client, L1 on every hero copy line. Owner: ECD with Executive Producer.

Both follow the same shape: a workflow they own, a set of dept Sub Agents they call, the Brain they read, the voice-corpus policy they enforce, the audit trail they produce. The shape is reusable, which is why the second orchestrator costs 30 to 50 percent less to ship.

---

**What Stays the Same and What Changes Across Phases**

The cross-phase view for this dept on one page:

- **The Brain is the substrate.** Grows in Phase 2, refreshed across Phase 3. Voice corpora per client, campaign archive, killed-concept rationale, awards-shortlist patterns, craft conventions per medium.
- **Sub Agents are the workers.** Exist in all three phases. What changes is autonomy level (L1 in Phase 1, L1 to L2 in Phase 2, occasional L3 on file logging in Phase 3) and the orchestration above them.
- **The Co-Pilot is the daily assistant.** Still ships, still gets used inside ChatGPT or Claude, Midjourney and Firefly, Frame.io and Adobe CC. Phase 3 does not replace it.
- **The dept orchestrator is the Phase 3 addition.** Two is the right number for Creative & Content (Brief-to-Concept and Content Production).
- **The Chief Agent is the cross-dept conductor.** Inherits every access policy underneath, including Chinese walls.
- **Policy envelopes, voice grounding, and HITL gates make it shippable.** Without them, autonomous Sub Agents here are a brand-voice incident risk. With them, a compounding craft asset.

Teams that absorb the whole picture and execute methodically over 12 to 18 months ship Phase 3 cleanly. Teams that leap to single multi-agent prompting before the orchestrator is stable end up retrofitting the substrate during a live pitch.

---

**What This Means For You**

- **For the Executive Creative Director.** The Phase 3 footprint inside Creative & Content is roughly 2 dept orchestrators, 7 to 10 Sub Agents, 1 dept Brain, the Chief Agent above. That is the shape that compounds. The acquisition question is whether the dept's voice corpora and orchestrator workflows would survive a change of ownership intact, which is exactly what a holdco buys for.
- **For the Creative Director.** Your orchestrator owns one workflow. Get the Sub Agents you call ready first: running at L1 in Phase 2 with Senior Writer and Art Director confidence. The orchestrator is then a coordination layer, not a from-scratch build. Insist every Concept Drafter call queries the voice corpus.
- **For the Senior Writer and Design Director.** Phase 3 audit is workflow-level. Build the policy template once, version it, apply across both orchestrators. Verify Chinese walls on day one of any Chief Agent rollout, and re-test every quarter.
- **For the AI Champion inside Creative & Content.** Keep the architecture clean: Sub Agents under the dept orchestrator, the orchestrator under the Chief Agent, the Brain underneath, policy and audit threaded through. Resist shortcuts that bypass the Brain or the policy envelope.
- **For a Senior Copywriter, Junior Art Director, or Studio Lead.** The dept orchestrator makes your day feel different. The Sub Agents you already worked with keep showing up, now coordinated. Your skill set evolves toward briefing the cascade and reviewing exceptions.

---

**Apply It**

Sketch the Phase 3 footprint Creative & Content would have when it is fully in place: the dept Brain, the dept Sub Agents, the two dept orchestrators, the Chief Agent above. Mark the parts you have already shipped (Brain by section, Sub Agent by Sub Agent), the parts you are mid-build, and the orchestrators that are next. That sketch is your Phase 3 roadmap for this dept. The rest of the section walks through the orchestrators one by one, in the order most Creative & Content teams build them.
