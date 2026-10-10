**Overview**

The earlier lessons in this dept section built up the Phase 3 picture inside Finance & Operations: a new surface (the Multi-Agent System), a new architectural pattern (vertical integration through the Job Cost to Bill and Month-End Close orchestrators), and a new interface (single multi-agent prompting). This lesson zooms in on the relationship between Finance & Operations's orchestrators and the Sub Agents they call. The orchestrator is not a smarter Sub Agent; it is a different kind of artefact, and Finance functions that confuse the two ship Phase 3 badly. This lesson explains how the dept's orchestrators delegate to existing Sub Agents, what the contract looks like, what the Chief Agent adds on top, and how Finance & Operations's two orchestrators plug into the pattern.

---

**The Orchestrator Calls Existing Finance Sub Agents, Not New Ones**

The most important point about Finance & Operations's Phase 3 architecture is that the orchestrator does not bring new Sub Agents. It calls the ones the dept already shipped.

- **Phase 1 Finance Sub Agents.** The first 4 to 6 scoped Sub Agents that shipped alongside the Co-Pilot in Workamajig and NetSuite. High HITL, narrow scope, propose-only. Examples: invoice-draft, SOW-to-job-code, AR-chase note, expense-report-routing, bank-feed categorisation.
- **Phase 2 Finance Sub Agents.** The expanded set that reads from the Finance Brain. Plus new ones the Brain made possible: budget-split (needs the rate-card corpus), freelancer-PO (needs the vendor-terms register), WIP-true-up (needs the percent-complete signal from Production), revenue-recognition (needs ASC 606 policy in force), variance-commentary, holdco-pack-draft (needs the chart-of-accounts mapping).
- **Phase 3 orchestrators.** Job Cost to Bill and Month-End Close call exactly the Sub Agents listed above. They add coordination, not new workers.

This determines order of investment. You do not skip Phase 1 and Phase 2 to ship orchestrators. Skip the foundation and the orchestrator has nothing to coordinate.

---

**The Contract Between Orchestrator and Finance Sub Agent**

The orchestrator and the Sub Agent talk through a structured contract, not free text. Five parts:

- **Input.** A structured payload: workflow context, Finance Brain retrieval, scope (client, job, cycle, freelancer), rate-card version reference, policy envelope for this step.
- **Task scope.** The orchestrator tells the Sub Agent exactly what step it is running. The Sub Agent does not need to know the whole workflow. This keeps Sub Agents reusable. The invoice-draft Sub Agent runs the same way whether called from Job Cost to Bill at kickoff or from Month-End Close on a milestone billing.
- **Output.** A structured payload: what it did, what it proposes (if L1), what it wrote back (if L2), exceptions raised, what it learned. A freelancer-PO drafted against a non-standard term feeds the vendor-terms register; a disputed-invoice resolution feeds the client billing-preference history.
- **Provenance.** Every output carries a provenance block: which Finance Brain query grounded it, which rate-card version, which template, which human approved, when. The orchestrator stitches per-step provenance into the workflow audit trail.
- **Exception path.** If the Sub Agent cannot complete the step, it returns an exception with enough context to route to a human. A budget-split Sub Agent that hits the rate-card floor is doing its job correctly; the exception routes to the Finance Manager and Account Director for a re-cut.

The clean version lets you swap a Sub Agent implementation without touching the orchestrator. The messy version has the orchestrator parsing free-text responses, which fails the first holdco internal-controls review.

---

**The Chief Agent Sits Above the Finance & Operations Orchestrators**

A 25-person independent agency may run Phase 3 with just the two Finance orchestrators. A 200-person holdco shop or independent past 80 people needs the Chief Agent, and Finance & Operations is one of the depts feeding it.

- **One Chief Agent per agency.** Routes cross-dept asks and queries every dept Brain on behalf of authorised users.
- **What Finance & Operations contributes.** When the Managing Director asks "show me the three retainers most at risk this quarter, the campaigns most over-budget inside them, and the cash impact of losing each," the Chief Agent routes the cash and margin questions to the Finance Brain via the dept's orchestrator. Finance contributes the cost-truth that anchors the answer.
- **Cross-dept policy enforcement.** The Chief Agent inherits every dept's access boundary, including segregation of duties on Finance entries and client-confidentiality walls on financial data. The Toyota team's job-cost ledger remains invisible to the Honda team's queries.
- **The conductor of conductors.** Finance & Operations's orchestrators conduct their Sub Agents. The Chief Agent conducts the Finance & Operations orchestrator when work crosses depts: a pitch decision needing Finance margin analysis plus Strategy positioning, a Client Save needing the retainer-rebate cash impact modelled, a holdco review needing every dept Brain feeding one pack. The Chief Agent does not call Finance Sub Agents directly; it calls the Finance & Operations orchestrator.

