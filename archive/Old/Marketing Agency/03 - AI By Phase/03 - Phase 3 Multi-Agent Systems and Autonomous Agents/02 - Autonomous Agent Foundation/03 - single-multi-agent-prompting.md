**Overview**

The second visible change in Phase 3 is the prompt itself. Up to Phase 2 a senior writer's or account director's prompt to AI was scoped: ask the Co-Pilot to draft this tagline, ask the Brain to surface this pattern, ask one Sub Agent to run one task. Phase 3 introduces single multi-agent prompting: an ECD, Account Director, Executive Producer, or Managing Director writes one natural-language ask, the Chief Agent (or a dept orchestrator) decomposes it into a plan, calls the right orchestrators or Sub Agents in sequence or parallel, gates at the right human approval points, and returns a coordinated result. One ask, cascading multi-workflow execution under policy. This lesson explains what single multi-agent prompting is, why it is a Phase 3 capability, what the failure modes look like, and how to scope it so it is useful rather than a client-incident risk.

---

**What Single Multi-Agent Prompting Looks Like**

The cleanest way to see it is to compare prompts across the phases:

- **Phase 1 prompt (Co-Pilot).** "Draft three headline options for the new Toyota hybrid campaign aimed at urban Gen Z, in the brand's playful-but-pragmatic voice." One task, one tool, one output. The Co-Pilot drafts, the senior writer picks and refines.
- **Phase 2 prompt (Brain).** "Across our last 24 months of automotive work, which insight territories drove the campaigns that won awards versus the ones that died in client review?" One question, one Brain query, one ranked answer. The Strategy Lead decides what to do with it.
- **Phase 3 prompt (single multi-agent).** "Prep the Toyota Q3 brief response. Run the brief through interrogation, pull every relevant reference from our past auto work, build three moodboard territories grounded in the client's voice corpus, draft a concept manifesto per territory, prep a vendor-shortlist for the likely production scope, and have the chemistry-meeting deck skeleton ready for me Thursday." One ask, cascading work across the Creative Brain, the Brief-to-Concept Orchestrator's Sub Agents, the Production Brain, and the deck-skeleton template. The ECD reviews the outputs in a single queue Thursday morning.

The Phase 3 prompt is what becomes possible when the Chief Agent or a dept orchestrator can decompose the ask, plan the steps, dispatch to the right Sub Agents under policy, and return a coordinated result. The ECD writes the same kind of sentence they would say to their senior team in a Monday stand-up, and the system runs the workflow.

---

**Why This is a Phase 3 Capability, Not a Phase 2 Trick**

The single multi-agent prompt only works once three things are already in place:

- **Multiple Brains, properly scoped.** The Creative Brain, the Account Brain, the Strategy Brain, the Production Brain, the Media Brain, and the New Business Brain all need to exist, with role-based access enforced and the NDA-and-Chinese-wall constraints already wired in. The Chief Agent cannot decompose "prep the Toyota Q3 brief response" if there is no Creative Brain to query or if the client confidentiality boundaries are still aspirational. This is why Phase 3 follows Phase 2, not the other way around.
- **Sub Agents that already work in isolation.** The Sub Agents the orchestrator calls (brief-interrogation, reference-pull, moodboard, concept-draft, vendor-shortlist) need to be already shipping at L1 or L2 with the senior team's confidence. The Chief Agent is the conductor; the Sub Agents are the orchestra. A conductor without an orchestra makes no music.
- **A policy envelope and HITL gates the dept has agreed.** Single multi-agent prompting cascades work fast. Without explicit policy on which steps run under L2 and which steps need ECD or Creative Director approval, the cascade either stalls at every step (useless) or runs past a gate that should have held (dangerous, especially on brand-voice-sensitive client-facing drafts). The policy envelope is the rail the cascade runs on.

Agencies that try single multi-agent prompting before these three things are in place produce theatrical demos that fall apart on the first real brief. The agencies that wait until Phase 3 ship cascades that hold up under both ECD scrutiny and the holdco's annual AI-use audit.

