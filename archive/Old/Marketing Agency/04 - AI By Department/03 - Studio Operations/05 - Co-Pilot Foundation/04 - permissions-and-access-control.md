**Overview**

A Co-Pilot is an extension of the studio operator using it, never a separate identity with extra rights. If the producer cannot see a project ticket, the Co-Pilot cannot see it. If the resource manager is not staffed on a particular account, neither they nor their Co-Pilot can read that account's project folders. This single principle - access parity - is the foundation of every governance decision in this lesson. Get it right on day one and most compliance, IP-leakage, contractor-data, and client-trust risk in your AI rollout disappears. Studio Operations has an extra wrinkle on top of access parity: the dept routinely touches three categories of sensitive information that most other depts do not see together - client-confidential project content, freelancer-contractor data (rates, contracts, performance notes), and timesheet/utilisation data that is one step from finance. The governance bar deserves attention.

---

**The Access Parity Principle**

The Co-Pilot inherits the user's permissions, exactly. Five practical consequences:

1. **Mirrored access rights.** Whatever the operator sees in their project management tool, resourcing schedule, time tracker, drive, inbox, or freelancer roster, the Co-Pilot sees. Nothing more, nothing less. No "service account" with super-user studio-wide access. No "let it just read all project folders for now and we'll lock it down later."
2. **Role-scoped by default.** A junior coordinator's Co-Pilot sees their assigned projects; it does not see another producer's confidential client work, the Head of Studio's salary spreadsheet, or freelancer rates the coordinator was never authorised to view. The Co-Pilot's view of the world is the same view as the human's.
3. **Auditable as the human.** Every Co-Pilot action - every freelancer brief drafted, every status note logged, every chase email sent - shows up in audit logs under the operator's name. There is no "AI did it" loophole; the human is on the hook for what they ship, and the resourcing or staffing decision is theirs regardless of whether the Co-Pilot surfaced it.
4. **Dynamic on role change.** If the operator's role changes (promotion, account change, departure), the Co-Pilot's access updates the same day from the same identity-management source. No drift. This matters especially for the freelancer and contractor population around Studio Operations - their access should expire on contract end-date, not on someone's calendar reminder.
5. **Read before write, always.** New connectors start read-only. Write access is turned on per workflow, per system, after the Studio Director has watched the Co-Pilot draft for a week and confirmed the outputs match the agency's standards. There is no rush.

---

**The Four Sensitive Surfaces in Studio Operations**

These are the surfaces that require extra care on day one:

- **Freelancer and contractor data.** Studio Operations holds the freelancer roster, their rates, their availability, often performance notes from past projects, and the contracts that govern their engagement. This data has dual sensitivity - commercially sensitive to the agency (rates are negotiating leverage with future freelancers) and personally sensitive to the contractor (their pay, their performance feedback). The Co-Pilot must not be able to pull rate or performance information into contexts where it should not appear (a client-facing brief, a freelancer-to-freelancer comparison, an account team's status update). Connector access should be scoped per role - producers see what they need to brief and book, finance sees what they need to pay, the Head of Studio sees the full picture.
- **Client-confidential project content.** Most of what passes through Studio Operations is under client NDA - unreleased campaigns, pitch decks, project briefs, scope documents. Cross-client leakage (data from Client A surfacing in a Co-Pilot session for Client B) is a confidentiality breach that ends client relationships. Connector access must be scoped per project or per account, not "all of the agency's drive."
- **Timesheet and utilisation data.** Time-tracking data is one step from finance and one step from individual performance evaluation. A junior creative's billable utilisation is HR-sensitive; a project's burn rate is commercially sensitive. The Co-Pilot can read utilisation data for the operator's existing scope (a producer can see their projects' burn, a Head of Studio can see studio-wide) but should not surface individual-level utilisation in contexts where it becomes a performance-evaluation artefact without HR oversight.
- **Pitch and new-business resourcing.** Pitches are high-sensitivity (competitive, time-bound, often NDA on the prospect's brand strategy). When Studio Operations is asked "can we resource this pitch?", the request itself is confidential. New-business resourcing folders and pitch project tickets should have a stricter access list than general client folders, and the Co-Pilot inherits that stricter list automatically.

A fifth note: **shared inboxes and team accounts** (\`studio\@agency.com\`, \`traffic\@agency.com\`) follow the same rule as in other industries - the Co-Pilot is connected through individual operator identities, never through a shared identity, so audit-log attribution is clean.

---

**Connector Configuration Checklist**

For each system you connect, IT/operations should confirm before go-live:

- **OAuth scope is minimum-necessary.** Not "full read all of the project tool," but "read this operator's assigned project tickets, the studio-wide resourcing schedule at the level their role can already see, their calendar, and their emails for the past 90 days."
- **Token refresh policy is set.** Tokens expire on a schedule, operators re-authenticate, dormant connections are revoked. Role-change events (promotion, account change, departure) should trigger immediate re-scoping.
- **Audit log is flowing.** The Co-Pilot platform's admin console shows every action and is reviewed weekly (at minimum) by the Head of Studio or Studio Director.
- **Retention is configured to your agency's policy.** How long does the Co-Pilot retain conversation history? It should match (or be shorter than) your existing project management, time-tracking, and email retention rules - and freelancer-contractor data may carry its own contractual retention obligation worth checking with legal.
- **Data residency is confirmed.** For agencies with European or APAC clients, the platform should be able to confirm data stays in a residency-acceptable region. EU clients in particular care about this for GDPR; freelancer-contractor data carries its own data-protection obligations under EU and UK law.
- **Off-boarding is automated.** When an operator leaves the agency, when a freelancer's contract ends, when an account move changes a producer's scope, the Co-Pilot access updates the same hour. This is an identity-management automation, not a manual checklist item - and the volume of freelancer turnover around Studio Operations makes this more important than in most other depts.
- **Per-project and per-role scoping is feasible.** Confirm the platform can scope connector access at the project / account / role level, not just at the user level. This is what makes cross-client IP leakage prevention and rate-confidentiality enforcement possible at the same time.
- **Finance system stays disconnected in Phase 1.** Timesheet and project burn data the operator already has access to is fine; the broader finance system (payroll, vendor payments, P\&L) does not connect in Phase 1.

---

**Human-in-the-Loop on Sensitive Actions**

Some actions need an explicit human approval gate even when the Co-Pilot has write access:

- Any change to a resourcing allocation that affects who is staffed on what - the producer or resource manager makes the call, not the Co-Pilot. The Co-Pilot at most proposes an option.
- Any freelancer booking confirmation or rate communication - human review and send, regardless of whether write access is on for the inbox.
- Any communication to a client that conveys a delivery delay, scope change, or commercial implication - human review of the draft.
- Any internal communication that includes individual performance information about a team member or freelancer - human review by the operator with HR/talent partner awareness as appropriate.
- Any AI-generated text that will become a written contract, statement of work, or freelancer agreement - human review and legal sign-off as the existing process requires.

The principle: the Co-Pilot helps with the coordination layer of Studio Operations, but anything that touches a person's pay, a client commitment, or a contractual relationship goes through the same human approval process as if no AI were involved.

---

**What This Means For You**

- **For the Managing Director / Head of Studio**: access parity plus per-project and per-role scoping means you can confidently say "the Co-Pilot cannot see freelancer rates beyond the operator's existing scope, and it cannot leak project content across accounts." That is the answer to the client-confidentiality question, the contractor-data question, and the "what about freelancers" question.
- **For Operations / IT / Studio Director**: this is mostly a job of getting connector scopes right at the project, account, and role level (not just at the user level), getting audit logs in front of a human weekly, and confirming the freelancer-contractor data residency and retention align with your contracts. Most platforms ship sensible defaults; your job is to confirm they match the agency's policy on these three specific surfaces.
- **For the Producer / Resource Manager**: the Co-Pilot will not surprise you with something from another account or a freelancer's rate sheet you should not have seen. If it surfaces a project brief or resourcing data, that is from a project you are already staffed on at the access level you already have.
- **For the Compliance / Legal-Adjacent Lead**: every Co-Pilot action lands in the audit log under the operator's name. The freelancer-contractor data residency, the client-confidentiality enforcement, and the timesheet/utilisation data access all map to the same forensic trail you already have for the existing systems. NDA review of the Co-Pilot platform's data-processing addendum is a one-time job at signing, with attention to the contractor-data sections.

---

**Apply It**

Before the Co-Pilot goes live, IT should run the connector configuration checklist (above) for each system being connected, with special attention to per-role rate-confidentiality and the freelancer off-boarding automation. The output is a one-page "Co-Pilot Access Map" the Head of Studio and the Studio Director co-sign. That sign-off is the gate to going live.
