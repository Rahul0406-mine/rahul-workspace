**Overview**

The second visible change in People & Talent's Phase 3 is the prompt itself. Up to Phase 2 a Head of Talent's prompt to AI was scoped: ask the Co-Pilot to draft this job spec, ask the People & Talent Brain to surface this comp pattern, ask one Sub Agent to run one NDA check. Phase 3 introduces single multi-agent prompting: a Head of People, Head of Talent, People Partner, or Freelance Booker writes one natural-language ask, the People & Talent orchestrator (or the Chief Agent above it) decomposes it into a plan, calls the right Sub Agents in sequence or parallel, gates at the right human approval points, and returns a coordinated result. One ask, cascading multi-workflow execution under policy. This lesson explains what single multi-agent prompting looks like in the function, why it is a Phase 3 capability, what the failure modes look like when the subjects are humans, and how to scope it so it is useful rather than a GDPR-risk or NDA-incident waiting to happen.

---

**What Single Multi-Agent Prompting Looks Like in People & Talent**

The cleanest way to see it is to compare prompts across the phases.

- **Phase 1 prompt (Co-Pilot).** "Draft a job spec for a Mid Producer with a digital production background, 4 to 6 years' experience, comfortable on TVC shoots." One task, one tool, one output. The Talent Acquisition Lead refines and posts.
- **Phase 2 prompt (Brain).** "Across our last 24 months of hires, which Mid Producers have stuck past 18 months and what did their interview-panel feedback have in common?" One question, one Brain query, one ranked answer. The Head of Talent decides what to do with the pattern.
- **Phase 3 prompt (single multi-agent).** "Prep next quarter's freelancer roster for the Toyota Q3 work. Sweep the People & Talent Brain for DOPs, Editors, and Producers with prior Toyota or adjacent automotive shoot experience, clear NDA-and-conflict checks against the Honda and Hyundai work we have in flight, confirm availability across the likely shoot windows in August, surface any cooling-off-period flags, and have a ranked shortlist of 8 ready for the Freelance Booker by Thursday." One ask, cascading across the People & Talent Brain, the Account Brain (for the active competitor accounts), the sourcing Sub Agent, the NDA-and-conflict Sub Agent, the availability Sub Agent, and the brief-fit Sub Agent. The Head of Talent reviews a single queue Thursday morning.

The Phase 3 prompt is what becomes possible when the dept orchestrator can decompose the ask, plan the steps, dispatch to the right Sub Agents under policy, and return a coordinated result. The Head of Talent writes the same kind of sentence they would say to their senior team in a Monday stand-up, and the system runs the workflow.

---

**Why This is a Phase 3 Capability, Not a Phase 2 Trick**

The single multi-agent prompt only works once three things are already in place inside People & Talent.

- **The People & Talent Brain is production-grade.** Clean NDA register, complete freelancer-engagement history, current comp bands, recent engagement-signal data, properly scoped access enforcing the Chinese walls between competitor accounts. The orchestrator cannot decompose "prep the Toyota Q3 roster" if the NDA register is stale or the Honda Brain access scoping is aspirational. This is why People & Talent's Phase 3 follows the dept's Phase 2 Brain investment, not the other way around.
- **The Sub Agents already work in isolation.** Sourcing, NDA-and-conflict, availability, brief-fit, booking, onboarding-paperwork, engagement-signal. Each needs to be already shipping at L1 or L2 with the Talent Acquisition Lead's and Freelance Booker's confidence. The orchestrator composes; it does not invent.
- **A policy envelope and GDPR Article 22 hard-stops the dept has agreed.** Single multi-agent prompting cascades work fast. Without explicit policy on which steps run under L2 and which need People Partner approval, the cascade either stalls at every step (useless) or runs past a gate that should have held (a real GDPR or NDA problem). The Head of People and the Studio Operations Lead sign the envelope; the orchestrator runs against it.

Agencies that try single multi-agent prompting in People & Talent before these three things are in place produce a demo that falls apart on the first real freelancer booking. The agencies that wait until Phase 3 ship cascades that hold up under the holdco's annual data-handling audit.

---

