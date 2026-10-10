**Overview**

The second visible change inside Finance & Operations in Phase 3 is the prompt itself. Up to Phase 2 a Finance Manager's prompt to AI was scoped: ask the Co-Pilot in Workamajig to draft this invoice, ask the Finance Brain to surface this WIP pattern, ask one Sub Agent to run one task. Phase 3 introduces single multi-agent prompting: the Finance Director, Finance Manager, or Studio Operations Lead writes one natural-language ask, the Job Cost to Bill or Month-End Close orchestrator decomposes it, calls the right Sub Agents in sequence or parallel, gates at the right approval points, and returns a coordinated result. One ask, cascading multi-workflow execution under policy. This lesson explains what it looks like inside Finance, why it is a Phase 3 capability, what the failure modes look like at month-end, and how to scope it so it is useful rather than an audit risk.

---

**What Single Multi-Agent Prompting Looks Like Inside Finance & Operations**

Compare prompts across the phases:

- **Phase 1 prompt (Co-Pilot).** "Draft a kickoff invoice for the Toyota Q3 SOW: 50% on signature, 40% on delivery, 10% on acceptance. PO required, billing address per the MSA." One task, one tool, one output.
- **Phase 2 prompt (Brain).** "Across our last 24 months, which client retainers have shown a margin profile below the agency floor for two consecutive quarters?" One question, one Brain query, one ranked answer.
- **Phase 3 prompt (single multi-agent).** "Prep the month-end close for May. Run WIP true-up across every open job, compute revenue recognition against the percent-complete signal from Production, accrue freelancer costs against the rate card, post the intercompany allocations to the holdco, draft the variance commentary against budget, and have the holdco pack ready for me Friday." One ask, cascading across the Month-End Close orchestrator, the Production Brain, the Talent Brain, and the holdco-pack-draft Sub Agent. The Finance Director reviews in a single queue Friday morning.

The Phase 3 prompt is what becomes possible when the orchestrator can decompose the ask, plan the steps, dispatch under policy, and return a coordinated result. The Finance Director writes the same sentence they would say to the Finance Manager in a Monday stand-up.

---

**Why This is a Phase 3 Capability for Finance & Operations**

The single multi-agent prompt only works once three things are in place:

- **The Finance Brain is production-grade.** The job-cost ledger, rate-card corpus, revenue-recognition policy, holdco chart of accounts, and client billing-preference register all need to be indexed and trustworthy.
- **The Sub Agents already work in isolation.** SOW-to-job-code, budget-split, freelancer-PO, invoice-draft, AR-chase, WIP-true-up, revenue-recognition, accrual-draft, holdco-pack-draft all need to be shipping at L1 or L2 with the Finance Manager's confidence. A conductor without an orchestra makes no music.
- **A policy envelope, segregation-of-duties enforcement, and HITL gates the dept has agreed.** Without explicit policy on which steps run under L2 and which need Finance Director approval, the cascade either stalls at every step or runs past a gate (a mis-posted journal at quarter-end).

Finance functions that try single multi-agent prompting before these three are in place produce theatrical demos that fall apart on the first real close.

---

**The Decomposition Layer Inside Finance & Operations**

How does one prompt become a Finance plan? The decomposition layer lives inside each Finance & Operations orchestrator.

- **Intent classification.** The orchestrator reads the prompt and identifies which workflow steps are in scope. "Prep the month-end close for May" maps to Month-End Close. "Run the Friday cash-cycle pack" maps to Job Cost to Bill's AR-chase and aging Sub Agents.
- **Scope resolution.** The orchestrator resolves what "the month-end" and "the top 10 retainers" mean by checking the user's identity, the calendar, and the account list. Identity from Entra ID, Okta, or Google Workspace governs which Brains the cascade is allowed to touch. A Job Cost Accountant on the Coke account cannot cascade across Pepsi's ledger.
- **Plan generation.** A step-by-step plan: which Sub Agent runs first, which feeds which, which steps are parallel, where the HITL gates sit.
- **Plan preview (high-stakes only).** For cascades touching the GL trial balance, the platform shows the plan before running. "I plan to run WIP true-up across 47 open jobs, post revenue recognition for each, accrue freelancer costs against the May rate card, post intercompany allocations, and draft the variance commentary. Approve to run?" Low-stakes cascades run without preview.
- **Dispatch.** The plan executes. Each step writes back with full provenance.

