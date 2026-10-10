**Overview**

A Co-Pilot is an extension of the publicist using it, never a separate identity with extra rights. If the publicist cannot see a client folder, the Co-Pilot cannot see it. If the junior publicist is not staffed on the crisis account, neither they nor their Co-Pilot can read the crisis chronology. This single principle - access parity - is the foundation of every governance decision in this lesson. Get it right on day one and most embargo, journalist-relationship, and client-trust risk in your AI rollout disappears. PR & Influencer carries an extra wrinkle on top of access parity: most agency work involves embargoed launches, NDAs on unannounced creator deals, and crisis-comms documents that are extremely time-sensitive and extremely leak-sensitive. The governance bar is higher than in most communications work.

---

**The Access Parity Principle**

The Co-Pilot inherits the user's permissions, exactly. Five practical consequences:

1. **Mirrored access rights.** Whatever the publicist sees in their media database, influencer relationship system, coverage tracker, drive, inbox, or calendar, the Co-Pilot sees. Nothing more, nothing less. No "service account" with super-user agency-wide access. No "let it just read all client folders for now and we'll lock it down later."
2. **Account-scoped by default.** A junior publicist's Co-Pilot sees the accounts they are staffed on; it does not see another team's pitch deck, an unrelated client's embargo, or a competitor account's crisis chronology. The Co-Pilot's view of the world is the same view as the human's.
3. **Auditable as the human.** Every Co-Pilot action - every pitch drafted, every journalist note logged, every coverage roundup compiled - shows up in audit logs under the publicist's name. There is no "AI did it" loophole; the human is on the hook for what they ship, especially when the recipient is a journalist or creator.
4. **Dynamic on staffing change.** If the publicist's staffing changes (rotated off an account, promoted, departed, contractor finished), the Co-Pilot's access updates the same day from the same identity-management source. No drift. This matters especially for freelance senior publicists and the crisis-comms specialists agencies bring in on short notice.
5. **Read before write, always.** New connectors start read-only. Write access is turned on per workflow, per system, after the team has watched the Co-Pilot draft for a week and is confident the quality is there. Pitch send authority is the last thing to turn on - and in most agencies it stays off through Phase 1 entirely. The human publicist always presses send to a journalist.

---

**The Three Sensitive Surfaces in PR & Influencer**

These are the surfaces that require extra care on day one:

**Embargoed and unannounced product launches.** Most launches a PR agency works on are under strict embargo (often weeks ahead of public announcement) and sometimes under NDA. Leaking an embargo - even through an AI-summarised internal note that lands in the wrong channel - ends client relationships and can trigger legal action. Connector access for embargoed work must be scoped tightly: the publicists staffed on the launch see it, nobody else does, the Co-Pilot inherits that scope, and embargo-sensitive folders carry a "no AI summarisation" tag (or live in a folder the AI cannot reach) until the embargo lifts. The Co-Pilot must never be the surface that broadens an embargo from "the named team" to "anyone who asked it the right question."

**Crisis comms chronologies and statements.** When an account goes into crisis (product recall, executive departure, regulatory action, accusation, scandal), the chronology and the draft statements are the most sensitive documents in the agency. They typically contain admissions of fact, legal-team guidance, and pre-deciding-publicly counterfactuals ("if we had to say this on Tuesday, here is what we would say") that must NEVER leak. Crisis war-rooms should run on a separate access-controlled folder, with the Co-Pilot either disconnected from that folder entirely or scoped only to the named crisis team, and with audit log review daily during active crisis (not weekly). When the crisis is over, access reverts and the folder is archived.

**Journalist and creator back-history and personal context.** The media database carries notes publicists have made over years about how each journalist responds to pitches, what they have declined, what beats they are warming on, and sometimes personal context (recently changed beats, recently moved publications, recently had a child, recently became hostile to a client category). The influencer relationship system holds similar history for creators - past brand deals, payment notes, performance history, sometimes personal flags. This is the agency's relationship IP and it is also subject to data-protection rules (GDPR for EU contacts, CCPA for Californian ones) on personal data. The Co-Pilot can read this for the publicist's own prep but should not be used to aggregate across the agency without explicit data-protection review - "give me every journalist who has soft-flagged this client" is a request that needs human governance, not a one-click AI synthesis.

