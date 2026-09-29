**Overview**

The four lessons in this section have built up the Phase 3 picture for Production & Studio: a new surface (the Multi-Agent System), a new architectural pattern (vertical integration through the Content Production Orchestrator), and a new interface (single multi-agent prompting). This closing foundation lesson zooms in on the relationship between the studio's orchestrator and the Sub Agents it calls. The orchestrator is not a smarter Sub Agent, it is a different kind of artefact, and the studios that confuse the two ship Phase 3 badly. This lesson explains how the Content Production Orchestrator delegates to existing Sub Agents, what the contract between them looks like, what the agency-level Chief Agent adds on top, and how the studio's seven Sub Agents plug into the pattern.

---

**The Orchestrator Calls Existing Sub Agents, Not New Ones**

The most important point about Phase 3 architecture inside Production & Studio is that the orchestrator does not bring new Sub Agents with it. It calls the ones you already shipped.

- **Phase 1 Sub Agents inside the studio.** The first scoped Sub Agents that shipped alongside the Co-Pilot rollout. High HITL, narrow scope, propose-only. The Brief Interpreter Sub Agent (parsing approved briefs into structured payloads). The Asset Naming and Tagging Sub Agent (DAM hygiene). The Version Tracker Sub Agent (file change attribution). The Proofing Round Manager Sub Agent (routing reviews in the right order). All sit inside Production & Studio, originally one-at-a-time tools.
- **Phase 2 Sub Agents inside the studio.** The expanded set that reads from the Production & Studio Brain. Same Sub Agents in many cases, now grounded in the dept's corpus. Plus a few new ones the Brain made possible: the Asset Planner Sub Agent (needs prior spec patterns from the Brain), the Design Coordinator Sub Agent (needs the per-client freelancer roster scope from the Brain). Two Sub Agents that live outside the studio also become part of the picture: the Copy Drafter Sub Agent from Creative & Content (needs the brand-voice corpus from the Creative & Content Brain) and the Review Consolidator Sub Agent from Account Management (needs the client stakeholder map from the Account Management Brain).
- **Phase 3 orchestrator.** The Content Production Orchestrator calls exactly the Sub Agents listed above: Brief Interpreter, Asset Planner, Copy Drafter, Design Coordinator, Proofing Round Manager, Version Tracker, Review Consolidator. Seven Sub Agents, three of which come from outside the dept. The orchestrator adds coordination, not new workers.

This matters because it determines the order of investment. You do not skip Phase 1 and Phase 2 Sub Agents to ship the orchestrator. The orchestrator is coordination on top of an already-working set. Skip the foundation and the orchestrator has nothing to coordinate.

---

**The Contract Between Orchestrator and Sub Agent**

The Content Production Orchestrator and each Sub Agent talk to each other through a structured contract, not free text. The contract has five parts:

- **Input.** The orchestrator passes a structured payload: the campaign context, the relevant Brain retrieval, the scope (which client, which brief, which campaign window, which freelancer-roster slice), the brand-voice corpus reference, and the policy envelope for this step.
- **Task scope.** The orchestrator tells the Sub Agent exactly what step of the production workflow it is running. The Sub Agent does not need to know about the whole workflow, only the step. This is what keeps Sub Agents reusable across orchestrators. The Copy Drafter Sub Agent runs the same way whether it is called from the Content Production Orchestrator (drafting hero copy on a shipped campaign) or from the Brief-to-Concept Orchestrator (drafting concept manifestos for a new territory).
- **Output.** The Sub Agent returns a structured payload: what it did, what it proposes (if L1), what it actually wrote back (if L2), what exceptions it raised, and what it learned (which goes back to the relevant Brain for calibration). Shipped campaign assets feed the Production & Studio Brain's spec-pattern corpus; killed asset versions feed it too, with the kill rationale.
- **Provenance.** Every Sub Agent output carries a provenance block: which Brain query grounded it, which brand-voice corpus version was used, which freelancer or designer touched it, which template was used, which human approved any decision, when. The Version Tracker Sub Agent in particular writes the IP chain to the DAM on every version change. The orchestrator stitches per-step provenance into the workflow-level audit trail. A client-procurement reviewer asking "where did this asset come from and who has residual rights" gets a complete, defensible answer.
- **Exception path.** If the Sub Agent cannot complete the step, it returns an exception with enough context for the orchestrator to route to a human or retry under different scope. Exceptions are first-class; they are not failures. A Design Coordinator Sub Agent that hits an NDA-block exception when trying to route a brief to a freelancer is doing its job correctly.