---

**The Decomposition Layer**

The mechanical question is: how does one prompt become a plan? The answer is the decomposition layer, which lives inside the Chief Agent and (in a narrower form) inside each dept orchestrator.

- **Intent classification.** The Chief Agent reads the prompt and identifies which workflows are in scope. "Prep the Toyota Q3 brief response" maps to the Brief-to-Concept Orchestrator plus a Production-Brain query and a deck-skeleton Sub Agent. "Run my Friday account health pass on the top 10 retainers" maps to the Account Health Orchestrator across each account. "Build me an awards-entry slate for D\&AD this cycle" maps to the Creative Brain plus an awards-fit Sub Agent across the last 12 months of shipped work.
- **Scope resolution.** The Chief Agent resolves what "my" and "this cycle" mean by checking the user's identity, dept, account list, and calendar. The user's identity from Entra ID, Okta, or Google Workspace governs which Brains and which Sub Agents the cascade is allowed to touch. The ECD on the Toyota account cannot accidentally cascade across the Honda account's Brain.
- **Plan generation.** The Chief Agent or dept orchestrator generates a step-by-step plan: which Sub Agent runs first, which feeds which, which steps are parallel, where the HITL gates sit, what the policy envelope is for each step.
- **Plan preview (high-stakes only).** For high-stakes cascades the platform shows the plan to the user before running it. "I plan to query the Creative Brain for past Toyota work and last-24-month auto category work, pull 40 reference assets, generate 3 moodboard territories, draft 3 concept manifestos, and prep a vendor-shortlist for a likely TVC + digital scope. Approve to run?" Low-stakes cascades (internal status, asset routing, calendar holds) run without preview.
- **Dispatch.** The plan executes. Each step writes its output back to the Brain and the systems of record with full provenance. The audit trail captures every dispatch decision, every retrieval, every write, every brand-voice grounding source.

The decomposition layer is what makes the natural-language prompt feel magic. It is also where the failure modes hide, which is why the next section is the most important one in this lesson.

---

**Failure Modes and How the Platform Mitigates Them**

Single multi-agent prompting has three serious failure modes. A marketing agency, with its brand-voice IP and client-NDA exposure, has low tolerance for any of them.

- **Cascade overreach.** The Chief Agent decomposes the prompt too aggressively and runs work the user did not intend. "Prep the Toyota Q3 brief response" becomes "auto-send all 12 reference-request emails to external photographers." Mitigation: explicit scope resolution against the user's account list and active brief assignment, plan preview on any cascade that touches more than a threshold number of records or any external-facing communication, and policy gates on outbound communication volume.
- **Cross-Brain leakage and Chinese-wall breach.** The Chief Agent queries a Brain the user should not see, because the prompt was ambiguous and the cascade read across competitor-account boundaries. The ECD on Toyota accidentally pulls reference patterns from the Honda Brain. Mitigation: identity-and-account-scoped Brain access enforced at the retrieval layer, not at the prompt layer. The Chinese-wall configuration on competitor accounts is hard-enforced. The prompt cannot widen scope.
- **HITL bypass on craft-sensitive work.** The cascade runs through a gate that should have held, because the policy was ambiguous or the dispatcher assumed approval. A concept-draft Sub Agent's output reaches the client deck before the ECD signs off. Mitigation: hard-coded HITL gates on all client-facing copy, all concept manifestos, all awards entries, all media-spend authorisation, all chemistry-meeting deck content. These gates are not policy-tunable, they are platform-enforced.

The platform's design choice is to make the safe path the easy path. The cascade defaults to narrow scope, asks for preview at the boundary, refuses to bypass HITL on client-facing or craft-sensitive work, and respects Chinese walls between competitor accounts. The Studio Operations Lead can widen the envelope; they cannot remove the platform-enforced gates.

---

**Where Single Multi-Agent Prompting Pays Back in a Marketing Agency**

The capability is most useful where the same senior team repeats the same multi-step preparation across many briefs, accounts, or campaigns. Six concrete patterns:

- **Weekly account health pass.** "Run my account health pass on the top 10 retainers." Cascades Account Brain query, scope-creep Sub Agent, satisfaction-signal Sub Agent, status-update prep.
- **New brief response.** "Prep the \[client] \[campaign] brief response for Thursday." Cascades Brief-to-Concept Orchestrator plus Production Brain plus deck-skeleton.
- **Awards-entry slate.** "Build me the D\&AD entry slate for this cycle." Cascades Creative Brain query across shipped work, awards-fit Sub Agent, entry-draft Sub Agent for each fit, with awards-craft review queue for the ECD.
- **Pitch prep.** "Prep the Acme pitch for next Tuesday's chemistry meeting." Cascades Pitch-to-Win Orchestrator: RFP analysis, prior-pitch-pattern across won pitches at similar client size, creative-territory exploration, team-shape, chemistry-prep notes.
- **Campaign post-mortem.** "Run the post-mortem on the Q2 \[client] campaign." Cascades the Account Brain, Production Brain, Media Brain, and Creative Brain to assemble the cross-functional post-mortem: scope vs delivered, budget vs actual, media performance, creative effectiveness, retainer-renewal signal.
- **Freelancer-roster sweep.** "Sweep my freelance roster for next quarter's likely briefs." Cascades Talent Brain query across past assignments, NDA-and-conflict check, availability sweep, and a ranked shortlist per likely brief.

The pattern is the same in every case: one natural-language ask, the cascade runs across multiple Sub Agents and Brains, the senior team reviews a single queue. The work that took a Thursday all-nighter takes a Thursday morning review pass.

---

**What This Means For You**

- **For the Managing Director / Agency Owner.** Single multi-agent prompting is the capability that makes Phase 3 feel different to the floor. It is also the capability with the most failure-mode surface area, and it is the one a client-procurement reviewer or a holdco data-handling auditor will probe hardest. Ship it only after the policy envelope is signed by Studio Ops and at least one dept head has used it through a quarter without incident. The board-relevant metric is cascades-run-without-exception, not cascades-shipped.
- **For the ECD / Creative Director / Strategy Lead.** Your dept's cascades are the workflows you and your most senior craft people run weekly today. The first cascade should be the one you already mentally rehearse on a Sunday night. Write it down step by step, gate by gate, and treat the platform's plan preview as the contract. If the preview ever surprises you, the cascade is not yet ready for the floor.
- **For the COO / Studio Operations Lead / Firm Risk.** Single multi-agent prompting is where client NDAs, brand-voice IP, holdco data-handling clauses, and craft-sensitivity meet a fast-moving cascade. The platform's hard-coded HITL gates and identity-scoped Brain access are non-negotiable; widen policy only inside those rails. The audit trail is per-cascade and per-step; keep retention long enough to defend a client-procurement review.
- **For the AI Champion.** Your job here is translation. When leadership asks for "an AI that runs the whole creative dept," the answer is "single multi-agent prompting against the orchestrators we have already built, scoped to workflows the dept has stable." Anything else is theatre. Help the partner meeting see the difference between a cascade that ran cleanly under audit and a demo that did not.
- **For a Senior Writer, Designer, Producer, or Account Manager.** The natural-language prompt is the new interface. The skill that compounds is writing the prompt clearly: what workflow you want run, what scope, what brand-voice grounding to anchor to, what you want returned, where you want to be asked before something writes back. The senior craft people who win in Phase 3 are the ones who learn to brief the cascade the way they used to brief their best junior team.

---

**Apply It**

Pick the one Monday-morning workflow you currently rehearse on a Sunday night. Write the prompt you would give it as a single sentence: "Run my \[workflow], scoped to \[account / brief / cycle], grounded in \[brand voice or past corpus], gated at \[decision point], returned as \[output]." If you can write that sentence in one line and the platform's plan preview matches what you imagined, you have your first single multi-agent prompt. If the preview surprises you, sharpen the prompt or sharpen the workflow underneath, then try again.
