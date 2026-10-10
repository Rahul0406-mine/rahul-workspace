**Overview**

A real example walkthrough of the Pitch-to-Win Orchestrator running on a competitive RFP from a challenger DTC skincare brand. This lesson takes the architecture from lesson 1 and shows what it looks like when it actually runs end-to-end on a live pitch: which Sub Agent fires when, what each one produces, where the two HITL gates trigger, what lands in the New Business Director's and the ECD's inboxes, and what the prospect sees in the chemistry meeting two weeks after the RFP arrived. The scenario is fictional but realistic across mid-market independent and holdco-owned agencies pitching DTC challenger brands. Every step maps to a Sub Agent or HITL gate covered in lesson 1.

---

**The Scenario**

The prospect is Riverbed Skincare, a Series B challenger brand based in Brooklyn with around 90 staff, doing roughly $40 million annualised revenue, scaling into Sephora and Mecca with a brand-led repositioning under a new CMO. The brief: full-year integrated brand campaign plus DTC content engine plus a hero film for the rebrand launch. Estimated scope $3.5 million to $4.5 million across twelve months. Five agencies invited to pitch: two holdco shops, two named independents, one challenger independent. The agency holding this pitch is a 95-person independent with offices in New York and London, known for craft work in lifestyle and beauty. The New Business Director on the pitch is Marcus, working alongside Lena (ECD), Aisha (Strategy Lead), and Jess (lead Creative Director). The RFP allows two weeks from receipt to chemistry meeting, then one week to formal presentation.

The orchestrator is running in production on the New Business desk at L2 autonomy on internal steps, L1 at both hard gates and at every external-facing action.

---

**Step-by-Step Walkthrough**

**T+0 (Monday 9:14am).** The Riverbed RFP lands in the New Business inbox as a 14-page PDF. The Brief Decomposer Sub Agent picks it up immediately and produces a structured intake payload: prospect (Riverbed Skincare), category (DTC skincare, expanding into wholesale beauty retail), scope (integrated brand campaign plus DTC content plus hero film), budget signal (implied $3 to 5 million from the production scope), evaluation criteria (creative leap, strategic clarity, integrated production capability, retail partnership experience), decision timeline (formal pitch in three weeks), panel composition (CMO, Head of Brand, CFO, founder). Confidence 0.88, above the 0.75 threshold. Marcus is pinged in Slack at 9:21am with a one-screen summary.

**T+30 minutes (Monday 9:45am).** Marcus reviews, adds two off-script notes from a back-channel conversation with the CMO's former colleague (the founder is craft-allergic and rejects anything that smells "agency-templated," the CFO drove the last agency switch over scope overruns). The orchestrator picks up the additions and fires Brand Researcher and Competitive Analyser in parallel.

- **Brand Researcher Sub Agent** queries the Strategy Brain plus public sources: Riverbed's current brand-voice corpus from twelve months of organic social, the founder's three recent podcast interviews, the new CMO's prior work at two other beauty challengers, the brand's positioning shift signals from the most recent product launches. Produces a six-paragraph brand-and-prospect dossier.
- **Competitive Analyser Sub Agent** queries the New Business Brain plus public sources: the two holdco shops invited (their recent beauty work, their procurement-friendly reputation), the two named independents (their craft signature, their recent awards-shortlisted work in beauty), the prospect's prior agency relationships from the founder's interviews, the "anyone but Wieden" pattern flagged from a New Business Brain note from a sister category pitch.

**T+4 hours (Monday 1:30pm).** The Creative Brief Drafter Sub Agent runs against the research outputs and the agency's voice corpus.

