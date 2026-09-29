**Overview**

A Co-Pilot is an extension of the team member using it, never a separate identity with extra rights. If the Producer cannot see a job bag, the Co-Pilot cannot see it. If the Studio Manager cannot pull freelancer rates from another producer's project, neither can the Co-Pilot. This single principle - access parity - is the foundation of every governance decision in this lesson. Get it right on day one and most client-confidentiality, supplier-rate-leakage, and freelancer-data risk in your AI rollout disappears. Production & Studio has two extra wrinkles: supplier and freelancer rate data is competitively sensitive (both ways - leaking your buying rates to other agencies, and leaking other freelancers' rates between freelancers, both end relationships), and almost everything you touch is client-confidential under NDA.

---

**The Access Parity Principle**

The Co-Pilot inherits the user's permissions, exactly. Five practical consequences:

1. **Mirrored access rights.** Whatever the Producer sees in their project management tool, resource scheduler, job-bag system, drive, or inbox, the Co-Pilot sees. Nothing more, nothing less. No "service account" with super-user rights. No "let it just read everything for now and we'll lock it down later."
2. **Role-scoped by default.** A Production Coordinator's Co-Pilot sees their assigned jobs; it does not see another Producer's job bag, another team's pitch logistics, or the head-of-production rate-card library. The Co-Pilot's view of the world is the same view as the human's.
3. **Auditable as the human.** Every Co-Pilot action - every status note logged, every booking email sent, every PO drafted - shows up in audit logs under the team member's name. There is no "AI did it" loophole; the human is on the hook for what they ship, and the supplier or freelancer on the receiving end of a booking confirmation is dealing with a human, not a bot.
4. **Dynamic on role change.** If the team member's role changes (promotion, account change, departure, freelance contract ends), the Co-Pilot's access updates the same day from the same identity-management source. No drift. This matters especially in Production where the freelancer and contractor cadence is much higher than in other agency depts.
5. **Read before write, always.** New connectors start read-only. Write access is turned on per workflow, per system, after the team has watched the Co-Pilot draft for a week and is confident the quality is there. There is no rush, and spend-committing systems (POs, contracts) wait the longest.

---

**The Four Sensitive Surfaces in a Production & Studio Team**

These are the surfaces that require extra care on day one:

- **Supplier and freelancer rate cards.** Your buying rates with post houses, music libraries, photographers, DOPs, edit houses, and the freelancer roster are competitively sensitive. Leaking your buying rates to a different agency (via a shared freelancer who triangulates) erodes your negotiating position; leaking one freelancer's rate to another erodes the freelancer's negotiating position with you. Rate-card data should be readable only by the Head of Production and the named Executive Producers; the Co-Pilot inherits that scope. In Phase 1 the safest default is to keep rate cards in a folder the Co-Pilot is NOT connected to at all, and surface them on-demand by paste-in only.
- **Client-confidential and unreleased production work.** Most of what a Production team touches is under NDA - unreleased campaigns mid-shoot, pitch production budgets for accounts you have not won, edit-house cuts of work that is embargoed. The Co-Pilot must not be able to pull content from one client's job bag while a Producer is working on another client's booking - that is a cross-account leakage risk that ends client relationships. Connector access should be scoped per job or per account, not "all of the studio drive."
- **Freelancer and talent personal data.** Freelancer rosters contain contact details, payment information, tax/superannuation/W-9 info, agent contacts, talent release forms, and (for some talent) personal information that is sensitive under privacy law (GDPR in the EU, the Privacy Act in Australia, CCPA in California). The freelancer roster should be accessible only to the team members who need it for current bookings, and the Co-Pilot's scope mirrors that. Retention should be configured to expire freelancer data on the schedule your privacy policy commits to.
- **Pitch production budgets and new-business cost estimates.** Pitches are high-sensitivity (competitive, time-bound, often involve numbers the prospect should not see in their final form). New-business cost-estimate folders should have a stricter access list than active-job folders, and the Co-Pilot inherits that stricter list automatically.

