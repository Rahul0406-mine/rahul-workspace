**Overview**

Phase 3 inside Finance & Operations is the moment the Sub Agents your Finance Director, Finance Manager, Job Cost Accountant, and Billing Coordinator have been reviewing for 12 to 18 months stop running in isolation and start coordinating against the end-to-end workflows that keep the agency solvent. Job costing, WIP recognition, retainer billing, freelancer payment runs, AR chase, holdco reporting, margin protection at SOW sign - coordinated under an orchestrator owned by Finance & Operations, against the Finance Brain, under explicit policy bands, with humans at the gates that matter most for cash and audit. This lesson frames what changes, what has to be true first, and what shape the dept's Phase 3 footprint takes.

---

**What Phase 3 Looks Like Inside Finance & Operations**

The dept's Phase 3 is not a fresh AI rollout. It is the coordination layer above Sub Agents you already shipped in Phase 1 and Phase 2.

- **Finance & Operations orchestrators.** Two named orchestrators owned by the Finance Director: Job Cost to Bill (signed SOW through invoice and cash) and Month-End Close (WIP reconciliation through holdco pack). Each calls multiple Sub Agents against a whole workflow.
- **The Finance Brain underneath.** Holds the SOW history, the job-cost ledger, the rate-card corpus, the WIP and revenue-recognition rules, the holdco chart of accounts, the prior audit findings, and the retainer-renewal calendar. Every orchestrator step queries it before it acts.
- **Higher autonomy under policy.** Sub Agents that used to propose every entry for the Finance Manager to approve now run within explicit policy bands: post a freelancer payment under threshold, auto-issue a recurring retainer invoice on the schedule signed in the MSA, draft the month-end WIP entry for review. The Finance Director approves the policy, not every line.
- **Cross-dept feeds into the Chief Agent.** When the Managing Director asks an agency-level question (which retainers are most at risk, which jobs are over-margin), Finance & Operations contributes the cash, margin, and cost truth that anchors the answer.

What does not change: the Finance Brain is still the substrate, the holdco chart of accounts is still enforced at retrieval, segregation of duties between Job Cost Accountant and Billing Coordinator is still hard-coded, audit logs still cover every entry, and the Finance Director still signs off the close and the holdco pack.

---

**Why a New Surface, Not Just More Finance Sub Agents**

Bolting more Finance Sub Agents on top of Phase 2 stops working past a certain volume. A Finance Manager reviewing four Sub Agent drafts a day drowns past 12, and "review everything" becomes "rubber-stamp everything," which is exactly the failure mode the holdco internal auditor flags first.

Three pressures force the shift:

- **End-to-end finance workflows do not respect Sub Agent boundaries.** A signed SOW triggers job-code creation, budget split, retainer-billing schedule update, freelancer-PO drafting, and holdco revenue forecast update. In Phase 2 each Sub Agent runs that slice and the Finance Manager stitches. In Phase 3 the Job Cost to Bill orchestrator stitches.
- **Autonomy needs a policy boundary, not a per-action boundary.** If the freelancer-PO Sub Agent has been drafting against approved vendor terms for 18 months at a 99% approval rate, the right answer is "approve the policy, audit the outputs, escalate the exceptions." The orchestrator is where that policy lives.
- **Holdco audit needs workflow-level provenance.** When the internal auditor asks "show me how this invoice got from the signed SOW to the GL," the answer needs to be one workflow diagram, not a reconstruction across Workamajig, NetSuite, Bill.com, the bank, and Excel.

Without this surface, you get a Phase 2 Finance function with more Sub Agents and a Finance Director who is more tired, not more leveraged.

---

**Finance & Operations's Two Orchestrators**

Named here only; the orchestrator lessons go deep on each.

