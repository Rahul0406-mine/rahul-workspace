**Overview**

Six representative workflows the Finance & Operations Co-Pilot runs on day 1 of Phase 1, each runnable today on per-message context plus live connectors (no Brain corpus, no Multi-Agent System orchestration). Each workflow is anchored by a trigger or strategic question, the Sub Agent the Co-Pilot calls, the named human-in-the-loop gate, the expected quantified outcome, and the "why Co-Pilot now, not Brain yet" rationale. After the six, the "Choosing Your First 3" section names the right pilot mix for week 1 of go-live and explains why. The Pilot Example lesson and the Rollout Across the Team lesson in the by-department view are the procedural companions to this one.

---

**Workflow 1: Monday Time-Entry Chase**

- **Trigger.** Monday 8:30am, the prior week's time-tracking export is ready and the controller wants under-loggers chased before the 10am cut-off.
- **What the Co-Pilot does.** The Time-Entry Chase Drafter reads the export from Harvest, Toggl, or Float, filters team members under the per-role expected hours (32 to 36 for billable roles, leave and internal-time codes excluded), and drafts an individual reminder in the agency's tone. Drafts land in the controller's queue with the gap and a one-line context note.
- **HITL gate.** The Financial Controller (or Billing Lead if delegated) reviews and sends. The Co-Pilot does not have send authority on day 1.
- **Expected outcome.** The 90-minute Monday chase ritual compresses to 15 minutes. Time-entry compliance at the 10am cut-off improves from 60-70% to 85%+ within four weeks.
- **Why Co-Pilot now, not Brain yet.** The workflow runs entirely from the live time-tracking export and the team roster. No cross-session memory needed; the agency's chase tone is one paragraph of system prompt.

---

**Workflow 2: Client Invoice Narrative Drafting**

- **Trigger.** End of billing cycle. The billing lead needs to issue 15 to 40 client invoices in two days, each with a line-item description matching the SOW and actual work performed.
- **What the Co-Pilot does.** The Invoice Narrative Drafter reads the active SOW, the time-tracking export filtered to that client's projects, and the agency's voice guide. It produces a one-paragraph description per client ("August retainer covering creative concepting across the brand refresh, two production rounds for the launch film, and media oversight for the Q3 campaign").
- **HITL gate.** The Billing Lead and Account Director jointly review the narrative against the SOW. The Financial Controller approves before the invoice is finalised and sent.
- **Expected outcome.** Per-invoice narrative drafting drops from 10-15 minutes to under 2. Billing-cycle compression of 1 to 3 days inside the first three months.
- **Why Co-Pilot now, not Brain yet.** The SOW and time export are pasted in per message; the voice guide fits in the system prompt. Brain in Phase 2 will make this faster (voice corpus-resident, prior-period invoices searchable), but the workflow ships clean today.

---

**Workflow 3: AP Coding Suggestion**

- **Trigger.** A vendor invoice lands in the AP inbox or a freelancer submits an expense. The AP coordinator needs to assign a GL code before the controller approves and posts.
- **What the Co-Pilot does.** The AP Coding Suggester reads the invoice, the vendor master, the current chart of accounts, and recent coding patterns (last 90 days of posted journals). It suggests a GL code with a one-line rationale ("Coded to 6210 - Freelance Production based on description 'editor day rate' and prior pattern for this vendor").
- **HITL gate.** The AP Coordinator reviews, accepts or overrides. The Financial Controller approves before the journal posts.
- **Expected outcome.** AP processing time per invoice drops from 4-6 minutes to under 2. The bottleneck moves from typing-and-coding to controller approval throughput, which is where the agency wants the controller's attention.
- **Why Co-Pilot now, not Brain yet.** The chart of accounts, vendor master, and recent posting history fit in per-message context or a scheduled CSV export. Controller spot-checks calibrate the Co-Pilot in week 1.

---

**Workflow 4: Project Margin Commentary for the Weekly Review**

- **Trigger.** Wednesday morning ahead of the weekly project-margin review with the Senior Producer, Account Director, and Group Account Director.
- **What the Co-Pilot does.** The Project Margin Commentary Drafter reads project budget-vs-actual position, the time-tracking export filtered to the project, the SOW, and project history. For each project at >80% of budget with <50% of scope delivered, it drafts a commentary naming variance driver candidates ("Budget consumption is running 30 percentage points ahead of scope completion. Likely drivers: the additional creative round added in week 3 and the talent ramp on the production phase. Controller verification needed on scope-change budget uplift.").
- **HITL gate.** The Senior Producer and Financial Controller review the commentary against actual project history. The controller verifies the variance drivers against the live project conversation - the Co-Pilot is reasoning from data, not from tacit team knowledge.
- **Expected outcome.** The 6am Wednesday prep becomes a 20-minute review. Project margin slippage caught one to two weeks earlier on average.
- **Why Co-Pilot now, not Brain yet.** The project data and SOW fit in per-message context. The human verification step catches the confidently-wrong commentary risk flagged in the Limitations lesson in the by-department view.

---

**Workflow 5: Scope-Change Email Thread Summarisation**

