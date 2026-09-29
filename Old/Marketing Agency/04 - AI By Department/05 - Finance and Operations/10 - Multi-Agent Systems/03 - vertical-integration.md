**Overview**

The biggest architectural shift inside Finance & Operations in Phase 3 is vertical integration. Up to Phase 2 each Finance Sub Agent ran independently, called by the Finance Manager or scheduled on its own cron, drawing from the Finance Brain but not coordinating with the others in the dept. Phase 3 introduces a Finance & Operations orchestrator that sits above and runs the dept's high-leverage workflows end-to-end. Trigger fires, orchestrator reads the Finance Brain, calls Sub Agent A, takes its output, calls Sub Agent B, gates at a human approval point, calls Sub Agent C, writes back to Workamajig and NetSuite and Bill.com, logs every step. This lesson explains why vertical integration is the right pattern for Finance, how it differs from the horizontal Zaps the dept has been bolting on for years, and what it changes day-to-day.

---

**Vertical vs Horizontal Inside Finance & Operations**

Most pre-Phase-3 Finance automation is horizontal: a Zapier chain that watches one system and writes to another. A new SOW signed in DocuSign, a Zap opens the job code in Workamajig. A new invoice in NetSuite, a Zap pings the Billing Coordinator. Useful, cheap, brittle. Every chain knows about exactly two systems and one trigger.

Vertical integration is different in three ways:

- **The orchestrator owns a workflow, not a hop.** Job Cost to Bill owns the whole workflow: signed SOW > Finance Brain analyses against rate-card corpus and prior similar jobs > SOW-to-job-code Sub Agent creates the code > budget-split Sub Agent allocates lines > retainer-billing-schedule Sub Agent updates if needed > freelancer-PO Sub Agent drafts POs > Finance Manager approves > invoice-draft Sub Agent generates the kickoff invoice > AR-chase Sub Agent watches aging.
- **The orchestrator reads the Finance Brain at every step.** A horizontal Zap has no memory. The freelancer-PO draft is grounded in approved vendor terms and the rate-card version. The invoice draft is grounded in the client's billing-preference history. The WIP true-up is grounded in the job's prior percent-complete pattern.
- **The orchestrator enforces policy, segregation of duties, and HITL at the workflow level.** Policy lives at the workflow level, not buried in 22 separate Zaps no one can audit when the holdco asks.

Finance functions still running horizontal automation have hundreds of Zaps and no one knows what runs against what. The ones that move to vertical integration have two orchestrators, each auditable end-to-end.

---

**One Orchestrator per High-Leverage Finance Workflow**

The right unit is one Finance & Operations orchestrator per high-leverage workflow. Not one per Sub Agent, not one for the whole agency.

- **Whole-agency orchestrator is too coarse.** The Chief Agent routes across depts but does not own Finance workflows. A single orchestrator owning New Business pitch costing, Creative job-cost setup, Production vendor payment, and Account billing would collapse the segregation-of-duties boundaries.
- **Per-Sub-Agent orchestrator is too fine.** A Sub Agent is already a bounded worker. Wrapping each adds latency and a redundant control layer.
- **Per high-leverage Finance workflow is the right unit.** Two orchestrators. Job Cost to Bill owns the cash cycle from SOW to AR. Month-End Close owns the reporting cycle from WIP true-up to holdco pack. Each has a clear owner, a clear policy envelope, a clear audit trail.

Two is the right count. More than three and the segregation-of-duties story gets harder to defend.

---

**What the Job Cost to Bill Orchestrator Actually Does in a Day**

Take Job Cost to Bill as the worked example.

- **Trigger.** A signed SOW lands in DocuSign or Adobe Sign, tagged to a client and an Account Director.
- **Read the Finance Brain.** The orchestrator queries for the client's billing preferences (PO required, billing address, invoice cycle, currency, retention), the rate-card version in force, prior similar jobs (margin profile, freelancer mix, scope-creep history), and the holdco chart-of-accounts mapping.
- **Call the SOW-to-job-code Sub Agent.** Creates the job code in Workamajig with the right service line, client code, Account Director, Executive Producer. L2 under policy; non-standard service lines route to the Finance Manager.
- **Call the budget-split Sub Agent.** Allocates lines across creative, production, media, third-party, and contingency per the agency's standard split. L1 on first run for a new client; L2 thereafter.
- **Call the retainer-billing-schedule Sub Agent.** If this SOW is a retainer addendum, updates the recurring schedule. L1 because retainer changes hit revenue recognition.
- **Call the freelancer-PO Sub Agent.** Drafts POs grounded in approved vendor terms and the rate-card version. L2 under threshold; L1 above threshold or any vendor on the conflict-of-interest register.
- **Human approval gate.** The Finance Manager reviews and approves or returns with comments. Comments log back to the Brain.
- **Call the invoice-draft Sub Agent.** Generates the kickoff invoice per the client's terms. L1 above threshold; L2 below. Billing Coordinator approves and issues.
- **Call the AR-chase Sub Agent.** Watches AR aging. Drafts a chase note at 30 days against the client's tone of voice and the Account Director's preferred escalation cadence.
- **Write back and log.** Every entry posts with full provenance.

