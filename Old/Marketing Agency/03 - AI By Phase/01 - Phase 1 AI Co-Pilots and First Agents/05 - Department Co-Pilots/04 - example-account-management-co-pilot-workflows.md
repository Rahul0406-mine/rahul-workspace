**Overview**

This lesson is the catalog of representative workflows the Account Management Co-Pilot runs in Phase 1. Each is a real day-to-day pattern the AE bench uses, runnable on top of the connectors that go live in the pilot (inbox, calendar, CRM, project management system), without requiring Phase 2's Brain corpus or RAG infrastructure. The point of laying these out is twofold: to give the rollout owner concrete material to demo in cohort training rather than hand-waving about "AI helps you work faster," and to make the trade-off between weekly-visible-win workflows (the ones that lift adoption) and compounding-data workflows (the ones that build the moat for Phase 2) explicit so the team can choose its first three with discipline.

For the architecture of the Co-Pilot itself and which 4-6 Sub Agents land inside it, see the companion lesson "Building Account Management Co-Pilot." For the deep-dive on the two-week pilot that tests three of these workflows live, see the Pilot Example lesson in the by-department view.

---

**Workflow 1: Long Client Thread Summary and Reply Draft**

**Trigger.** The AE opens a 23-email client thread with three people CC'd, two attachments, and a question buried in email 17. Deadline is "by end of week" and today is Wednesday.

**What the Co-Pilot does.** The Inbox Triage Sub Agent reads the thread, returns "the ask, the deadline, who needs to be looped in, what the client referenced from previous threads," and on request drafts a reply in the AE's voice that commits to a Friday turnaround.

**HITL gate.** Account Manager review before send. Account Director review if the thread touches commercial terms or an escalation. The Co-Pilot does not have inbox send authority.

**Expected outcome.** A 12-minute reading task drops to four minutes. The reply draft saves a further 5-8 minutes. Across an AE day with 6-10 long threads, this is 60-90 minutes compressed. Inbox triage drops 30% on the pilot success bar.

**Why Co-Pilot now, not Brain yet.** Runs entirely from the thread itself and the AE's voice in their sent folder. Needs no dept corpus and no cross-session memory.

---

**Workflow 2: Friday Weekly Status Report Drafting**

**Trigger.** Friday 2pm. The weekly status doc is due to the client by 5pm. The AE has a stack of project updates, an inbox folder of client emails, last week's status doc, and 90 minutes scheduled for what was supposed to be a 30-minute task.

**What the Co-Pilot does.** The Status Report Drafter pulls this week's project state from the project management system (Asana, Monday, Workamajig), this week's client email exchanges, last week's status doc, and drafts the new status report in the agency's standard template and the AE's voice. Pre-tags action items to owners with deadlines. Flags risks.

**HITL gate.** Account Manager review before send. Account Director review on any status touching commercial terms (scope-change cost recognition, retainer over-burn) or an active escalation. Group Account Director sign-off on at-risk accounts.

**Expected outcome.** Status report turn-around drops 40-60%. The 90-minute Friday task drops to 35-45 minutes. The AE spends the saved hour on judgement - which two metrics to lead with, which sensitivity to handle in person, which risk paragraph needs softer language.

**Why Co-Pilot now, not Brain yet.** Runs from this week's connectors and last week's doc. Does not need the multi-year archive the Brain will hold.

---

**Workflow 3: Contact Report Drafting from Meeting Notes**

**Trigger.** The AE comes out of a 45-minute client meeting. Notes are four dictated bullets. A contact report needs to be in the CRM tonight while the conversation is fresh.

**What the Co-Pilot does.** The Contact Report Drafter takes the AE's dictation (or a Granola / Otter / Read AI transcript) and drafts in the agency's standard structure: attendees, recap, decisions, action items, next steps, sentiment. Pre-tags decisions by stakeholder so attribution is visible.

**HITL gate.** Account Executive review before save to CRM, attribution verified against memory. Group Account Director review on any contact report recording a commercial decision (scope change agreed, renewal signalled, termination raised, escalation initiated).

**Expected outcome.** Time-to-first-draft drops from 30 minutes to 8. CRM contact-note completeness goes up because friction is lower - one of the pilot success bar metrics.

