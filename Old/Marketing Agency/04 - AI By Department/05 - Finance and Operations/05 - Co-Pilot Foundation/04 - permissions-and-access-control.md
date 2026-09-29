**Overview**

A Co-Pilot is an extension of the finance team member using it, never a separate identity with extra rights. If the controller cannot see a particular client's billing ledger, the Co-Pilot cannot see it. If the AP coordinator does not have access to payroll, neither the AP coordinator nor their Co-Pilot can read it. This single principle - access parity - is the foundation of every governance decision in this lesson. Get it right on day one and most confidentiality, internal-control, and statutory-audit risk in your AI rollout disappears. Finance & Operations has an extra wrinkle on top of access parity: the team holds the most sensitive surfaces in the agency (payroll, banking authority, client billing, vendor margin, holding-company consolidation feeds) and a single sloppy connector decision can leak personal-data, breach client contracts, or contaminate the audit trail. The governance bar here is the highest of any operational dept in this course.

---

**The Access Parity Principle**

The Co-Pilot inherits the user's permissions, exactly. Five practical consequences:

1. **Mirrored access rights.** Whatever the finance team member sees in their accounting platform, time-tracking system, project management tool, expense system, drive, or inbox, the Co-Pilot sees. Nothing more, nothing less. No "service account" with super-user firm-wide access. No "let it just read all client ledgers for now and we'll lock it down later."
2. **Role-scoped by default.** The AP coordinator's Co-Pilot sees vendor invoices and AP-related coding, not payroll and not the CEO's expense report. The billing lead's Co-Pilot sees AR and client ledgers, not payroll. The Financial Controller's Co-Pilot sees more, the CFO's sees more again - but each Co-Pilot's view is the same view as the human's. Role drives scope; scope drives Co-Pilot reach.
3. **Auditable as the human.** Every Co-Pilot action - every chase email drafted, every invoice narrative produced, every journal coding suggestion - shows up in audit logs under the finance team member's name. There is no "AI did it" loophole; the human is on the hook for what they post, and the controller's signature remains on every approved journal and invoice.
4. **Dynamic on role change.** If the team member's role changes (promoted from AP to controller, moved from billing to ops, departed), the Co-Pilot's access updates the same day from the same identity-management source. No drift. This matters specifically because finance roles touch the most sensitive surfaces and any drift between role-on-record and Co-Pilot-access is an internal-control finding.
5. **Read before write, always.** New connectors start read-only. Write access is turned on per workflow, per system, after the controller has watched the Co-Pilot draft for a week and confirmed the spot-checks pass. Write access never extends to journal posting, payment authorisation, payroll changes, or invoice send without explicit human approval. There is no rush.

---

**The Four Sensitive Surfaces in an Agency Finance & Ops Team**

These are the surfaces that require extra care on day one:

- **Payroll data.** Salary, bonus, commission, severance, equity, garnishments. This is the most personal-data-rich surface in the agency and the one with the strictest legal protection (GDPR Article 9 in the UK and EU, federal and state employment law in the US, Privacy Act in Australia). Payroll stays disconnected from the Co-Pilot in Phase 1. Period. If the team needs AI assistance on payroll reconciliation, that is a Phase 2 conversation with a much tighter governance overlay - it does not happen by accident in Phase 1 because the connector was simply not turned on.
- **Banking authority and payment release.** Bank feeds (read) are usually fine on a properly-scoped connector; banking authority (the ability to authorise a payment) is a hard no for any Co-Pilot in Phase 1. Most accounting platforms have a separation between "draft a payment run" and "approve and release a payment run" - the Co-Pilot can assist with the former under controller review, never the latter. Dual-control payment approval (two named humans) is preserved throughout.
- **Client master services agreements and rate cards.** Some clients (regulated industries, public-sector tenders, large enterprise contracts) include explicit contractual restrictions on how their data and rates can be processed, including by AI tools. The Co-Pilot connector to the contract repository should respect those clauses - typically by excluding the relevant client folders or by tagging them for human-only handling. Account management and legal should sign off on which clients are AI-eligible before the rollout begins.
- **Vendor margin and freelancer rate data.** Agencies make money on the spread between vendor cost (freelancer day rates, production house quotes, media buying margins) and client price. This data is among the most commercially sensitive surfaces in the firm - if it leaks (to a client, to a competitor, to a departing employee) the consequences are commercial, not regulatory, but they are severe. Co-Pilot access to vendor master data and margin reports should be limited to the controller, CFO, and named operations leads - not to AP coordinators or billing assistants whose role does not require it.