- **Trigger.** An Account Manager forwards the controller a 40-email thread between the Account Director and a client about a scope change. Finance needs to estimate cost and timeline impact before the next status meeting.
- **What the Co-Pilot does.** The Inbox Triage and Scope-Change Summariser reads the thread and produces a structured summary: original scope, proposed change, implied uplift candidates, and the open questions finance needs the Account Director to confirm before estimating.
- **HITL gate.** The Financial Controller and Account Director review the summary together before the estimate goes back to the client. The Account Director confirms tacit context the Co-Pilot cannot see (client tone, holding-company precedent on scope-change pricing).
- **Expected outcome.** The 30-to-60-minute "catch me up on this thread" call compresses to a 10-minute review. Scope-change estimates land faster and improve project margin discipline.
- **Why Co-Pilot now, not Brain yet.** The thread is read per message via the inbox connector. The agency's rate card and SOW template fit in per-message context. The Account Director's tacit knowledge is the continuity, not Brain.

---

**Workflow 6: Month-End Commentary Drafting for the Management Pack**

- **Trigger.** Day 5 of month-end close. The controller has period-locked numbers (revenue by client, gross margin, billable utilisation, retainer GP% by team) and needs a draft variance commentary for the CFO's management pack.
- **What the Co-Pilot does.** The Month-End Commentary Drafter reads the management-pack data feed (CSV export from the accounting platform plus utilisation export from time-tracking), the prior two months' commentary for voice continuity, and the standard pack format. It drafts a one-page commentary section by section: revenue variance with named clients driving up or down, gross margin variance with project-margin drivers, utilisation variance, retainer GP% movement, and a forward-look paragraph.
- **HITL gate.** The Financial Controller reviews and refines (the institutional knowledge the Co-Pilot does not have on the client conversation, talent ramp, pitch outcome). The CFO reviews before distribution. The pack does not go to the Managing Director or holding company without both reviews.
- **Expected outcome.** The Sunday-night marathon moves to a Friday-afternoon polish. Controller hours on the commentary drop from 4-6 hours to 60-90 minutes.
- **Why Co-Pilot now, not Brain yet.** The data feed and prior commentary are pasted in per message. Brain in Phase 2 will make voice continuity automatic and let the Co-Pilot draw on the full prior-year commentary set; the Phase 1 workflow ships clean today.

---

**Choosing Your First 3**

Week 1 of go-live is not "turn on all six". The dept gets the best signal and the cleanest controller spot-check outcome by piloting three. The right mix is one weekly visible win, one compounding-data workflow, and one strategic-justifier:

- **Weekly visible win: Monday Time-Entry Chase.** The workflow the whole agency feels in week 1. The compression from 90 minutes to 15 is something the CFO and Managing Director will notice without being told. It lands fast because the data is clean and the chase tone is well-understood. Pick this one because it builds organisational confidence in the Co-Pilot fast.
- **Compounding-data workflow: AP Coding Suggester.** The workflow that gets better every week. Each AP coding decision the controller approves or overrides becomes calibration. By week 4 the suggestion accuracy is materially higher than week 1, and that compounding is what builds the "I trust this surface" feeling in the AP coordinator and the controller. Pick this one because the trust curve is steepest here.
- **Strategic justifier: Project Margin Commentary.** The workflow the CFO and Managing Director see and the one that affects commercial outcomes (catching project margin slippage one to two weeks earlier on average). It also has the highest hallucination risk, so the controller-Senior-Producer review gate matters. Pick this one because it justifies the AI investment to the people who approve the budget for it.

The remaining three (Invoice Narrative, Scope-Change Summariser, Month-End Commentary) come in weeks 3 and 5 once the first three have hit the controller spot-check bar. The Rollout Across the Team lesson in the by-department view sequences which Sub Agents land with which cohort.

---

**What This Means For You**

- **For the CFO / Managing Director:** the six workflows together represent 4 to 8 hours per finance team member per week recovered, with payback inside the first billing cycle. None require Brain or the Multi-Agent System; all run on per-message context plus live connectors.
- **For the Financial Controller:** these workflows fill your week around the close. Day 1 of go-live, your Monday chase compresses, your AP review accelerates, your weekly project-margin prep moves from 6am-start to a 20-minute review. Your spot-check is the bar that gates each workflow's rollout.
- **For the Billing Lead and Senior Management Accountants:** the invoice narrative, scope-change summary, and month-end commentary are your wins. The Account Director and Account Manager become collaborators on the verification step.
- **For the AP Coordinator:** the AP Coding Suggester is your daily Co-Pilot from week 1. Spend the first month learning to override well; your override pattern is the calibration the controller relies on, and that fluency opens the next role on the career ladder.
- **For the Senior Producer and Account Director:** the project margin commentary and scope-change summary pull you in as the verifier. The Co-Pilot reasons from data; you verify against tacit project knowledge.
- **For Operations / IT:** confirm connector coverage and OAuth scope for each of these six before go-live week. The Permissions & Access Control checklist in the by-department view is the gate. Payroll, banking authority, vendor margin where role-inappropriate, and contractually-restricted client folders are out of scope for all of these workflows.
- **For the Skeptical Veteran Controller:** none of these workflows post a journal, release a payment, or send an invoice without your approval. The Co-Pilot drafts; you sign. If the bar is not met in week 1, the workflow goes back to the prompt-tuning queue, not into production.

---

**Apply It**

This week, name the three workflows the dept will pilot in week 1 of go-live (the recommendation: Monday Time-Entry Chase, AP Coding Suggester, Project Margin Commentary). Confirm the controller has time blocked for the spot-check review at the end of weeks 1, 2, and 4. Run the Pilot Example lesson in the by-department view as the procedural playbook. The remaining three workflows (Invoice Narrative, Scope-Change Summarisation, Month-End Commentary) land in cohort 2 of the rollout, gated by the controller's spot-check outcome on the first three.
