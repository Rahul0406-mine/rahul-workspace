**Overview**

The fastest path to a credible rollout in Studio Operations is staged: OTS and Co-Pilots in Phase 1, the first custom Sub Agent in Phase 2. This lesson is the rollout playbook - specific scope, specific cadence, specific success bar.

Cultural reality: operations teams adopt AI quickly when the Sub Agent makes their day easier. The skeptic protocol is mostly about cross-dept trust - the Sub Agent must not surface false bottlenecks that drag other teams into noise.

---

**The Right First Sub Agent**

Most agencies find that the **workflow bottleneck sensing workflow** is the right Phase 2 starting point (Phase 1 is OTS-only: time tracking adoption, PM automations, Slack triage tools, calendar coordination via Reclaim / Clockwise). Three reasons:

1. **Highest visible impact, lowest cross-dept friction.**
2. - The Sub Agent reads PM state, time tracking, calendars, and Slack channels per project, surfacing slipping projects in Week 1 instead of Week 3. The Studio Manager validates before escalating to other teams; no false alarms hit producers or ADs un-vetted.
3. **Universal across the project portfolio.**
4. - Every active project produces the same signal types (planned vs actual hours, dependency state, comment cadence, approval state). The Sub Agent reads consistently across project types.
5. **Self-evident success bar.**
6. - Bottleneck detection lead time (vs eventual surfacing), false-positive rate, Studio Manager agreement rate, downstream project recovery success - all measurable from Day 1.

Runner-up first workflows: **the resource conflict detection workflow** (catching over-allocation before delivery slips) or **the project triage workflow** (prioritisation drafts when multiple fires hit at once).

---

**Pilot Scope**

- **One pod:** Studio Manager / Operations Director + Resource Manager + 2-3 Project Managers / Producers covering 15-25 active projects of mixed shape (cross-section of the portfolio).
- **One Sub Agent:** the workflow bottleneck sensing workflow only. Don't stack on top.
- **Two weeks** of active pilot, after one week of baseline measurement.
- **One owner:** named Head of Operations or Studio Manager who runs the pilot end-to-end. Not "the team" - one person.

---

**Day-by-Day Cadence**

**Week 0 (before pilot):**

1. **Day 1: Stakeholder kickoff.**
2. - Head of Operations + Studio Manager + Resource Manager + Producers + 1-2 Account Director representatives in a 60-min meeting.
   - Walk through scope, success bar, override protocol, the rule that the Sub Agent surfaces signal to operations; operations validates before escalating to other teams.
3. **Day 2-3: Baseline measurement starts.**
4. - Capture current bottleneck detection lead time (retrospective on 5-10 recent slipping projects), Studio Manager hours on status synthesis, false-alarm rate (currently zero because nothing is automated).
5. **Day 4-5: Sub Agent provisioned.**
6. - Integrated with PM system (Wrike / Asana / Monday / ClickUp), time tracking (Workamajig / FunctionFox / Harvest / Toggl), calendars (Google / Outlook), Slack channels per project.
   - Tested on 10-15 historical projects (closed, some slipped, some on-time) to confirm bottleneck signal patterns match Studio Manager's retrospective judgement.

**Week 1 (active pilot):**

1. **Daily.**
2. - Sub Agent runs daily, surfaces flagged projects to the Studio Manager. Studio Manager validates, dismisses false positives, escalates true ones via existing channels.
   - Slack channel for the pilot team to flag missing signals, false positives, schema gaps.
3. **End of day 3: 15-min check-in.**
4. - Where is the Sub Agent over-flagging (creating noise) or under-flagging (missing real drift)?
5. **End of week 1: 30-min retrospective.**
6. - False-positive rate, true-positive lead time, Studio Manager time on validation vs status synthesis.

**Week 2 (refine + decide):**

1. **Refine** the Sub Agent's signal logic or thresholds based on Week 1 patterns.
2. **Continue baseline measurement.**
3. **End of week 2: go/no-go decision** against the success bar.

---

**Success Bar**

The pilot passes if:

- **Bottleneck detection lead time improves by ≥7 days** vs prior retrospective baseline (e.g., catching at end of Week 1 instead of end of Week 2).
- **False-positive rate is ≤25%** by end of Week 2 (Sub Agent flags that the Studio Manager validates as real drift).
- **No cross-dept noise** from false alarms reaching producers or ADs unvalidated.
- **Studio Manager voluntarily says they'd keep using it** (single Yes/No at end of Week 2).

