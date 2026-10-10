**Overview**

A Co-Pilot is an extension of the Pitch Lead using it, never a separate identity with extra rights. If the Pitch Lead cannot see a prospect folder, the Co-Pilot cannot see it. If the Pitch Lead is not staffed on a specific pitch, neither the Pitch Lead nor their Co-Pilot can read that pitch's content. This single principle - access parity - is the foundation of every governance decision in this lesson. Get it right on day one and most NDA, conflict-of-interest, and competitive-intelligence risk in your AI rollout disappears. New Business & Pitching has an extra wrinkle that other depts do not: many active pitches are under prospect NDA and many are competitive with prospects the agency is *already* pitching - so the per-pitch access discipline matters more here than almost anywhere else in the agency.

---

**The Access Parity Principle**

The Co-Pilot inherits the user's permissions, exactly. Five practical consequences:

1. **Mirrored access rights.** Whatever the Pitch Lead sees in their CRM, pitch library, case study archive, drive, or inbox, the Co-Pilot sees. Nothing more, nothing less. No "service account" with super-user firm-wide access. No "let it just read all pitches for now and we'll lock it down later."
2. **Pitch-scoped by default.** A Pitch Producer's Co-Pilot sees the pitches they are staffed on; it does not see another Pitch Lead's competitive pitch or a pitch the agency has decided to firewall for conflict reasons. The Co-Pilot's view of the world is the same view as the human's.
3. **Auditable as the human.** Every Co-Pilot action - every CRM note logged, every prospect email drafted, every credentials slide assembled - shows up in audit logs under the Pitch Lead's name. There is no "AI did it" loophole; the human is on the hook for what they ship.
4. **Dynamic on staffing change.** If the Pitch Lead's staffing changes (rotated off a pitch, conflict identified mid-pitch, promoted, departed), the Co-Pilot's access updates the same day from the same identity-management source. No drift. Conflict-driven removals are a real category in New Business work and need to flow through identity-management immediately.
5. **Read before write, always.** New connectors start read-only. Write access is turned on per workflow, per system, after legal has watched the Co-Pilot draft for a week and confirmed the NDA-handling is clean. There is no rush.

---

**The Four Sensitive Surfaces in a New Business Team**

These are the surfaces that require extra care on day one:

- **Prospect NDAs and unreleased prospect content.** Most active pitches are under prospect-side NDA - the prospect's brand strategy, marketing plans, internal commercial data, leadership-team material, and competitive context are shared with the agency in confidence. Cross-pitch leakage (data from Prospect A surfacing in a Co-Pilot session for Prospect B) is an NDA breach that ends the relationship before it begins and can trigger legal action. Connector access must be pitch-scoped, never agency-wide.
- **Conflicting and firewalled pitches.** New Business teams routinely pitch competing brands in the same category - a beverage agency pitching two cola companies, a fintech agency pitching two challenger banks. The agency's response is usually a Chinese-wall firewall between the pitch teams. The Co-Pilot must respect those walls perfectly - a Pitch Lead on the Cola A pitch cannot see Cola B's content, and vice versa, even if both pitches sit in the same agency CRM. Per-pitch (not per-account) scoping is what makes this work.
- **Competitive intelligence and unreleased agency pitch craft.** Your agency's strategic playbooks, pricing frameworks, win-back templates, and pitch-craft IP are competitively sensitive. The Co-Pilot's access to internal pitch IP should be governed - it is fine for Pitch Leads to use it on their own pitches, but it should not be exposable to freelancers, contractors, or pitch-period secondees who do not have permanent IP rights.
- **Sales-intelligence tools and personal data on prospect leaders.** Sales Navigator, ZoomInfo, Apollo, and similar tools contain personal data on prospect leaders (named individuals, contact details, career history). GDPR (for EU prospects) and equivalent laws elsewhere impose obligations on how that data is processed - including by AI tools. Confirm with legal that the platform's data-processing addendum covers personal-data processing under GDPR Article 28, and that retention is set appropriately for prospect data that does not convert.

