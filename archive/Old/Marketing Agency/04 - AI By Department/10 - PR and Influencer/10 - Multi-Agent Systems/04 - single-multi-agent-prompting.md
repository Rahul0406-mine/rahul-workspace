**Overview**

The second visible change in Phase 3 inside PR & Influencer is the prompt itself. Up to Phase 2 a PR Account Manager's or Influencer Coordinator's prompt to AI was scoped: ask the Co-Pilot to draft this pitch, ask the Brain to surface this journalist's beat, ask one Sub Agent to vet one creator. Phase 3 introduces single multi-agent prompting: a PR Director, Influencer Lead, or Senior PR Account Manager writes one natural-language ask, the dept orchestrator (or the Chief Agent for cross-dept asks) decomposes it into a plan, calls the right Sub Agents in sequence or parallel, gates at the right human approval points, and returns a coordinated result. One ask, cascading multi-workflow execution under policy. This lesson explains what single multi-agent prompting looks like inside PR & Influencer, why it is a Phase 3 capability, what the failure modes are for this dept, and how to scope cascades so they are useful rather than a client-or-relationship-incident risk.

---

**What Single Multi-Agent Prompting Looks Like in PR & Influencer**

Compare prompts across the phases.

- **Phase 1 prompt (Co-Pilot).** "Draft a pitch to \[journalist] for the \[client] \[product] launch in their playful, data-led tone." One task, one tool, one output.
- **Phase 2 prompt (Brain).** "Across our last 24 months of consumer tech launches, which pitch angles drove tier-1 coverage versus the ones that died in inbox?" One question, one Brain query, one ranked answer.
- **Phase 3 prompt.** "Prep the \[client] \[product] launch press push for embargo lift Thursday 9am. Build a tier-1-and-2 list grounded in our journalist relationships, draft per-journalist personalised pitches, schedule the embargo send window, sequence follow-ups, set coverage monitoring live from lift, sentiment summary in my inbox Friday." One ask, cascading work across the Brain and the Press Pitch orchestrator's Sub Agents.

The PR Director writes the same kind of sentence they would say to their Senior PR Account Manager in a Monday stand-up, and the system runs the launch-week workflow.

---

**Why This is a Phase 3 Capability for PR & Influencer**

The single multi-agent prompt only works once three things are in place:

- **The PR & Influencer Brain is production-grade.** The orchestrator cannot decompose "prep the launch press push" if the journalist-relationship corpus is incomplete or the spokespeople lists are still in a shared drive nobody updates.
- **PR & Influencer Sub Agents already work in isolation.** Journalist-list builder, pitch-draft, embargo-tracking, follow-up-cadence, coverage-monitoring, influencer-vetting, disclosure-language: each needs to be shipping at L1 or L2 with the senior PR team's confidence.
- **A policy envelope and HITL gates the dept has agreed.** Without explicit policy on which steps run under L2 (internal coverage monitoring) and which need PR Director approval (every journalist-facing draft, every creator-facing disclosure), the cascade either stalls or runs past a gate that should have held.

---

**The Decomposition Layer Inside PR & Influencer**

How does one prompt become a plan? The decomposition layer lives in the Press Pitch and Influencer Campaign orchestrators (with the Chief Agent handling cross-dept asks).

- **Intent classification.** "Prep the \[client] launch press push" maps to Press Pitch end-to-end. "Run the \[campaign] influencer review pass" maps to Influencer Campaign's content-review branch.
- **Scope resolution.** The orchestrator resolves "the client" by checking the user's identity, account list, and active brief assignment. The PR Director on Brand A cannot accidentally cascade across Brand B's spokesperson list. The Brain's identity-aware retrieval is what enforces this.
- **Plan generation.** Which Sub Agent runs first, which feeds which, where the HITL gates sit (always at every journalist-facing draft, always at every creator-facing brief, always at every paid-partnership disclosure).
- **Plan preview.** For any cascade that touches a journalist or a creator, the platform shows the plan before running it. "I plan to query the Brain for the \[client] spokesperson list and tier-1-and-2 trade and consumer tech journalists, build a 40-name list, draft per-journalist pitches, hold for your approval before any send. Approve to run?" Internal-only cascades run without preview.
- **Dispatch.** Each step writes output back to the Brain, Muck Rack, Cision, the campaign tracker, and Asana with full provenance.

---

**Failure Modes Inside PR & Influencer and How the Platform Mitigates Them**

Three failure modes inside this dept:

- **Cascade overreach.** "Prep the launch press push" becomes "auto-send pitch drafts to the tier-3 long-tail." Mitigation: every journalist-facing send is platform-enforced HITL. The cascade can prepare; only the human can send.
- **Cross-account leakage.** The PR Director on a tech client accidentally pulls a spokesperson list from the auto client. Mitigation: identity-and-account-scoped Brain access enforced at the retrieval layer. Chinese-wall configuration on competitor accounts is hard-enforced.
- **Disclosure bypass on paid-partnership content.** A creator brief ships without the right paid-partnership disclosure for the platform and region. Mitigation: hard-coded HITL gates on every creator-facing brief; the disclosure-language Sub Agent runs before the brief-pack Sub Agent and the orchestrator refuses to dispatch if the disclosure reference is missing.

The platform's design choice is to make the safe path the easy path. The cascade defaults to narrow scope, asks for preview at the boundary, refuses to bypass HITL on external comms, and respects Chinese walls. The Studio Operations Lead can widen the envelope on internal monitoring; the platform-enforced gates on external comms or disclosure cannot be removed.

---

**Where Single Multi-Agent Prompting Pays Back Inside PR & Influencer**

The capability is most useful where the same senior team repeats the same multi-step prep across many launches, campaigns, or accounts. Six concrete patterns:

- **Launch press push.** "Prep the \[client] \[product] launch for embargo Thursday 9am." Cascades Press Pitch orchestrator end-to-end.
- **Multi-creator influencer campaign.** "Spin up the \[campaign] influencer campaign for \[region], 15 creators across IG and TikTok." Cascades Influencer Campaign orchestrator with per-platform disclosure language.
- **Weekly coverage and sentiment recap per account.** "Run the Friday recap across the \[client] account: top coverage clips, sentiment shift, journalist responses to last week's pitches, any tier-1 misses to re-pitch." Cascades coverage-monitoring + sentiment-read + journalist-response Sub Agents.
- **Awards-PR push.** "Build the awards-PR slate for the \[client] \[campaign] win at \[show]. Tiered media plan, spokesperson availability, talking points per outlet, embargo timing per category announcement." Cascades the PR & Influencer Brain plus pitch-draft per tier.
- **Influencer roster refresh per category.** "Refresh the creator shortlist for \[client] \[category] across \[region] for the next quarter's planned campaigns. Filter for past performance, contract availability, brand-category exclusivity clearance, and disclosure-compliance record." Cascades influencer-vetting plus contract-and-rate-card across the roster.
- **Crisis-prep dry-run.** "Run a dry-run on the \[client] \[scenario] crisis. Stakeholder map, holding statement draft, Q\&A bank, spokesperson availability." Cascades the PR Crisis Response orchestrator (year two only) in dry-run mode, no external send.

The pattern is the same in every case: one natural-language ask, the cascade runs across multiple Sub Agents and the Brain, the senior PR team reviews a single queue. The work that took a Thursday all-nighter takes a Thursday morning review pass.

---

**What This Means For You**

- **For the PR Director / Head of PR.** Single multi-agent prompting makes Phase 3 feel different on the PR floor. It is also the capability with the most failure-mode surface. Ship it only after Press Pitch has run cleanly through a quarter of real launches. The dept metric is cascades-without-relationship-incident.
- **For the Influencer Lead.** Your cascades touch creator briefs and paid-partnership disclosures. The first cascade should be the multi-creator review-pass workflow you already mentally rehearse. Treat the plan preview as the contract; if it surprises you on disclosure language, the cascade is not ready.
- **For the Studio Operations Lead.** Single multi-agent prompting is where FTC / ASA / ACCC disclosure, embargo integrity, and talent NDAs meet a fast-moving cascade. The platform's hard-coded HITL gates and identity-scoped Brain access are non-negotiable. Keep audit retention long enough to defend an FTC inquiry.
- **For the AI Champion.** When leadership asks for "an AI that runs the PR dept," the answer is "single multi-agent prompting against the orchestrators we have already built, scoped to workflows the dept has stable." Anything else is theatre.
- **For the Senior PR Account Manager and Influencer Coordinator.** The natural-language prompt is your new interface. The skill that compounds is writing it clearly: what workflow, what scope, what Brain grounding, what return, where you want to be asked before something writes back.

---

**Apply It**

Pick the one Monday-morning PR or influencer workflow you currently rehearse on a Sunday night. Write the prompt you would give it as a single sentence: "Run my \[workflow], scoped to \[client / campaign / embargo window], grounded in \[journalist relationships / disclosure language / spokesperson list], gated at \[my approval before any send], returned as \[single queue Friday morning]." If the platform's plan preview matches what you imagined, you have your first single multi-agent prompt. If it surprises you, sharpen the prompt or sharpen the workflow underneath.
