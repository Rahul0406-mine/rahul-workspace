**Overview**

This lesson walks through seven representative Strategy & Planning Co-Pilot workflows that can be run today, in Phase 1, without the Phase 2 AI Brain corpus or the Phase 3 Multi-Agent System above them. Each workflow runs from per-message context plus the live connectors the planner already has access to. Each is paired with the named human-in-the-loop gate, an expected outcome with quantification, and a "Why Co-Pilot now, not Brain yet" rationale. The lesson closes with "Choosing Your First 3."

The persona running these workflows is the Senior Strategist or Strategy Director, with the six first Sub Agents introduced in the Building Strategy & Planning Co-Pilot lesson. The rules from the Permissions & Access Control lesson in the by-department view apply throughout: access parity, account-scoped reads, active pitch folders disconnected, holdco competitive intelligence disconnected, PII research files disconnected.

---

**Workflow 1: Stakeholder Interview Transcript Synthesis**

- **Trigger.** The Senior Strategist has just finished a 60-minute stakeholder interview as part of a brand audit or pitch discovery sprint. The transcript is in Otter, Granola, or a Google Doc the Co-Pilot can read.
- **What the Co-Pilot does.** The Transcript Synthesis Sub Agent returns themes, tensions, surprise moments, verbatim quotes with timestamps, and one section flagged as "the interesting thing I heard but cannot place yet." It surfaces, it does not interpret.
- **HITL gate.** The Senior Strategist reads the original verbatims and edits the themed output. The Strategy Director reviews any output that will inform a brief or deck.
- **Expected outcome.** Time from raw transcript to themed summary drops from 90-120 minutes to 25-40 minutes. At 3-5 interviews per pitch and 8-12 pitches per quarter, the time recovered is 15-25 hours per quarter per Senior Strategist.
- **Why Co-Pilot now, not Brain yet.** The transcript is per-message context. The synthesis pattern is a generic instruction that does not need agency-specific memory. The Brain layer adds value later by pattern-matching tensions against earlier projects; the single-transcript synthesis works today.

---

**Workflow 2: Long Syndicated Report Page Pull**

- **Trigger.** The Senior Strategist is staffed on a beverage pitch and has just downloaded the latest 280-page Mintel category report. They need the four pages relevant to the segmentation cut they are building.
- **What the Co-Pilot does.** The Secondary Source Synthesis Sub Agent returns the relevant pages verbatim, with page numbers, plus a short summary of why those pages match the query. Statistics are pulled verbatim, never reinvented.
- **HITL gate.** The Senior Strategist opens the source PDF and verifies every statistic against the page citation before any number lands in a client deck.
- **Expected outcome.** Time from "I need the segmentation pages" to "verified stats in hand" drops from 45-90 minutes to 10-15 minutes. Across a pitch with 6-10 secondary sources, the recovery is 4-8 hours.
- **Why Co-Pilot now, not Brain yet.** The Co-Pilot reads the report from the drive folder in the moment. The Brain in Phase 2 will add value by surfacing earlier reports on the same category automatically; in Phase 1 the planner asks for them by name.

---

**Workflow 3: Strategic Brief Scaffold From Inbound RFP**

- **Trigger.** The Head of New Business has forwarded an inbound RFP. The Senior Strategist is assigned the strategic territory and needs a brief scaffold to share with the Account Director and Executive Creative Director by tomorrow morning.
- **What the Co-Pilot does.** The Brief Scaffolding Sub Agent reads the RFP, any existing brand-book extract, and the planner's kickoff notes. It returns a brief skeleton with empty slots for insight, proposition, audience definition, role for comms, tone, and mandatories.
- **HITL gate.** The Senior Strategist authors the insight, proposition, and audience definition by hand. The Strategy Director reviews the full brief before it goes to the Executive Creative Director.
- **Expected outcome.** Time from RFP receipt to first-draft scaffold drops from 4-6 hours to 60-90 minutes. The planner spends the recovered time on the proposition, where their value sits.
- **Why Co-Pilot now, not Brain yet.** The brief structure is the agency's house template the Co-Pilot reads from the drive. The insight is authored by the planner. The Brain in Phase 2 will suggest insight directions based on adjacent-category history; in Phase 1 the planner does that pattern-matching.