A fifth note: **shared inboxes** (\`newbusiness\@agency.com\`, \`rfp\@agency.com\`) follow the same rule as in other industries - the Co-Pilot is connected through individual Pitch Lead identities, never through a shared identity, so audit-log attribution is clean. New Business teams often have a shared RFP inbox that everyone monitors; the Co-Pilot connection is per-person, not via the shared mailbox.

---

**Connector Configuration Checklist**

For each system you connect, IT/operations should confirm before go-live, with legal co-signing:

- **OAuth scope is minimum-necessary.** Not "full read all of CRM," but "read this Pitch Lead's assigned pitches, their calendar, and their emails for the past 90 days."
- **Per-pitch scoping is enforced at the platform level.** The Co-Pilot must not be able to read pitch content outside the Pitch Lead's staffing. Test this before go-live by attempting (with a staged test account) to read a pitch the Pitch Lead is not on. Particularly stress-test the conflicting-pitch scenario where Cola A and Cola B both sit in the same CRM.
- **Token refresh policy is set.** Tokens expire on a schedule, Pitch Leads re-authenticate, dormant connections are revoked. Staffing-rotation and conflict-removal events should trigger immediate re-scoping.
- **Audit log is flowing.** The Co-Pilot platform's admin console shows every action and is reviewed weekly (at minimum) by the New Business Operations lead, with legal copied on any flagged events.
- **Retention is configured to your agency's NDA policy.** How long does the Co-Pilot retain conversation history? It must match (or be shorter than) the retention obligations in your prospect NDAs - many NDAs require deletion of confidential information after a defined period or upon request.
- **Data residency is confirmed.** For EU prospect data (or APAC), the platform should be able to confirm data stays in a residency-acceptable region. Many EU prospects ask about this directly in pitch evaluation.
- **Off-boarding is automated.** When a Pitch Lead leaves the agency, rotates off a pitch, is conflicted off mid-pitch, or a freelancer's contract ends, their Co-Pilot access is updated the same hour.
- **Pitch library and case study archive scoping respects IP boundaries.** Read access to internal IP is governed by employment status (permanent vs freelance vs secondee) and confirmed at connector configuration.

---

**Human-in-the-Loop on Sensitive Actions**

Some actions need an explicit human approval gate even when the Co-Pilot has write access:

- Drafting and sending any communication to a prospect - human review mandatory, regardless of whether write access is on for the inbox.
- Any communication that includes NDA-bound content (the prospect's brand strategy, commercial data, leadership-team material) - human review of the draft, with the legal lead consulted on any external sharing.
- Any factual claim in a pitch deck or credentials response - sourced and verified by the human before include (more on this in lesson 6 - fabricated case studies and misattributed wins are a real failure mode).
- Any case study or credentials selection that crosses an NDA boundary (a case study you have permission to discuss in some pitches but not others) - human picks the case study, never the Co-Pilot alone.
- Any pricing, scope-of-work, or commercial terms in a pitch response - human authors and the agency's commercial/legal lead reviews.

The principle: the Co-Pilot helps with the production layer of pitch work, but anything that crosses an NDA boundary or commits the agency commercially goes through the same human judgement and approval process as if no AI were involved.

---

**What This Means For You**

- **For the Managing Director / New Business Lead**: access parity plus per-pitch scoping means you can confidently say "the Co-Pilot cannot see anything across pitches the Pitch Lead is not staffed on, and the conflict firewalls are enforced at the platform level." That is the answer to the NDA question, the conflict-of-interest question, and the "what about freelancers" question.
- **For Operations / IT / Legal**: this is mostly a job of getting per-pitch scoping working at the platform level (harder than per-account scoping - many platforms do account-level by default), getting the audit log to legal weekly, and confirming sales-intelligence tools handle prospect personal data in a GDPR-compatible way. Pitch-period freelancers and secondees need separate identity profiles with time-bounded access.
- **For the Pitch Lead**: the Co-Pilot will not surprise you with something from another pitch that you should not have seen. If it surfaces a prospect dossier or case study, that is from a pitch you are staffed on. There is no shadow archive, and the conflict firewalls are real.
- **For the Legal / Compliance Lead**: every Co-Pilot action lands in the audit log under the Pitch Lead's name, retained for the period your prospect NDAs require. NDA review of the Co-Pilot platform's data-processing addendum is a one-time job at signing; per-pitch scoping plus the audit log give you the forensic posture you need for any post-pitch dispute or breach inquiry.

---

**Apply It**

Before the Co-Pilot goes live, IT and legal should jointly run the connector configuration checklist (above) for each system being connected, with special attention to per-pitch scoping and the conflicting-pitch firewall test. The output is a one-page "Co-Pilot Access Map" the Managing Director and Legal Lead co-sign. That sign-off is the gate to going live.