- **Creative brief draft** lands in Lena's (ECD) inbox at 1:42pm: strategic territory ("Skincare that earns the morning, not the algorithm"), creative provocation (challenge the algorithm-bait aesthetic that DTC skincare has converged on), audience truth (the Sephora-shopping 30-something who feels manipulated by the category and wants quiet authority), format envelope (hero film plus integrated content engine plus retail activation), must-hit proof points (the agency's lifestyle-craft case studies, the production capability for the hero film, the integrated content team shape).
- **Provenance block** attached: Strategy Brain queries (eight), Creative Brain voice-corpus version (v4.2 of the agency's own voice), public source citations (eleven), the Brand Researcher's six-paragraph dossier, the Competitive Analyser's category-position map.

**T+5 hours (Monday 2:15pm). HITL Gate 1: Creative Brief Sign-Off by ECD.** A Slack DM lands in Lena's channel: "Riverbed creative brief ready for sign-off. 1 click to approve, or open in the doc to edit." Lena opens the doc, agrees with most of the brief, sharpens the strategic territory to "Skincare that earns the morning, not the feed," reframes the audience truth from "Sephora-shopping 30-something" to "the woman who left the algorithm and wants her bathroom shelf back," and adds a note that the hero film must feel directed by a craft director, not a content director. She signs off at 2:48pm. The diff is captured for Creative Brain calibration.

**T+1 day (Tuesday 9:00am).** The orchestrator fires deck assembly and presentation prep in parallel.

- **Pitch Deck Assembler Sub Agent** drafts the deck against the signed-off brief, the agency's voice corpus, and prior winning pitch templates. Section drafts produced for the agency intro, the category truth, the strategic territory, the creative provocation, three creative routes, the production capability slide, the integrated content team shape, the retainer model, the case studies, the next-steps slide. Each section carries the brand-voice corpus version and the Brain query trail in provenance.
- **Brief Decomposer (panel-prep mode) plus Brand Researcher** produce the chemistry-meeting prep brief for Marcus: panel bios (CMO, Head of Brand, CFO, founder), likely questions, suggested team shape for the meeting (Lena, Jess, Aisha, plus a senior producer for the production-capability question, plus Marcus to chair), room logistics, the agency's narrative arc through the meeting.

**T+2 days (Wednesday 10:30am).** Three section drafts come back below the agency's craft floor when scored against the awards-shortlisted corpus: the creative provocation section reads templated, two of the three creative routes feel derivative. Circuit breaker fires the bounded retry envelope: the orchestrator re-prompts the Pitch Deck Assembler with the craft-floor gap surfaced, re-runs the three sections, and lands the second draft in Jess's (lead Creative Director) review queue at 1:15pm. Jess accepts the re-drafted provocation, rejects the second-pass routes, takes both routes off the orchestrator and drafts them by hand by end of Thursday. The orchestrator captures both human-drafted routes back into the Creative Brain for future calibration.

**T+5 days (Friday 11:00am).** The full deck is assembled: 42 slides plus a speaker-notes draft plus an appendix on the production-capability case. Aisha walks the strategy spine end-to-end with Lena and Jess in a 90-minute room session, tightens three transitions, and asks the orchestrator to re-draft the case-study slide using a different prior client (the Brain surfaced the original choice based on category-fit but the panel-prep brief flagged a procurement-conflict risk). The orchestrator re-drafts in under an hour.

**T+8 days (Monday week 2, 9:00am). HITL Gate 2: Deck Sign-Off Before Client Send.** Marcus, Lena, Aisha, and Jess gather in a 60-minute room. The orchestrator presents the deck, the speaker notes, the chemistry-meeting prep brief, the staged follow-up sequence, and the audit pack (every Brain query, every brand-voice corpus version, every approval, every section's provenance) in one shared view. The team makes seven edits live (three copy tweaks, one slide reorder, two image swaps, one speaker-note rewrite). Lena signs off the creative posture, Aisha signs off the strategy, Jess signs off the craft, Marcus signs off the commercial and the follow-up cadence. The deck is locked at 10:38am.

**T+10 days (Wednesday week 2, 2:00pm). Chemistry meeting.** Marcus, Lena, Jess, Aisha, and the senior producer walk into Riverbed's Brooklyn office. Marcus chairs. Lena leads the creative provocation. Jess walks the three routes. Aisha takes the founder's "what does this look like in six months" question. The senior producer takes the CFO's question on production capability and budget governance. The meeting runs 75 minutes. The founder asks for the agency's reel before lunch the next day.

**T+10 days (Wednesday week 2, 4:30pm).** The orchestrator stages the post-meeting follow-up sequence in Marcus's outbox. Same-day thank-you note (drafted in Marcus's voice, tuned per panel member), a 24-hour reel-package send (triggered by the founder's ask), a 48-hour additional reference (the production-governance case study the CFO leaned in on), a one-week procurement nudge to the CFO, a two-week decision check-in with the CMO. Marcus reviews and one-click approves the thank-you note at 4:45pm. The reel-package send is queued for one-click approval Thursday morning.

**T+10 days (Wednesday week 2, 5:15pm).** The orchestrator logs delivered, files the full pitch record back into HubSpot, and stages the audit trail (every Brain query, every brand-voice corpus version, every Sub Agent action, every HITL approval with timestamp and identity) for the Studio Operations Lead's pitch audit pull.

---

**What the New Business Director Sees**

Marcus's view across the ten working days is mostly Slack DMs, shared docs, and inbox approvals, not a separate "AI console."

- **One structured intake review** in Slack Monday morning (the parsed RFP plus the gap-flag for his off-script additions).
- **One shared creative brief doc** he watches Lena sign off Monday afternoon (he is read-only on the gate; the ECD owns it).
- **One full deck review session** in the room with Lena, Jess, and Aisha on day 8 (Gate 2), where the orchestrator presents everything in one shared view.
- **A series of one-click follow-up approvals** in his outbox over the week after the chemistry meeting, each tuned per panel member.
- **A clean audit pack** filed automatically to HubSpot for the Studio Operations Lead's monthly pitch audit.

What he does not see: the parallel Brain queries, the brand-voice corpus version checks, the cross-client wall enforcement, the craft-floor scoring on draft sections, the audit log being written. The orchestrator does the work; Marcus, Lena, Aisha, and Jess do the judgement.

---

**Outcome**

For Riverbed: a chemistry meeting that lands the agency on the shortlist of two for the formal pitch the following week. The founder's reel ask within 24 hours of the meeting is the leading indicator the agency's chemistry posture worked. The CMO confirms the agency is through to the formal pitch on day 13.

For the pitch team: roughly half the late-night stitching effort of a comparable pre-orchestrator pitch. Lena's ECD time stays where it should be (the creative brief sign-off, the deck creative posture, the chemistry-meeting craft read). Aisha's Strategy Lead time goes to the strategic spine and the founder's hardest question rather than slide assembly. Jess's lead Creative Director time goes to the two routes she hand-drafted instead of the dozen she would have hand-drafted pre-orchestrator. Marcus's New Business Director time goes to the panel prep, the chemistry meeting itself, and the relationship work that gets the agency invited back.

For the agency: pitch turnaround compressed from a typical 18 to 21 working days down to 10 working days, with the same craft floor or higher. The same Sub Agent set, Brain set, and orchestrator code now run on every pitch the New Business desk works. The marginal cost of the next pitch run is near zero; the leverage compounds across the pipeline.

---

**What This Means For You**

- **For the Managing Director / Agency Owner.** Pitch turnaround compressed from three weeks to ten working days, at the same or higher craft floor, is the unlock for running two more pitches per quarter without adding new-business headcount. The compounding effect on the pipeline conversion rate is the metric the partner meeting cares about, and this orchestrator is where it shows up first.
- **For the ECD / Creative Director.** Your creative brief sign-off gate is what makes the orchestrator shippable. The walkthrough shows the gate working as intended: research and synthesis done by the orchestrator, the strategic territory and the audience truth sharpened by your judgement, the deck assembled against the brief you signed. The craft-floor circuit breaker is your insurance policy; it pages your senior Creative Director when a draft section reads templated.
- **For the New Business Director.** Your role compresses on the mechanical pitch work and expands on the prospect-relationship work. The back-channel CMO note Marcus added Monday morning is the kind of insight no orchestrator can produce; the orchestrator's job is to make sure that insight shapes the brief, not to replace it. The follow-up sequence cadence is your lever; trust earned shows up as faster meeting-to-shortlist conversion on the next pitch.
- **For the Studio Operations Lead / Firm Risk.** Every pitch run produces an audit pack with Brain queries, brand-voice corpus versions, cross-client wall enforcement records, and HITL approvals stamped with identity and timestamp. The procurement-AI questionnaire evidence and the holdco firm-risk pitch audit assemble themselves; your job is to spot-check, sample for quality, and produce the quarterly pitch-audit summary for the Managing Director.
- **For the AI Champion.** The shape Marcus, Lena, Aisha, and Jess's pitch week takes in this walkthrough is the shape every pitch starts taking on this orchestrator. Roll out on the next two pitches first, measure by craft-floor accept rates and by chemistry-meeting-to-shortlist conversion, ratchet autonomy on the steps that earn the team's trust. Resist any pressure to skip the two HITL gates for speed; the gates are why the orchestrator is shippable in front of any panel.

---

**Apply It**

Pick the most recent pitch the agency worked end-to-end and walk it against this scenario. Mark the steps where a Sub Agent already runs in your Phase 2 setup, the steps that are still manual today, and the two HITL gates as you would place them. The gap between your walkthrough and Marcus's is the build plan for your first Pitch-to-Win orchestrator instance; the bigger the gap, the more leverage the orchestrator unlocks when it ships.