**The Decomposition Layer Inside People & Talent**

The mechanical question is: how does one prompt become a plan? The answer is the decomposition layer, which lives inside the dept orchestrator (and, when the agency runs one, inside the Chief Agent above it).

- **Intent classification.** The orchestrator reads the prompt and identifies which workflow is in scope. "Prep next quarter's freelancer roster for Toyota Q3" maps to the Freelancer Roster orchestrator plus an Account Brain query for active competitor accounts. "Run the 30-60-90 checkpoints for last month's hires" maps to the Onboarding & Ramp orchestrator. "Show me which Senior Designers are signalling burnout this month" maps to the Producer Coaching / Retention orchestrator plus Account, Production, and Creative Brain queries for current account load.
- **Scope resolution.** The orchestrator resolves what "next quarter," "last month," and "this month" mean by checking the user's identity, dept, scope, and calendar. The Talent Acquisition Lead's identity from Entra ID, Okta, or Google Workspace governs which Brains and which Sub Agents the cascade is allowed to touch. The Freelance Booker on Toyota cannot accidentally cascade across the Honda team's freelancer pool.
- **Plan generation.** The orchestrator generates a step-by-step plan: which Sub Agent runs first, which feeds which, which steps run in parallel, where the human-in-the-loop gates sit, what the policy envelope is for each step.
- **Plan preview (high-stakes only).** For high-stakes cascades the platform shows the plan to the user before running it. "I plan to query the People & Talent Brain for 25 candidate DOPs, Editors, and Producers, run NDA-and-conflict checks against active Honda and Hyundai engagements, confirm August availability, and return a ranked shortlist of 8. Approve to run?" Low-stakes cascades (calendar holds, standing-meeting reminders, NDA register sync) run without preview.
- **Dispatch.** The plan executes. Each step writes its output back to the Brain and the systems of record with full provenance. The audit trail captures every dispatch, every retrieval, every write, every NDA check.

The decomposition layer is what makes the natural-language prompt feel useful. It is also where the failure modes hide, which is why the next section is the most important one in this lesson.

---

**Failure Modes and How the Platform Mitigates Them in People & Talent**

Single multi-agent prompting has three serious failure modes inside People & Talent. The function, with its GDPR Article 22 exposure and freelancer NDA register, has low tolerance for any of them.

- **Cascade overreach into automated personnel decisions.** The orchestrator decomposes a prompt too aggressively and runs work it should not have. "Prep next quarter's freelancer roster" becomes "auto-send all 8 engagement letters." Mitigation: hard-coded human-in-the-loop on every booking, every contract, every offer, every comp change, every exit communication, every performance flag. These gates are not policy-tunable; they are platform-enforced. The Head of People can tighten; nobody can widen past the hard-stop.
- **Chinese-wall breach across competitor accounts.** The cascade queries a Brain the user should not see because the prompt was ambiguous, and the cascade reads across competitor-account boundaries. The Toyota Freelance Booker accidentally pulls the freelancer engagement history for the Honda team. Mitigation: identity-and-account-scoped Brain access enforced at the retrieval layer, not at the prompt layer. The Chinese wall configuration on competitor accounts is hard-enforced. The prompt cannot widen scope.
- **GDPR Article 22 bypass on a decision affecting a person.** The cascade runs through a step that should have been staging-only. A performance-flag synthesis reaches a People Partner's queue framed as an action rather than a decision brief. Mitigation: explicit decision-brief framing on every Producer Coaching cascade output, hard-coded human decision capture, full audit trail showing the human signed the action. These rails are not optional.

The platform's design choice in People & Talent is to make the safe path the easy path. The cascade defaults to narrow scope, asks for preview at the boundary, refuses to bypass human-in-the-loop on personnel actions, and respects Chinese walls between competitor accounts. The Studio Operations Lead can widen the envelope; they cannot remove the platform-enforced gates.

---

**Where Single Multi-Agent Prompting Pays Back in People & Talent**

The capability is most useful where the Head of Talent, Head of People, or Freelance Booker repeats the same multi-step preparation across many briefs, hires, or accounts. Six concrete patterns.

