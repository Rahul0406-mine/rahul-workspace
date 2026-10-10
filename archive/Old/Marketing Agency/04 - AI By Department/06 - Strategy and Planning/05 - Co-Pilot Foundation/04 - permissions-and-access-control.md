**Overview**

A Co-Pilot is an extension of the planner using it, never a separate identity with extra rights. If the planner cannot see a pitch deck, the Co-Pilot cannot see it. If the planner is not staffed on a particular client account, neither the planner nor their Co-Pilot can read that client's brand audit or financial data. This single principle - access parity - is the foundation of every governance decision in this lesson. Get it right on day one and most client-confidentiality, competitor-intelligence, and pitch-information risk in your AI rollout disappears. Strategy & Planning has an extra wrinkle on top of access parity: many agencies sit inside holding companies where multiple operating companies compete for the same client work and the same talent, and where client-conflict rules and Chinese-wall arrangements impose stricter limits on cross-account visibility than almost any other agency function. The governance bar is higher than it looks from the outside.

---

**The Access Parity Principle**

The Co-Pilot inherits the user's permissions, exactly. Five practical consequences:

1. **Mirrored access rights.** Whatever the planner sees in their project management tool, deck repository, drive, inbox, or research repository, the Co-Pilot sees. Nothing more, nothing less. No "service account" with super-user agency-wide access. No "let it just read all client folders for now and we'll lock it down later."
2. **Account-scoped by default.** A Senior Strategist's Co-Pilot sees the client accounts and pitches they are staffed on; it does not see another planner's client work, another Strategy Director's portfolio, or any historical pitch they were not part of. The Co-Pilot's view of the world is the same view as the planner's.
3. **Auditable as the human.** Every Co-Pilot action - every workshop recap drafted, every client email sent, every transcript summary saved - shows up in audit logs under the planner's name. There is no "AI did it" loophole; the human is on the hook for what they ship, and the point of view in every deliverable is the planner's.
4. **Dynamic on staffing change.** If the planner's staffing changes (rotated off an account, promoted to a different practice, restricted by a client-conflict event, departed), the Co-Pilot's access updates the same day from the same identity-management source. No drift. This matters especially in pitch season when staffing shifts daily and conflict-clearance happens in real time.
5. **Read before write, always.** New connectors start read-only. Write access is turned on per workflow, per system, after the Strategy Operations lead has watched the Co-Pilot draft for a week and confirmed the deliverable quality holds. There is no rush.

---

**The Four Sensitive Surfaces in a Strategy & Planning Team**

These are the surfaces that require extra care on day one:

