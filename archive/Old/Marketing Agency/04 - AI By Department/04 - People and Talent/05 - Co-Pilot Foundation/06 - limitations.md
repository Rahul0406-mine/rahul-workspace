**Overview**

A Co-Pilot is a powerful tool, not a magic wand. Knowing the four real limitations - connector gaps, hallucinations, the human-in-the-loop ceiling, and platform dependency - lets your People & Talent team adopt the Co-Pilot with calibrated expectations and avoid the early-adopter mistakes other agencies have already made. This lesson is the honest brief on what Co-Pilots cannot do in Phase 1, with the candidate-fairness, employee-trust, and regulatory angles that matter specifically for People work.

---

**Limitation 1: Connector Gaps**

The Co-Pilot can only act on the systems it is connected to. In an agency People function this matters because:

- **The ATS market is fragmented and connector depth varies.** Greenhouse, Lever, Workable, Ashby, and similar systems usually have a Co-Pilot connector or a webhook integration available, but the depth (read-only vs read-write, candidate-level vs role-level scoping) is different on each. Always confirm against the platform's connector catalog before signing, and prioritise the ATS your agency actually uses.
- **HRIS connector depth varies even more.** BambooHR, HiBob, Rippling, Workday, and SuccessFactors all have different integration profiles. Workday (used by most large network agencies) often requires middleware or a parent-network IT engagement; the lighter platforms have lighter integration paths.
- **Performance management tools** (Lattice, 15Five, Culture Amp, Leapsome) usually have integration paths but few have native Co-Pilot connectors yet. Most rollouts in Phase 1 wait on these and use the drive-folder approach (export performance review documents to a connected drive folder) instead.
- **Bespoke or in-house tools** (a custom interview-scheduling system, an internal onboarding tracker, a legacy HR document store) will need bespoke integration work, usually through middleware or via MCP if the system supports it.
- **Background check and reference check providers** intentionally stay disconnected in Phase 1. Those vendors hold the most sensitive third-party-provided data the agency touches, and adding a Co-Pilot connector before the platform's enterprise governance has been verified end-to-end is not worth the risk.

The practical move: in the pilot phase, only connect systems that have native, supported connectors. Defer the awkward ones (especially Workday in network-agency settings and performance management) to Phase 2 when the team's Co-Pilot fluency is higher and you have a clearer picture of which integrations are worth the build.

---

**Limitation 2: Hallucinations**

Frontier models are confident-by-default. They will produce a fluent, well-structured answer even when they should say "I don't know." This shows up in People work in five specific ways - and the consequences range from awkward to legally consequential:

- **Fabricated candidate experience.** A Co-Pilot asked to "summarise this candidate's portfolio" or "tell me about this candidate's role at their last agency" will sometimes invent achievements, awards, or campaign credits that are plausible but never appeared in the materials. The mitigation: the People human reads the candidate's actual materials and treats the Co-Pilot summary as a starting point, not a substitute. Never let a fabricated credit reach a hiring panel as if it were verified.
- **Misstated policy.** When a manager asks "what is our parental leave policy in the UK office?" the Co-Pilot may confidently produce a policy that does not exist in the agency's actual handbook (either because it pulled from an outdated version or because it generated from training data). The mitigation: the Co-Pilot must be grounded in the live employee handbook via the connected drive; every policy answer cites the specific section of the handbook so the human can verify; the People human is the final source of truth on policy.
- **Misstated employment law or regulatory positions.** Employment law (notice periods, equal pay rules, GDPR data subject rights, IR35 contractor rules in the UK, US state-by-state non-compete rules) varies by jurisdiction and changes frequently. A Co-Pilot drawing on training data from 18 months ago may give a confidently-wrong answer that, if acted on, creates real legal exposure. The mitigation: employment law questions of consequence go to the agency's employment counsel, not to the Co-Pilot. The Co-Pilot is at most a starting point for the People human to take to counsel.
- **Hallucinated reference quotes or scorecard summaries.** When summarising interview scorecards or reference check notes, the Co-Pilot may add quotes that were not said or omit signal that was. The mitigation: scorecard summaries are reviewed against the original scorecards before being used in a hiring decision; the panel members' actual words are the record, not the Co-Pilot's paraphrase.
- **Off-tone candidate communications.** Rejection notes, salary negotiations, and offer letters carry brand weight in a small talent market. The Co-Pilot will sometimes generate copy that is technically grammatical but tonally off - too cold for a strong-second candidate, too warm for a candidate the agency does not want to encourage. The mitigation: every candidate-facing message gets a human polish before send, with the People function holding the candidate-experience bar.

The pattern: hallucinations cluster where the Co-Pilot has been asked to generate from memory rather than synthesise from a grounded source. Keep it grounded - and in People work, treat every policy citation, every candidate claim, and every employment-law statement as something the human needs to verify before it moves anyone's career or the agency's liability position.

