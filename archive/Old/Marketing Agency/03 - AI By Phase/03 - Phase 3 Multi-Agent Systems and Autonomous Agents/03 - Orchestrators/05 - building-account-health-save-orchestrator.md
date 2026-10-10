**Overview**

The Account Health → Save Orchestrator owns the workflow most agencies cannot afford to lose and most agencies still run reactively: spotting a retainer that is starting to wobble early enough to save it, before the client's procurement team is already running an RFP. Unlike Pitch-to-Win or Brief-to-Concept, this orchestrator runs continuously rather than in discrete campaign cycles. It listens across the account portfolio for the small, mixed signals that precede a churn event (scope creep complaints, response-time lapses, brief quality drops, an exec change at the client, a billing dispute, a satisfaction-score drift) and assembles them into a save play the Account Director and Managing Director can act on while there is still time. It coordinates four Sub Agents that already exist from Phase 1 and Phase 2, reads from two dept Brains, applies hard HITL gates on every commercial conversation with the client, and produces a per-account audit trail the Managing Director can defend in any partner meeting. This lesson covers the architecture: the workflow it owns, the Sub Agents it calls, the Brains it queries, the orchestration logic, the HITL gates that protect the client relationship, the failure modes it is designed to fail safely under, and the compliance overlay around contractual notification.

---

**The Workflow This Orchestrator Owns**

Unlike a campaign-cycle orchestrator, the start trigger here is continuous rather than discrete. The orchestrator runs against every active retainer in the agency's portfolio every day, and the end state is a save play assembled, approved, and acted on (or a deliberate no-action decision logged, because not every signal is a save signal).

- **Trigger.** Continuous portfolio monitoring across every active retainer client. Signal aggregation runs nightly; threshold breaches trigger same-day. New-signal events (client exec change, billing dispute filed, NPS dropped, response-time SLA missed) trigger immediately.
- **Signal aggregation.** Health signals pulled from Asana / Monday / Wrike (scope creep, deadline slips), Slack and email (response-time lapses, sentiment shifts), the brief intake log (brief quality drops), Frame.io (review-cycle churn), finance (billing disputes, payment slowdowns), and the satisfaction-survey cadence. Aggregated per account into a rolling health score with provenance.
- **Save-play recommendation.** When the score breaches threshold, the orchestrator drafts a recommended save play grounded in what has worked on similar accounts: account replan, scope renegotiation, exec sponsor outreach, creative refresh, fee-structure renegotiation, or a deliberate stand-down.
- **Exec sponsor outreach drafting.** Where the play involves the Managing Director reaching out to the client's exec sponsor, the orchestrator drafts the outreach grounded in the relationship history, prior interactions, and the specific signals that prompted it.
- **Scope renegotiation drafting.** Where the play involves renegotiating the SOW, the orchestrator drafts the variation note, the revised deliverables, the revised fee, and the client-facing rationale. Always L1 with both Account Director and Managing Director approval.
- **End state.** Save play executed, client conversation logged back into the Account Brain, outcome (saved, lost, deferred) captured for future calibration. Or a deliberate no-action decision logged with rationale.

This is the loop that, when it works, protects 60 to 80 percent of agency revenue (the retainer book) from the silent churn that competitive RFPs feed on.

---

**Participating Sub Agents**

The orchestrator does not bring new Sub Agents with it. It calls four already shipped in Phase 1 and Phase 2, now coordinated continuously across the portfolio.

