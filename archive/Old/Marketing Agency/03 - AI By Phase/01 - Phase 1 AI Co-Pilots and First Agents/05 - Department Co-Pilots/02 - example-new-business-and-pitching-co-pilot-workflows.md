**Overview**

This lesson walks the seven workflows the New Business & Pitching Co-Pilot will run from week one. Each is runnable in Phase 1 because it draws on per-message context, the three pilot connectors (Email, Calendar, CRM), and what the Pitch Lead pastes into the chat. None require the Phase 2 Brain corpus, cross-session pitch memory, or a full pitch-library RAG index. The seven are designed to deliver visible weekly wins, compound the data quality the dept needs for Phase 2, and prove the win-rate scoreboard holds during the pitch-crunch weeks that decide the quarter.

For the architecture under these workflows, see the Building New Business & Pitching Co-Pilot lesson that precedes this one. For the Phase 1 surface details, read the by-department view's seven lessons.

---

**Workflow 1: Inbound RFP Triage**

- **Trigger.** An RFP lands in the New Business Director's inbox, or arrives through a procurement portal and the Pitch Lead pastes it into the chat. Volume: two to six per week.
- **What the Co-Pilot does.** The RFP Triage Sub Agent reads the document, classifies the prospect category, extracts deadlines, evaluation criteria, scoring weights, mandatory credentials, and red flags. Returns a structured one-page triage note with a pursue/no-pursue recommendation.
- **HITL gate.** The Pitch Lead decides pursue or no-pursue. The New Business Director co-signs any pursue decision on a tentpole or competitive-firewall pitch.
- **Expected outcome.** RFP-to-triage-note time drops from 60 to 90 minutes per RFP to 5 to 10 minutes of review. At two to six RFPs per week, that is 3 to 9 hours back across the Pitch Leads.
- **Why Co-Pilot now, not Brain yet.** Triage runs entirely on the pasted document plus the agency's standard triage-note format in the prompt. No pitch corpus required. When Brain ships, the Co-Pilot will also recall how the agency triaged similar prospects over the last 18 months. That cross-session memory is Phase 2.

---

**Workflow 2: Chemistry-Meeting Prep Brief**

- **Trigger.** A chemistry meeting is on the Pitch Lead's Thursday calendar. On Wednesday afternoon the Pitch Lead asks for a prep brief.
- **What the Co-Pilot does.** Pulls the prospect record from the CRM, reads recent email threads, summarises the stated business challenge, and proposes a likely buying committee, three opening questions, and category context. Returns a one-page brief.
- **HITL gate.** The Researcher verifies every named person, every campaign reference, and every agency-of-record claim against a real source. The Pitch Lead reads the brief, adds the strategic angle the Co-Pilot deliberately does not author, and walks into the room.
- **Expected outcome.** Chemistry-meeting prep moves from a 45-minute Wednesday-night job to a 15-minute Wednesday-afternoon verification. The Researcher's time shifts from raw retrieval to the harder synthesis.
- **Why Co-Pilot now, not Brain yet.** The brief runs on the CRM record, recent emails, and public context the Pitch Lead pastes in. It does not yet draw on the agency's library of prior briefs. In Phase 2, Brain will surface "the last three times the agency met a CMO at a challenger fintech, here is what the conversation moved towards."

---

**Workflow 3: Credentials Slide Assembly**

- **Trigger.** A credentials response is due Friday. The Pitch Lead has selected three case studies from the archive and pastes their content into the chat.
- **What the Co-Pilot does.** Assembles a one-page credentials slide per case study in the agency's standard format (challenge, idea, execution, result), in the Pitch Lead's voice, surfacing the results that match the brief's scoring weights.
- **HITL gate.** The Pitch Lead checks every quantified result against the source case study (the single biggest hallucination risk in New Business work). The Pitch Lead verifies any awards claim against the actual awards database. The ECD reviews creative-language framing if the case study is in the ECD's portfolio.
- **Expected outcome.** Credentials assembly drops from 2 hours per response to 25 minutes. At three to five responses per week, that is 5 to 9 hours back per Pitch Lead.
- **Why Co-Pilot now, not Brain yet.** The Sub Agent works from case studies the Pitch Lead has explicitly selected. It does not retrieve from the full archive on its own. When Brain ships, the Co-Pilot will retrieve and rank case studies from the indexed archive automatically.

---

