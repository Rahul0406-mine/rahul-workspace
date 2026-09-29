**Overview**

A Co-Pilot is an extension of the team member using it, never a separate identity with extra rights. If the writer cannot see a client folder, the Co-Pilot cannot see it. If the designer cannot pull from an unrelated account's brand voice corpus, neither can the Co-Pilot. This single principle - access parity - is the foundation of every governance decision in this lesson. Get it right on day one and most compliance, IP-leakage, and client-trust risk in your AI rollout disappears. Creative & Content has an extra wrinkle: most of what your agency touches is client-confidential under NDA, so the governance bar is higher than in many other depts.

---

**The Access Parity Principle**

The Co-Pilot inherits the user's permissions, exactly. Five practical consequences:

1. **Mirrored access rights.** Whatever the creative sees in their project management tool, drive, brand voice corpus, inbox, or asset library, the Co-Pilot sees. Nothing more, nothing less. No "service account" with super-user rights. No "let it just read everything for now and we'll lock it down later."
2. **Role-scoped by default.** A junior writer's Co-Pilot sees their assigned projects; it does not see another team's pitch deck or an unrelated account's brand voice corpus. The Co-Pilot's view of the world is the same view as the human's.
3. **Auditable as the human.** Every Co-Pilot action - every project note logged, every draft email sent, every brief drafted - shows up in audit logs under the creative's name. There is no "AI did it" loophole; the human is on the hook for what they ship.
4. **Dynamic on role change.** If the creative's role changes (promotion, account change, departure), the Co-Pilot's access updates the same day from the same identity-management source. No drift. This matters especially for freelancers and contractors whose access should expire on contract end.
5. **Read before write, always.** New connectors start read-only. Write access is turned on per workflow, per system, after the team has watched the Co-Pilot draft for a week and is confident the quality is there. There is no rush.

---

**The Three Sensitive Surfaces in a Creative Agency**

These are the surfaces that require extra care on day one:

- **Client-confidential and unreleased creative work.** Most of what an agency touches is under NDA - unreleased campaigns, pitch decks for accounts you do not yet have, competitive intelligence on rival brands. The Co-Pilot must not be able to pull content from one client's folder while a creative is working on another client's brief - that is a cross-account IP-leakage risk that ends client relationships. Connector access should be scoped per project or per account, not "all of the agency's drive."
- **Brand voice corpus per client.** The brand voice corpus is the IP that compounds. Each client's corpus should be readable only by the team members staffed on that account. The Co-Pilot's access mirrors that. If a writer joins a new account, their Co-Pilot access to that account's corpus turns on the same day; when they leave the account, it turns off the same day.
- **Pitch documents and new-business decks.** Pitches are high-sensitivity (competitive, time-bound, often involves NDA on the prospect's brand strategy). New-business pitch folders should have a stricter access list than general client folders, and the Co-Pilot inherits that stricter list automatically.

A fourth surface worth a callout: **shared inboxes and team accounts** (\`creative\@agency.com\`, \`account\@agency.com\`). If the Co-Pilot is connected through a shared identity, its actions get attributed to the shared account, which defeats the audit trail. Use individual team-member identities for Co-Pilot connections, even when the underlying inbox is shared.

---

**Connector Configuration Checklist**

For each system you connect, IT/operations should confirm before go-live:

- **OAuth scope is minimum-necessary.** Not "full read all of drive," but "read this creative's assigned project folders, calendar, and emails for the past 90 days."
- **Token refresh policy is set.** Tokens expire on a schedule, team members re-authenticate, dormant connections are revoked.
- **Audit log is flowing.** The Co-Pilot platform's admin console shows every action and is reviewed weekly (at minimum) by the Studio Operations lead.
- **Retention is configured to your agency's policy.** How long does the Co-Pilot retain conversation history? It should match (or be shorter than) your existing project management and email retention rules - which for agency work are often shorter than other industries because of client-data minimisation.
- **Data residency is confirmed.** For agencies with European or APAC clients, the platform should be able to confirm data stays in a residency-acceptable region. EU clients in particular care about this for GDPR.
- **Off-boarding is automated.** When a team member leaves (or a freelancer's contract ends), their Co-Pilot access is revoked the same hour. This is an identity-management automation, not a manual checklist item - and the freelancer cadence in agency work makes this more important than in most other industries.
- **Per-project scoping is feasible.** Confirm the platform can scope connector access at the project / account / folder level, not just at the user level. This is what makes cross-client IP leakage prevention possible.

---

**Human-in-the-Loop on Sensitive Actions**

Some actions need an explicit human approval gate even when the Co-Pilot has write access:

- Drafting and sending any communication to a client - human review mandatory, regardless of whether write access is technically on for the inbox.
- Any communication that includes client-confidential information (campaign concepts, unreleased work, pricing) - human review of the draft.
- Any factual claim in a pitch deck or case study - sourced and verified by the human before include.
- Any AI-generated text that will become client-facing copy (headlines, body, scripts) - the craft review process applies; no shortcut.

The principle: the Co-Pilot helps with the production layer of the work, but anything that touches the client or the public goes through the same craft and approval process as if a human wrote it.

---

**What This Means For You**

- **For the Managing Director / ECD**: access parity means you can confidently say "the Co-Pilot cannot see anything the team member cannot already see, and the per-project scoping means we cannot leak across accounts." That is the answer to the client-confidentiality question, the compliance question, and the "what about freelancers" question.
- **For Operations / IT / Studio Manager**: this is mostly a job of getting connector scopes right at the project/account level (not just the user level) and getting audit logs in front of a human weekly. Most platforms ship sensible defaults; your job is to confirm they match the agency's confidentiality policy.
- **For the Creative**: the Co-Pilot will not surprise you with something from another account that you should not have seen. If it surfaces a brief or asset, that is from a project you are staffed on. There is no shadow archive.
- **For the Compliance / Legal-Adjacent Lead**: every Co-Pilot action lands in the audit log under the team member's name. You have the same forensic trail you have today for the existing systems, in the same place. NDA review of the Co-Pilot platform's data-processing addendum is a one-time job at signing.

---

**Apply It**

Before the Co-Pilot goes live, IT should run the connector configuration checklist (above) for each system being connected, with special attention to per-project scoping and the freelancer off-boarding automation. The output is a one-page "Co-Pilot Access Map" the Managing Director can review and sign off on. That sign-off is the gate to going live.
