**Overview**

The Pitch-to-Win Orchestrator is the workflow most marketing agencies build first in Phase 3, because it owns the loop the agency lives and dies on: an RFP lands or a chemistry meeting is booked, and within two to four weeks the agency walks into the room with a deck that wins. The orchestrator coordinates brief decomposition, prospect and brand research, competitive analysis, creative brief drafting, deck assembly, presentation prep, and the follow-up sequence across the Sub Agents that already exist from Phase 1 and Phase 2. It reads from three dept Brains, applies two hard HITL gates (ECD sign-off on the creative brief, full team sign-off on the deck before it leaves the building), and produces a workflow-level audit trail the Studio Operations Lead can defend against a prospect NDA review or a holdco firm-risk pull. This lesson walks the architecture: what the orchestrator owns, which Sub Agents it calls, where the human stays in the loop, how it fails safely, and what each persona sees when it ships.

---

**The Workflow This Orchestrator Owns**

The start trigger is a new business signal landing in the agency: an RFP arriving in the New Business inbox, a chemistry meeting confirmed by an existing client referral, a warm intro from a Strategy Lead's network, or an inbound from the website's pitch form. The end state is a delivered pitch (chemistry meeting, formal presentation, or recorded async deck) with the follow-up sequence staged and every prospect query, brand-voice draft, decision, and approval captured for audit.

- **Trigger.** RFP PDF lands in the New Business inbox, chemistry meeting booked through the agency calendar, warm intro logged in HubSpot or Salesforce, or pitch form submission on the website routed to the New Business Director.
- **Brief decomposition.** RFP parsed into structured fields (prospect, category, scope, budget signal, evaluation criteria, decision timeline, panel composition), gaps surfaced to the New Business Director.
- **Brand and prospect research.** Prospect's current brand voice, recent campaigns, executive bios, category position, agency history, and procurement posture pulled and synthesised.
- **Competitive analysis.** Likely competing agencies identified, their recent work in the category surfaced, the prospect's "anyone but" patterns flagged.
- **Creative brief drafting.** The internal creative brief drafted: the strategic territory, the creative provocation, the audience truth, the format envelope, the proof points the deck must hit.
- **Deck assembly.** The pitch deck assembled from the creative brief, brand-voice corpus, and prior-pitch templates. Concepts drafted in the agency's voice, not in any other client's voice.
- **Presentation prep.** Chemistry meeting prep brief drafted: panel bios, likely questions, suggested team shape, room logistics, the agency's narrative arc through the meeting.
- **End state.** Deck delivered, chemistry meeting run, follow-up sequence staged in the New Business Director's outbox. Orchestrator logs delivered and closes the workflow.

This is the loop that defines the agency's pipeline. Compressing it from three weeks of late-night deck stitching to ten focused working days, while raising the win rate, is the single largest leverage point Phase 3 unlocks for any agency that competes on pitch.

---

**Participating Sub Agents**

The orchestrator does not bring new Sub Agents with it. It calls the ones already running across Phase 1 and Phase 2, now coordinated end-to-end against the pitch.

- **Brief Decomposer Sub Agent (New Business).** Shipped Phase 1. Parses the inbound RFP or chemistry-meeting input, structures the fields, flags the gaps, and routes to the right team shape based on category and scope. Produces the structured intake payload the rest of the workflow runs on.
- **Brand Researcher Sub Agent (New Business and Strategy).** Shipped Phase 2 (needed the New Business Brain plus the Strategy Brain). Pulls the prospect's current brand voice corpus from public work, recent campaigns, founder and executive bios, category positioning, and procurement-posture signals. Feeds the creative brief and the deck.
- **Competitive Analyser Sub Agent (New Business and Strategy).** Shipped Phase 2. Identifies likely competing agencies from the prospect's category history and procurement pattern, surfaces their recent work, and flags the prospect's "we already saw that" risks.
- **Creative Brief Drafter Sub Agent (Creative and Strategy).** Shipped Phase 2 (needed the Creative Brain plus the Strategy Brain). Drafts the internal creative brief: strategic territory, creative provocation, audience truth, format envelope, must-hit proof points. Grounded in the agency's voice, not the prospect's, until the ECD says otherwise.
- **Pitch Deck Assembler Sub Agent (New Business and Creative).** Shipped Phase 2. Assembles the deck from the approved creative brief, prior-pitch templates, and the brand-voice corpus. Generates section drafts, suggests layout patterns, stages reference imagery, and produces the speaker notes draft.
- **Follow-Up Drafter Sub Agent (New Business).** Shipped Phase 1, expanded in Phase 2 with prospect-context grounding. Drafts the post-meeting follow-up sequence: same-day thank-you note, 48-hour additional reference, one-week procurement nudge, two-week decision check-in. All in the agency's voice and tuned per panel member.