**Workflow 4: CRM Hygiene After Chemistry Meeting**

- **Trigger.** The Pitch Lead walks out of a chemistry meeting at 11:30 AM. In the lift, the Pitch Lead dictates the highlights to the Co-Pilot.
- **What the Co-Pilot does.** Parses the dictation into the agency's standard contact-note format: who attended, what was discussed, decision-committee inference, follow-up commitments, pitch-stage update. Proposes a stage move if warranted.
- **HITL gate.** The Pitch Lead reviews and saves to the CRM. Week one, manual paste. Week two onward, scoped write-back with review on each save.
- **Expected outcome.** CRM completeness goes up because friction collapsed from 12 minutes per note to 60 seconds of review. Pitch-stage updates land within the hour. The New Business Director's pipeline view stops being a fiction.
- **Why Co-Pilot now, not Brain yet.** The Sub Agent works on the dictation plus the CRM record. It does not yet draw on the agency's 18-month history to detect patterns. In Phase 2, Brain will surface "your last three chemistry meetings with similar prospects all stalled at the same procurement step."

---

**Workflow 5: Follow-Up Email Drafting**

- **Trigger.** After a chemistry meeting, a warm-intro request, or a procurement-contact reply, the Pitch Lead asks for the draft.
- **What the Co-Pilot does.** Reads the recent thread, takes the Pitch Lead's dictated intent ("thank them, confirm credentials deck by Tuesday, propose a 30-minute follow-up the week after"), drafts in the Pitch Lead's voice.
- **HITL gate.** The Pitch Lead reviews and sends. The Co-Pilot does not have send authority. Any commitment about timelines, scope, or commercial terms gets escalated to the New Business Director before sending.
- **Expected outcome.** Email-drafting time drops from 8 to 15 minutes per response to 90 seconds of review. At 15 to 30 prospect-facing emails per Pitch Lead per week, that is 2 to 7 hours back. Voice consistency also improves because the Co-Pilot does not get tired by 6 PM Thursday.
- **Why Co-Pilot now, not Brain yet.** The drafter works on the recent thread plus dictated intent. It does not yet draw on the dept's library of past prospect emails to learn the agency's house voice. The voice-library compounding is Phase 2.

---

**Workflow 6: Weekly Pipeline Summary for the New Business Director**

- **Trigger.** Friday afternoon, the New Business Director asks for a pipeline summary across active opportunities.
- **What the Co-Pilot does.** Pulls the pitch-stage view from the CRM, summarises which pitches are slipping, which are at chemistry-meeting stage, which are awaiting RFP, and which have stalled past expected stage-duration. Surfaces three to five pitches needing attention next week.
- **HITL gate.** The New Business Director reads and decides. No outbound action. Any conflict-firewall flag is escalated to the conflict-review board.
- **Expected outcome.** Friday-afternoon pipeline-review prep that used to take 45 minutes of CRM grinding takes 10 minutes of reading. Monday-morning stand-up runs against a sharper view.
- **Why Co-Pilot now, not Brain yet.** The summariser works on the live CRM record. It does not yet predict win likelihood from historical pitch outcomes, because that needs the attributed-outcomes corpus Brain builds. Win-likelihood scoring is Phase 2 going on Phase 3.

---

**Workflow 7: Prospect Research Brief**

