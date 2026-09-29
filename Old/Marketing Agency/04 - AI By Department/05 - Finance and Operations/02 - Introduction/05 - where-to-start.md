**Overview**

The fastest path to a credible rollout in Finance & Operations is staged: OTS first in Phase 1, then the first custom Sub Agent in Phase 2. This lesson is the rollout playbook for both - specific scope, specific cadence, specific success bar.

Cultural reality: finance teams adopt AI quickly when accuracy is verifiable and audit posture is clear. The skeptic protocol is about audit trail and reconciliation, not philosophy.

---

**The Right First Sub Agent**

Most agencies find that the **project profitability tracking workflow** is the right Phase 2 starting point (Phase 1 is OTS-only: AP automation via Bill.com, expense categorization via Expensify/Pleo/Ramp, bank rec rules in QuickBooks/Xero). Three reasons:

1. **Highest visible impact on margin.**
2. - A weekly profitability roll-up that surfaces margin erosion in Week 2 instead of post-close is the difference between a saved engagement and a written-off scope overrun.
   - Senior finance hours reclaimed for modelling, not assembly.
3. **The data is already structured.**
4. - Workamajig/FunctionFox/Harvest hours x rate cards x project budgets - the inputs are clean. The Sub Agent does the roll-up logic and the variance commentary the Controller would have written.
5. **Self-evident success bar.**
6. - Time-to-roll-up, variance commentary accuracy, Controller edit ratio - measurable from Day 1.
   - Margin erosion caught vs missed is a portfolio-level outcome metric.

Runner-up first workflows: **the utilization reporting workflow** (lower stakes, weekly cadence, high team-leader visibility) or **the T\&M invoice drafting workflow** (compresses dispatch time, low judgement risk).

---

**Pilot Scope**

- **One pod:** Controller + 1-2 Project Accountants + Operations Director covering 8-15 active projects of similar shape (retainer-heavy or T\&M-heavy, not both).
- **One Sub Agent:** the project profitability tracking workflow only. Don't stack on top.
- **Two weeks** of active pilot, after one week of baseline measurement.
- **One owner:** named Controller or Finance Director who runs the pilot end-to-end. Not "the team" - one person.

---

**Day-by-Day Cadence**

**Week 0 (before pilot):**

1. **Day 1: Stakeholder kickoff.**
2. - Controller + Project Accountants + Operations Director + Account Director representative (for client context) in a 60-min meeting.
   - Walk through scope, success bar, override protocol, audit log expectations, and the rule that no Sub Agent output is treated as authoritative without Controller sign-off.
3. **Day 2-3: Baseline measurement starts.**
4. - Capture current time-to-roll-up, time-to-variance-commentary, margin erosion catch rate (in retrospect, against prior 6 months).
   - Without baseline, you can't tell if the Sub Agent moved the metric.
5. **Day 4-5: Sub Agent provisioned.**
6. - Integrated with Workamajig/FunctionFox/Harvest, the GL (Xero/QuickBooks/NetSuite), and project budget store.
   - Tested on 5-10 historical projects (recent closed) to confirm roll-up math reconciles to manually produced reports.

**Week 1 (active pilot):**

1. **Daily / weekly.**
2. - Weekly roll-up runs Sunday night. Controller reviews Monday morning. Edits and overrides logged.
   - Slack/Teams channel for the pilot team to flag math discrepancies, missing project codes, or variance commentary that misses context.
3. **End of day 3: 15-min check-in.**
4. - Where is the Sub Agent missing nuance (e.g. one-off pass-through markup, contract amendment not yet booked, holiday hours that distort utilization)?
5. **End of week 1: 30-min retrospective.**
6. - Reconciliation accuracy, variance commentary quality, time saved.

**Week 2 (refine + decide):**

1. **Refine** the Sub Agent's logic, rate card inputs, or commentary prompts based on Week 1 overrides.
2. **Continue baseline measurement.**
3. **End of week 2: go/no-go decision** against the success bar.

---

**Success Bar**

The pilot passes if:

- **Time-to-roll-up drops by ≥60%** (e.g., 8 hours → 3 hours or less per cycle).
- **Roll-up math reconciles to the Controller's manual roll-up within ±0.5%** consistently.
- **Controller edit ratio on variance commentary is ≤30%** by end of Week 2.
- **Controller voluntarily says they'd keep using it** (single Yes/No at end of Week 2).

The pilot fails (and needs iteration before expansion) if:

- **Math reconciliation gaps exceed 1%** at any point in the pilot (precision is the floor).
- **Controller edit ratio on commentary stays >50%** at end of Week 2.
- **Controller stops using it without prompting** (it's not actually saving time; investigate).

---

**Skeptic Protocol**

Skeptics in Finance & Operations fall into three archetypes. Address each differently:

1. **The veteran Controller ("I've closed every month for 15 years; AI will quietly hallucinate a number into the variance commentary").**
2. - Walk through the reconciliation log. The Sub Agent reads the same source data the Controller would; the math is auditable line-by-line.
   - Their pattern recognition - knowing which projects always drift, which clients dispute pass-throughs - is craft. The Controller's overrides become the training signal that improves the Sub Agent.
3. **The risk-averse CFO ("what if we publish a profitability number that's wrong and a partner makes a distribution decision on it?").**
4. - Walk through the sign-off chain: no Sub Agent output is authoritative until the Controller signs. Audit trail captures every Sub Agent action and human edit with timestamp.
   - The chain is more complete than manual roll-up usually produces. The risk of a wrong number is lower with the Sub Agent + Controller review than with Controller-only manual roll-up.
5. **The Project Accountant worried about role security ("if the Sub Agent does the roll-up, what's my job?").**
6. - Plainly: the role shifts from data assembly to reconciliation, exception handling, and analytical support to project leads. That is the work that grows the career into a senior finance role.
   - Year 1 day-shape for a junior on the pilot: morning is reviewing the Sub Agent's roll-up against source timesheets and the GL, surfacing reconciliation gaps to the Controller, and chasing the project leads on anomalies. Afternoon is variance commentary editing - the analytical reps that previously got squeezed by spreadsheet assembly time.

---

**Override Path**

- **The Controller, Finance Director, or CFO can override any Sub Agent output**, no questions asked.
- **Overrides are logged** with timestamp, line item, and reason. Reviewed weekly by the Controller and Finance Director.
- **The kill switch:** if the Sub Agent produces a roll-up that reconciles incorrectly to source, or surfaces a variance commentary that misrepresents project status in a way that would mislead leadership, the case is escalated, the Sub Agent's auto-actions are paused, and the issue is documented in the audit log. Pause is a 10-minute call to the named pilot owner.

---

**Graduation Criteria**

The pilot graduates from "pilot" to "default" when:

- **4 consecutive weeks** of reconciliation precision within ±0.5%.
- **No misreported margin numbers** reaching leadership.
- **Pilot team retention** (Controller and Project Accountants actively using it voluntarily).
- **A second pod or client portfolio can adopt** without Finance Director hand-holding.

Once project profitability tracking is default, the next Sub Agent to add is typically **the utilization reporting workflow** (weekly cadence, team-leader visibility), then **the T\&M invoice drafting workflow** (dispatch compression), then **the capacity planning workflow** (Phase 3 readiness).

---

**What This Means For You**

- **If you're the rollout lead:** this playbook gives you the 2-week Phase 2 pilot calendar. Run Phase 1 OTS adoption in parallel - they don't conflict.
- **If you're a Controller:** the close shape changes. The Sub Agent does the roll-up; you review, sign, and partner with leadership on what the numbers mean.
- **If you're a junior accountant or AP/AR clerk in Year 1:** the OTS layer (Bill.com, Expensify, bank rec rules) reduces the highest-volume, lowest-judgement tasks first. Your day-shape shifts to exception handling, reconciliation, and analytical support to the Controller. The data-entry reps shrink; the analytical reps grow earlier in your career.
- **If you don't want to be on the pilot:** that's fine. Wait until the second pod adopts.

---

**Apply It**

Set the kickoff date. Run Phase 1 OTS adoption now (AP/expense/bank rec). Schedule the Phase 2 profitability pilot for after the OTS layer stabilises. Have the "Controller sign-off is the floor" conversation before kickoff, not during it.