- **Account Health Monitor Sub Agent (Account Management, shipped Phase 2).** Needed the Account Brain to ship. Aggregates the signal feed across project tools, comms, finance, and survey data. Produces the per-account rolling health score with structured provenance (which signals fired, when, against which threshold). Runs nightly at L2 within an approved policy envelope on data sources and thresholds.
- **Save Play Drafter Sub Agent (Account Management, shipped Phase 2).** Needed the Account Brain plus prior save-play outcomes corpus. Drafts the recommended save play when threshold breaches. Grounded in what has worked on similar accounts (industry, retainer size, exec sponsor profile, prior save history). L1 with Account Director approval before any play is acted on.
- **Exec Sponsor Sequencer Sub Agent (Account Management, shipped Phase 1, expanded Phase 2).** Drafts the exec sponsor outreach when the play calls for Managing Director or ECD intervention. Reads the relationship history, the prior touchpoint cadence, the chemistry-meeting notes, the awards and press the client has been part of. L1 throughout; the Managing Director always reviews and sends.
- **Scope Renegotiation Drafter Sub Agent (Account Management + Finance & Operations, shipped Phase 2).** Drafts the SOW variation, the revised deliverables list, the revised fee structure, and the client-facing rationale. Reads the original SOW, the actual delivery against it, the scope-creep log, and the client's prior negotiation patterns. L1 with Account Director plus Managing Director plus (where required by agency policy) Finance Lead co-sign.

Four Sub Agents, all of which the Account Director has already worked with on individual accounts. Phase 3's addition is the orchestrator stitching them into a continuous portfolio-level loop.

---

**Brains This Orchestrator Queries**

Two dept Brains underneath, each contributing a different layer of context. The orchestrator queries them via MCP with the Account Director's or Managing Director's identity propagated.

- **Account Management Brain.** The relationship and health layer. Holds account history, retainer terms, exec sponsor relationship history, prior save plays and outcomes, scope-creep patterns, satisfaction-survey trends, key client contacts and turnover history, prior brief patterns, and review-cycle dynamics. Queried by all four Sub Agents in the chain.
- **Finance & Operations Brain.** The commercial layer. Holds the SOW history, fee structure history, profitability per account, billing dispute history, payment patterns, freelancer cost allocation per account, and the prior scope-variation history. Queried by the Save Play Drafter (for play feasibility) and the Scope Renegotiation Drafter (for the commercial reality of any variation).

Each Brain enforces its own access policy. Account Directors see only their portfolio; the Managing Director sees the full portfolio; Finance sees commercial data scoped by role. The Chinese walls between competitor accounts still hold. An Account Director working on the Toyota account cannot retrieve any Honda account history through the orchestrator, even though the orchestrator runs across the full portfolio in aggregate.

---

**The Orchestration Logic**

The orchestrator runs as a continuous loop with event-driven escalation, not a one-shot directed graph. Each tier has a precondition, a Sub Agent or set of Sub Agents to call, and an escalation path.

- **Nightly portfolio sweep.** The Account Health Monitor runs across the full portfolio every night. Updates the per-account rolling health score. No human action triggered unless a threshold breach is detected. The output lands on the Account Director's morning dashboard either way (no surprises, no silent watching).
- **Threshold-breach escalation.** When an account crosses an amber or red threshold, the orchestrator fires the Save Play Drafter. The draft play is delivered to the Account Director by 8am the following morning, or same-day if the breach is a hard signal (exec change, billing dispute, NPS drop past floor).
- **Play-type branching.** Based on the recommended play, the orchestrator fires the appropriate downstream Sub Agent in parallel. Exec sponsor play fires the Sequencer; scope renegotiation play fires the Renegotiation Drafter; account replan or creative refresh routes to the appropriate dept orchestrator (Brief-to-Concept for a creative refresh, Pitch-to-Win for a re-pitch).
- **HITL gate at every client-facing artefact.** No client outreach, no scope conversation, no fee change reaches the client without explicit human approval. The orchestrator drafts; the Account Director and Managing Director decide.
- **Outcome capture.** Once the play is executed (or deliberately not executed), the orchestrator captures the outcome back into the Account Brain. Saved, lost, deferred, no-action-justified. The outcome corpus is what makes the Save Play Drafter sharper on the next account.

The orchestrator is event-driven and idempotent on the threshold side. The same signal does not fire the same play twice; an already-active save play suppresses further drafts on the same account until the play closes out.

---

**HITL Gates**

This orchestrator carries strict HITL gates on every commercial or exec-level conversation with the client. The gates exist because the cost of an unapproved AI-drafted message reaching a wobbling client's exec sponsor is the loss of the account.