- **Trigger.** The Researcher prepares a deep-dive brief ahead of a Monday chemistry meeting.
- **What the Co-Pilot does.** The Chemistry-Meeting Prep Sub Agent runs in extended mode: takes the prospect's public-source context the Researcher pasted in (recent campaigns, leadership team, agency-of-record history, earnings tone, ASA or FTC complaints), synthesises against category understanding, surfaces three "what the agency could open with" angles. Strategic angle is not authored.
- **HITL gate.** The Researcher verifies every named person, named campaign, agency-of-record claim, and quantified result against a real source. The Researcher synthesises the harder layer (the prospect's politics, the real buyer, what competitors have done that the prospect has not acknowledged) that the Sub Agent cannot reach.
- **Expected outcome.** Raw retrieval drops from 6 hours per brief to 90 minutes of verification. The 4 hours saved go into synthesis. The Researcher graduates from a Google-pulling-and-tidying role into a strategic analyst, which is the Researcher-evolution conversation in the dept-view Rollout lesson.
- **Why Co-Pilot now, not Brain yet.** The brief runs on what the Researcher pastes in plus the CRM record. It does not yet retrieve from a library of prior briefs on similar prospects and does not maintain a per-prospect dossier that updates as new public context arrives. Persistent prospect dossiers are Phase 2.

---

**Choosing Your First 3**

Five to seven workflows is the long-term Phase 1 library. The pilot Pitch Lead and the cohort 1 pioneers will not run all of them in week one. Pick three to start, deliberately spread across three categories.

- **One weekly visible win: Workflow 5 (Follow-Up Email Drafting).** This is the workflow the Pitch Lead runs 15 to 30 times a week. It is the workflow where the Co-Pilot proves it can hold the agency's voice without the Pitch Lead having to rewrite the draft. It is the workflow where the time saved is immediate and obvious, which builds Pitch Lead trust and opens the conversation about Sub Agents that act more autonomously in Phase 2. Visible wins are the cultural on-ramp.
- **One compounding-data workflow: Workflow 4 (CRM Hygiene After Chemistry Meeting).** This is the workflow that fixes the universal weak spot in every New Business team: CRM completeness. Every chemistry-meeting note that lands in the CRM correctly is a row in the dataset Brain will index in Phase 2 to detect patterns ("this prospect category always stalls at the procurement step"). Skip this workflow in Phase 1 and Brain has nothing to compound on in Phase 2. Compounding workflows are the Phase-2 foundation.
- **One strategic-justifier workflow: Workflow 1 (Inbound RFP Triage).** This is the workflow the New Business Director will cite when the CFO asks "is the Co-Pilot worth what we are paying for it." The triage-time-saved number is the easiest ROI sentence to construct: "we saved 3 to 9 hours per week per Pitch Lead on RFP triage, freed that time for the strategic angle, and the win rate held."

Add workflows 2 (Chemistry-Meeting Prep) and 3 (Credentials Assembly) in cohort 2, once the pilot Pitch Lead has lived with the first three and the CRM data quality has come up. Add workflows 6 (Pipeline Summary) and 7 (Prospect Research) in cohort 3, once the New Business Director and the Researcher are inside the rollout and ready to adopt.

---

**What This Means For You**

- **For the Managing Director / New Business Lead**: the seven workflows together compress 14 to 28 hours per Pitch Lead per week on the production layer. That is the room the Pitch Lead now has for the strategic angle, the ECD partnership, and chemistry-meeting prep. Win-rate proves the trade.
- **For the New Business Director**: workflow 6 (Pipeline Summary) is yours from cohort 3. Until then, defend the workflow-prioritisation discipline: three in pilot, two more in cohort 2, two more in cohort 3.
- **For the Pitch Lead**: workflows 1, 4, and 5 are your weekly bread-and-butter. Workflows 2 and 3 are your pitch-crunch workflows. Workflow 7 you partner on with the Researcher. The pitch craft stays yours.
- **For the Researcher**: workflow 7 is your role-evolution workflow. The raw-retrieval hours go into the synthesis layer the Sub Agent cannot reach. The dept-view's Rollout Across the Team lesson is the longer treatment.
- **For Operations / IT**: pilot turns on workflows 1, 4, 5. Cohort 2 turns on 2 and 3 (case-study archive scoping needs to be solid, see the Permissions & Access Control lesson in the by-department view). Cohort 3 turns on 6 and 7.
- **For the Legal Lead**: every workflow has a named HITL gate. Workflows 1, 5, and 6 touch NDA-bound content. Workflow 7 touches GDPR-relevant personal data. Weekly audit-log review; any cross-pitch flag is escalated immediately.
- **For the Skeptical Pitch Veteran**: none of these seven author the pitch. They compress the production layer. Pick the one that drains you most (likely 1 or 5), try it for two weeks on a non-tentpole pitch, decide for yourself.

---

**Apply It**

This week, with the pilot Pitch Lead, pick the first three workflows from the Choosing Your First 3 frame above (Workflow 5 visible win, Workflow 4 compounding, Workflow 1 strategic justifier is the recommended default). Document the named HITL gate for each. Set a baseline measurement for time-spent on each workflow before the Co-Pilot ships. At end of pilot week two, compare against the baseline and walk the result through the dept-view's Pilot Example lesson's five-point success bar. That comparison is what greenlights cohort 1, and cohort 1 is what greenlights the rest of Phase 1.