The clean version of this contract lets you swap a Sub Agent implementation (new model, new vendor, new prompt) without touching the orchestrator. The messy version has the orchestrator parsing free-text Sub Agent responses, which is brittle and unauditable.

---

**How Each of the Studio's Seven Sub Agents Plugs Into the Orchestrator**

Each Sub Agent has a specific job, a specific autonomy level, and a specific Brain it grounds against.

- **Brief Interpreter Sub Agent (Creative & Content, called by the orchestrator first).** Parses the approved brief into the structured production payload. L2 by Phase 3 for routine briefs, L1 for briefs carrying ambiguity flags. Grounds against the Creative & Content Brain.
- **Asset Planner Sub Agent (Production & Studio, called in parallel with Copy Drafter).** Breaks each deliverable into the asset sequence and spec list. L2 for standard campaign formats, L1 for any new deliverable type. Grounds against the Production & Studio Brain for prior spec patterns and platform-specific format requirements.
- **Copy Drafter Sub Agent (Creative & Content, called in parallel with Asset Planner).** Drafts first-pass copy per asset. L1 throughout because copy quality is craft and brand-voice fidelity is the moat. Grounds against the Creative & Content Brain for the client's voice corpus.
- **Design Coordinator Sub Agent (Production & Studio, called after the first HITL gate).** Generates design briefs per asset, routes to designers and freelancers inside the approved roster. L2 for routing inside the approved roster, L1 for any freelancer engagement that crosses NDA scope. Grounds against the Production & Studio Brain for the per-client freelancer scope.
- **Proofing Round Manager Sub Agent (Production & Studio, called once design coordination completes).** Routes proofing to the Senior Writer, then Designer, then Creative Director in sequence. Consolidates round feedback. L2 throughout because routing is reversible. Grounds against the Production & Studio Brain for prior Creative Director correction patterns.
- **Version Tracker Sub Agent (Production & Studio, runs throughout the workflow).** Logs every file change through Frame.io, Bynder, or the studio DAM, attributing edits to the named designer or freelancer. L3 (act-and-notify) because version logging is the lowest-risk reversible action in the workflow. Grounds against the Production & Studio Brain for the DAM structure and rights chain schema.
- **Review Consolidator Sub Agent (Account Management, called after proofing rounds complete).** Pulls feedback from email, Frame.io comments, Slack threads, and direct client tools, deduplicates, flags conflicts between stakeholders, surfaces the structured response set. L1 throughout because client feedback interpretation shapes craft direction. Grounds against the Account Management Brain for prior stakeholder feedback patterns.

Seven Sub Agents, three autonomy levels, three Brains. The orchestrator is the artefact that stitches them together against the workflow that defines the studio.

---

**The Chief Agent Sits Above the Studio's Orchestrator**

A 25-person independent agency may run Phase 3 with just dept orchestrators (including this one) and no Chief Agent. A 200-person holdco shop or independent past 80 people needs the Chief Agent to coordinate cross-dept work. Lesson 6 covers the Chief Agent in detail; for now, three points matter for Production & Studio:

- **The Chief Agent does not call the studio's Sub Agents directly.** It calls the Content Production Orchestrator, which calls the Sub Agents. This protects the policy envelope the Studio Operations Lead and Executive Producer set; the Chief Agent inherits it.
- **The Chief Agent reads the Production & Studio Brain for cross-dept synthesis.** When the Managing Director asks "show me the three campaigns most at risk of missing delivery this quarter, the freelancers most under-utilised, and the production margin trend," the Chief Agent queries the Production & Studio Brain alongside Account Management and Finance to assemble the answer.
- **The Chief Agent routes work into the studio orchestrator from outside.** When a Client Save flag from the Account Health Orchestrator needs a production-feasibility check on an emergency rework, the Chief Agent stages the ask, then routes it to the Content Production Orchestrator for execution against the studio's HITL gates.

This is why the section heading uses "Multi-Agent System" rather than "Autonomous Agent." The unit of Phase 3 inside the studio is the system: seven Sub Agents, one dept orchestrator, three Brains they read, the brand-voice corpus and freelancer-NDA wall they ground against, the policy envelope that constrains them, and the audit boundary that makes the whole thing defensible.

---

**What Stays the Same and What Changes Across Phases Inside the Studio**

The clearest way to close the foundations section is the cross-phase view on one page.