Six Sub Agents, all of which the New Business Director and the ECD have already worked with one at a time. Phase 3's addition is the orchestrator stitching them into one workflow against a single live pitch.

---

**Brains This Orchestrator Queries**

Three dept Brains underneath, each contributing a different layer of context. The orchestrator queries them via MCP with the New Business Director's identity propagated, and inherits the Chinese-wall scope for any competitor accounts already in the agency.

- **New Business and Pitching Brain.** The pitch-history layer. Holds prior pitches won and lost, the deck patterns that landed, the panel-question patterns that came up, the procurement objections that recurred, the chemistry-meeting room reads that worked. Queried by the Brief Decomposer, the Pitch Deck Assembler, and the Follow-Up Drafter.
- **Strategy and Planning Brain.** The category and audience layer. Holds the agency's accumulated category knowledge, audience research, strategic frameworks, and category-truth patterns. Queried by the Brand Researcher, the Competitive Analyser, and the Creative Brief Drafter for the strategic spine of the pitch.
- **Creative and Content Brain.** The craft and brand-voice layer. Holds the agency's own voice corpus (for use in pitch decks), prior winning creative territories, awards-shortlisted work, and the agency's distinctive visual and copy patterns. Queried by the Creative Brief Drafter and the Pitch Deck Assembler so the pitch sounds and looks like the agency, not like a templated pitch shop.

Each Brain enforces its own access policy. If the prospect is in a category where the agency already holds a competitor account (a Coca-Cola pitch when the agency holds Pepsi, an Adidas pitch when the agency holds Nike), the Chinese-wall scope blocks competitor-account retrievals at the Brain layer. The orchestrator inherits the block. The pitch team cannot read across the wall, even with the orchestrator running.

---

**The Orchestration Logic**

The orchestrator runs as a directed graph with explicit decision points, parallel calls where safe, and bounded retries.

- **Sequential intake.** The Brief Decomposer Sub Agent finishes first; everything downstream depends on the structured intake payload. If RFP parsing confidence is below threshold, the orchestrator halts and routes to the New Business Director for clarification before any Brain is queried.
- **Parallel research.** Brand Researcher (Strategy Brain plus public sources) and Competitive Analyser (New Business Brain plus public sources) run in parallel once intake is structured. Both feed into the creative brief draft.
- **Creative brief drafting.** Creative Brief Drafter runs once research is in. It pulls from the Strategy Brain for the spine and the Creative Brain for the agency-voice patterns. The brief lands as a structured doc, not a freeform output.
- **First HITL gate: creative brief sign-off by ECD.** The ECD reviews and signs off the brief before any deck draft is produced. The gate that protects the agency from running 60 slides on the wrong strategic territory.
- **Parallel deck assembly and presentation prep.** Pitch Deck Assembler builds the deck against the signed-off brief. In parallel, the Brief Decomposer (re-invoked for panel-prep mode) plus the Brand Researcher pull together the chemistry-meeting prep brief.
- **Bounded retries on draft sections.** If a deck section draft comes back below the agency's craft floor (judged by a craft-floor scorer trained on the agency's awards-shortlisted work), the orchestrator re-drafts up to two times with revised prompts before surfacing to the senior writer or designer with the gap flagged.
- **Second HITL gate: deck sign-off before client send.** The full pitch team (ECD, New Business Director, Strategy Lead, lead Creative Director) signs off the deck and the follow-up sequence before either leaves the building.
- **Follow-up sequence staged.** Once the pitch is delivered, the Follow-Up Drafter stages the post-meeting sequence in the New Business Director's outbox, each touch held for explicit one-click approval before send.

