## Phase 2 Finance & Operations Agents

5 agents ship in this phase:

1. **Account Profitability Narrator** - rolls up every engagement, retainer, and out-of-scope hour against the client account, attributes the unbilled relationship investment most systems miss, and writes a narrative explaining which accounts earn their margin and which are subsidised.
2. **Retainer Invoice Generator (HITL · NL + Contract → Stripe)** - reads the signed retainer contract or a plain-language description of the deal, extracts the commercial terms, and configures the recurring schedule in Stripe. Each cycle it generates the invoice, applies any due uplift or proration, and routes a one-page summary for approval before issue.
3. **AR Collections Sequence Drafter** - watches the aged AR ledger and drafts the right collections message for each overdue invoice, calibrated to invoice age, payment history, the engagement behind it, and the agency's brand voice. Relationship-sensitive accounts route to the Account Director; Finance reviews, edits, approves.
4. **Vendor & Freelancer Payments** - ingests every freelancer and production-vendor invoice from email, PDF, or portal; extracts the line items; matches each to the right job and cost code; routes it to the commissioning approver; and schedules it into the payment run.
5. **Contract Review Agent** - reads every incoming MSA, SOW, retainer agreement, NDA, or client procurement paper; compares it clause by clause against the agency's negotiation playbook; flags every deviation by risk severity; drafts suggested redlines; and routes a one-page review summary to the approver.
