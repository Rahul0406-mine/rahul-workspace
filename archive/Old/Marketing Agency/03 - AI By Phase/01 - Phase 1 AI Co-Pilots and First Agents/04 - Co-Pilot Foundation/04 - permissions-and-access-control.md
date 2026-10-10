**Overview**

A Co-Pilot is an extension of the human team member using it, never a separate identity with extra rights. If a copywriter cannot see a client's confidential brand strategy doc, neither can their Co-Pilot. If a media buyer cannot pull spend data from another agency office's media plan, neither can their Co-Pilot. This single principle - access parity - is the foundation of every governance decision in this lesson. Get it right on day one and most compliance and client-confidentiality risk in your AI rollout disappears. This lesson covers the access parity principle and the sensitive surfaces that span multiple departments in a marketing agency.

---

**The Access Parity Principle**

The Co-Pilot inherits the user's permissions, exactly. Five practical consequences:

1. **Mirrored access rights.** Whatever the team member sees in their project management tool, CRM, inbox, calendar, asset library, brand voice corpus, or media platform, the Co-Pilot sees. Nothing more, nothing less. No "service account" with super-user rights. No "let it just read everything for now and we'll lock it down later."
2. **Role-scoped by default.** A Junior Copywriter's Co-Pilot sees the briefs and asset folders they have been given access to; it does not see the agency's full client roster, salary information, or another team's pitch material. The Co-Pilot's view of the world is the same view as the human's.
3. **Auditable as the human.** Every Co-Pilot action - every CRM note logged, every draft email sent, every project ticket updated, every campaign brief saved - shows up in audit logs under the team member's name. There is no "AI did it" loophole; the human is on the hook for what they ship.
4. **Dynamic on role change.** If the team member's role changes (promotion, move between client teams, departure), the Co-Pilot's access updates the same day from the same identity-management source. No drift.
5. **Read before write, always.** New connectors start read-only. Write access is turned on per workflow, per system, after the team has watched the Co-Pilot draft for a week and is confident the quality is there. There is no rush.

---

**The Cross-Department Sensitive Surfaces**

These are the surfaces that span multiple departments in a marketing agency and require extra care on day one:

- **Client-confidential strategy and IP.** Brand strategy decks, planning territories, creative work in development, upcoming campaign concepts. These touch Strategy, Creative, Production, and Account Management - every team handling live client work. The risk is twofold: leakage between client teams inside the agency (a creative on Client A accidentally seeing Client B's in-flight work) and leakage outside the agency (a Co-Pilot training run incorporating client IP). The mitigation: client-isolated folder structures, client-team-scoped access groups, and an enterprise tier with a data-processing addendum that contractually excludes the Co-Pilot's vendor from training on your data.
- **Pitch materials and competitive intelligence.** New Business pitch decks, RFP responses, competitor analysis, win/loss notes. These touch New Business, Strategy, Creative, and senior leadership. The risk is leakage to a competitor or premature disclosure to a prospect. The mitigation: pitch folder permissions scoped tightly to the pitch team plus named contributors; never to "all agency."
- **Financial and commercial data.** Client SOWs, retainer values, profitability per account, salary information, pitch budgets, media commission rates. These touch Finance, MD, Heads of Account Management and New Business, plus Studio Operations on utilisation data. The risk is leakage of commercially sensitive information across the agency or to clients. The mitigation: Finance and senior leadership only; named exceptions logged. Never connect agency-wide payroll or per-account profitability into a Co-Pilot accessible to client teams.
- **HR and people data.** Performance reviews, salary bands, candidate pipelines, exit interview notes, employee development plans. These touch People & Talent, MD, and department heads. The risk is privacy breach (GDPR / equivalent local frameworks) and internal trust damage. The mitigation: People & Talent and named department heads only; consent-based access for self-managed development data.
- **Media platform spend and credentials.** Direct platform access to Meta Ads Manager, Google Ads, TikTok Ads, LinkedIn Campaign Manager, programmatic DSPs. These touch Media & Performance and the client teams the Media department supports. The risk is unauthorised spend changes, account compromise via over-broad OAuth scopes, or accidental data exposure across clients in a shared agency account. The mitigation: read-only OAuth scopes in Phase 1, write-scoped to specific campaigns later, never agency-wide platform admin permissions for a Co-Pilot.

---

**Connector Configuration Checklist**

For each system you connect, IT/operations should confirm before go-live:

- **OAuth scope is minimum-necessary.** Not "full read all data," but "read this team member's projects, briefs, and assets for the past 12 months."
- **Token refresh policy is set.** Tokens expire on a schedule, team members re-authenticate, dormant connections are revoked.
- **Audit log is flowing.** The Co-Pilot platform's admin console shows every action and is reviewed weekly (at minimum) by an operations lead.
- **Retention is configured to your agency's policy.** How long does the Co-Pilot retain conversation history? It should match (or be shorter than) your existing client-data retention rules and any client-contractual obligations.
- **Data residency is confirmed.** For agencies handling clients in regulated industries (financial services, healthcare, government) or in jurisdictions with strict data-residency laws (EU, UK, Australia), confirm the platform can keep data in the right region.
- **Off-boarding is automated.** When a team member leaves, their Co-Pilot access is revoked the same hour. This is an identity-management automation, not a manual checklist item.
- **Client-data isolation is verified.** Test that a team member on Client A cannot accidentally pull data from Client B via the Co-Pilot, even if both are connected. If your project management or asset platform mixes clients in the same root folder structure, fix the folder structure first.

---

**Human-in-the-Loop on Sensitive Actions**

Some actions need an explicit human approval gate even when the Co-Pilot has write access:

- Any communication sent to a client - even routine status updates - reviewed and sent by the human Account Manager.
- Any change pushed live to a paid media campaign (budget, targeting, creative swap) - human Media Buyer review mandatory.
- Any communication to a journalist, influencer, or third-party partner - human PR / Influencer Lead review.
- Any modification to a signed SOW, MSA, or commercial doc - human Finance or MD review.
- Any external-facing creative or copy that uses generative content (AI imagery, AI copy) - disclosure compliance review per the platform / market (Meta, Google, EU AI Act labelling requirements).

These are not theoretical. Platforms and regulators have published guidance in 2024 - 2026 about AI-generated content disclosure, and clients are increasingly asking their agencies for AI usage policies as part of the master services agreement. The penalty for getting this wrong is contractual, reputational, and in regulated markets (EU AI Act, Australian Privacy Act amendments) legal.

---

**What This Means For You**

- **For the Managing Director / Agency Principal**: access parity means you can confidently say "the Co-Pilot cannot see anything the team member cannot already see." That is the answer to the client-confidentiality question, the cross-team leakage question, and the "what if a team member goes rogue" question.
- **For the Chief Technology / Operations Officer**: this is mostly a job of getting connector scopes right and getting audit logs in front of a human weekly. Most platforms ship sensible defaults; your job is to confirm they match your agency's client-data policy and the contractual obligations baked into your MSAs.
- **For Department Heads (ECD, Head of Account Management, Head of Strategy, Head of Media, Head of Production, Head of PR, Head of New Business)**: the Co-Pilot will not surprise your team with something they should not have seen. If it surfaces a brief, a client, or a campaign, that is something already in their existing access. There is no shadow database. Your job is to keep client-team folder structures tight enough that access parity actually works.
- **For the Head of People & Talent**: HR data stays in HR's permissions group. The Co-Pilot makes no exception for senior leaders to see what they did not have access to before.
- **For the Finance Lead**: commercial data, retainer values, and profitability stay scoped to Finance and named exceptions. Cross-departmental Co-Pilot use does not change the existing financial confidentiality boundary.

---

**Apply It**

Before the Co-Pilot goes live, IT should run the connector configuration checklist (above) for each system being connected. The output is a one-page "Agency Co-Pilot Access Map" the MD and CTO/COO can review and sign off on. That sign-off is the gate to going live.