- **Job Cost to Bill.** Owned by the Finance Director with the Studio Operations Lead and Billing Coordinator. Coordinates SOW-to-job-code, budget-split, retainer-billing-schedule, freelancer-PO, time-and-expense check, invoice-draft, and AR-chase Sub Agents end-to-end. Runs against the Finance Brain plus the Account Brain for client billing preferences. Clearest cash-cycle ROI; usually first live.
- **Month-End Close.** Owned by the Finance Director with the Finance Manager. Coordinates WIP-true-up, revenue-recognition, freelancer-cost accrual, GL-post, intercompany-allocation, and holdco-pack-draft Sub Agents. Runs against the Finance Brain plus the Production Brain (for percent-complete signal) and the Talent Brain (for freelancer accrual). Shortens close from eight days to three.

You do not ship both at once. Wave 1 is Job Cost to Bill because every Finance team feels the cash-cycle pain weekly. Wave 2 is Month-End Close once the first orchestrator is stable through a full quarter.

---

**What Has To Be True Before Phase 3 Starts**

Phase 3 is not a paint job over Phase 2. Three things have to be true:

- **Phase 1's Co-Pilot has weekly active usage above 70% inside Finance & Operations.** If the Finance Manager, Billing Coordinator, and Job Cost Accountant are not already working with AI inside Workamajig, NetSuite, Bill.com, and the holdco workbook, an orchestrator running a multi-step close on their behalf will feel alien and get switched off.
- **The Finance Brain exists and is trustworthy.** The job-cost ledger, rate-card corpus, SOW history, revenue-recognition policy, and holdco chart of accounts all need to be indexed and grounded. A Job Cost to Bill orchestrator on a Finance Brain that hallucinates rate cards is worse than no orchestrator.
- **The Sub Agents have a track record.** Each Sub Agent in the chain should have been running under Phase 2 governance for at least three months at a measurable approval rate. Orchestrating four untested Sub Agents produces compound error, and at month-end that error shows up in the holdco pack the Finance Director's name is on.

Finance functions that respect these preconditions ship Phase 3 in months 18 to 24. The ones that compress end up with an orchestrator that breaks mid-close.

---

**What This Means For You**

- **For the Finance Director / CFO.** Phase 3 is when Finance & Operations stops being the bottleneck of the reporting cadence and starts being operating leverage. The eight-day month-end becomes three, the WIP leakage you absorbed quarterly gets caught at SOW sign, and the holdco pack arrives drafted. This is also where one bad orchestrator can mis-post revenue at quarter-end, so the policy envelope and segregation-of-duties gates are non-negotiable.
- **For the Finance Manager.** Your day shifts from per-entry approval to policy review, exception handling, and the human-judgement work the Sub Agents cannot do: the awkward client billing call, the SOW that needs a re-cut, the holdco question that needs context. Writing the policy band becomes part of your craft alongside the original month-end skill.
- **For the Job Cost Accountant and Billing Coordinator.** Job-code setup, PO drafting, retainer-invoice generation, AR-chase notes - all move under the orchestrator. The freed-up hours go to job-margin analysis, billing-dispute resolution, and the freelancer-cost reconciliation that used to slip to next month.
- **For the Studio Operations Lead.** You co-own Job Cost to Bill. The cost-truth on freelancer engagement, studio day rates, and the conflict-of-interest blocks that prevent a freelancer being PO'd against a client they cannot work with all flow through your orchestrator. Cross-dept resourcing decisions get cleaner.
- **For the AI Champion.** Two orchestrators is the right Finance footprint. Resist pressure to add a third before both are stable through a full holdco quarter. Keep the Finance Brain current; a stale rate-card corpus underneath a busy orchestrator gets noticed by the Finance Director in the first week.

---

**Apply It**

Before the orchestrators ship, write one sentence per orchestrator naming the Finance & Operations owner, the Brain it runs against, and the wave you would ship it in. If you can name owner and Brain for both, you are ready for the rest of this section. If you cannot, your Phase 2 Finance Brain is the gap that has to close before Phase 3 starts.