**Why Co-Pilot now, not Brain yet.** Runs from the meeting notes and the CRM template. Does not need the multi-year archive of contact reports for the same client.

---

**Workflow 4: Account History Brief Before a Client Meeting**

**Trigger.** The AE has a QBR with the marketing director at 3pm. It is 2:45. Last QBR was three months ago. There have been two scope changes, one delivery slip, one resolved escalation, and a renewal discussion floated in passing.

**What the Co-Pilot does.** The Account History Brief Sub Agent pulls the last 6 months of meetings, email thread highlights, deliverables shipped, scope changes opened and closed, action items still open, and decisions made. Returns a one-screen brief plus a "things to be ready for" section based on patterns in recent threads.

**HITL gate.** None required because the output is internal-only and informational.

**Expected outcome.** Meeting prep collapses from 45 minutes to 15 minutes. The AE arrives with a tighter handle on what the client cares about, not a thinner one.

**Why Co-Pilot now, not Brain yet.** The strongest "Co-Pilot today" example in the dept. Reads live connectors and returns a snapshot. The Brain in Phase 2 graduates the workflow with deeper memory ("this client historically raises renewal questions one quarter before they actually want to renegotiate"), but the Phase 1 version is already a meeting-prep multiplier.

---

**Workflow 5: Action Item Chase Across Open Items**

**Trigger.** Monday morning. The AE has 14 open action items across 7 accounts. Half are internal, half external. Three are overdue.

**What the Co-Pilot does.** The Action Item Chaser reads contact reports, status reports, and project management ticket states, identifies all open items with owners, flags overdue, and drafts the internal nudge to the producer and the external nudge to the client contact. Pre-segments by tier - top-tier accounts get a softer touch.

**HITL gate.** Account Manager review before any external send. Account Director review on any chase to a senior client contact (CMO, VP Marketing, the client-side decision-maker).

**Expected outcome.** Overdue items resolve 30-50% faster because the chase happens Monday morning rather than Thursday afternoon. The agency's "things that fell through the cracks" volume drops measurably.

**Why Co-Pilot now, not Brain yet.** Runs from the live state of contact reports, status reports, and project tickets. Current-state synthesis, not historical pattern.

---

**Workflow 6: Quiet Account Surfacing and Proactive Re-Engagement**

**Trigger.** Wednesday. The Group Account Director asks "any accounts gone quiet this fortnight?" The historical answer comes from gut feel and a CRM activity log scan, both of which miss the mid-tier accounts that quietly drift.

**What the Co-Pilot does.** The Quiet Account Surfacer flags accounts with no meaningful client touch in 14 days (excluding holiday weeks and accounts with a QBR in the next 7 days) and drafts a re-engagement note for each. Not a "checking in" note - a "thinking about your Q3 push, wanted to flag the trend we noticed in the category" note, in the AE's voice, with a specific reason for the outreach.

**HITL gate.** Account Director judgement on whether to send each one (quiet because on holiday vs cooling relationship are very different responses). Group Account Director review on any top-tier re-engagement note.

**Expected outcome.** Account-relationship sentiment holds or improves at the quarterly client conversation. Mid-tier renewal rate lifts 5-8 percentage points across a 12-month cycle because the agency catches drift earlier.

**Why Co-Pilot now, not Brain yet.** Runs from the CRM activity log and the calendar. Does not need the multi-year relationship-pattern memory the Brain will hold.

---

**Workflow 7: Pre-Renewal Account Health Snapshot**

**Trigger.** A retainer renewal is 60 days out. The Group Account Director needs to know where the account stands - what was delivered, what slipped, what the client is likely to push back on, what the renewal conversation should lead with.

**What the Co-Pilot does.** The Account History Brief Sub Agent extends into a renewal-specific format. Pulls the 12-month delivery record from the project management system, the 12-month scope-change record from the CRM, the 12-month client sentiment signal from contact reports, the 12-month retainer burn from the time-tracking system (Phase 1 is usually a manual paste), and returns a renewal-readiness brief: what to lead with, what to flag preemptively, what the likely pushback is.

