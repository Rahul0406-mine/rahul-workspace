**Overview**

The three foundation lessons before this one have built up the Phase 3 picture for Account Management: a new surface (the Multi-Agent System), a new architectural pattern (vertical integration through the dept orchestrator), and a new interface (single multi-agent prompting). This closing lesson zooms in on the relationship between the Account Health Save Orchestrator and the four Sub Agents it calls. The orchestrator is not a smarter Sub Agent; it is a different kind of artefact. The depts that confuse the two ship Phase 3 badly. This lesson explains how the orchestrator delegates to the dept's existing Sub Agents, what the contract between them looks like, how the Chief Agent above interacts with the dept's orchestrator, and what stays the same and what changes across the three phases for Account Management.

---

**The Orchestrator Calls Existing Sub Agents, Not New Ones**

The most important point about Phase 3 architecture in this dept is that the orchestrator does not bring new Sub Agents with it. It calls the ones the Account Management dept already shipped:

- **Phase 1 Sub Agents.** Scoped, propose-only, narrow. Status-report-draft, meeting-recap, inbox-triage for client comms, the scope-creep flagger running against one account at a time.
- **Phase 2 Sub Agents.** The expanded set that reads from the Account Brain. The four Sub Agents the orchestrator now calls all matured here: Account Health Monitor, Save Play Drafter, Exec Sponsor Sequencer, Scope Renegotiation Drafter. Each needed the Brain plus its specific corpus (prior-save-play outcomes, exec relationship history, SOW variation patterns) to ship.
- **Phase 3 orchestrator.** The Account Health Save Orchestrator calls exactly those four Sub Agents. It adds coordination, not new workers.

This determines the order of investment. The dept does not skip Phase 1 and Phase 2 to ship the orchestrator. Skip the foundation and the first save play it drafts is grounded in nothing.

---

**The Contract Between the Orchestrator and Each Sub Agent**

The orchestrator and each Sub Agent talk through a structured contract, not free text. The contract has five parts:

- **Input.** Structured payload: the workflow context (which retainer, which signal fired, which threshold was breached), the relevant Account Brain retrieval, the scope (which account, which contractual clauses are in play), and the policy envelope for this step.
- **Task scope.** The orchestrator tells the Sub Agent exactly what step it is running. The Sub Agent does not need to know about the whole workflow. This keeps Sub Agents reusable across workflows.
- **Output.** Structured payload: what it did, what it proposes (since client-facing Sub Agents here are L1), what exceptions it raised, what it learned. Successful and failed saves both feed the Drafter's outcome corpus with rationale.
- **Provenance.** Every output carries a provenance block: which Brain query grounded the draft, which prior-play precedent was cited, which human approved, when. A holdco reviewer asking "where did this come from" gets a defensible answer.
- **Exception path.** If the Sub Agent cannot complete the step, it returns an exception with context for the orchestrator to route to the Account Director or retry under different scope. A Renegotiation Drafter hitting a contractual-clause exception is doing its job correctly; the clause surfaces inline, the draft pauses, the Studio Operations Lead joins the chain.

The clean contract lets the dept swap a Sub Agent implementation without touching the orchestrator. The messy version parses free-text responses, which is brittle and unauditable.

---

**The Chief Agent Sits Above the Account Management Orchestrator**

A small independent agency may run Phase 3 with dept orchestrators only. An agency past 80 people or any holdco shop needs the Chief Agent above them. From the Account Management dept's point of view, the Chief Agent is the layer that turns the dept orchestrator from a portfolio loop into part of an agency-level operating system.

- **The Chief Agent does not call the Account Management Sub Agents directly.** It calls the Account Health Save Orchestrator. Every dept HITL gate still holds. The Chief Agent stages; the dept orchestrator executes.
- **The Chief Agent surfaces cross-dept signal the dept cannot see alone.** A retainer might look healthy in the Account Brain while the Production Brain shows the dept burning 140% of budget on the client's last three projects and the Creative Brain shows three concept-round rejections. The Chief Agent reads all three and surfaces the picture before the wobble shows in Account Management signals.
- **The Chief Agent enforces cross-dept policy.** Competing-brand conflict rules, NDA confidentiality walls between client teams, EU AI Act disclosure on any generative artefact reaching a client. The dept orchestrator inherits these.

