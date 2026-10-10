**Overview**

The second visible change in Phase 3 inside Creative & Content is the prompt itself. Up to Phase 2 a Senior Writer's prompt was scoped: ask one Sub Agent to run one task. Phase 3 introduces single multi-agent prompting: a Creative Director writes one natural-language ask, the Chief Agent or Brief-to-Concept Orchestrator decomposes it, calls the right Sub Agents in sequence, gates at the right craft-approval points, and returns a coordinated result. One ask, cascading execution under policy. This lesson explains what it looks like inside Creative & Content, why it is a Phase 3 capability, what the failure modes are, and how to scope it.

---

**What Single Multi-Agent Prompting Looks Like**

The cleanest way to see it is to compare prompts from a Creative Director across the phases:

- **Phase 1 (Co-Pilot).** "Draft three headline options for the Toyota hybrid campaign aimed at urban Gen Z, in the brand's playful-but-pragmatic voice." One task, one output. The Senior Writer picks and refines.
- **Phase 2 (Brain).** "Across our last 24 months of automotive work, which insight territories drove campaigns that won D\&AD shortlist versus the ones that died in client review?" One Brain query, one ranked answer.
- **Phase 3 (single multi-agent).** "Prep the Toyota Q3 brief for Thursday's concept room. Run through Brief Interrogator, pull every relevant Toyota and adjacent-auto reference from Bynder, build three moodboards grounded in the Toyota voice corpus, draft a manifesto per territory with three example executions each, have the concept-board skeleton ready Thursday morning." One ask, cascading across the Brain, the Brief-to-Concept Orchestrator's Sub Agents (Brief Interrogator, Reference Puller, Moodboard Generator, Concept Drafter, Manifesto Writer), and the deck skeleton.

The Phase 3 prompt becomes possible when the orchestrator can decompose the ask, plan the steps, dispatch under policy, and return a coordinated result. The Creative Director writes what they would say to their senior team, and the system runs against the Brain.

---

**Why This is a Phase 3 Capability, Not a Phase 2 Trick**

The single multi-agent prompt only works once three things are in place inside this dept:

- **The Brain is production-grade.** Voice corpora per client, killed-concept rationale, awards-shortlist patterns, Chinese walls all loaded and access-enforced at retrieval. The orchestrator cannot decompose "prep the Toyota Q3 brief" if the Toyota voice corpus is half-loaded or the wall to Honda is still aspirational.
- **The dept's Sub Agents already work in isolation.** Brief Interrogator, Reference Puller, Moodboard Generator, Concept Drafter, Manifesto Writer need to be shipping at L1 with the senior craft team's confidence. The orchestrator is the conductor; the Sub Agents are the orchestra.
- **A craft policy envelope the ECD has signed.** Without explicit policy on which steps run under L2 (cutdowns, asset names) and which need ECD approval (manifestos, hero copy, anything client-facing), the cascade either stalls (useless) or runs past a gate that should have held (dangerous).

---

**The Decomposition Layer**

How does one prompt become a plan? The decomposition layer lives inside the Chief Agent and (narrower) inside Brief-to-Concept.

- **Intent classification.** "Prep the Toyota Q3 brief" maps to the Brief-to-Concept Orchestrator. "Build me an awards-entry slate for D\&AD this cycle" maps to the Awards-Fit Sub Agent across the last 12 months. "Run the voice-corpus refresh on Toyota" maps to the Voice Corpus Updater Sub Agent.
- **Scope resolution.** The orchestrator checks the Creative Director's identity, client roster, and assigned briefs to resolve scope. Identity from Entra ID, Okta, or Google Workspace governs which voice corpora the cascade can touch. The Creative Director on Toyota cannot cascade across the Honda Brain because the Chinese wall is hard-enforced.
- **Plan generation.** The orchestrator generates a step-by-step plan: which Sub Agent runs first, which feeds which, where HITL gates sit, what the policy envelope is per step.
- **Plan preview on craft-sensitive cascades.** For client-facing copy or concept work the platform shows the plan: "Query the Brain for past Toyota and 24-month auto work, pull 40 references, generate 3 moodboards grounded in Toyota voice corpus v3.2, draft 3 manifestos, route to your queue Thursday. Approve?" Low-stakes cascades run without preview.
- **Dispatch.** The plan executes. Each step writes back with full provenance to voice corpus version and human approval.

---

**Failure Modes and Mitigations**

Three serious failure modes inside this dept. Creative & Content, with brand-voice IP and client-NDA exposure, has low tolerance for any of them.