- **Quarterly freelancer roster sweep.** "Sweep the freelance roster for next quarter's pipeline." Cascades the People & Talent Brain across past assignments, NDA-and-conflict check against in-flight competitor accounts, availability sweep, and a ranked shortlist per likely brief.
- **New-hire 30-60-90 batch review.** "Run the 30-60-90 checkpoints for last month's hires." Cascades the Onboarding & Ramp orchestrator across each new hire, surfaces ramp-pace exceptions, drafts the 1:1 prompts for each manager.
- **At-risk craft-person sweep.** "Surface the Senior Designers and Senior Writers flagging burnout signals this month." Cascades engagement-signal Sub Agents across Culture Amp, Lattice, and 15Five, cross-references current account load via Account and Production Brain queries, returns a Producer Coaching decision-brief queue for the Head of People.
- **Comp-equity audit per dept.** "Run the comp-equity audit for the Creative dept." Cascades the comp-benchmark Sub Agent across role bands, surfaces gaps, returns a decision-brief for the Head of People with the Head of Creative.
- **Pitch-team staffing draft.** "Draft the staffing for the Acme pitch." Cascades the People & Talent Brain across senior-craft availability, the New Business Brain for pitch context, the NDA-and-conflict Sub Agent against the prospect's competitor set, and returns a recommended pitch team for the Managing Director.
- **Exit-pattern synthesis.** "Synthesise the exit interviews from the last quarter and surface the patterns." Cascades the exit-synthesis Sub Agent across the People & Talent Brain, returns a thematic read with named-individual flags only where policy allows, and stages a decision-brief for the Head of People.

The pattern is the same in every case: one natural-language ask, the cascade runs across multiple Sub Agents and Brains, the Head of People or Head of Talent reviews a single queue. The work that took a Thursday all-nighter takes a Thursday morning review.

---

**What This Means For You**

- **For the Head of People / Head of Talent.** Single multi-agent prompting is the capability that makes Phase 3 feel different from the seat. It is also the capability with the most failure-mode surface area in People & Talent, and the one the holdco data-handling auditor will probe hardest. Ship it only after the Freelancer Roster orchestrator has been running clean for a quarter and the People Partner has signed the policy envelope. The board-relevant metric is cascades-run-without-exception, not cascades-shipped.
- **For the People Partner / HR Business Partner.** The cascades you run weekly are the workflows you and the dept Heads mentally rehearse on a Sunday night. The first cascade should be the one you already think through before Monday. Write it step-by-step; treat the platform's plan preview as the contract. If the preview ever surprises you, the cascade is not yet ready for the floor.
- **For the Talent Acquisition Lead.** Pitch-team staffing draft and quarterly freelancer roster sweep are the cascades that change your week. Defend the human-in-the-loop on every shortlist; the cascade can clear the operational hops, the senior judgement on chemistry stays yours.
- **For the Freelance Booker / Resource Manager.** The quarterly freelancer roster sweep cascade compresses what used to be two days of NDA-and-conflict work into a Thursday morning review. The freed-up hours go to the freelancer relationships the cascade cannot have for you.
- **For the AI Champion / AI Lead inside the dept.** Your job here is translation. When leadership asks for "an AI that runs the whole People & Talent function," the answer is "single multi-agent prompting against the three orchestrators we have built, scoped to the workflows the dept has stable." Anything wider is theatre with GDPR exposure.
- **For the L\&D Lead and DEI Lead.** The at-risk craft-person sweep and the comp-equity audit cascades pull from your data. Keep the L\&D outcomes, DEI pipeline data, and engagement-signal Brain feeds current; the cascades are only as good as the Brain underneath.

---

**Apply It**

Pick the one Monday-morning People & Talent workflow you currently rehearse on a Sunday night. Write the prompt you would give it as a single sentence: "Run my \[workflow], scoped to \[account / dept / cohort], grounded in \[Brain context], gated at \[decision point], returned as \[output]." If you can write that sentence in one line and the platform's plan preview matches what you imagined, you have your first single multi-agent prompt. If the preview surprises you, sharpen the prompt or sharpen the workflow underneath, then try again.