---

**Limitation 3: The Human-in-the-Loop Ceiling**

In Phase 1, the Co-Pilot is review-then-send for everything. This is by design - the trust has not been earned yet, the team is still calibrating where the Co-Pilot is reliable, and the consequences of mistakes in the People function are high. The practical implications:

- Every email drafted to a candidate or employee is reviewed and sent by the People human. The Co-Pilot does not have send authority.
- Every change to an HRIS record (role, manager, compensation, performance rating) is reviewed and saved by the People human. The audit log shows the human's name as the actor.
- Every offer letter, every PIP, every termination paperwork, every reference letter is authored by the human. The Co-Pilot at most helps with the wording.
- Every screening decision (advance to next round, reject) is made by the human panel. The Co-Pilot does not score, rank, or recommend hiring decisions in Phase 1.
- Every policy answer to a manager or employee is verified by the People human against the live handbook before send.

The People-specific addition: even when the Co-Pilot has expanded write access in Phase 2 (months from now), hiring decisions, performance ratings, employee-relations conclusions, and any communication with legal or regulatory implications always go through the same human judgement and approval process as if no AI were involved. The Co-Pilot speeds up the production layer; the People judgement does not move.

This ceiling is intentional and it is also where the candidate-fairness and employee-trust commitments live. The autonomy graduation - where the Co-Pilot becomes the Sub Agent that acts on its own under bounded conditions - is what Phase 2 and Phase 3 are about. In People & Talent, that graduation is one of the slowest in the agency, and that is the right pace.

---

**Limitation 4: Platform Dependency**

You are renting capability from a third party (Anthropic, Microsoft, Google, OpenAI). Three risks come with that:

- **Model deprecation.** The model the Co-Pilot is built on today will be retired in 12 - 24 months and replaced with a newer one. Behaviour will shift slightly - prompts that worked perfectly may need re-tuning. Build in a quarterly review of "is anything broken or behaving differently?", and pay extra attention to whether the candidate-facing communication tone has drifted on the new model.
- **Pricing changes.** Enterprise platform pricing has been falling, but contract structure (per-seat vs per-message vs per-token) can shift on renewal. Read your contract before sign and again before renewal. For agencies inside holding-company contracts, the parent-level renewal cycle controls this.
- **Vendor lock-in.** A Co-Pilot you have configured deeply on one platform (custom GPTs, custom connectors, custom Co-Pilot configurations, audit-log archives) is not trivially portable to another. The mitigation is to use open standards (MCP for connectors) where possible and to keep custom configuration documented separately from the platform. For People work, also confirm that the audit log of every employee and candidate data interaction is exportable in case of a platform switch - regulators and data-subject-rights requests can come years after the interaction.

The strategic answer is not to avoid the dependency - all four platforms are owned by the most-funded enterprise vendors in the world and they are not going away. The answer is to keep eyes open and plan as you would for any other strategic vendor, with particular attention to the data-portability piece because People-function data outlives platform contracts.

---

**What This Means For You**

- **For the Managing Director / Agency Principal**: limitations are not weaknesses, they are the boundaries of what you should trust the Co-Pilot to do in Phase 1. Operating inside those boundaries protects the agency's employer brand, the candidate-experience reputation in a small talent market, and the agency's regulatory exposure. Pushing past them is what creates the discrimination complaint, the data breach, or the candidate-rejection-letter that goes viral on LinkedIn.
- **For the Head of People / Talent Director**: the hallucination risk and the policy-misstatement risk are the ones with material People-function consequences. Every policy answer is verified against the live handbook. Every candidate claim is verified against the materials. Every employment-law question goes to counsel. The Co-Pilot is a production tool; the People judgement and the policy authority stay with you.
- **For the People Coordinators (Human Agents)**: review every Co-Pilot output before sending or saving. The trust is built one accurate output at a time. Three months from now you will know exactly where it is reliable and where it is not - and where the Head of People or external counsel needs to weigh in instead.
- **For Operations / IT**: the platform-dependency risk and the data-portability piece are your watch. Quarterly review of platform changes, annual review of contract terms, a documented retention and deletion process aligned to GDPR (or equivalent), and a portability plan in case a switch becomes necessary.

---

**Apply It**

Add the four limitations and their mitigations to your agency's AI use policy as a short appendix - and include the People-specific rules explicitly ("Co-Pilot does not make hiring or performance decisions", "every policy answer is verified against the live handbook", "every candidate-facing message is human-reviewed before send", and "employment law questions go to counsel"). Walk through them in the cohort-1 training so the first batch of People humans and hiring managers arrives calibrated. A team that knows the limitations on day one trusts the Co-Pilot more, not less.