The unit of Phase 3 is the system: Sub Agents, the dept's two orchestrators, the Chief Agent above, the Brain they read, the rate-card and policy versions they ground against, the segregation-of-duties envelope, and the audit boundary.

---

**How Finance & Operations's Two Orchestrators Plug Into the Pattern**

Each Phase 3 orchestrator is covered as its own dept-level lesson later. Here is how each plugs into the contract:

- **Job Cost to Bill Orchestrator.** Calls the SOW-to-job-code, budget-split, retainer-billing-schedule, freelancer-PO, time-and-expense-check, invoice-draft, and AR-chase Sub Agents. Reads the Finance Brain plus the Account Brain (for client billing preferences) plus the Talent Brain (for freelancer vendor terms). L1 on invoice issue above threshold, SOW-to-job-code first run for new clients, and any payment above threshold; L2 on recurring retainer issue, freelancer PO under threshold against approved vendor, and standard AR-chase; L3 on bank-feed categorisation. Owner: Finance Director.
- **Month-End Close Orchestrator.** Calls the WIP-true-up, revenue-recognition, freelancer-cost accrual, GL-post, intercompany-allocation, and holdco-pack-draft Sub Agents. Reads the Finance Brain plus the Production Brain (for percent-complete signal) plus the Talent Brain (for freelancer-cost accrual). L1 throughout because the close is audit-critical; the value is the eight-day close becoming three through orchestrated parallelism. Owner: Finance Director with Finance Manager as operator.

Each orchestrator follows the same shape: a workflow it owns end-to-end, a set of Sub Agents it calls, the Brains it reads from, a policy and segregation-of-duties envelope, an audit trail. The shape is reusable, which is why Month-End Close is 30 to 50 percent cheaper to ship than Job Cost to Bill.

---

**What Stays the Same and What Changes Across Phases**

The cross-phase view on one page:

- **The Finance Brain is the substrate.** Grows in Phase 2, refreshed across Phase 3, the layer every Sub Agent and orchestrator reads from.
- **Finance Sub Agents are the workers.** Exist in all three phases. What changes is autonomy level and the orchestration above.
- **The Co-Pilot is the Finance Manager's daily assistant.** Still ships inside Workamajig, NetSuite, Bill.com, and Excel for the holdco workbook. Phase 3 does not replace it.
- **The orchestrator is the Phase 3 addition.** Job Cost to Bill and Month-End Close. Two is the right Finance footprint.
- **The Chief Agent is the cross-dept conductor.** Pulls Finance & Operations in when the question needs cash, margin, or cost truth.
- **Policy envelopes, segregation-of-duties enforcement, and HITL gates make it shippable.** Without them, an audit-finding risk. With them, a compounding asset.

---

**What This Means For You**

- **For the Finance Director / CFO.** The Phase 3 footprint at a healthy mid-sized agency is: 2 dept orchestrators, 10 to 12 Sub Agents, 1 Finance Brain, feeding 1 Chief Agent above. The cultural question is whether Finance and Studio Ops are leading the design rather than IT bolting it on.
- **For the Finance Manager.** Job Cost to Bill owns one workflow. Get the Sub Agents ready before it ships: at L1 in Phase 2 with the Billing Coordinator's and Job Cost Accountant's confidence. The rate-card grounding is your control lever.
- **For the Studio Operations Lead.** Phase 3 audit is workflow-level. Per-orchestrator policy envelope, per-step HITL gate, per-cascade provenance. Verify segregation-of-duties enforcement on day one of any Chief Agent rollout and re-test quarterly.
- **For the AI Champion.** Keep the architecture clean: Sub Agents under orchestrators, orchestrators under the Chief Agent, Finance Brain underneath, policy and audit through every layer.
- **For the Job Cost Accountant, Billing Coordinator, AP or AR Clerk.** Your skill set evolves toward briefing the cascade, reviewing exceptions, and spending freed-up time on dispute resolution and margin protection.

---

**Apply It**

Sketch the Phase 3 footprint Finance & Operations would have when fully in place: the Brain, the Sub Agents, the two orchestrators, how the dept feeds the Chief Agent. Mark the parts already shipped, the parts mid-build, the orchestrators next. That sketch is your Phase 3 roadmap.
