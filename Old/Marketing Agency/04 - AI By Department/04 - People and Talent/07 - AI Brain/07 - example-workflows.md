**Overview**

This lesson is the "what does the Brain actually do" answer for your dept. It walks through seven concrete workflows a People & Talent Brain enables - each one with the question the user asks, the data sources the Brain retrieves from, and the output. Some of these workflows are impossible without a Brain (no Co-Pilot can answer "which source channel produces senior creatives who stay past 24 months" because it requires cross-corpus pattern recognition); others are simply 10x faster than the manual version. Use this lesson to communicate the Brain's value to the dept, and to scope the queries the build needs to handle on day one.

---

**Workflow 1: Source Channel Retention Analysis**

- **Question pattern.** "Pull every senior creative hire we've made in 36 months and surface the patterns across the ones still here versus the ones who left in under 18 months. Break down by source channel (agency-source vs LinkedIn vs referral vs portfolio review vs Cannes / D\&AD pickup), by interview panel composition, by hiring manager, by comp band, and by onboarding-completion signal. Highlight what differentiates the stayers."
- **Data sources retrieved.** ATS records (source channel, pipeline timing, interview panel composition, offer details), HRIS (current tenure, role family, level, manager history), performance management (review history), exit interviews for the departed cohort, onboarding L\&D completion records.
- **Output.** A 6 - 10 page retention analysis with stay rate by channel, panel composition correlation, hiring-manager retention pattern, comp-band correlation, and onboarding signal correlation. The CPO and Head of Talent use it to redirect sourcing investment and rebalance the panel design. Saves 25 - 40 hours of senior People-ops analyst time on a question that previously required pulling exports from three systems and reconciling them by hand.
- **Why this works on a Brain and not a Co-Pilot.** Cross-corpus pattern recognition at this depth requires querying the full ATS-plus-HRIS-plus-exit corpus, not just what one HRBP happens to remember.

---

**Workflow 2: Freelancer Booking Recommendation**

- **Question pattern.** "We need a senior copywriter for a 4-week fintech campaign sprint. Surface our top freelancer candidates by category fit, recent re-booking pattern, current availability window, day rate vs our band, and CD-requester history. Flag any contractor agreement gaps."
- **Data sources retrieved.** Freelancer roster (profile, day rate, specialisations, availability, agreement status), past project bookings (CD requesters, project ratings), category-tagged past work, contractor agreement repository.
- **Output.** Ranked freelancer shortlist of 6 - 10 names with fit factors - "Priya has been re-booked five times in 24 months for fintech work, current day rate is at-band, available the requested window, three of our CDs have requested her by name, NDA current." The Head of Talent or producer uses this for the booking decision. Saves 2 - 4 hours per booking on a process that previously required cross-referencing a spreadsheet, three calendars, and the contracts drive.
- **Compounding value.** Every freelancer engagement that goes through this workflow updates the booking-pattern data, making the next booking recommendation sharper. Particularly valuable in agencies where 20 - 40% of creative output runs through freelancers and the institutional booking knowledge sits in one or two producers' heads.

---

**Workflow 3: Exit Interview Theme Synthesis**

- **Question pattern.** "Pull every exit interview from the last 12 months and surface the three or four themes that keep recurring. Break down by dept, tenure band, and regrettable / non-regrettable. Highlight any manager-specific patterns where 3+ direct reports have departed citing similar themes."
- **Data sources retrieved.** Exit interview transcripts and summaries, HRIS (dept, manager, tenure, regrettable flag), performance management (final review history for the departed cohort), engagement survey aggregated data for the departed cohort.
- **Output.** A structured theme report with the top recurring themes, dept and tenure breakdowns, and manager-flagged patterns. The CPO and senior HRBPs use it for the quarterly people review with the leadership team. Saves 15 - 25 hours of senior HRBP synthesis time per quarter on a process that previously involved manually re-reading transcripts and tagging by hand.
- **Why this is Brain-only.** Pattern recognition across qualitative transcripts at this scale is exactly what RAG does well, and exactly what no spreadsheet or BI tool surfaces.

---

**Workflow 4: Manager Effectiveness Synthesis**

