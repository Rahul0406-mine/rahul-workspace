**Overview**

A Co-Pilot is an extension of the team member using it, never a separate identity with extra rights. If the Talent Acquisition Lead cannot see another partner's confidential employee-relations case, the Co-Pilot cannot see it. If the People Operations Coordinator cannot pull salary data for the executive band, neither can the Co-Pilot. This single principle - access parity - is the foundation of every governance decision in this lesson. Get it right on day one and most compliance, privacy, and employee-trust risk in your AI rollout disappears. People & Talent has a higher governance bar than almost any other dept in the agency because the systems it touches hold the most sensitive personal data the agency stores.

---

**The Access Parity Principle**

The Co-Pilot inherits the user's permissions, exactly. Five practical consequences:

1. **Mirrored access rights.** Whatever the People human sees in their ATS, HRIS, performance management tool, drive, inbox, or policy library, the Co-Pilot sees. Nothing more, nothing less. No "service account" with super-user rights across all employees. No "let it just read everything for now and we'll lock it down later."
2. **Role-scoped by default.** A People Operations Coordinator's Co-Pilot sees the records they are the assigned partner for; it does not see the Head of People's executive-band compensation data, employee-relations case files they are not on, or candidate slates for confidential executive searches. The Co-Pilot's view of the world is the same view as the human's.
3. **Auditable as the human.** Every Co-Pilot action - every candidate summary drafted, every offer letter drafted, every employee record read - shows up in audit logs under the People human's name. There is no "AI did it" loophole; the human is on the hook for what they ship.
4. **Dynamic on role change.** If the People human's role changes (promotion to Head of People, departure, parental leave coverage by a contractor), the Co-Pilot's access updates the same day from the same identity-management source. No drift. This matters especially for the People function because a People coordinator who leaves still has historical access to the most sensitive data in the agency until the off-boarding completes.
5. **Read before write, always.** New connectors start read-only. Write access is turned on per workflow, per system, after the team has watched the Co-Pilot draft for a week and is confident the quality is there. There is no rush.

---

**The Four Sensitive Surfaces in an Agency People Function**

These are the surfaces that require extra care on day one:

- **Employee personal data and performance records.** The HRIS holds names, contact details, salary, bank details, identification documents, performance reviews, and (in many regimes) sensitive personal data such as health-leave reasons. Under GDPR and equivalent laws this is the highest-sensitivity data category the agency holds. Connector access should be scoped strictly to the records the People human is assigned to; the Co-Pilot must not be able to pull "all employees" data into a single prompt unless the human has that scope today. Most HRIS platforms support this scoping natively; confirm before connecting.
- **Compensation and offer data.** Salary, equity, bonus, and offer letters are sensitive both individually (an employee's compensation) and collectively (an agency-wide pay band table is highly sensitive market intelligence). Compensation data should be scoped per record and excluded from any cross-employee summarisation unless the People human explicitly has that authority. Heads of People and Finance are typically the only roles with cross-employee compensation read access; the Co-Pilot inherits that.
- **Employee-relations case files.** Performance improvement plans, complaints, investigations, grievances. These are restricted to the People humans actively handling each case and (where applicable) external legal counsel. Connector scoping for ER files must be per-case, not "all ER files for this People human." If your case management tool cannot support per-case scoping cleanly, leave it disconnected in Phase 1 and handle those interactions outside the Co-Pilot.
- **Confidential executive search and confidential candidate slates.** Some hiring is confidential - replacing an incumbent who has not yet been told, building a slate for a senior role that is being kept off the internal Slack. Confidential candidate slates should be scoped per role to the named people on the search, and the Co-Pilot inherits that scope. If a People human is added to or removed from a confidential search, the Co-Pilot's access changes the same day.

A fifth surface worth a callout: **shared inboxes** (\`careers\@agency.com\`, \`people\@agency.com\`). If the Co-Pilot is connected through a shared identity, its actions get attributed to the shared account, which defeats the audit trail. Use individual People-human identities for Co-Pilot connections, even when the underlying inbox is shared.

---

**Connector Configuration Checklist**

For each system you connect, IT/operations should confirm before go-live:

- **OAuth scope is minimum-necessary.** Not "full read all of HRIS," but "read the records this People human is assigned to, with compensation and ER data scoped per record."
- **Token refresh policy is set.** Tokens expire on a schedule, team members re-authenticate, dormant connections are revoked.
- **Audit log is flowing.** The Co-Pilot platform's admin console shows every action and is reviewed weekly (at minimum) by the Operations lead or Head of People - whoever holds the agency's data-protection accountability.
- **Retention is configured to your agency's policy.** How long does the Co-Pilot retain conversation history that may include employee or candidate data? It should match (or be shorter than) your existing HRIS and ATS retention rules - which under GDPR and equivalent regimes have strict upper limits, particularly for unsuccessful candidate data (often 6 - 24 months max).
- **Data residency is confirmed.** For agencies with European employees, the platform must keep data in an EU or otherwise GDPR-compliant region. The People function will be the strictest data-residency owner in the agency; confirm before signing.
- **Off-boarding is automated.** When a People team member leaves, their Co-Pilot access is revoked the same hour. Identity-management automation, not a manual checklist - and the urgency is higher here because the data is more sensitive.
- **Per-record (not just per-user) scoping is feasible.** Confirm the platform can scope connector access at the record level for confidential ER cases and confidential searches. This is what makes the executive-search and ER-case confidentiality model possible.
- **Data subject rights are handled.** Under GDPR an employee or candidate can request access to, or deletion of, their personal data. Confirm the Co-Pilot platform supports surfacing all conversation history involving a named data subject and deleting it on request.

---

**Human-in-the-Loop on Sensitive Actions**

Some actions need an explicit human approval gate even when the Co-Pilot has write access:

- Drafting and sending any communication to a candidate or employee - human review mandatory, regardless of whether write access is technically on for the inbox. Candidate-facing tone is brand-reputation work in a small talent market.
- Any communication that includes compensation, offer, or termination information - human review of the draft, no automated send under any circumstance.
- Any change to an employee record (role, manager, compensation band, performance rating) - human review and sign-off, with the change appearing in the audit log under the human's name.
- Any classification of an applicant by anything other than the criteria the hiring manager defined - the Co-Pilot does not "screen out" candidates on its own. Hiring decisions stay with the human hiring panel, with the People human as the integrity check.
- Any AI-generated text that becomes part of a formal personnel record (performance review, PIP, ER investigation summary) - human authorship is required; the Co-Pilot at most helps with the wording.

The principle: the Co-Pilot helps with the production layer of the People work, but anything that touches the employee or candidate in a record-of-truth way goes through the same human judgement and approval process as if a human wrote it.

---

**What This Means For You**

- **For the Managing Director / Agency Principal**: access parity means you can confidently say "the Co-Pilot cannot see anything the People team member cannot already see, and the per-record scoping means confidential searches and ER cases stay confidential." That is the answer to the privacy question, the compliance question, and the "what about the executive search" question.
- **For Operations / IT / Studio Manager**: this is mostly a job of getting connector scopes right at the record level (not just the user level) and getting audit logs in front of a human weekly. The People function is the strictest data-residency and retention owner in the agency; build to their bar.
- **For the People & Talent Team**: the Co-Pilot will not surprise you with something from a confidential search you are not on, or an employee record you are not the assigned partner for. If it surfaces a record, that is data you already had the right to see. There is no shadow archive.
- **For the Data Protection / Compliance Lead (or the Head of People wearing that hat)**: every Co-Pilot action lands in the audit log under the People human's name. You have the same forensic trail you have today for the existing systems, in the same place. The data-processing addendum is the one-time job at signing, and the data-subject-rights and retention behaviour of the platform is the thing to verify before the first connector goes live.

---

**Apply It**

Before the Co-Pilot goes live, IT should run the connector configuration checklist (above) for each system being connected, with special attention to per-record scoping for ER and confidential search data, and to GDPR (or equivalent) retention compliance. The output is a one-page "Co-Pilot Access Map" the Managing Director and Head of People can review and sign off on. That sign-off is the gate to going live.
