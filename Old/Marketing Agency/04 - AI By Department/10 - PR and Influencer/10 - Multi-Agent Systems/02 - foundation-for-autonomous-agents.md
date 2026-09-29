**Overview**

Phase 3 introduces a Multi-Agent System surface to your PR & Influencer dept. This is the moment your Sub Agents stop running in isolation and start coordinating under a dept orchestrator, against end-to-end PR and creator workflows, with explicit policy and human-in-the-loop gates. This lesson sets the foundation for the dept's Phase 3 build: what an autonomous agent is inside a PR & Influencer team, how it differs from the Co-Pilot the PR Account Managers and Influencer Coordinators use in Phase 1 and the PR & Influencer Brain you built in Phase 2, what "autonomous" actually means when journalist relationships and creator contracts are at stake, and why the right unit of Phase 3 work for this dept is the dept orchestrator coordinating existing Sub Agents.

---

**The Three Surfaces, Now With Coordination Inside PR & Influencer**

Your PR & Influencer dept has shipped two surfaces. Phase 3 adds the third.

- **Co-Pilot (Phase 1).** Chat-driven assistant inside individual workflows. One pitch draft, one journalist research note, one influencer-vetting summary at a time. ChatGPT and Claude for PR Account Managers, Muck Rack and Cision Co-Pilot for journalist research, Tagger or CreatorIQ Co-Pilot for influencer discovery, Granola or Otter on internal calls.
- **PR & Influencer Brain (Phase 2).** Dept-level intelligence layer with persistent memory. Identity-aware, audit-logged, role-scoped, NDA-respecting. Holds the journalist relationship corpus (past beats, recent stories, response patterns), the influencer roster (rate cards, contract terms, performance by platform), spokespeople lists, disclosure-language library, embargo house rules, coverage and sentiment history.
- **Multi-Agent System (Phase 3).** Sub Agents coordinated by a dept orchestrator into end-to-end PR and influencer workflows. The Chief Agent sits above the dept orchestrators and routes cross-dept work.

Sub Agents are the cross-phase axis. Phase 1 ships the first 4 to 6 scoped Sub Agents with heavy HITL. Phase 2 expands the set so each reads from the Brain. Phase 3 introduces the orchestrator pattern: a dept-level coordinator that calls multiple existing Sub Agents in sequence or parallel against a full workflow under policy.

---

**What "Autonomous" Means Inside PR & Influencer**

Autonomy is a continuum, not a switch. The platform models three levels; PR & Influencer sits mostly at L1 with selective L2 because the dept's outputs touch journalist relationships and regulator-grounded disclosure.

- **L1 - Propose only.** The Sub Agent drafts, the PR Director or Influencer Lead approves before anything reaches a journalist, a creator, or a client. Phase 1 and early Phase 2 default. Every pitch, every paid-partnership brief, every embargo confirmation, every crisis holding statement sits in a review queue. The PR Director, Senior PR Account Manager, and Influencer Lead approve.
- **L2 - Act within policy, review out-of-band.** The Sub Agent acts inside an explicit policy envelope (approved influencer roster, approved disclosure language per region, approved coverage-monitoring keyword set, approved sentiment thresholds) and only out-of-band cases come back for human review. Used in Phase 3 for narrow, low-risk loops: daily coverage-clip pulls, internal sentiment dashboards, influencer-content-status tracking, embargo-window monitoring, weekly performance summaries.
- **L3 - Act and notify.** The Sub Agent acts and the responsible human sees the result on a dashboard. Used sparingly inside this dept: meeting reminders, file delivery confirmations, internal Slack pings on new coverage clips. Never on journalist-facing comms. Never on creator-facing briefs. Never on client crisis statements. Never on paid-partnership disclosures.

Most PR & Influencer Phase 3 work lives at L1 for anything that touches a journalist, a creator, or a client, and at L2 for the internal monitoring, tracking, and reporting work. The big shift from Phase 2 is not "the agent now pitches alone," it is "the PR Director approves the policy bands once a month and the orchestrator runs against them daily."

---

**Why PR & Influencer Has Its Own Phase 3 Constraints**

The dept has constraints that shape every orchestrator design.

