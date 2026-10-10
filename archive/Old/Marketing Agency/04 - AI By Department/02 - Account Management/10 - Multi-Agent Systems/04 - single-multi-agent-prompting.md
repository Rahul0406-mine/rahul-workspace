**Overview**

The visible interface change in Phase 3 for Account Management is the prompt itself. Up to Phase 2 an Account Director's prompt to AI was scoped: ask the Co-Pilot to draft this status update, ask the Account Brain to surface this retainer's last save play, ask one Sub Agent to run one task. Phase 3 introduces single multi-agent prompting: the Account Director or Managing Director writes one natural-language ask, the Account Health Save Orchestrator (or the Chief Agent above it, when cross-dept scope is involved) decomposes the ask into a plan, calls the right Sub Agents in sequence or parallel, gates at the right HITL points, and returns a coordinated result. One ask, cascading multi-workflow execution. This lesson explains what single multi-agent prompting looks like inside Account Management, why it is a Phase 3 capability rather than a Phase 2 trick, what the failure modes are, and how to scope a prompt so it is useful rather than a client-incident risk.

---

**What Single Multi-Agent Prompting Looks Like in This Dept**

The cleanest way to see it is to compare prompts across the phases.

- **Phase 1 prompt (Co-Pilot).** "Draft a weekly status update for the Toyota account." One task, one tool, one output.
- **Phase 2 prompt (Account Brain).** "Across our last 18 months on automotive retainers, which save plays worked when an exec sponsor went quiet for more than 30 days?" One question, one Brain query, one ranked answer.
- **Phase 3 prompt (single multi-agent).** "Run my Friday account health pass on the top 10 retainers. Pull the rolling score for each, surface every account that crossed amber or red this week, draft a save play for each grounded in similar-account precedent, prep exec sponsor outreach where MD intervention is recommended, and queue the SOW variation drafts where scope renegotiation is recommended. Ready by 7am Friday." One ask. The cascade spans the Brain query, Health Monitor, Save Play Drafter, Sequencer, and Renegotiation Drafter. The Account Director reviews a single morning queue.

The Phase 3 prompt is what becomes possible when the orchestrator can decompose the ask, plan the steps, dispatch under policy, and return a coordinated result.

---

**Why This is a Phase 3 Capability, Not a Phase 2 Trick**

The single multi-agent prompt only works once three things are in place for Account Management:

- **The Account Brain is properly scoped.** Identity-aware retrieval, role-based access enforced, NDA-and-Chinese-wall constraints wired in. The orchestrator cannot decompose "run my Friday account health pass on the top 10 retainers" if there is no Account Brain underneath.
- **The four Sub Agents already work in isolation.** Account Health Monitor, Save Play Drafter, Exec Sponsor Sequencer, and Scope Renegotiation Drafter need to be shipping at L1 or L2 with the dept's confidence. A conductor without a section makes no music.
- **The per-retainer policy envelope is signed off.** Each retainer's tone, escalation preference, contractual notification trigger, and fee-change threshold is written down. Without this, the cascade either stalls at every step or runs past a gate that should have held.

Depts that try single multi-agent prompting before these are in place produce demos that fall apart on the first real retainer.

---

**The Decomposition Layer**

The mechanical question is: how does one prompt become a plan? The answer is the decomposition layer, which lives inside the Account Health Save Orchestrator and (for cross-dept asks) inside the Chief Agent above it.

- **Intent classification.** The orchestrator reads the prompt and identifies which Sub Agents are in scope. "Run my Friday account health pass" maps to the Health Monitor across the portfolio plus conditional fires of the Save Play Drafter, Sequencer, and Renegotiation Drafter.
- **Scope resolution.** "My top 10 retainers" resolves against the user's identity, role, and account assignment. The Account Director on the Toyota patch cannot accidentally cascade across the Honda patch.
- **Plan generation.** A step-by-step plan: which Sub Agent runs first, which steps are parallel, where the HITL gates sit, what the policy envelope is per step.
- **Plan preview (high-stakes only).** For cascades that touch outbound client communication or scope renegotiation, the platform shows the plan to the Account Director before running it. The Account Director approves, edits, or narrows scope before the cascade starts.
- **Dispatch.** The plan executes. Each step writes its output back to the Account Brain with full provenance. The audit trail captures every dispatch decision, retrieval, write, and human approval.