- **The Production & Studio Brain is the substrate.** Grew in Phase 2, refreshed across Phase 3, the layer every studio Sub Agent and the orchestrator reads from. Plus the Creative & Content Brain (voice and craft) and the Account Management Brain (client and stakeholder) for the cross-dept Sub Agents.
- **Sub Agents are the workers.** Exist in all three phases. What changes is autonomy level (L1 in Phase 1, L1 to L2 in Phase 2, L1 to L2 with occasional L3 in Phase 3) and the orchestration above them.
- **The Co-Pilot is the senior craft person's daily assistant.** Still ships, still gets used inside ChatGPT or Claude for spec sheets, inside Midjourney and Firefly for reference exploration, inside Adobe CC and Frame.io for craft execution. Phase 3 does not replace it.
- **The Content Production Orchestrator is the Phase 3 addition for Production & Studio.** Coordinates the seven Sub Agents into the campaign-production workflow. One orchestrator per dept on day one of Phase 3; a second studio orchestrator (often shoot-planning or asset-delivery cycle) follows in months 18 to 24 once the first is stable.
- **The Chief Agent is the cross-dept conductor.** One per agency. Coordinates dept orchestrators when work crosses boundaries. Inherits the Production & Studio dept's access policy, including freelancer NDA walls and Chinese walls between competitor accounts.
- **Policy envelopes, brand-voice grounding, NDA enforcement, and HITL gates make it shippable.** Without them, autonomous agents inside a studio are a client-incident risk, a freelancer-IP exposure, and a holdco audit problem. With them, they are a compounding asset that the studio owns and the holdco cannot easily replicate.

Studios that absorb the whole picture and execute methodically over 12 to 18 months ship Phase 3 cleanly. The ones that leap to the Chief Agent before the studio orchestrator is stable, or to the orchestrator before Sub Agents are reliable, or to Sub Agents before the Production & Studio Brain is trustworthy, end up retrofitting the substrate while the cascade is already running, often during a live campaign delivery week.

---

**What This Means For You**

- **For the Executive Producer.** The Phase 3 footprint inside Production & Studio at a healthy mid-sized agency is roughly: 1 dept orchestrator on day one (Content Production), 7 Sub Agents coordinated by it (4 of which live inside the dept, 3 borrowed from Creative & Content and Account Management), 3 Brains underneath. That is the shape that compounds. The capital question is the order you build them in. The cultural question is whether the studio team is leading the orchestrator design rather than IT bolting it on. The acquisition question is whether the production playbooks and freelancer rosters would survive a change of ownership intact, which is exactly what a holdco buys for.
- **For the Studio Operations Lead.** Get the Sub Agents you call ready before the orchestrator ships: they should already be running at L1 in Phase 2 with your senior designers' and producers' confidence. The orchestrator is then a coordination layer, not a from-scratch build. The freelancer-NDA scope is your hard wall; insist that every Design Coordinator Sub Agent call validates the scope against the Production & Studio Brain and that every cascade preserves the provenance back to it.
- **For the Creative Director.** Your craft gates are workflow-level. Per-orchestrator policy envelope, per-step HITL gate, per-cascade provenance. The brand-voice grounding is your lever on every copy step; insist that the Copy Drafter Sub Agent calls the Creative & Content Brain and that the provenance chain back to the corpus version is preserved.
- **For the AI Champion.** Your job through Phase 3 is to keep the architecture clean: Sub Agents under the orchestrator, the orchestrator under the Chief Agent, Brains underneath all of them, policy and audit threaded through every layer, brand-voice and freelancer-NDA grounding on every client-touching draft and routing decision. Resist any shortcut that bypasses the Brain or the policy envelope; both will cost more to retrofit than to do right the first time, and both will surface in the first client-procurement review on AI use.
- **For a Senior Designer, Senior Writer, or Producer.** The orchestrator is what makes your day feel different in Phase 3. The Sub Agents you already worked with in Phase 1 and Phase 2 keep showing up, now coordinated. The Chief Agent above is what makes the single-prompt-runs-the-workflow experience possible. Your skill set evolves toward briefing the cascade, reviewing exceptions, and spending the freed-up time on the human work that wins awards, holds shoot days together, and renews retainers.

---

**Apply It**

Sketch the Phase 3 footprint your studio would have when it is fully in place: the three Brains (Production & Studio, Creative & Content, Account Management) you would query, the seven Sub Agents you would coordinate (four in the dept, three borrowed), the Content Production Orchestrator owning the campaign-production workflow, whether you would have a Chief Agent above. Mark the parts you have already shipped (Brain by Brain, Sub Agent by Sub Agent), the parts you are mid-build, and the orchestrator as the next milestone. That sketch is your Phase 3 roadmap. The next two lessons walk through the Chief Agent's role in cross-dept coordination and the strategic-analysis use cases the Chief Agent unlocks for the studio.
