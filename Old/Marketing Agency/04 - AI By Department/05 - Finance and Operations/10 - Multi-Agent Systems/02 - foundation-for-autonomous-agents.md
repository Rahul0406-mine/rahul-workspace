**Overview**

Phase 3 introduces a new surface to Finance & Operations: the Multi-Agent System. The Sub Agents your Finance Manager, Job Cost Accountant, and Billing Coordinator have been reviewing in Phase 2 stop running alone and start coordinating under an orchestrator, against end-to-end finance workflows, with explicit policy and human-in-the-loop gates. This lesson sets the foundation: what an autonomous agent is at Finance scale, how it differs from the Co-Pilot in Workamajig you rolled out in Phase 1 and the Finance Brain you built in Phase 2, what "autonomous" means when retainer revenue and holdco audit are at stake, and why the right unit is the Finance & Operations orchestrator coordinating existing Sub Agents.

---

**The Three Surfaces Inside Finance & Operations**

You have already shipped two surfaces inside the dept. Phase 3 adds the third.

- **Co-Pilot (Phase 1).** Chat-driven assistant inside individual finance workflows. One SOW review, one freelancer PO, one AR chase email at a time. Reads on demand, drafts on demand, forgets between sessions. ChatGPT and Claude for the Finance Manager, inline AI inside Workamajig or NetSuite, Bill.com AI for AP, Excel Copilot for the holdco workbook.
- **Brain (Phase 2).** Department-level intelligence layer with persistent memory across the Finance & Operations corpus. Identity-aware, audit-logged, segregation-of-duties scoped. Holds SOW history, job-cost ledger, rate-card corpus, revenue-recognition policy, holdco chart of accounts, prior audit findings, retainer-renewal calendar, vendor-terms register.
- **Multi-Agent System (Phase 3).** Finance Sub Agents coordinated by an orchestrator into end-to-end workflows. The SOW-to-job-code Sub Agent feeds the budget-split Sub Agent, which feeds the retainer-billing-schedule Sub Agent, which feeds the AR-chase Sub Agent, all under one Job Cost to Bill orchestrator.

Sub Agents themselves are the cross-phase axis. They exist in all three phases. What graduates is autonomy level and orchestration. Phase 1 ships the first 4 to 6 Finance Sub Agents with heavy HITL. Phase 2 expands them so each reads from the Finance Brain. Phase 3 introduces the orchestrator: a coordinator that calls multiple existing Sub Agents in sequence against a full Finance workflow.

---

**What "Autonomous" Means Inside Finance & Operations**

Autonomy is a continuum, not a switch. Three levels and Finance & Operations uses all three:

- **L1 - Propose only.** The Sub Agent drafts, the Finance Manager or Finance Director approves before anything posts to the GL, sends to a client, or commits cash. Every invoice over threshold, every WIP entry, every holdco journal, every freelancer PO above threshold sits in a review queue.
- **L2 - Act within policy.** The Sub Agent acts inside an explicit policy envelope (approved vendor terms, signed retainer-billing schedule, rate-card-grounded freelancer PO under threshold) and only out-of-band cases come back. Used for recurring retainer invoice issue on the schedule signed in the MSA, freelancer PO post under threshold against an approved vendor, time-and-expense check against the rate card, AR chase notes at standard cadence.
- **L3 - Act and notify.** Sparingly used: bank-feed categorisation against the chart of accounts, expense-report routing to the right approver, reminder pings on overdue freelancer timesheets.

Most Finance & Operations Phase 3 work lives at L2 with hard L1 gates on anything that touches the GL trial balance, the holdco pack, a client invoice over threshold, or any intercompany entry. The shift from Phase 2 is not "the agent posts journals alone." It is "the Finance Director approves the policy once a month and the orchestrator runs the recurring entries against it daily."

---

**Why Finance & Operations Has Its Own Phase 3 Constraints**

Finance does not carry the brand-voice IP burden Creative carries, but it has its own non-negotiables:

- **Segregation of duties between authoring and approving.** Audit standards require the person who creates a payment cannot be the same person who approves it. The Job Cost to Bill orchestrator inherits this: the freelancer-PO Sub Agent drafts, the Finance Manager approves; the AR-chase Sub Agent sends a notice, the Finance Director approves any settlement offer. Hard-coded, not policy-tunable.
- **Holdco chart of accounts and revenue-recognition policy.** A holdco-owned agency carries the parent's chart and the parent's revenue-recognition policy (often ASC 606 percent-complete). A Sub Agent that creates a GL line outside the chart or recognises revenue against the wrong milestone is a quarter-end audit finding.
- **Client confidentiality on financial data.** SOW values, retainer rates, margin posture, and freelancer rate cards are highly confidential. A Sub Agent running inside the Coke account orchestrator cannot retrieve a SOW, rate card, or aged-invoice record from the Pepsi account. Enforced at retrieval, inherited by every orchestrator.
- **Bank-account and payment-authorisation walls.** Only named human signatories with dual-control on the bank can initiate a payment. The orchestrator drafts the run, routes for approval, logs the trail; the bank instruction is human-authorised.
- **Holdco audit scrutiny.** Every orchestrator step is logged with full provenance. The internal auditor's "show me the chain from this SOW to this payment" is answered in one workflow query.