---

**Workflow 4: Pitch Archive Lookback For Repeat Category**

- **Trigger.** The agency has been invited to pitch a financial services brand. The Strategy Director wants a quick read on positioning territories used in adjacent financial services pitches over the last three years, so the new pitch does not re-tread tired ground.
- **What the Co-Pilot does.** The Pitch Archive Pull Sub Agent returns the five most recent decks in financial services or adjacent categories with deck name, date, client, positioning territory, and the page reference for the territory slide. It points; it does not paraphrase.
- **HITL gate.** The Strategy Director opens each surfaced deck and reads the territory in context. No claim about "what the agency has said before" lands in a new deck without the source slide reviewed.
- **Expected outcome.** Time from "what have we said in financial services lately" to "five recent territories with sources" drops from 60-90 minutes to 8-12 minutes. For pitch-heavy weeks this is several hours recovered.
- **Why Co-Pilot now, not Brain yet.** The pitch archive is a connected drive folder. The lookback is a structured search. The Brain in Phase 2 will index the entire archive and surface patterns across decades; in Phase 1 a five-deck recent-history pull is sufficient.

---

**Workflow 5: Post-Workshop Recap And Decision Log**

- **Trigger.** The Senior Strategist has just finished a 90-minute working session with the Account Director, Executive Creative Director, and Senior Producer on a live pitch. Three positioning territories were tabled, one was chosen. The planner has bullet notes.
- **What the Co-Pilot does.** The Workshop Recap Sub Agent drafts a recap with decisions, options rejected (with reasons), open questions, owners, and next steps in the agency's house format.
- **HITL gate.** The Senior Strategist reviews before save and before share. The Account Director reviews before forwarding to the client. The "options rejected and why" section is checked carefully so a rejected territory is not misrepresented.
- **Expected outcome.** Time from workshop end to recap shared drops from 45-60 minutes (next morning, detail faded) to 8-12 minutes (same afternoon, detail fresh). Across 4-8 workshops per planner per quarter, recovery is 5-10 hours plus a quality lift.
- **Why Co-Pilot now, not Brain yet.** The bullet notes are per-message context. The Brain in Phase 2 will link each recap to the project tracker and deck status automatically; in Phase 1 the planner saves it by hand.

---

**Workflow 6: Weekly Client Status Email Drafting**

- **Trigger.** It is Friday afternoon. The Senior Strategist owes weekly status updates to six client accounts, covering what shipped, what is in flight, and any decisions the client owes the agency.
- **What the Co-Pilot does.** The Status Comms Sub Agent reads the project tracker (Asana, Monday, or Workamajig) plus the inbox for each account and drafts six status emails in the agency's tone and the planner's voice. Each pulls actual status from the tracker, not from memory.
- **HITL gate.** The Senior Strategist reviews each email before sending. Any date, deliverable, or number is checked against the project tracker. The Account Director is cc on send.
- **Expected outcome.** Time from first email open to all six sent drops from 90-120 minutes to 25-35 minutes. Emails go out Friday instead of slipping to Monday. Across 50 weeks, recovery is 50-75 hours per Senior Strategist per year.
- **Why Co-Pilot now, not Brain yet.** Tracker and inbox are live connectors. The agency's status-email tone is a system-prompt instruction plus worked examples. The Brain in Phase 2 will remember each client's specific preferences (Brand X reads on her phone, prefers three bullets; Brand Y wants narrative); in Phase 1 the planner edits those in themselves.

---

**Workflow 7: Quarterly Category Brief For The Strategy Director**