The dept orchestrator and Chief Agent are not in tension. The dept orchestrator runs the dept's workflow; the Chief Agent threads it into agency-level work when scope crosses depts.

---

**How the Account Management Orchestrator Plugs Into the Pattern**

The Account Health Save Orchestrator follows the same shape as every other dept orchestrator:

- **A workflow it owns end-to-end.** Continuous retainer-portfolio monitoring through threshold-breach, save-play, outreach, renegotiation, and outcome capture.
- **A set of Sub Agents it calls.** Account Health Monitor, Save Play Drafter, Exec Sponsor Sequencer, Scope Renegotiation Drafter.
- **A Brain it reads from.** The Account Brain primarily; the Finance and Operations Brain for commercial decisions.
- **A policy envelope it enforces.** L2 on internal monitoring loops; L1 on every client-facing artefact; hard-coded gates on contractual-clause-triggered artefacts.
- **An audit trail it produces.** Per-account, per-step, per-cascade. Defensible in a partner meeting, holdco audit, or client-procurement review.

The shape is reusable; a second orchestrator inside the dept would be 30 to 50 percent cheaper. The first is the template.

---

**What Stays the Same and What Changes Across Phases for This Dept**

The cleanest way to close the foundations section is the cross-phase view on one page:

- **The Account Brain is the substrate.** Grew through Phase 2, refreshed across Phase 3. Holds account history, retainer terms, exec sponsor relationship, prior save plays and outcomes, scope-creep patterns, satisfaction trends.
- **The four Sub Agents are the workers.** Exist across phases. Autonomy graduates (L1 in Phase 1; L1 to L2 in Phase 2 and Phase 3 for internal loops; never L2 on client-facing artefacts).
- **The Co-Pilot is the Account Director's daily assistant.** Still ships inside Outlook or Gmail, the inline AI in Asana, Monday, or Wrike, Granola or Otter on client calls.
- **The Account Health Save Orchestrator is the Phase 3 addition.** Coordinates the four Sub Agents into the continuous portfolio loop. One per dept.
- **The Chief Agent above is the cross-dept conductor.** One per agency. Routes cross-dept work to the dept orchestrator when an at-risk retainer needs Creative, Production, or Finance signal alongside the dept's view.
- **Policy envelopes, per-retainer tone calibration, HITL gates make it shippable.** Without them, the orchestrator is a client-incident risk. With them, a compounding retainer-defence asset.

Depts that execute methodically over 12 to 18 months ship cleanly. The ones that leap to the orchestrator before the Sub Agents are reliable end up retrofitting during a live save play.

---

**What This Means For You**

- **For the Managing Director.** The Phase 3 footprint is one orchestrator, four Sub Agents underneath, two Brains it reads from. That is the shape that compounds. The acquisition question is whether the retainer-defence workflow would survive a change of ownership intact - which is exactly what a holdco buys for.
- **For the Account Director / Group Account Director.** Your orchestrator owns one workflow. Get the four Sub Agents ready before it ships: they should be running at L1 with the dept's confidence. Per-retainer tone calibration is your craft lever; insist every output preserves provenance back to the account's communication history.
- **For the Account Manager.** The Sub Agents you already worked with on individual accounts now coordinate across the portfolio. Your skill set evolves toward briefing the cascade, reviewing exceptions, and spending recovered hours on chemistry meetings and renewals.
- **For the AI Champion.** Keep the architecture clean: four Sub Agents under one orchestrator, the orchestrator under the Chief Agent, the Brain underneath, contractual clauses surfaced inline. Resist any shortcut that bypasses the Brain or the platform-enforced gates.
- **For the Studio Operations Lead.** Phase 3 audit is workflow-level. Per-orchestrator policy envelope, per-step HITL gate, per-cascade provenance. Build the template once, version per retainer. Verify Chinese walls between competitor accounts on day one; re-verify quarterly.

---

**Apply It**

Sketch the Phase 3 footprint Account Management would have when it is fully in place: the Account Brain, the four Sub Agents (Health Monitor, Save Play Drafter, Sequencer, Renegotiation Drafter), the one orchestrator (Account Health Save), and how it threads into the Chief Agent above. Mark the parts the dept has already shipped, the parts mid-build, and what is next. That sketch is the dept's Phase 3 roadmap, and it is what the rest of this section walks through in detail.