The Finance functions that respect these constraints get to ship Phase 3 at all.

---

**What Phase 3 Looks Like in Practice**

A representative mid-sized agency ships two Finance & Operations orchestrators in Phase 3:

- **Job Cost to Bill Orchestrator.** Coordinates SOW-to-job-code, budget-split, retainer-billing-schedule, freelancer-PO, time-and-expense-check, invoice-draft, and AR-chase Sub Agents. L1 on invoice issue above threshold and SOW-to-job-code first run; L2 on recurring retainer issue and freelancer PO under threshold; L3 on bank-feed categorisation. Finance Director owns; Billing Coordinator and Job Cost Accountant operate.
- **Month-End Close Orchestrator.** Coordinates WIP-true-up, revenue-recognition, freelancer-cost accrual, GL-post, intercompany-allocation, and holdco-pack-draft Sub Agents. L1 throughout because the close is audit-critical; the value is the eight-day close becoming three through orchestrated parallelism. Finance Director owns; Finance Manager operates.

Each is covered as its own dept lesson later. The shape: Phase 3 inside Finance & Operations is two orchestrators on top of existing Sub Agents, against the two workflows that matter most.

---

**Where the Orchestrator Lives in the Finance Stack**

The orchestrator is not a new vendor purchase. It is a coordination layer that calls existing pieces:

- **The Finance Brain underneath.** The orchestrator reads it for memory and grounding before every step.
- **The Sub Agents above.** The orchestrator calls existing Phase 1 and Phase 2 Sub Agents. It composes, it does not replace.
- **The connector layer.** Workamajig or other agency PM, NetSuite or Sage Intacct or Xero, Bill.com or AP automation, the bank-feed integration, the holdco reporting workbook, Slack and email for routing. MCP-compliant where possible.
- **Identity, audit, segregation of duties.** Entra ID, Okta, or Google Workspace for identity; the LLM gateway for audit logging; the platform's role model for segregation-of-duties enforcement.
- **The runtime.** Claude's managed agents API, OpenAI's responses API, or self-hosted Temporal. Implementation detail.

A clean Phase 3 Finance architecture has two orchestrators, drawing from the Finance Brain, calling existing Sub Agents, logging to the same audit boundary the Brain uses. A messy one bypasses the segregation-of-duties layer and does not survive the first holdco audit.

---

**What This Means For You**

- **For the Finance Director / CFO.** Phase 3 is where Finance & Operations shows up in agency economics, not just in the Finance Manager's productivity. The eight-day month-end becomes three, WIP leakage gets caught at SOW sign, the holdco pack drafts itself. Plan one orchestrator in year one, not two.
- **For the Finance Manager.** The Job Cost to Bill orchestrator is your daily surface. The architecture is shared; the policy envelope, approval gates, and rate-card grounding rules are yours to define. Get the Job Cost Accountant and Billing Coordinator to both sign off. If they disagree, the orchestrator is not ready to run on a Friday afternoon.
- **For the Studio Operations Lead.** Phase 3 is mostly a policy and audit project. Every L2 loop needs a written policy envelope, a documented HITL gate, and a logged audit trail. Build the policy template once, version it, reuse across both orchestrators.
- **For the AI Champion.** The Finance Brain in Phase 2 was the foundation. Your Phase 3 job is to translate "let's ship Finance agents" into "let's ship Job Cost to Bill, prove the pattern, then ship Month-End Close." The first orchestrator is the template; the second is 30 to 50 percent cheaper.
- **For the Job Cost Accountant, Billing Coordinator, AP or AR Clerk.** Your day shifts from "key the PO, chase the timesheet, post the WIP entry" to "approve policy on Monday, review exceptions through the week, spend the freed-up hours on judgement work."

---

**Apply It**

Pick the one workflow that, if it ran orchestrator-driven against the Finance Brain, would move your year most. Almost always Job Cost to Bill. Write the workflow in plain English: trigger, steps, decision points, who approves what, where segregation of duties applies. That workflow is your first orchestrator. If you cannot name one, your Phase 2 Finance Brain is still where the leverage is.