---

**Failure Modes and How the Platform Mitigates Them**

Single multi-agent prompting has three serious failure modes. Finance & Operations has zero tolerance at quarter-end.

- **Cascade overreach.** The orchestrator decomposes too aggressively and runs work the Finance Director did not intend. "Prep the month-end close" becomes "auto-issue 47 client invoices for May." Mitigation: explicit scope resolution against the close calendar and the user's role, plan preview on any cascade touching the GL or outbound communication, hard policy gates on invoice issue above threshold.
- **Cross-account leakage on client financial data.** The orchestrator queries an account's ledger the user should not see. The Finance Manager on Toyota accidentally pulls margin patterns from Honda. Mitigation: identity-and-account-scoped Brain access enforced at the retrieval layer, not the prompt layer.
- **Segregation-of-duties bypass.** The cascade runs through a gate that should have held two separate humans. A freelancer-PO Sub Agent's output reaches the bank instruction before the second approver signs off. Mitigation: hard-coded segregation-of-duties gates on every payment, every invoice issue above threshold, every GL post. Not policy-tunable, platform-enforced.

The platform's design choice is to make the safe path the easy path. The cascade defaults to narrow scope, asks for preview at the boundary, refuses to bypass segregation of duties, and respects client-confidentiality walls. The Studio Operations Lead can widen the envelope; they cannot remove the platform-enforced gates.

---

**Where Single Multi-Agent Prompting Pays Back**

The capability is most useful where the Finance team repeats the same multi-step prep against the same calendar cycle. Five patterns:

- **Weekly cash-cycle pack.** "Run the Friday cash-cycle pack on the top 10 retainers." Cascades AR aging, scope-creep cost signal, retainer-renewal calendar lookup, summary per account.
- **Month-end close.** "Prep the month-end close for May." Cascades WIP true-up, revenue recognition, freelancer-cost accrual, intercompany allocation, holdco-pack draft, variance commentary.
- **New SOW kickoff.** "Open the kickoff package for the Toyota Q3 SOW." Cascades SOW-to-job-code, budget-split, retainer-billing-schedule update, freelancer-PO drafting, kickoff-invoice draft.
- **Quarterly holdco pack.** "Prep the Q2 holdco pack." Cascades GL trial-balance reconciliation, intercompany-allocation roll-up, revenue-by-account analysis, gross-margin trend, WIP aging, freelancer-spend roll-up, draft commentary.
- **Vendor-payment-run prep.** "Prep the Thursday vendor payment run." Cascades approved-invoice aggregation, vendor-terms check, FX-rate lookup, draft payment instruction package for dual-control approval.

One natural-language ask, the cascade runs across multiple Sub Agents and the Brain, the Finance team reviews a single queue.

---

**What This Means For You**

- **For the Finance Director / CFO.** This is the capability that makes Phase 3 feel different to the floor. It also has the most failure-mode surface area and is the one a holdco internal auditor will probe hardest. Ship it only after the policy envelope is signed and Job Cost to Bill has run through a full quarter without incident.
- **For the Finance Manager.** The cascades the dept ships are the workflows you mentally rehearse on a Sunday night. Write the first cascade down step by step and treat the platform's plan preview as the contract. If the preview surprises you, the cascade is not ready.
- **For the Studio Operations Lead.** Single multi-agent prompting is where holdco audit, client confidentiality, segregation of duties, and a fast-moving cascade meet. The hard-coded gates and identity-scoped Brain access are non-negotiable.
- **For the AI Champion.** Your job is translation. When leadership asks for "an AI that runs the whole Finance dept," the answer is "single multi-agent prompting against the orchestrators we have built, scoped to workflows the dept has stable."
- **For the Job Cost Accountant, Billing Coordinator, AP or AR Clerk.** The natural-language prompt is the new interface. The skill that compounds is writing the prompt clearly: what workflow, what scope, what policy version to anchor to, what you want returned.

---

**Apply It**

Pick the one Monday-morning Finance workflow you currently rehearse on a Sunday night. Write the prompt as a single sentence: "Run \[Job Cost to Bill / Month-End Close], scoped to \[client / job / cycle], grounded in \[rate-card version / policy], gated at \[Finance Manager / Finance Director], returned as \[output]." If you can write that in one line and the platform's plan preview matches what you imagined, you have your first cascade. If the preview surprises you, sharpen the prompt or the workflow underneath.
