**Overview**

The second visible change in Phase 3 for the pitch dept is the prompt itself. Up to Phase 2 the Head of New Business's or Strategy Lead's prompt to AI was scoped: ask the Co-Pilot to draft this competitive paragraph, ask the Brain to surface this win-rate pattern, ask one Sub Agent to run one task. Phase 3 introduces single multi-agent prompting: the MD, Head of New Business, or ECD writes one natural-language ask, the Pitch to Win Orchestrator (or the Chief Agent for cross-dept asks) decomposes it into a plan, calls the right Sub Agents in sequence or parallel, gates at the right human approval points, and returns a coordinated result. One ask, cascading multi-workflow execution under policy. This lesson explains what single multi-agent prompting looks like for the pitch dept, why it is a Phase 3 capability, what the failure modes are, and how to scope it so it is useful rather than a lost-pitch risk.

---

**What Single Multi-Agent Prompting Looks Like in the Pitch Dept**

The cleanest way to see it is to compare prompts across the phases.

- **Phase 1 prompt (Co-Pilot).** "Draft three opening lines for the Acme chemistry-meeting deck in the agency's confident-but-warm voice." One task, one tool, one output. The Co-Pilot drafts, the Strategy Lead picks and refines.
- **Phase 2 prompt (New Business Brain).** "Across our last 36 months of CPG pitches, which territory shapes won the chemistry meeting versus the ones that died in the room?" One question, one Brain query, one ranked answer. The Strategy Lead decides what to do with it.
- **Phase 3 prompt (single multi-agent).** "Prep the Acme pitch for next Tuesday. Triage the RFP against win-pattern history, pull the prospect intel and competitive teardown, surface three strategic territory options grounded in the Strategy Brain, seed two creative concepts per territory through the ECD, draft the deck skeleton with team-shape page and pricing scaffold, and have the chemistry-meeting talking points ready for me Friday morning." One ask, cascading work across the New Business Brain, the Pitch to Win Orchestrator's Sub Agents, the Creative Brain (concept seeding), the Production Brain (likely feasibility), and the Talent Brain (chemistry-team availability). The Head of New Business reviews the outputs in a single queue Friday morning.

The Phase 3 prompt is what becomes possible when the orchestrator can decompose the ask, plan the steps, dispatch to the right Sub Agents under policy, and return a coordinated result. The Head of New Business writes the same kind of sentence they would say to their pitch team in a Monday stand-up, and the system runs the workflow.

---

**Why This is a Phase 3 Capability for the Pitch Dept, Not a Phase 2 Trick**

The single multi-agent prompt only works once three things are already in place:

- **The New Business Brain plus the cross-dept Brains it queries.** The Pitch to Win Orchestrator on its own can do most of the in-dept work, but the most powerful cascades reach across to the Creative Brain (concept history), Strategy Brain (cultural-tension and audience-insight history), Production Brain (feasibility), Talent Brain (chemistry-team availability), and Finance Brain (fee-history patterns). The orchestrator cannot decompose "prep the Acme pitch" if those neighbouring Brains do not exist or the cross-account confidentiality boundaries are still aspirational.
- **The six Sub Agents already work in isolation.** RFP Triage, Prospect Intel, Competitive Teardown, Strategic Territory, Creative Concept Seeding, and Deck Assembly all need to be shipping at L1 with the pitch team's confidence. The orchestrator is the conductor; the Sub Agents are the section players. A conductor without players makes no music.
- **A policy envelope and HITL gates the dept has agreed.** Single multi-agent prompting cascades work fast. Without explicit policy on which steps run under L2 and which need Head of New Business, Strategy Lead, ECD, or MD approval, the cascade either stalls at every step (useless) or runs past a gate that should have held (dangerous, especially on prospect-facing artefacts in the chemistry meeting).

The dept that tries single multi-agent prompting before these three things are in place produces theatrical demos that fall apart on the first real holdco RFP. The one that waits until Phase 3 ships cascades that hold up under both ECD scrutiny and the holdco's annual AI-use audit.

---

**The Decomposition Layer for Pitch Cascades**