The pilot fails (and needs iteration before expansion) if:

- **False-positive rate stays >40%** at end of Week 2 (signal logic is too noisy).
- **Any false alarm reaches a producer or AD without operations validation** (process discipline failure - re-tighten the rule).
- **Studio Manager stops using it without prompting** (it's not actually saving time; investigate).

---

**Skeptic Protocol**

Skeptics in Studio Operations fall into three archetypes. Address each differently:

1. **The veteran Studio Manager ("I already know which projects are at risk; I don't need a Sub Agent to tell me").**
2. - This is partly right. The senior Studio Manager has pattern recognition that the Sub Agent will not match Day 1.
   - Show the side-by-side: what did the Sub Agent flag this week vs what did the Studio Manager flag? The agreements validate the Sub Agent; the disagreements (in either direction) reveal where the Sub Agent's logic needs tuning or where the Studio Manager's intuition missed signal.
   - Their judgement is the moat. The Sub Agent's job is to free their hours for systemic work, not replace the judgement.
3. **The risk-averse Head of Operations ("if the Sub Agent flags a project as at-risk and that flag gets seen by an AD or CD, it damages cross-dept trust").**
4. - Walk through the validation chain: Sub Agent surfaces to operations only; operations validates before any escalation. No raw Sub Agent output reaches other depts.
   - This is critical - violating it once will set the rollout back six months. Front-load the rule in kickoff.
5. **The Operations Coordinator worried about role security ("if AI surfaces the status, what's my job?").**
6. - Plainly: the role shifts from manual status assembly to validation, recovery planning, cross-dept coordination, and SOP improvement work. That is the work that grows into senior operations craft.
   - Year 1 day-shape on the pilot: morning is reviewing what the Sub Agent flagged against the actual project state (PM system, time tracking, recent comments) and confirming whether it's real drift or a false positive; midday is sitting with the Studio Manager to learn pattern reasoning (the craft reps); afternoon is recovery coordination work on validated drifts (chasing approvers, surfacing options to producers) - the operations craft that previously got squeezed by manual status assembly. The operations judgement reps arrive earlier.

---

**Override Path**

- **Any Studio Manager, Operations Director, or Head of Operations can override any Sub Agent output**, no questions asked.
- **Overrides and false-positive validations are logged** and reviewed weekly by the Head of Operations.
- **The kill switch:** if a Sub Agent flag reaches another dept (producer, AD, CD) without operations validation, or if the false-positive rate creates a cross-dept trust issue, the case is escalated, the Sub Agent's auto-actions are paused, and the issue is documented. Pause is a 10-minute call to the named pilot owner.

---

**Graduation Criteria**

The pilot graduates from "pilot" to "default" when:

- **4 consecutive weeks** of false-positive rate <25% and bottleneck detection lead time improvement >5 days.
- **No cross-dept trust incidents** in those 4 weeks.
- **Pilot team retention** (Studio Manager and Operations Coordinators actively using it voluntarily).
- **A second project portfolio cross-section can adopt** without Head of Operations hand-holding.

Once workflow bottleneck sensing is default, the next Sub Agent to add is typically **the resource conflict detection workflow** (over-allocation surfacing), then **the project triage workflow** (prioritisation drafts), then **the project kickoff coordination workflow** (Phase 3 readiness).

---

**What This Means For You**

- **If you're the rollout lead:** this playbook gives you the 2-week Phase 2 pilot calendar. Run Phase 1 OTS adoption in parallel (time tracking discipline, PM automations, Slack triage). The "operations validates before escalation" rule is the floor.
- **If you're a Studio Manager:** your Monday-morning shape changes. The Sub Agent does the status synthesis; you do the validation and recovery work. Time goes to the systemic fixes nobody else has time for.
- **If you're an Operations Coordinator in Year 1:** less time on manual status assembly and approval chasing. More time validating what the Sub Agent flagged, learning what the Studio Manager prioritises and why, and starting to run recovery coordination on validated drifts. The operations craft journey shortens; you're learning judgement from review reps earlier.
- **If you don't want to be on the pilot:** that's fine. Wait until the second portfolio cross-section adopts.

---

**Apply It**

Set the kickoff date. Tighten PM system hygiene and time tracking discipline before kickoff (data prep is the precondition). Have the "operations validates before any cross-dept escalation" conversation with the team before kickoff, not during it.