A fifth note: **shared inboxes** (\`accounts\@agency.com\`, \`ap\@agency.com\`) follow the same rule as in other industries - the Co-Pilot is connected through individual finance team member identities, never through a shared identity, so audit-log attribution is clean and role-scoping is preserved.

---

**Connector Configuration Checklist**

For each system you connect, IT/operations should confirm before go-live, with the Financial Controller co-signing:

- **OAuth scope is minimum-necessary.** Not "full read all accounting data," but "read this finance team member's currently-permitted GL accounts, project budgets, AP/AR ledgers, and their calendar and emails for the past 90 days."
- **Role-scoping is enforced at the platform level.** The Co-Pilot must not be able to read accounts or modules outside the finance team member's role permissions. Test this before go-live by attempting (with a staged test account) to read payroll data from an AP coordinator's Co-Pilot session - the attempt should fail.
- **Token refresh policy is set.** Tokens expire on a schedule, finance team members re-authenticate, dormant connections are revoked. Role-change events should trigger immediate re-scoping the same hour.
- **Audit log is flowing.** The Co-Pilot platform's admin console shows every action and is reviewed weekly (at minimum) by the controller - and the audit log must be retained for the same period as accounting records (often 7+ years for tax purposes, longer in some jurisdictions).
- **Retention is configured to your record-keeping policy.** How long does the Co-Pilot retain conversation history? It must be at least as long as the statutory record-keeping requirement for the financial data it touches, and no longer than is contractually permitted by the client whose data is in scope.
- **Data residency is confirmed.** For multi-jurisdiction agencies (and any holding-company-owned agency), the platform should be able to confirm data residency matches the regulatory requirement (UK and EU client data stays in UK/EU regions, US client data stays in US regions, AU client data stays in AU regions).
- **Off-boarding is automated.** When a finance team member leaves, rotates role, or is placed on leave, their Co-Pilot access is updated the same hour. For finance roles this is non-negotiable because the surfaces touched are high-stakes.
- **Payroll, banking authority, vendor margin (where role-inappropriate), and contractually-restricted client folders are NOT connected.** The controller and the CFO confirm these stay disconnected throughout Phase 1.

---

**Human-in-the-Loop on Sensitive Actions**

Some actions need an explicit human approval gate even when the Co-Pilot has write access:

- Posting any journal entry to the general ledger - the controller authors or approves; the Co-Pilot at most stages a draft for review.
- Releasing any payment from the bank or the accounting platform - dual-control human approval mandatory, no Co-Pilot involvement in the approval step.
- Sending any invoice to a client - the billing lead or controller reviews and sends; the Co-Pilot drafts the narrative only.
- Drafting any communication to a statutory auditor, tax authority, or regulator - human review mandatory, regardless of whether write access is on for the inbox.
- Drafting any internal email about an employee compensation matter, a redundancy, or a sensitive HR-finance topic - human review mandatory.
- Any change to a vendor master record (especially bank details for payment) - human review mandatory, separate from the person who originated the change request. This is a long-standing control against vendor-impersonation fraud and the Co-Pilot does not weaken it.

The principle: the Co-Pilot helps with the production layer of finance and ops work, but every posting, payment, invoice send, and regulator-facing communication goes through the same human judgement and internal-control process as if no AI were involved.

---

**What This Means For You**

- **For the CFO / Finance Director / Managing Director**: access parity plus role-scoping plus payroll-and-banking exclusion means you can confidently say "the Co-Pilot cannot post journals, cannot release payments, cannot see payroll, and cannot send invoices without human approval - it assists the team with the production layer only." That is the answer to the internal-controls question, the auditor question, and the GDPR-compliance question.
- **For Operations / IT**: this is mostly a job of getting role-scoping working at the platform level, getting the audit log to the controller weekly, and confirming payroll and banking authority stay disconnected. Most platforms support per-module and per-account scoping in the accounting platform; the agency-specific configuration is the role-mapping rule, which usually requires custom configuration in Phase 1.
- **For the Finance Team Member**: the Co-Pilot will not surprise you with payroll data, banking authority, or another team member's compensation. If it surfaces a project budget or a vendor invoice, that is from a scope your role permits. There is no shadow archive and no exposure to data your role does not cover.
- **For the Financial Controller / Internal Audit Lead**: every Co-Pilot action lands in the audit log under the finance team member's name, retained for the full statutory record-keeping period. Payroll stays disconnected. Banking authority stays disconnected. The Co-Pilot is positioned and configured as a production-layer assistant, not as a tool that posts, pays, or sends - which keeps the internal-control posture intact through statutory audit and acquirer-diligence review.

---

**Apply It**

Before the Co-Pilot goes live, IT and the Financial Controller should jointly run the connector configuration checklist (above) for each system being connected, with special attention to role-scoping and the disconnection of payroll, banking authority, vendor margin (where role-inappropriate), and contractually-restricted client folders. The output is a one-page "Co-Pilot Access Map" the CFO and Financial Controller co-sign. That sign-off is the gate to going live.