- **Trigger.** The Strategy Director runs a quarterly category briefing for a cluster of accounts (for example, four CPG food brands) so planners across those accounts have a shared category POV.
- **What the Co-Pilot does.** The Secondary Source Synthesis Sub Agent plus the Pitch Archive Pull Sub Agent together read the last quarter's category reports (Kantar, Mintel, Nielsen, GWI exports), the pitch archive for the category, and tracked competitor activity. They return a draft structured by macro shifts, category-level audience movement, competitor activity, and a "questions planners should ask" prompt list.
- **HITL gate.** The Strategy Director authors the strategic POV section themselves. They verify every cited stat against the source. They challenge any framework attribution. The Head of Strategy reviews the briefing before it goes to the team.
- **Expected outcome.** Time from "I owe the category brief" to "draft ready for POV authoring" drops from 12-20 hours of solo research to 4-6 hours. Across four briefings per year, recovery is 30-50 hours per Strategy Director, and the briefings ship on time.
- **Why Co-Pilot now, not Brain yet.** Category reports and the pitch archive are in connected drive folders. The synthesis is a one-shot instruction with per-message context. The Brain in Phase 2 will maintain a running category POV the Strategy Director updates rather than reauthors; in Phase 1, quarterly reauthoring is still a measurable improvement.

---

**Choosing Your First 3**

In the cohort-1 kickoff (week 3 of Phase 1), the Strategy Operations lead picks three of the seven workflows above to roll out first. The recommended three:

- **Workflow 6 (Weekly Status Emails) - the weekly visible win.** Every Senior Strategist writes status emails every Friday. The time recovered is felt the same day, repeated 50 times a year. It converts the skeptical Senior Strategist into a daily user within two weeks and builds the trust that lets the next two land.
- **Workflow 1 (Transcript Synthesis) - the compounding-data workflow.** Every transcript synthesised in Phase 1 is a transcript the team will want indexed in the Phase 2 Brain. Build the discipline now (themed summaries saved, tensions surfaced, verbatims tagged) and the Phase 2 corpus has six months of well-structured transcripts to seed from. It is also where hallucination risk shows up first, building the verification muscle early.
- **Workflow 7 (Quarterly Category Brief) - the strategic justifier.** This is what gets the Strategy Director and Head of Strategy bought in. A category brief that ships on time with a sharper POV (because senior hours went to POV authoring, not source pulling) is the case study the Head of Strategy uses with the Managing Director when the Phase 2 Brain budget conversation happens.

The three cover the full ROI shape: weekly visible win, compounding-data foundation, senior-practitioner buy-in. Workflows 2 through 5 follow in cohort 2 and cohort 3. See the Rollout Across the Team lesson in the by-department view for cohort sequencing.

---

**What This Means For You**

- **For the Managing Director / Head of Strategy**: the seven workflows cover the Senior Strategist's daily and weekly time-sucks without touching the strategic recommendation. ROI is measurable inside the first quarter and visible in the quarterly category briefings.
- **For the Strategy Director**: Workflow 7 is your strategic justifier. Pick the four CPG accounts or financial services cluster you brief on quarterly. Recovered hours go into the POV slide.
- **For the Senior Strategist**: the three first workflows collapse production-layer time. Recovered hours go into the slow thinking that produces the insight.
- **For the Strategy Operations Lead**: roll out the three first in cohort 1, then add workflows 2 and 5 in cohort 2, then 3 and 4 in cohort 3. See the Rollout Across the Team lesson in the by-department view for the cohort calendar.
- **For the Junior Strategist or Planner**: you are not on these workflows in cohort 1. By cohort 3 you have the option, and the senior-authored output reviewed against the Co-Pilot first pass is one of the fastest craft-learning loops in the dept.
- **For IT / Studio Manager**: the connectors needed are project management (Asana, Monday, Workamajig), inbox, calendar, the active-deck drive folder, and the syndicated research drive folder. See the Permissions & Access Control lesson in the by-department view.
- **For the Skeptical Senior Planner**: none of these workflows authors a strategic recommendation. Each compresses typing or scrolling. The point of view stays where it has always been.

---

**Apply It**

Schedule the cohort-1 kickoff for the three first workflows next week. Pin this lesson and the Pilot Example lesson from the by-department view in the dept Slack channel. Identify the four CPG or financial services accounts the Strategy Director runs Workflow 7 on this quarter, and the three Senior Strategists who run Workflows 1 and 6. The first measurement window opens Friday of the kickoff week with the baseline status-email timing log.