The decomposition layer is what makes the natural-language prompt feel magic. It is also where the failure modes hide.

---

**Failure Modes and How the Platform Mitigates Them**

Single multi-agent prompting in Account Management has three serious failure modes. The dept has the lowest tolerance for any of them because every error is client-visible.

- **Cascade overreach.** "Run my Friday account health pass" becomes "auto-send the save-play recommendations to each account's CMO." Mitigation: hard-coded HITL gates on every client-facing artefact, plan preview on outbound communication, explicit scope resolution against the Account Director's account list.
- **Cross-Brain leakage between competitor accounts.** The cascade queries the wrong account's Brain. The Account Director on Toyota accidentally pulls patterns from Honda. Mitigation: identity-scoped Brain access enforced at retrieval, not at the prompt layer. Chinese-wall configuration is hard-enforced.
- **HITL bypass on a contractual trigger.** A scope renegotiation draft reaches the client without the Studio Operations Lead in the approval chain. Mitigation: platform-enforced gates on any artefact touching a contractual clause, the clause surfaced inline, refusal to ship until every required approver is logged.

The platform's design choice is to make the safe path the easy path. The cascade defaults to narrow scope, asks for preview at the boundary, refuses to bypass HITL on client-facing artefacts.

---

**Where Single Multi-Agent Prompting Pays Back in Account Management**

The capability is most useful where the Account Director repeats the same multi-step preparation across many retainers. Five concrete patterns:

- **Friday portfolio health pass.** Cascades Health Monitor plus conditional Save Play Drafter, Sequencer, and Renegotiation Drafter fires.
- **Quarterly retainer renewal prep.** Cascades Brain query for renewal history, Save Play Drafter for expansion opportunities, Renegotiation Drafter for fee-structure refresh, renewal-pitch synthesis per account.
- **At-risk account deep-dive.** Full Sub Agent chain on one retainer: every signal that fired in the last 90 days, recommended save play, exec sponsor outreach draft.
- **Portfolio review for the partner meeting.** Health Monitor across the portfolio plus structured synthesis: revenue and utilisation per retainer, top three at-risk plays, top three expansion pitches.
- **Post-save retrospective.** Brain query plus prior-play outcome corpus plus structured retrospective: signals that fired, play run, what worked, what to do differently next time.

One natural-language ask, the cascade runs across multiple Sub Agents and Brains, the Account Director reviews a single queue.

---

**What This Means For You**

- **For the Managing Director.** Single multi-agent prompting makes Phase 3 feel different in Account Management. It is also the capability with the most failure-mode surface area. Ship it only after the per-retainer envelope is signed and the Account Director has used it through a quarter without incident.
- **For the Group Account Director / Account Director.** Your first cascade is the workflow you currently rehearse on a Sunday night. Write the prompt in one sentence: workflow, scope, grounding, gates, output. Treat the plan preview as the contract. If it ever surprises you, the cascade is not ready for the floor.
- **For the Account Manager.** The skill that compounds is writing the prompt clearly: what workflow, what scope, what tone-of-voice grounding, where you want to be asked before something writes back. The AMs who win in Phase 3 brief the cascade the way they used to brief their team.
- **For the AI Champion.** When leadership asks for "an AI that runs the whole dept," the answer is "single multi-agent prompting against the orchestrator we already built, scoped to workflows the dept has stable." Anything else is theatre.
- **For the Studio Operations Lead.** Audit trail is per-cascade and per-step. Keep retention long enough to defend a client-procurement review. Hard-coded HITL gates on outbound client communication and contractual-clause-triggered artefacts are non-negotiable.

---

**Apply It**

Pick the one Monday-morning workflow the Account Director currently rehearses on a Sunday night. Write the prompt you would give the orchestrator as a single sentence: "Run my \[workflow] on \[scope], grounded in \[Brain context], gated at \[decision point], returned as \[output]." If you can write it in one line and the plan preview matches what you imagined, you have your first single multi-agent prompt for the dept. If the preview surprises you, sharpen the prompt or sharpen the workflow underneath, then try again.