The orchestrator is event-driven and idempotent. A re-run on the same RFP produces the same output; a failed step retries within the bounded envelope, then escalates rather than looping.

---

**HITL Gates**

Two hard gates, plus the per-action approvals the underlying Sub Agents enforce. The hard gates exist for craft, brand, and prospect-NDA reasons, not just for trust.

- **Gate 1: Creative brief sign-off by ECD.** Triggers after research and creative brief drafting complete. The ECD sees the structured brief (strategic territory, creative provocation, audience truth, format envelope, must-hit proof points, the agency's intended creative leap), edits if needed, and signs off. Approve here means "this is the brief, the deck can be drafted against it." Edit-then-approve is the common path; the orchestrator captures the diff for Creative Brain calibration. The ECD's sign-off is non-delegable on pitches above a defined revenue threshold.
- **Gate 2: Deck sign-off before client send.** Triggers after deck assembly and presentation prep complete. The pitch team (ECD, New Business Director, Strategy Lead, lead Creative Director) reviews the full deck, the speaker notes, the chemistry-meeting prep brief, and the staged follow-up sequence. Approve here means "this represents the agency in front of the prospect." The gate that protects the agency's brand on every pitch and the gate the Managing Director will not delegate when the pitch is over a defined revenue threshold.
- **Sub Agent-level approvals underneath.** Every external-facing Sub Agent action (any prospect outreach, any LinkedIn touch on a panel member, any procurement contact) still surfaces its own explicit approval, inheriting the read-only and internal-notify and external-approval hierarchy from the Brain-to-Agent integration pattern.
- **What "approve" looks like in practice.** Approvals land in the team's normal tools: Slack DM for the brief gate (with a one-click open into the doc), shared Frame.io or Figma comment thread for the deck gate, the New Business Director's inbox for each follow-up send. Not a separate approval queue. A senior creative's patience for one more tool is zero.

The gates are the reason the orchestrator is shippable in front of any pitch panel. Removing them is how agencies end up sending a deck with a competitor's tone of voice or a fabricated case study to the prospect that would have signed.

---

**Failure Modes + Circuit Breakers**

Four specific failure modes the orchestrator is designed to fail safely under, each with a circuit breaker that halts the cascade and routes to a human.

- **Ambiguous or under-specified RFP.** Intake parsing confidence below threshold, or required fields (budget signal, decision timeline, evaluation criteria) missing. Circuit breaker: orchestrator halts before any Brain query, routes to the New Business Director to chase the prospect for clarification. No research run, no creative brief drafted, no slide assembled until the brief is intelligible.
- **Cross-client IP leak risk.** Brand Researcher or Pitch Deck Assembler pulls a pattern, line, or visual reference that traces to an active competitor account's corpus. Circuit breaker: hard stop on that retrieval, log the attempt, surface the alternative-source ask. Studio Operations Lead is paged on any repeated attempt against the same wall.
- **Brand-voice contamination.** Creative Brief Drafter or Pitch Deck Assembler produces copy that, when scored against the agency's voice corpus, reads more like another active client's brand than like the agency's pitch voice. Circuit breaker: the draft is rejected, the senior writer is paged with the contamination flag, the draft re-runs with the voice corpus re-anchored. The orchestrator does not send a Pepsi-voiced section into a Coke pitch deck.
- **Prospect NDA scope breach.** A prospect's RFP carries an NDA that restricts use of the brief content (data residency clause, no-train clause, third-party model restriction). Circuit breaker: orchestrator switches to NDA-compliant model routing and a restricted Brain-write policy for the duration of the pitch, or halts and routes to the Studio Operations Lead if the NDA cannot be honoured by available infrastructure.

Pager rules: brief-gate halts route to the New Business Director in Slack. Brand-voice and IP-leak stops also page the ECD and the Studio Operations Lead. NDA breaches page the Studio Operations Lead and the Managing Director. The pitch team always sees a clear "halted at step X, here is why" message; never a silent failure on the night the deck is due.

---

**Compliance Overlay**

This orchestrator runs against a prospect under NDA, drafts in the agency's voice, and pulls from a Brain that may hold competitor accounts. The compliance overlay is moderate rather than high-risk (no EU AI Act high-risk classification, no GDPR Article 22 automated-decision burden), but the IP and confidentiality posture is the heart of the agency's defensibility.

- **Prospect NDA scope.** The orchestrator inherits the prospect NDA's data-handling, training-data, and model-vendor restrictions at the policy envelope. NDA-compliant model routing is enforced for the duration of the pitch.
- **No cross-client IP leak.** Chinese-wall scopes between competitor accounts are enforced at the Brain layer and inherited by the orchestrator. Audit log captures every retrieval attempt against a walled corpus, surfaced or blocked.
- **Brand-voice provenance.** Every client-facing draft carries a provenance block: which brand-voice corpus version grounded it, which Brain retrieval supported it, which human approved each gate. A procurement reviewer asking "where did this concept come from" gets a defensible answer.
- **Audit trail at the workflow level.** Every Brain query, every Sub Agent action, every HITL approval is stamped with identity and timestamp. The Studio Operations Lead can produce the pitch's audit pack on demand for a holdco firm-risk review or a prospect's procurement-AI questionnaire.

This is the section the holdco firm-risk team and the enterprise prospect's procurement-AI reviewer will most want to see. The orchestrator produces the evidence; the Studio Operations Lead curates the policy.

---

**What This Means For You**

- **For the Managing Director / Agency Owner.** This is the orchestrator that, when working, compresses pitch turnaround from three weeks of late nights to ten focused working days while raising win rate. It is also the most prospect-facing orchestrator in the agency, which makes the brand-voice and NDA posture non-negotiable. Get the two HITL gates right before scaling adoption; cutting corners here is the kind of mistake that costs the next pitch and damages the agency's reputation in the category.
- **For the ECD / Creative Director.** The creative brief sign-off gate is yours. It is also the gate that, more than any other, determines whether the deck wins. Insist on owning the gate personally for pitches above the agency's revenue threshold; delegate below it. Your sign-off is what makes the orchestrator shippable; without it, the orchestrator is a deck generator pretending to be a pitch.
- **For the New Business Director.** You own the orchestrator. The brief decomposition quality, the prospect research scope, the follow-up sequence cadence are yours to set. The orchestrator's hit rate is your hit rate, mediated through a layer that compounds across pitches. Expect to spend the freed-up time on the prospect relationships that get the agency invited to pitch in the first place.
- **For the Studio Operations Lead / Firm Risk.** The two HITL gates and the cross-client wall are yours to defend. The NDA-compliant model routing, the brand-voice provenance evidence, the audit pack for procurement reviewers are all your domain. Build the policy template once and apply it to every pitch instance.
- **For the AI Champion.** This is the first orchestrator the agency ships in Phase 3. Every architectural decision (the Brain MCP contract, identity propagation, the brand-voice grounding contract, the audit log schema, the Chinese-wall enforcement) becomes the template the other four orchestrators inherit. Spend the time on the first build; the second and third are 30 to 50 percent cheaper.

---

**Apply It**

Map your agency's current Pitch-to-Win loop against the architecture above: which Sub Agents you already have running at L1 or L2, which Brains are production-grade enough to be queried, where the two HITL gates live in your current pitch workflow, what compliance evidence the loop produces today. The gaps are your orchestrator backlog. The first orchestrator typically takes 10 to 14 weeks to ship; the gaps in your Sub Agent or Brain layer are what determine whether you ship at week 10 or week 22.
