**Overview**

A Co-Pilot is an extension of the AE using it, never a separate identity with extra rights. If the AE cannot see a client's CRM record, the Co-Pilot cannot see it. If the AE is not staffed on a particular account, neither the human nor their Co-Pilot can read that account's email threads, project files, or contracts. This single principle - access parity - is the foundation of every governance decision in this lesson. Get it right on day one and most client-confidentiality, NDA, and conflict-of-interest risk in your AI rollout disappears. Account Management has an extra wrinkle on top of access parity: this dept sits closer to client commercials (pricing, contracts, renewals, retainer values, scope-change negotiations) than any other dept in the agency, so the governance bar on what the Co-Pilot can read and surface is correspondingly higher.

---

**The Access Parity Principle**

The Co-Pilot inherits the user's permissions, exactly. Five practical consequences:

1. **Mirrored access rights.** Whatever the AE sees in their inbox, calendar, CRM, project management system, drive, or SOW folder, the Co-Pilot sees. Nothing more, nothing less. No "service account" with super-user agency-wide access. No "let it just read all accounts for now and we'll lock it down later."
2. **Account-scoped by default.** A junior AE's Co-Pilot sees the accounts they are staffed on; it does not see another AE's portfolio, the GAD's full client roster, or an account from another office or region. The Co-Pilot's view of the world is the same view as the human's.
3. **Auditable as the human.** Every Co-Pilot action - every contact report drafted, every status report sent, every CRM note logged, every scope-change line added - shows up in audit logs under the AE's name. There is no "AI did it" loophole; the human is on the hook for what they ship, and the named owner on every client artifact is the AE.
4. **Dynamic on staffing change.** If the AE's account assignment changes (rotated to a different account, promoted, departed), the Co-Pilot's access updates the same day from the same identity-management source. No drift. This matters especially for freelancers, contract AEs, and team members rotating across accounts during pitch crunches.
5. **Read before write, always.** New connectors start read-only. Write access is turned on per workflow, per system, after the team has watched the Co-Pilot draft for a week and is confident the quality and tone are there. There is no rush.

---

**The Four Sensitive Surfaces in Account Management**

These are the surfaces that require extra care on day one:

- **Client-confidential commercial data.** SOWs, MSAs, retainer pricing, change-order values, renewal dates, margin notes. This is the most commercially sensitive content in the agency, and Account Management owns the largest concentration of it. Connector access must be scoped per account, and access to the agency's commercial-margin notes (which is internal agency data, not client data) should be restricted to GAD-and-above roles even within the dept.
- **Conflict and competitive accounts.** Most agencies have conflict policies that prevent the same AE bench from working on competing brands (Coke vs Pepsi, Ford vs GM). The Co-Pilot's access scoping must respect those firewalls - an AE staffed on Brand A's account must not have their Co-Pilot surfacing content from a Brand A competitor's account, even if that competitor is also a client of the agency. This usually means CRM and drive access is segmented by conflict group, not just by user.
- **New-business pitch folders.** Pitches are high-sensitivity (competitive, time-bound, often involve NDA on the prospect's strategy). The new-business pitch folder should have a stricter access list than general account folders, and the AE bench is usually not on it by default. The Co-Pilot inherits that stricter list automatically - which means by default the dept Co-Pilot will not see pitch material unless the AE has been explicitly added.
- **Client commercial communications (renewals, terminations, escalations).** Threads about renewal terms, fee discussions, termination notices, or escalations to the client's CFO are the highest-sensitivity client communications the AE handles. Drafting in the Co-Pilot is fine; sending is human-only, and any draft that touches commercial terms should be reviewed by the GAD or Head of Client Services before send.

A fifth note: **shared inboxes and account aliases** (\`accounts\@agency.com\`, \`\[client]-team\@agency.com\`) follow the same rule as in other industries - the Co-Pilot is connected through individual AE identities, never through a shared identity, so audit-log attribution is clean.

---

**Connector Configuration Checklist**

For each system you connect, IT/operations should confirm before go-live:

- **OAuth scope is minimum-necessary.** Not "full read all of the CRM," but "read this AE's staffed accounts, their calendar, and their emails for the past 90 days."
- **Account-only scoping is enforced at the platform level.** The Co-Pilot must not be able to read CRM records, drive folders, or project tickets outside the AE's account staffing. Test this before go-live by attempting (with a staged test account) to read an account the AE is not on.
- **Token refresh policy is set.** Tokens expire on a schedule, AEs re-authenticate, dormant connections are revoked. Account-rotation events should trigger immediate re-scoping.
- **Audit log is flowing.** The Co-Pilot platform's admin console shows every action and is reviewed weekly (at minimum) by the Studio Operations lead or Head of Client Services.
- **Retention is configured to your agency's policy.** How long does the Co-Pilot retain conversation history? It should match (or be shorter than) your existing CRM and email retention rules - and shorter still for any pitch-related content because of NDA expiry obligations.
- **Data residency is confirmed.** For agencies with European or APAC clients, the platform should be able to confirm data stays in a residency-acceptable region. EU clients in particular care about this for GDPR.
- **Off-boarding is automated.** When an AE leaves the agency, rotates off an account, or is restricted by a conflict-policy update, their Co-Pilot access is revoked or re-scoped the same hour. This is an identity-management automation, not a manual checklist item - and the freelancer / contract AE cadence in agency work makes this more important than in most other industries.
- **Conflict-policy mapping is documented.** Operations should maintain the conflict-group map (which accounts are mutually exclusive for any given AE) so that access scoping has a single source of truth.

---

**Human-in-the-Loop on Sensitive Actions**

Some actions need an explicit human approval gate even when the Co-Pilot has write access:

- Drafting and sending any communication to a client - human review mandatory, regardless of whether write access is technically on for the inbox.
- Any communication that touches commercial terms (renewal pricing, scope-change cost, fee adjustments, late-payment chasers) - draft reviewed by the GAD or Head of Client Services before send.
- Any communication tied to an active escalation, a client complaint, or a renewal in jeopardy - human review by the senior on the account.
- Any contact report or CRM note that records a commercial decision (client agreed to scope change, client requested SOW renegotiation, client signalled renewal intent) - the AE reviews and saves; the Co-Pilot does not save commercial decisions on its own.
- Any new-business pitch communication - human-only, no AI drafting in Phase 1.

The principle: the Co-Pilot helps with the production layer of the AE day, but anything that touches commercial terms, an active escalation, or new-business goes through the same client-judgement and senior-review process as if no AI were involved.

---

**What This Means For You**

- **For the Managing Director / Head of Client Services**: access parity plus account-only scoping plus conflict-group mapping means you can confidently say "the Co-Pilot cannot see anything the AE cannot already see, it cannot cross account or conflict lines, and it cannot send anything without the AE reviewing it." That is the answer to the client-confidentiality question, the conflict-of-interest question, and the "what about freelance AEs" question.
- **For Operations / IT / Studio Manager**: this is mostly a job of getting connector scopes right at the account level (not just the user level), confirming the conflict-group map is the source of truth for access, and getting audit logs in front of a human weekly. Most platforms ship sensible defaults; your job is to confirm they match the agency's confidentiality and conflict policy.
- **For the AE**: the Co-Pilot will not surprise you with something from another account you should not have seen, and it will not pull from a competitive client even if that competitor is also an agency client. If it surfaces a contact, a thread, or a contract, that is from an account you are staffed on. There is no shadow archive.
- **For the GAD / Head of Client Services**: every Co-Pilot action lands in the audit log under the AE's name. You have the same forensic trail you have today for the existing systems, in the same place. Commercial-terms communications still require your sign-off before send - the Co-Pilot does not change that gate.

---

**Apply It**

Before the Co-Pilot goes live, IT should run the connector configuration checklist (above) for each system being connected, with special attention to account-only scoping and the conflict-group map. The output is a one-page "Co-Pilot Access Map" the Managing Director and Head of Client Services co-sign. That sign-off is the gate to going live.