**HITL gate.** Group Account Director and Head of Client Services co-review before the brief informs the renewal conversation. Any commercial number is verified against the source system before it leaves the AE's screen.

**Expected outcome.** Renewal preparation collapses from 4 hours to 60 minutes. Renewal win rate lifts measurably because the GAD walks in with a tighter handle on value delivered and likely objections. Retainer GP% holds or improves.

**Why Co-Pilot now, not Brain yet.** Runs from the agency's own systems. Does not need cross-client benchmarking or historical renewal-conversation transcripts (both Phase 2).

---

**Choosing Your First 3**

Of these seven, the question every rollout owner faces in week 1 is "which three do we turn on for the pilot?" The answer is not "all of them" and it is not "whichever the AE volunteers." It is a deliberate choice across three categories: one weekly visible win, one compounding-data workflow, one strategic justifier.

**The weekly visible win: Workflow 2, Friday Status Report Drafting.** Every AE feels this every Friday. The 90-minute task dropping to 35-45 minutes is the single most visible time-saver, the one demoed at cohort kickoff, the one veterans grudgingly admit works after week 2. This is what lifts cohort 2 and cohort 3.

**The compounding-data workflow: Workflow 3, Contact Report Drafting.** This is what quietly builds the agency's Phase 2 Brain. Every contact report drafted, reviewed, and saved to the CRM is a structured artifact that joins the corpus the Brain will train on in months 9-12. CRM contact-note completeness is on the pilot success bar specifically because this is what makes Phase 2 earnable.

**The strategic justifier: Workflow 7, Pre-Renewal Account Health Snapshot.** The Managing Director and CFO/Finance Director care about this. Retainer renewals are the dominant revenue line for most agency Account Management teams. A measurable lift in renewal win rate or GP% is the argument that justifies the Co-Pilot budget for Phase 2 expansion.

The other four workflows (inbox triage, account history brief, action item chase, quiet account surfacing) come on over weeks 3-10 as the cohorts roll out. By end of Phase 1, all six Sub Agents are live across 80%+ of the bench. For rollout pacing and cohort discipline, see the Rollout Across the Team lesson in the by-department view. For the four limitations these workflows operate inside (connector gaps, hallucinations, the human-in-the-loop ceiling, platform dependency), see the Limitations lesson in the by-department view.

---

**What This Means For You**

- **For the Managing Director.** The first three workflows are not chosen for AE convenience. They are chosen for adoption (the weekly win), Phase 2 readiness (the compounding-data workflow), and leadership justification (the strategic workflow). All three lift together.
- **For the Head of Client Services.** Workflows 6 and 7 (Quiet Account Surfacer, Pre-Renewal Snapshot) carry the biggest retention implications. Even before they roll out to the full bench, GADs should be running them on their portfolios.
- **For the Group Account Director.** Your role across all seven is the senior review gate: commercial-terms communications, escalations, top-tier chases, renewal briefs. Your sign-off is what makes the human-in-the-loop ceiling work.
- **For the Account Director.** Workflows 2, 3, and 4 (Status Report, Contact Report, Account History Brief) are your day-to-day. Expect 4-8 hours per week back inside the first month.
- **For the Account Manager.** Workflows 1, 2, 5 compress your week the most. The Monday morning chase routine is the one you will notice first.
- **For the Senior Producer / Studio Manager.** Workflow 5 protects you from Thursday-afternoon fire drills. Earlier surfacing means earlier resolution.
- **For Operations / IT.** Each workflow's HITL gate is a permission boundary you configure. Read-only on launch; scoped write per workflow per system once trust is built.

---

**Apply It**

Pick your first three workflows this week. The default recommendation is Workflows 2, 3, and 7 - the weekly visible win, the compounding-data workflow, and the strategic justifier. Confirm the Account Director piloting agrees, confirm the GAD reviewing agrees, confirm the connectors required are live and scoped to the pilot account portfolio. Schedule the cohort-1 demo session for week 3 around these three workflows. Workflows 1, 4, 5, and 6 land in cohorts 2 and 3 over weeks 5-10. By week 12 all six Sub Agents are live and the team has invented two or three workflows the trainer did not show - capture those in the quarterly retrospective; they become the seed for Phase 2.