- **Question pattern.** "Which managers in the agency run teams with consistently high engagement scores plus low regrettable attrition over the last 24 months, and which run teams where both signals are degrading? Cross-reference against tenure-of-direct-reports and the manager's own performance review history."
- **Data sources retrieved.** Engagement survey aggregated by manager, HRIS (manager-to-direct-report relationships current and historical, departure flags), performance management (manager's own reviews), 1:1 frequency and content where opt-in.
- **Output.** A ranked manager-effectiveness view for the CPO and the executive team, with the specific signals driving each ranking. Used in succession-planning conversations, calibration sessions, and to direct manager-development investment. The Brain ranks on data; the human conversation about why a manager is in a given position stays with the CPO.
- **Honesty notes.** This is a high-stakes output and the access tier on it is the tightest in the Brain (CPO and named senior HRBPs only). The Brain surfaces correlation patterns; causation conversations and any decisioning about individual managers happen in the room with the manager and their own manager, not via the Brain.

---

**Workflow 5: Offer-Loop Risk Surfacing**

- **Question pattern.** "Which open requisitions are at risk this week? Use time-in-stage versus the role-family's historical pattern, interview feedback completeness, candidate-engagement signals from coordinator notes, hiring-manager response time, and competing-offer signals."
- **Data sources retrieved.** ATS pipeline activity, candidate engagement signals from coordinator notes, hiring-manager calendar response patterns, historical patterns for comparable requisitions, external market signals (competitor hiring announcements in adjacent roles).
- **Output.** A ranked at-risk requisition list with the specific signal for each - "this Senior Producer requisition has been at offer stage 12 days, our historical average for this role family is 4 - 6, the candidate mentioned a competing offer last Friday, the hiring manager has not responded to the closing call request in 5 days." The Head of Talent uses this for the weekly pipeline review.
- **Why this is Brain-only.** It synthesises signals across ATS, calendar, and coordinator notes in a way no single dashboard surfaces.

---

**Workflow 6: Comp Decision Support**

- **Question pattern.** "We're putting an offer together for a Senior Designer in our London office. Surface the current band, the last three hires we made in this role family in London with their final offer details, comparable senior-designer hires across the agency and their retention outcomes, the candidate's signal from interview feedback, and any market signals from our comp benchmark feed in the last quarter."
- **Data sources retrieved.** Role-family ladders and comp bands (static), past offer records (ATS), retention outcomes (HRIS), interview feedback (ATS), comp benchmarking exports (Pave / Figures / Ravio).
- **Output.** A structured comp-decision brief with the band, the precedents, the market context, and the candidate-specific signal. The HRBP and hiring manager use it in the offer-construction conversation. Critical: this is decision-support, not decision-making. The Brain produces the evidence; the human signs the offer.
- **Compliance note.** In jurisdictions with automated-employment-decision-tool rules (NYC LL 144, Illinois AIVI, EU AI Act high-risk classification), the Brain's role as decision-support and not decision-maker has to be documented, the human's final-call status preserved in audit logs, and any candidate-facing notice obligations met. Counsel-led template language for the offer process covers this.

---

**Workflow 7: Pitch and Staffing Capacity Planning**

- **Question pattern.** "We're pitching three major new-business opportunities in the next 60 days. Pull current capacity by discipline (creative, strategy, account, production, motion, copy, design), planned hires in flight, freelancer availability, and any leave or risk-flagged employees in the affected teams. Surface where staffing the wins would stretch us and where it wouldn't."
- **Data sources retrieved.** HRIS (current headcount and allocation by dept), ATS (open requisitions and expected close dates), freelancer roster (availability windows), planned leave from HRIS, engagement and attrition risk signals for affected teams.
- **Output.** A capacity-readiness matrix by discipline with green / amber / red flags and named gaps. The CPO and COO use it in the new-business commit conversation with the leadership team. Saves 8 - 12 hours of People-ops analyst time per major pitch round on a question that previously required pulling exports from HRIS, the ATS, and the freelancer roster manually.
- **Why this is high-value.** Pitches won without honest staffing readiness cost the agency more than pitches declined. The Brain surfaces the truth before the commit.

---

**Choosing The Right Seven For Your Build**

These seven workflows are illustrative, not prescriptive. The Brain build should be scoped around the 5 - 10 highest-value workflows for your agency specifically. To pick:

- Run a structured interview with the CPO and senior HRBPs: "what are the five strategic questions you wish you could answer in minutes instead of hours?"
- Cross-reference against the data sources you actually have. Some workflows require exit interview transcripts the agency does not consistently capture yet - decide whether to invest in that capture or defer the workflow.
- Pick a mix: 2 - 3 "easy wins" the Brain delivers in week 1 (workflows 2, 5, 6 above), 2 - 3 "compound value" workflows that get more useful over months (workflows 1, 3), and 1 - 2 "strategic" workflows that justify the project to agency leadership (workflows 4, 7).

The build team trains the Brain on these specific workflows first - the retrieval, the prompt scaffolding, the answer format. New workflows are added in the second wave once the first set is stable.

---

**What This Means For You**

- **For the CPO / Head of People**: workflows 1 (source channel retention), 4 (manager effectiveness), and 7 (pitch capacity) are the ones that pay back at the leadership level. Workflow 3 (exit theme synthesis) is the one that builds the compounding retention moat that survives senior People-team departures. Greenlight the build with these in mind.
- **For HRBPs and Senior Recruiters**: workflows 2, 5, and 6 are the ones you and your teams will use daily. Your feedback on output quality is what shapes how the Brain scales to the rest of the dept.
- **For the Head of HR Operations / IT**: the workflows in this lesson are also the retrieval test bed. Every workflow on the list should be validated for retrieval quality and access-tier filtering before the Brain goes wide. The Workflow 4 access tier is the most sensitive in the dept.
- **For the Talent Team**: the Brain is not autonomous. Every output goes through your review before it touches a comp decision, an offer, a manager calibration, or any output the affected employee would see. The judgement about people stays human; the retrieval and synthesis layer is what speeds up. As Phase 2+ Sub Agents come online for narrower autonomous slices (automated requisition routing, draft offer-letter generation under counsel-approved templates, exit-interview theme tagging), the same review principle holds: the human still signs.

---

**Apply It**

Run the structured interview with the CPO and senior HRBPs this week: which 5 - 10 strategic questions would the Brain answering save the most time on, and which carry the highest stakes for accuracy and access control. Compare against the seven examples above. The output is the workflow shortlist that scopes the Brain's initial build - and for this dept, it is also the list employment counsel will review against the jurisdictional regulations covering automated processing of employee data.