The Finance Manager's Friday afternoon used to be "key the job code, split the budget, draft three POs, draft a kickoff invoice, send a chase note." Under the orchestrator it becomes "review the morning package, approve exceptions, spend the freed-up hours on the disputed invoice with Client Y and the variance commentary the Finance Director needs Monday."

---

**Why Vertical Integration Beats the Alternatives**

Three alternatives get pitched and all underperform:

- **Buy a single vendor end-to-end product.** Some agency-PM vendors pitch their own "AI finance module" that runs the cycle inside their product. It only knows their product. The moment your workflow crosses Workamajig into NetSuite into Bill.com into the bank into the holdco workbook, the vendor-locked agent stops working.
- **Run more horizontal Zaps.** Scales linearly until it does not. Past 30 Zaps the segregation-of-duties story collapses and the holdco internal audit cannot be answered cleanly.
- **Custom-code each workflow in-house.** Some holdco shops write orchestration in Temporal or Airflow. Requires engineering headcount most agencies do not have, and tends to reinvent the audit pattern badly.

Vertical integration on the platform's orchestrator framework is the cheapest, safest, and most portable option for a Finance function without an embedded engineering team.

---

**What Vertical Integration Changes About How Finance & Operations Runs**

Four visible day-to-day shifts:

- **The Monday cash-cycle meeting changes.** Previously the Finance Manager pulled reports from four systems. The orchestrator produces the view automatically and the meeting becomes about the exceptions.
- **WIP leakage gets caught at SOW sign, not quarter-end.** The budget-split Sub Agent grounded in the rate-card corpus catches the SOW priced under the floor before the job opens.
- **Audit becomes a policy-review job.** The Studio Operations Lead reviews policies monthly, exceptions weekly, audit logs on demand. A holdco audit on "how this payment got from SOW to bank" takes minutes, not days.
- **Finance knowledge lives in the Brain and the orchestrator, not the Finance Manager's spreadsheet.** When a Finance Manager leaves, the dept does not lose three months of context on legacy rates or freelancer terms.

---

**What This Means For You**

- **For the Finance Director / CFO.** Vertical integration is the architecture that lets Finance & Operations compound. Horizontal Zaps add cost linearly, vendor-locked products add lock-in, custom code adds engineering headcount. A Finance & Operations orchestrator on top of existing Sub Agents adds leverage. Start with Job Cost to Bill.
- **For the Finance Manager.** Job Cost to Bill captures how the dept works at its best. Treat the workflow design as a serious exercise: trigger, steps, decision points, exception paths, rate-card grounding, segregation-of-duties gates. The orchestrator you ship is the workflow Finance & Operations runs from then on.
- **For the Studio Operations Lead.** Vertical integration is your friend on audit. The end-to-end audit trail is a single query, not a reconstruction across five systems. Write the policy template once, reuse across both orchestrators.
- **For the AI Champion.** Resist more horizontal Zaps. The right Phase 3 move is two orchestrators owning end-to-end workflows.
- **For the Job Cost Accountant, Billing Coordinator, AP or AR Clerk.** Notice which parts of your day compress (keying POs, chasing timesheets, stitching the holdco pack) and which parts elevate (the disputed invoice, the freelancer cost dispute, the variance commentary).

---

**Apply It**

Sketch one Finance workflow as a sequence: trigger, each step, which Sub Agent runs each, where the segregation-of-duties gate sits, what the policy envelope looks like, where exceptions route. If you can sketch Job Cost to Bill in 15 minutes on a whiteboard, it is ready for an orchestrator. If it takes more than an hour and three people still disagree on segregation of duties, tighten it manually first, then orchestrate.