- **Gate 1: Save play approval.** Triggers after the Save Play Drafter produces a recommendation. The Account Director sees the draft play (the signals that prompted it, the recommended action, the prior-account precedents, the projected outcome). Approve means "this is the right play, draft the artefacts." Edit-then-approve is common; "decline, take no action" is a valid outcome and is logged with rationale.
- **Gate 2: Exec sponsor outreach approval.** Any outreach to a client exec (CMO, CEO, founder) drafted by the Sequencer goes to the Managing Director. The Managing Director reviews tone, fit, relationship context, and either sends from their own inbox (the orchestrator does not send from a Managing Director account) or edits and sends. The gate that protects against a tone-deaf or off-brand exec touchpoint at the worst possible moment.
- **Gate 3: Scope renegotiation approval.** Any SOW variation or fee change drafted by the Renegotiation Drafter requires Account Director plus Managing Director sign-off. Where the agency's policy requires it (most independents past 30 staff, most holdco shops), the Finance Lead co-signs on any fee change above the agreed threshold. The artefact reaches the client only after every approver is logged.
- **Gate 4: Contractual notification triggers.** Where the save play touches a contractual notification requirement (most retainers carry one for material scope changes, fee changes, or termination-adjacent moves), the Operations Lead or COO is on the approval chain alongside Account Director and Managing Director. The orchestrator surfaces the contractual clause that applies; the humans confirm compliance.
- **What "approve" looks like in practice.** Approvals land in the Account Director's and Managing Director's normal tools: Slack DM for the save play approval, the inbox or Outlook for the exec outreach draft, the SOW editing tool (typically the agency's contract management system or a shared doc) for the scope renegotiation. Not a separate approval queue. Managing Directors will not adopt a new tab for this.

The gates are the reason the orchestrator is shippable at all. The agencies that try to ship this loop at L2 on the client-facing side end up in a client incident within the first month.

---

**Failure Modes + Circuit Breakers**

Four specific failure modes the orchestrator is designed to fail safely under, each with a circuit breaker that halts the cascade and routes to a human.

- **False-positive save signal triggering unnecessary outreach.** The Account Health Monitor fires a red threshold breach off a benign signal (a single late response from a client on holiday, a one-off brief quality drop on a junior client contact's first solo brief). Circuit breaker: a 24-hour cooldown on any newly-triggered play before the draft reaches the Account Director's gate; the Account Director sees the signal first, can manually dismiss before the draft is even produced. The cost of crying wolf to a client exec is too high to risk an automated cascade.
- **Stale Brain context driving the wrong play.** The Save Play Drafter recommends a fee-structure renegotiation based on a profitability read that is two months stale; the account has since shifted scope and the read no longer holds. Circuit breaker: freshness checks at retrieval, hard stop if the underlying financial data is older than the workflow tolerance, mandatory Account Director context-confirm step before any commercial play is drafted.
- **Cross-account scope leak in the play recommendation.** The Save Play Drafter pulls a prior-play precedent from a competitor account the running identity is not scoped for, exposing confidential commercial detail in the draft. Circuit breaker: identity propagation is non-optional at the Brain MCP boundary; any retrieval that touches a Chinese-walled account is filtered before reaching the drafter; the audit log flags any cross-account retrieval attempt for immediate Operations Lead review.
- **Contractual notification window missed.** A play triggers a material change to the SOW; the contract requires 30 days written notice; the orchestrator drafts a play that breaches the window. Circuit breaker: the Operations Brain holds the contractual notification map per client; the orchestrator checks every play against it; any play that would breach a contractual window is halted before reaching the gate, with the window surfaced to the Operations Lead.

Pager rules: cross-account scope leaks page the Operations Lead and the AI Champion immediately. Contractual-window breaches page the COO. Stale-context halts page the Account Director. False-positive cooldowns are surfaced quietly on the dashboard, not paged. The Account Director and Managing Director always see a clear "halted at step X, here is why" message; never a silent failure on a client account.

---

**Compliance Overlay**

This orchestrator is not under the EU AI Act high-risk umbrella the way Recruitment's scoring orchestrators are, but it carries its own compliance load grounded in contractual obligations and client confidentiality.

- **Contractual notification requirements.** Every retainer SOW carries notification clauses for material scope changes, fee changes, exec-level escalations, and termination-adjacent moves. The Operations Brain holds the per-client notification map; the orchestrator enforces it; the Operations Lead signs off the policy quarterly.
- **Client NDA boundaries.** Every Sub Agent retrieval respects the per-account NDA scope. Chinese walls between competitor accounts are enforced at the Brain MCP boundary and stitched into the workflow-level audit trail. A play drafted for the Toyota account never references Honda account context, even in the prior-play precedent retrieval.
- **GDPR and client data handling.** Client contact data, exec sponsor relationship history, and satisfaction-survey data are processed under the agency's GDPR or local-equivalent privacy posture. The Operations Brain holds the per-client data-handling overlay; the orchestrator inherits it.
- **Audit trail for the partner meeting.** Every save play, every approval, every contractual-window check, every exec outreach is logged with identity and timestamp. The Managing Director can produce a per-account save-play history for any partner meeting or board review in one query.

The Operations Lead curates the contractual notification map and the client NDA scope. The AI Champion enforces it at the orchestrator runtime. The Managing Director defends it when a holdco audit or a client procurement review asks the question.

---

**What This Means For You**

- **For the Managing Director / Agency Owner.** This is the orchestrator that protects the retainer book, which on most mid-sized agencies is 60 to 80 percent of revenue. Compressed early-warning time on a wobbling account from "we noticed at the QBR" to "we acted on it the morning after the signal" is the single largest churn-reduction lever in Phase 3. It is also the orchestrator with the highest commercial-conversation risk; do not ship it at L2 on the client-facing side. Sequence it after Brief-to-Concept (so the Creative Brain and Account Brain are both production-grade) and treat the HITL gates as non-negotiable.
- **For the Account Director / Head of Accounts.** The orchestrator changes how you run the portfolio. The morning dashboard becomes your primary surface; the save play drafts become your primary judgement work; the per-account audit trail becomes the artefact you walk into every retainer renewal with. The autonomy ratchet on this orchestrator stays low for a long time; the value lives in the early-warning speed and the play-quality compounding, not in automation of the client conversation itself.
- **For the COO / Studio Operations Lead.** The contractual notification map is yours to maintain. Every new retainer SOW that lands needs its notification clauses captured in the Operations Brain on day one; every variation that ships needs the map updated. Your sign-off is on the orchestrator's policy envelope for contractual-window enforcement, and on the Chinese-wall verification between competitor accounts every quarter.
- **For the AI Champion.** This is the third orchestrator most agencies ship, after Pitch-to-Win and Brief-to-Concept. By this point the orchestrator-Sub Agent contract is locked, the Brain MCP boundary is proven, the autonomy ratchet pattern is in place. What is new here is the continuous-loop pattern (versus the discrete-cycle pattern of the first two) and the cross-Brain dependency between Account Management and Finance & Operations. Get the freshness checks and the cross-account scope filtering right; the cost of getting them wrong is a client-facing incident.
- **For the Account Manager or junior Account Director.** Your day on this loop changes from "I will look at the account next QBR" to "I see the health trend every morning and act on it weekly." The save plays you used to brainstorm in a panic two weeks before the renewal conversation now arrive as drafts you sharpen and act on early. The skill you sharpen in Phase 3 is reading the health dashboard well, judging which plays to greenlight, and handling the exec-level conversations the orchestrator hands you a strong draft for but cannot have on your behalf.

---

**Apply It**

Map your agency's current account-health practice against the architecture above: how often you actually look at each retainer's health, what signals you currently track (and which you would if you could), how many save plays you have run in the last 12 months versus how many accounts you lost without a save attempt, and where the contractual notification windows on your top retainers sit. The gap between your current practice and the orchestrator above is your retention backlog. Most agencies find the orchestrator pays for itself on the first retainer it saves; the second and third saved accounts are pure compounding.