How does one prompt become a plan for the pitch workflow? The decomposition layer lives inside the Pitch to Win Orchestrator (for in-dept cascades) and inside the Chief Agent (for cross-dept cascades).

- **Intent classification.** The orchestrator reads the prompt and identifies which steps of the pitch workflow are in scope. "Prep the Acme pitch for Tuesday" maps to the full workflow: triage, intel, teardown, territory, concept seeding, deck assembly. "Run the Friday triage pass on this week's inbound RFPs" maps to RFP Triage only, in batch. "Build me a win-pattern map for CPG over the last three years" maps to a Brain query, not a cascade.
- **Scope resolution.** The orchestrator resolves what "Acme" and "Tuesday" mean by checking the user's identity, dept, pitch assignments, and calendar. The user's identity from Entra ID, Okta, or Google Workspace governs which Brains and which Sub Agents the cascade is allowed to touch. The pitch lead on Acme cannot accidentally cascade across the Acme-competitor pitch the agency might also be working on.
- **Plan generation.** The orchestrator generates a step-by-step plan: which Sub Agent runs first, which feeds which, which steps are parallel (Prospect Intel and Competitive Teardown), where the HITL gates sit (Strategy Lead on territories, ECD on concept seeds, pitch lead on final deck), what the policy envelope is for each step.
- **Plan preview on high-stakes pitches.** For holdco pitches, AOR pitches, and any pitch above a fee threshold, the platform shows the plan to the user before running it. "I plan to triage the RFP, run Prospect Intel and Competitive Teardown in parallel, generate three strategic territories grounded in the Strategy Brain's CPG history, surface them to the Strategy Lead and ECD, then run concept seeding on the approved territories. Approve to run?" Low-stakes cascades (internal triage batch, internal competitive scans, internal benchmark pulls) run without preview.
- **Dispatch.** The plan executes. Each step writes its output back to the Brain and the CRM and the pitch folder with full provenance. The audit trail captures every dispatch decision, every retrieval, every draft, every conflict-check pass.

The decomposition layer is what makes the natural-language prompt feel magic. It is also where the failure modes hide.

---

**Failure Modes and How the Platform Mitigates Them**

Single multi-agent prompting has three serious failure modes. The pitch dept, with its prospect-NDA exposure and its chemistry-meeting-first impression stakes, has low tolerance for any of them.

- **Cascade overreach.** The orchestrator decomposes the prompt too aggressively and runs work the user did not intend. "Prep the Acme pitch for Tuesday" becomes "auto-send the prospect-intel summary email to Acme's CMO contact." Mitigation: explicit scope resolution against the user's pitch assignments, plan preview on any cascade that touches more than a threshold number of records or any prospect-facing communication, and policy gates on outbound communication.
- **Cross-Brain leakage and competing-brand breach.** The orchestrator queries a Brain the user should not see, because the prompt was ambiguous and the cascade read across a competing-brand boundary. The pitch lead on Acme accidentally pulls territory patterns from the Acme-competitor pitch. Mitigation: identity-and-pitch-scoped Brain access enforced at the retrieval layer, not at the prompt layer. The competing-brand wall is hard-enforced; the prompt cannot widen scope.
- **HITL bypass on prospect-facing work.** The cascade runs through a gate that should have held, because the policy was ambiguous or the dispatcher assumed approval. A Creative Concept Seeding Sub Agent's output reaches the chemistry-meeting deck before the ECD signs off. Mitigation: hard-coded HITL gates on all prospect-facing artefacts (the deck, the chemistry-meeting talking points, the pricing scenario, the team-shape page, the post-pitch follow-up). These gates are not policy-tunable; they are platform-enforced.

The platform's design choice is to make the safe path the easy path. The cascade defaults to narrow scope, asks for preview at the boundary, refuses to bypass HITL on prospect-facing work, and respects competing-brand walls.

---

**Where Single Multi-Agent Prompting Pays Back in the Pitch Dept**

The capability is most useful where the same senior team repeats the same multi-step preparation across many pitches. Six concrete patterns for this dept:

- **End-to-end pitch prep.** "Prep the \[prospect] pitch for \[date]." Cascades the full Pitch to Win Orchestrator plus cross-dept feasibility and chemistry-team availability.
- **Weekly inbound triage batch.** "Run Friday triage on this week's inbound RFPs." Batches the Triage Sub Agent across every RFP that landed, surfaces a ranked pursue or pass list with conflict-check status.
- **Pitch-pipeline coverage snapshot.** "Show me where pitch-pipeline coverage is thinnest for next quarter and what we should be hunting for." Cascades the Brain across pipeline stage history, win-rate by sector, and forward-booked revenue gaps.
- **Holdco group review prep.** "Prep the group pitch review for the holdco call next month: our pitch wins, losses, and active pursuits this quarter, with what worked and what did not." Cascades the New Business Brain plus the cross-dept post-mortem corpus.
- **Lost-pitch post-mortem.** "Run the post-mortem on the \[prospect] loss." Cascades the New Business Brain, Strategy Brain, Creative Brain, and Finance Brain to assemble the cross-functional post-mortem: territory that lost, competing agency that won (if known), pricing position, team-shape, chemistry-meeting feedback.
- **Win-pattern refresh.** "Refresh the agency's win-pattern signature based on the last 12 months of shipped pitches." Updates the Brain's win-rate signature, which then grounds every future Triage call.

The pattern is the same in every case: one natural-language ask, the cascade runs across multiple Sub Agents and Brains, the senior team reviews a single queue. The work that took the Strategy Lead a Friday all-nighter takes a Friday morning review pass.

---

**What This Means For You**

- **For the Managing Director.** Single multi-agent prompting is the capability that makes Phase 3 feel different on pitch week. It is also the capability with the most failure-mode surface area, and it is the one a holdco AI-use auditor will probe hardest. Ship it only after the policy envelope is signed by Studio Ops and at least three full pitches have run through the orchestrator without exception. The board-relevant metric is cascades-run-without-exception, not cascades-shipped.
- **For the Head of New Business.** Your cascades are the pitch workflows you and the Strategy Lead and ECD run weekly today. The first cascade should be the end-to-end pitch prep you already mentally rehearse on a Sunday night before a Monday pitch-team kickoff. Write it down step by step, gate by gate, and treat the platform's plan preview as the contract. If the preview ever surprises you, the cascade is not yet ready for the floor.
- **For the Studio Operations Lead / Firm Risk.** Single multi-agent prompting in the pitch dept is where prospect NDAs, competing-brand walls, holdco data-handling clauses, and chemistry-meeting craft-sensitivity meet a fast-moving cascade. The platform's hard-coded HITL gates and identity-scoped Brain access are non-negotiable; widen policy only inside those rails. The audit trail is per-cascade and per-step; keep retention long enough to defend a holdco AI-use review.
- **For the AI Champion.** Your job here is translation. When MD or partner asks for "an AI that runs the whole pitch dept," the answer is "single multi-agent prompting against the Pitch to Win Orchestrator we have already built, scoped to the workflow the dept has stable." Anything else is theatre. Help the partner meeting see the difference between a cascade that ran cleanly under audit and a demo that did not.
- **For the Strategy Lead, Senior Strategist, or pitch-team Account Director.** The natural-language prompt is the new pitch-week interface. The skill that compounds is writing the prompt clearly: which pitch you want prepped, what scope, what brand-voice grounding to anchor concept seeds to, what you want returned, where you want to be asked before something writes back. The senior pitch people who win in Phase 3 are the ones who learn to brief the cascade the way they used to brief their best pitch team.

---

**Apply It**

Pick the one Sunday-night pitch workflow you currently rehearse mentally before a pitch-team kickoff. Write the prompt you would give it as a single sentence: "Prep the \[prospect] pitch for \[date], scoped to \[pitch class], grounded in \[win-pattern history or category corpus], gated at \[decision point], returned as \[output]." If you can write that sentence in one line and the platform's plan preview matches what you imagined, you have your first single multi-agent prompt for the pitch dept. If the preview surprises you, sharpen the prompt or sharpen the workflow underneath, then try again on the next pitch.