A fifth surface worth a callout: **shared inboxes and team accounts** (\`production\@agency.com\`, \`studio\@agency.com\`, \`bookings\@agency.com\`). If the Co-Pilot is connected through a shared identity, its actions get attributed to the shared account, which defeats the audit trail - and worse, it can mean a booking email goes out under a generic identity instead of the named Producer who is the actual relationship owner. Use individual team-member identities for Co-Pilot connections, even when the underlying inbox is shared.

---

**Connector Configuration Checklist**

For each system you connect, IT/operations should confirm before go-live:

- **OAuth scope is minimum-necessary.** Not "full read all of drive," but "read this Producer's assigned job folders, calendar, and emails for the past 90 days."
- **Token refresh policy is set.** Tokens expire on a schedule, team members re-authenticate, dormant connections are revoked.
- **Audit log is flowing.** The Co-Pilot platform's admin console shows every action and is reviewed weekly (at minimum) by the Studio Operations lead - with extra spot-checks on any access to rate-card or freelancer-fee folders if those are connected at all.
- **Retention is configured to your agency's policy.** How long does the Co-Pilot retain conversation history? It should match (or be shorter than) your existing project-management, email, and freelancer-data retention rules - and freelancer personal data should expire on the schedule your privacy policy commits to.
- **Data residency is confirmed.** For agencies with European or APAC clients (and especially for talent and freelancer data sourced from those regions), the platform should be able to confirm data stays in a residency-acceptable region. EU clients and EU-based freelancers care about this for GDPR.
- **Off-boarding is automated.** When a team member leaves (or a freelancer's contract ends), their Co-Pilot access is revoked the same hour. This is an identity-management automation, not a manual checklist item - and the freelancer cadence in Production work makes this more important than in any other agency dept.
- **Per-job scoping is feasible.** Confirm the platform can scope connector access at the job / account / folder level, not just at the user level. This is what makes cross-client leakage prevention possible.
- **Rate-card and freelancer-fee folders are explicitly excluded** from connected scope in Phase 1 unless the Head of Production has signed off otherwise.

---

**Human-in-the-Loop on Sensitive Actions**

Some actions need an explicit human approval gate even when the Co-Pilot has write access:

- Sending any booking confirmation, PO, contract, or rate negotiation to a freelancer or supplier - human review mandatory. The booking is a commitment of agency money and a relationship moment with the supplier; both belong to the Producer.
- Any communication that includes rate, fee, or budget information - human review of the draft, with extra attention to whether the recipient should see the figure at all.
- Any talent or model release form, location release, or music licensing communication - human review by the Producer with rights expertise, not the most junior person available. Rights errors compound: a wrong music license or a missing release scuttles the deliverable.
- Any draft that quotes a supplier or freelancer rate to a client without the Head of Production's sign-off - this is the gross-margin conversation and it is partner-level decision territory.

The principle: the Co-Pilot helps with the coordination layer of the work, but anything that commits agency money, signs the agency up to a rights obligation, or exposes a rate to a party that should not see it goes through the same human review and sign-off as if no AI were involved.

---

**What This Means For You**

- **For the Managing Director / Head of Production**: access parity means you can confidently say "the Co-Pilot cannot see anything the team member cannot already see, and the per-job scoping plus rate-card exclusion means we cannot leak across accounts or expose buying rates." That is the answer to the client-confidentiality question, the freelancer-trust question, and the supplier-relationship question all at once.
- **For Operations / IT / Studio Manager**: this is mostly a job of getting connector scopes right at the job/account level (not just the user level), explicitly excluding rate-card and freelancer-fee folders in Phase 1, and getting audit logs in front of a human weekly. Most platforms ship sensible defaults; your job is to confirm they match the studio's commercial sensitivity, not just the standard client-confidentiality bar.
- **For the Producer / Studio Manager**: the Co-Pilot will not surprise you with another Producer's freelancer rate or another account's pitch budget. If it surfaces a booking or a rate, that is from a job you are staffed on and a folder you already have access to. There is no shadow archive.
- **For the Compliance / Legal-Adjacent Lead**: every Co-Pilot action lands in the audit log under the team member's name. You have the same forensic trail you have today for the existing systems, in the same place. NDA and freelancer DPA review of the Co-Pilot platform's data-processing addendum is a one-time job at signing - and the freelancer privacy piece needs to be specifically addressed in the platform's contract, not assumed.

---

**Apply It**

Before the Co-Pilot goes live, IT should run the connector configuration checklist (above) for each system being connected, with special attention to per-job scoping, rate-card exclusion, and the freelancer off-boarding automation. The output is a one-page "Co-Pilot Access Map" the Managing Director and the Head of Production both review and sign off on. That sign-off is the gate to going live.