A fourth surface worth a callout: **shared inboxes and team accounts** (\`press\@agency.com\`, \`newsroom\@client-account.com\`, \`team\@agency.com\`). If the Co-Pilot is connected through a shared identity, its actions get attributed to the shared account, which defeats the audit trail. Use individual publicist identities for Co-Pilot connections, even when the underlying inbox is shared.

---

**Connector Configuration Checklist**

For each system you connect, IT/operations should confirm before go-live:

- **OAuth scope is minimum-necessary.** Not "full read all of drive," but "read this publicist's assigned client folders, calendar, and emails for the past 90 days, excluding the embargo and crisis subfolders."
- **Token refresh policy is set.** Tokens expire on a schedule, team members re-authenticate, dormant connections are revoked. Staffing-rotation events trigger immediate re-scoping.
- **Audit log is flowing.** The Co-Pilot platform's admin console shows every action and is reviewed weekly (at minimum) by the agency operations lead. Daily during active crisis windows on the accounts in crisis.
- **Retention is configured to your agency's policy.** How long does the Co-Pilot retain conversation history? It should match (or be shorter than) your existing project management and email retention rules - which for PR work are often shorter because of client-data minimisation, embargo windows, and personal-data minimisation for journalist and creator records.
- **Data residency is confirmed.** For agencies with European or APAC clients, the platform should be able to confirm data stays in a residency-acceptable region. EU clients and EU journalist data both care about this for GDPR.
- **Off-boarding is automated.** When a publicist leaves (or a freelancer's contract ends), their Co-Pilot access is revoked the same hour. This is an identity-management automation, not a manual checklist item - and the freelancer cadence in PR work (crisis specialists, launch-window seniors, awards-season hires) makes this more important than in most other industries.
- **Per-account scoping is feasible.** Confirm the platform can scope connector access at the client / account / folder level, not just at the user level. This is what makes embargo containment and cross-client leakage prevention possible.
- **Embargo and crisis folders are tagged and excluded.** Confirm the platform can either exclude tagged folders from Co-Pilot reach, or apply a separate stricter access scope to them. Test this with a staged embargo folder before go-live.

---

**Human-in-the-Loop on Sensitive Actions**

Some actions need an explicit human approval gate even when the Co-Pilot has write access:

- Sending any pitch to a journalist - the human publicist reviews and sends, regardless of whether write access is on for the inbox. Pitch send authority is not granted in Phase 1.
- Sending any outreach to an influencer or creator - same rule. The relationship is the asset; the Co-Pilot does not approach it directly.
- Drafting any crisis statement, holding statement, or response-to-media-enquiry - human-led, with AI assist on structure or option-generation only. The senior publicist authors the words that reach the journalist.
- Any factual claim in a press release, fact sheet, or briefing document - sourced and verified by the human before include.
- Any communication that could affect an embargo (asking the Co-Pilot to "summarise the launch" when the launch is embargoed) - blocked at the folder level, not just by policy.
- Disclosure-flagged influencer content (FTC, ASA, ACMA, EU DSA) - the human publicist confirms the disclosure language and the surface (caption, in-video, hashtag) before any brief reaches the creator.

The principle: the Co-Pilot helps with the production layer of PR work, but anything that touches a journalist, a creator, a regulator, or an embargo goes through the same publicist judgement and approval process as if no AI were involved.

---

**What This Means For You**

- **For the Managing Director / Head of PR**: access parity plus per-account scoping plus embargo/crisis folder exclusion means you can confidently say "the Co-Pilot cannot see across accounts, cannot reach embargoed launches without explicit staffing, and cannot send a pitch in a publicist's name." That is the answer to the client-confidentiality question, the embargo question, and the journalist-relationship question.
- **For Operations / IT / Agency Operations Lead**: this is mostly a job of getting connector scopes right at the account level (not just the user level), getting embargo and crisis folders tagged and excluded, getting audit logs in front of a human weekly (daily during crises), and getting the freelancer off-boarding automation working. Most platforms ship sensible defaults; your job is to confirm they match the agency's embargo and crisis-comms policies.
- **For the Senior Publicist / Account Director**: the Co-Pilot will not surprise you with something from another account that you should not have seen, will not reach the embargoed launch you are not staffed on, and will not send a pitch in your name. The relationship layer stays where it is.
- **For the Compliance / Legal-Adjacent Lead**: every Co-Pilot action lands in the audit log under the publicist's name. NDA and embargo enforcement is configurable at the folder level. Data-protection obligations on journalist and creator personal data are met by the same minimum-necessary scoping that mirrors the human's view. The one-time job at signing is reviewing the platform's data-processing addendum against your client MSAs and your data-protection registrations.

---

**Apply It**

Before the Co-Pilot goes live, IT should run the connector configuration checklist (above) for each system being connected, with special attention to per-account scoping, embargo and crisis folder exclusion, and freelancer off-boarding automation. The output is a one-page "Co-Pilot Access Map" the Managing Director and Head of PR co-sign. That sign-off is the gate to going live.