- **Active pitch information.** A live pitch contains the agency's working hypothesis, the client's RFP (often under NDA), the competitive analysis of which other agencies are pitching, and the financial and team commitments the agency is willing to make. Leakage of any of this - to another planner inside the agency working on a competing brief, to another operating company inside the same holdco, or to a holdco-shared system - is a pitch-killing event and in some cases a contract-breaching one. Active pitch folders must be planner-scoped, never agency-wide or holdco-wide.
- **Client-confidential business data.** Brand audits, segmentation studies, financial performance data, product roadmaps, and category strategies shared by clients under MSA confidentiality clauses. The planner is allowed to see this for their staffed accounts; the Co-Pilot inherits that access exactly and nothing more. Cross-client leakage (a competitor brand's audience insight surfacing in a Co-Pilot session for a different client in the same category) is a confidentiality breach that ends client relationships.
- **Holdco-shared competitive intelligence.** Many holdco agencies maintain shared competitive-intelligence repositories (what competitor agencies have pitched, won, lost; what creative work has been produced). These often contain information from competing operating companies that individual planners may have legitimate access to for one purpose but should not be aggregated by an AI tool. In Phase 1, these stay disconnected from the Co-Pilot.
- **Audience panel and primary research with PII.** Qualitative interview transcripts often contain participant names, locations, employer details, and personal disclosures. Quantitative panel data is usually anonymised but the source files sometimes contain identifying metadata. PII obligations under GDPR, CCPA, and local equivalents apply regardless of whether AI is involved. The Co-Pilot should only see panel data through interfaces that already strip or pseudonymise PII for the planner.

A fifth note: **shared inboxes** (\`strategy\@agency.com\`, \`newbiz\@agency.com\`) follow the same rule as in other departments - the Co-Pilot is connected through individual planner identities, never through a shared identity, so audit-log attribution is clean and Chinese-wall posture is auditable.

---

**Connector Configuration Checklist**

For each system you connect, IT/operations should confirm before go-live, with the Strategy Operations lead and (where applicable) the holdco's risk function co-signing:

- **OAuth scope is minimum-necessary.** Not "full read all client folders," but "read this planner's currently-staffed account folders, their calendar, and their emails for the past 90 days."
- **Account-scoped access is enforced at the platform level.** The Co-Pilot must not be able to read client folders or pitch folders outside the planner's staffing. Test this before go-live by attempting (with a staged test account) to read a folder the planner is not on.
- **Token refresh policy is set.** Tokens expire on a schedule, planners re-authenticate, dormant connections are revoked. Staffing-change events and client-conflict-clearance events should trigger immediate re-scoping.
- **Audit log is flowing.** The Co-Pilot platform's admin console shows every action and is reviewed weekly (at minimum) by the Strategy Operations lead - and the audit log should be retained for the same period as client-confidential project files (often 2 - 7 years depending on the MSA).
- **Retention is configured to the agency's client-confidentiality policy.** How long does the Co-Pilot retain conversation history? It must match (or be shorter than) your existing project-file retention rules, and it must be deletable on client request where the MSA requires it.
- **Data residency is confirmed.** For agencies operating across regions, the platform should be able to confirm data residency matches each client's regulatory requirement (EU client data stays in EU data centres, US client data in US, AU government client data in-country, etc.).
- **Off-boarding is automated.** When a planner leaves the agency, rotates off an account, or is restricted by a client-conflict event, their Co-Pilot access is updated the same hour.
- **Active pitch folders, holdco competitive intelligence repositories, and PII-bearing primary research files are NOT connected** in Phase 1 unless explicitly scoped and signed off by the Head of Strategy and the agency's legal lead.

---

**Human-in-the-Loop on Sensitive Actions**

Some actions need an explicit human approval gate even when the Co-Pilot has write access:

- Drafting any communication to a client CMO, brand lead, or procurement contact - human review mandatory, regardless of whether write access is on for the inbox.
- Drafting any pitch deliverable that conveys the strategic recommendation (positioning, proposition, audience definition, comms architecture) - the human planner authors the recommendation; the Co-Pilot at most helps with structure, scaffolding, or the boilerplate sections.
- Citing any third-party research source (Kantar, Mintel, Forrester, Gartner, Euromonitor, Nielsen, GWI, academic literature) - the human verifies the citation exists, is current, and says what the Co-Pilot claims it says. Frontier models confidently invent these citations regularly.
- Citing or paraphrasing any strategic framework (Byron Sharp, Binet & Field, Mark Ritson, BJ Fogg, jobs-to-be-done, Cialdini, Maslow, brand archetypes) - the human verifies the attribution and the substance, because frontier models routinely garble who said what and which framework actually applies.
- Any client-facing deliverable that names a competitor or asserts a competitive position - human reviews for accuracy and for legal exposure (defamation, false comparison) before send.

The principle: the Co-Pilot helps with the production layer of strategy work, but every recommendation, every cited source, every framework attribution, and every client-facing deliverable goes through the same planner judgement and Strategy Director review as if no AI were involved.

---

**What This Means For You**

- **For the Managing Director / Head of Strategy**: access parity plus account-scoped access means you can confidently say "the Co-Pilot cannot see anything across client accounts or across operating companies, and the strategic recommendation in every deliverable is the planner's." That is the answer to the client-confidentiality question, the competitive-intelligence question, and the holdco-Chinese-wall question.
- **For Operations / IT / Studio Manager**: this is mostly a job of getting account-scoped access working at the platform level, getting the audit log to the Strategy Operations lead weekly, and confirming the active pitch folders, holdco competitive intelligence repositories, and PII-bearing research files stay disconnected. Most platforms support per-folder scoping; the agency-specific configuration is the per-account-staffing rule and (in holdcos) the per-operating-company isolation rule, which usually require custom configuration in Phase 1.
- **For the Planner**: the Co-Pilot will not surprise you with something from another client account or another planner's work that you should not have seen. If it surfaces a deck or a transcript, that is from an account you are staffed on. There is no shadow archive.
- **For the Legal / Risk Lead (Agency or Holdco)**: every Co-Pilot action lands in the audit log under the planner's name, retained for the full client-confidentiality period. Active pitch folders stay disconnected. Holdco competitive intelligence stays disconnected. Primary research with PII stays disconnected. The Co-Pilot is positioned and configured as a productivity assistant, not as a tool that aggregates information across the Chinese walls that holdco governance depends on.

---

**Apply It**

Before the Co-Pilot goes live, IT, the Strategy Operations lead, and the agency's legal lead should jointly run the connector configuration checklist (above) for each system being connected, with special attention to account-scoped access and the disconnection of pitch folders, holdco intelligence repositories, and PII-bearing research. The output is a one-page "Co-Pilot Access Map" the Head of Strategy and the legal lead co-sign. That sign-off is the gate to going live.