- **Journalist relationships are the moat.** Phase 3 orchestrators must treat journalist relationship history as a hard input on every pitch draft. A pitch-draft Sub Agent that ignores a journalist's stated dislike of embargoed pitches, or pitches a story to a beat they moved off three years ago, burns the relationship in one send.
- **Regulator-grounded paid-partnership disclosure is non-negotiable.** FTC endorsement guides in the US, ASA / CAP rules in the UK, ACCC guidance in AU, platform-specific labels (Instagram Paid Partnership tag, TikTok Branded Content toggle, YouTube paid-promotion disclosure). The disclosure-language library lives in the Brain and every creator-facing draft pulls from it.
- **Embargo and exclusive integrity.** An orchestrator that leaks an embargo through a coverage-monitoring keyword alert, or sends an exclusive pitch to a second outlet, breaks the agency's standing with the press in one incident.
- **Talent and creator NDAs.** Celebrity partnerships, creator exclusivity clauses, fee confidentiality, brand-category exclusion windows. The Brain enforces these at the retrieval layer; the orchestrator inherits them.
- **Crisis sensitivity and AI-output stigma.** A client whose crisis statement is visibly AI-templated loses trust in one news cycle. Crisis orchestrators must be calibrated by the PR Director and tested against fire-drill scenarios before they touch a real incident.

---

**What Phase 3 Looks Like in Practice for PR & Influencer**

A dept past 12 people usually ships two orchestrators in Phase 3, with a third following once the first two are stable:

- **Press Pitch orchestrator.** Coordinates journalist-list builder, pitch-draft, embargo-tracking, follow-up-cadence, and coverage-monitoring Sub Agents end-to-end. L1 on every journalist-facing draft; L2 on internal coverage monitoring.
- **Influencer Campaign orchestrator.** Coordinates influencer-shortlist, contract-and-rate-card, disclosure-language, brief-pack, content-review, and post-campaign-reporting Sub Agents. L1 on creator-facing comms; L2 on internal tracking.
- **PR Crisis Response orchestrator (year two).** Coordinates issue-detection, stakeholder-map, holding-statement-draft, and Q\&A-rehearsal Sub Agents. L1 throughout. Ships only after Press Pitch and Influencer Campaign have a clean record.

---

**Where the Orchestrator Lives in PR & Influencer's Stack**

The orchestrator is not a new vendor purchase. It is a coordination layer that calls existing pieces:

- **The PR & Influencer Brain underneath.** The orchestrator reads the Brain before every step. No Brain, no orchestrator.
- **The Sub Agents above.** The orchestrator calls existing PR & Influencer Sub Agents. It composes them, it does not replace them.
- **The connector layer.** Muck Rack, Cision, Meltwater, Tagger, CreatorIQ, Aspire, the contract management tool, Asana / Monday / Wrike, Slack, the client's spokesperson calendar, the coverage feed. Ideally MCP-compliant.
- **Identity and audit.** Entra ID, Okta, or Google Workspace for identity; the LLM gateway for prompt routing, audit logging, and per-action provenance. Every step is logged with who triggered it, which Sub Agent ran, what was retrieved, what disclosure-language corpus grounded the draft, and which human approved.

---

**What This Means For You**

- **For the PR Director / Head of PR.** Phase 3 is where AI shows up in your dept's economics, not just pitch productivity. Pitch-list build, follow-up chase, morning clip pull, weekly sentiment summary: orchestrator-driven now. Freed-up hours move to journalist-relationship craft, spokesperson prep, and awards-PR storytelling. Plan one orchestrator in year one, not two.
- **For the Influencer Lead.** Your Influencer Campaign orchestrator is yours to own. Disclosure-language grounding, creator-onboarding policy, and platform-specific approval gates are your call. Get your most cautious Senior Influencer Manager and the Studio Operations Lead to sign off before any creator-facing cascade runs.
- **For the Studio Operations Lead.** PR & Influencer Phase 3 is mostly a policy and audit project. Every L2 loop needs a written policy envelope, a documented HITL gate, and a logged audit trail. FTC / ASA / ACCC disclosure clauses are gating criteria for go-live on Influencer Campaign.
- **For the AI Champion.** Ship Press Pitch first, prove the pattern, ship Influencer Campaign second, then earn the crisis orchestrator. The first is the template; the second is 30 to 50 percent cheaper.
- **For the Senior PR Account Manager and Influencer Coordinator.** Your day shifts from "log in to four systems, chase three follow-ups, pull clips by hand, write the weekly recap" to "approve policy on Monday, review exceptions through the week, spend the freed hours on the journalist coffee, the creator chemistry call, and the awards-PR craft."

---

**Apply It**

Pick the one workflow that, if orchestrator-driven against the Brain, would move your quarter most. Most PR Directors pick Press Pitch on a major launch; most Influencer Leads pick a multi-creator paid-partnership campaign. Write it in plain English: trigger, steps, decision points, approvals, which Brain grounding is non-negotiable, where the disclosure-language library plugs in. If you cannot name one, the PR & Influencer Brain is still where the leverage is.