- **Cascade overreach on craft work.** The orchestrator decomposes too aggressively. "Prep the Toyota Q3 brief" becomes "auto-route three manifestos into the client deck without ECD review." Mitigation: hard-coded HITL gates on every manifesto, every hero copy line, every client-facing draft. Plan preview on any cascade touching concept generation. These gates are not policy-tunable.
- **Cross-Brain leakage and Chinese-wall breach.** The orchestrator queries a voice corpus the Creative Director should not see. The Creative Director on Toyota accidentally pulls reference patterns from Honda. Mitigation: identity-and-account-scoped Brain access enforced at retrieval, not at the prompt layer.
- **Voice-corpus drift inside the cascade.** The Concept Drafter generates a manifesto grounded in a stale corpus. The client's new brand book lands Monday, the orchestrator runs Tuesday against the previous corpus, the manifesto is two weeks out of voice. Mitigation: voice-corpus version-pinning at every cascade step, with the version surfaced in the plan preview.

The platform makes the safe path the easy path. The cascade defaults to narrow scope, previews at the craft boundary, refuses to bypass HITL on client-facing work, respects Chinese walls. The ECD can widen the envelope but cannot remove platform-enforced craft gates.

---

**Where It Pays Back Inside Creative & Content**

Most useful where the senior craft team repeats the same multi-step preparation across briefs and clients. Six concrete patterns:

- **Brief response prep.** "Prep the \[client] \[campaign] brief response for \[day]." Cascades Brief Interrogator, Reference Puller, Moodboard Generator, Concept Drafter, deck skeleton.
- **Awards-entry slate.** "Build me the D\&AD slate for this cycle." Cascades Brain query, Awards-Fit Sub Agent, Entry Drafter per fit, ECD review queue.
- **Voice-corpus refresh.** "Refresh the \[client] voice corpus after the new brand book lands." Cascades Voice Corpus Updater, regression-tests Sub Agent prior output, surfaces drafts that no longer fit.
- **Killed-concept review.** "Run the killed-concept analysis on \[client] from the last 12 months." Cascades Brain query, Killed-Concept Pattern Sub Agent, summary brief for Monday stand-up.
- **Cutdown burst.** "Generate the 15 social cutdowns for the approved \[client] \[campaign]." Cascades Copy Drafter at L2, Design Coordinator, version logging.
- **Cross-client trend pull.** "Across my approved retail work, what voice and visual patterns are winning?" Cascades Brain query inside permitted client list (Chinese walls respected), Pattern Synthesiser, review queue.

The pattern is the same: one ask, cascade across multiple Sub Agents and Brain retrievals, the senior craft team reviews a single queue. The work that took a Thursday all-nighter takes a Thursday morning review pass.

---

**What This Means For You**

- **For the Executive Creative Director.** Single multi-agent prompting makes Phase 3 feel different to the studio floor. It also has the most failure-mode surface area and it is what a client-procurement reviewer probes hardest. Ship only after the policy envelope is signed and one Creative Director has used it through a quarter without incident.
- **For the Creative Director.** Your first cascade should be the brief-response prep you already rehearse on a Sunday night. Write it down step by step, treat the plan preview as the contract. If the preview surprises you, the cascade is not ready for the floor.
- **For the Senior Writer and Design Director.** Hard-coded HITL gates on manifestos and hero copy are non-negotiable; widen policy only inside those rails. The audit trail is per-cascade; keep retention long enough to defend a client-procurement review on voice handling.
- **For the AI Champion inside Creative & Content.** Your job is translation. When the ECD asks for "an AI that runs the creative dept," the answer is "single multi-agent prompting against the Brief-to-Concept Orchestrator, scoped to brief-response prep the dept has stable." Anything else is theatre.
- **For a Senior Copywriter or Junior Art Director.** The natural-language prompt is the new interface. The skill that compounds is writing the prompt clearly: what workflow, what scope, what voice corpus to ground against, what you want returned. The senior craft people who win are the ones who learn to brief the cascade the way they briefed their best junior team.

---

**Apply It**

Pick the one Monday-morning workflow you currently rehearse on a Sunday night. Write the prompt as a single sentence: "Run my \[creative workflow], scoped to \[client / brief / cycle], grounded in \[voice corpus version], gated at \[decision point], returned as \[output]." If you can write it in one line and the plan preview matches what you imagined, you have your first single multi-agent prompt. If the preview surprises you, sharpen the prompt or the workflow underneath and try again.
