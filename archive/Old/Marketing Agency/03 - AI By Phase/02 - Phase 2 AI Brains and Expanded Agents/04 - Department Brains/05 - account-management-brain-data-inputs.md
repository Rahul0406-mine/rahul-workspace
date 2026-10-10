**Overview**

This is the concrete data inventory for the Account Management Brain. Every entry below names the source tool, the connector or export pattern, the owner role, the refresh cadence, and the sensitivity tag. The AD, account-ops lead, or Head of Account Management reading this should be able to write the ingestion plan tomorrow. The strategic argument lives in the Data Aggregation & Preparation lesson in the by-department view; the deep static vs dynamic breakdown lives in the Static Data and Dynamic Data lessons in the same view.

---

**The Spine: CRM and Agency Management System**

- **CRM (Salesforce, HubSpot, Pipedrive).** Account records, contact roster with role and decision power, opportunity history, renewal dates, contract values, account-team staffing, activity logs. API connector on a 6-hour refresh, webhook listeners on contact role change, renewal date change, account-team change. Owner: account-ops lead with AD or GAD signing off on per-account record quality. Sensitivity: account-confidential, scoped by existing CRM role permissions.
- **Agency management system (Workamajig, Function Point, Synergist, Scoro, Mavenlink).** SOWs, change orders, project hours actual vs estimated, billable utilisation, retainer consumption, profitability snapshots. API daily, separate weekly margin extract on a different access tag. Owner: account ops or finance partnership. SOWs and change orders are AD-and-above; margin and profitability are leadership-only.

These two get the Brain to roughly half its eventual value. Everything below is incremental capability.

---

**Client Meeting Transcripts**

The single highest-value unstructured input.

- **Otter, Granola, Read, Fireflies, Zoom AI, Microsoft Teams summaries.** Status calls, QBRs, kickoffs, executive check-ins, escalation calls, renewal conversations. Vendor API or calendar-integrated capture. Real-time landing, 24-hour indexing delay so the AD can redact or flag.
- **Owner.** Lead AD on each account signs off on whether a meeting is captured. Account ops runs the pipeline. Default for status calls and QBRs; opt-in for escalation and renewal-strategy calls; never for legal-privileged conversations.
- **Sensitivity.** Status calls are account-team visible. Escalation and renewal-strategy transcripts are AD-and-above. Exec-sponsor calls with the client CMO or CFO are GAD-and-above.

Start with the top 15 accounts. Status calls plus QBRs only. Escalation and renewal calls in wave two.

---

**Contracts and Document Management**

- **Ironclad, ContractWorks, DocuSign CLM, SharePoint.** MSAs, SOWs, addenda, NDAs, DPAs, renewal terms, exclusivity clauses, competing-brand conflict carve-outs, IP carve-outs, AI-clause language. CLM API on execution and amendment, quarterly bulk refresh to catch anything filed outside the CLM.
- **Owner.** Legal or operations lead, with the relevant AD signing off on per-account scope. The MSA-audit scope from the Brain kickoff lives here.
- **Sensitivity.** AD-and-above on contract bodies, leadership-only on commercial terms and exclusivity clauses.

Needs clause-aware chunking. A randomly split indemnification clause loses its meaning.

---

**Email Archive**

- **Gmail or Outlook.** Client correspondence, escalation threads, scope conversations, renewal negotiations, payment-issue threads. Google Workspace or Microsoft Graph API. Daily refresh with per-account opt-in.
- **Owner.** Account ops runs the pipeline. Head of Account Management defines the opt-in policy. Each lead AD opts each account in.
- **Sensitivity.** Account-team visible by default; escalation and renewal threads AD-and-above. Some agencies exclude email entirely in Year 1.

Plan a per-client right-to-delete workflow before this source goes live.

---

**Slack and Teams Channels**

- **Slack, Microsoft Teams.** Internal account channels, client-facing shared channels, Slack Connect channels. Workspace export or Slack API on 12-hour refresh. Shared channels need client permission per Slack Connect terms.
- **Owner.** Account ops with lead AD opting each channel in or out.
- **Sensitivity.** Internal channels AD-and-above. Shared channels follow account-team access. Slackbot, system messages, calendar holds, internal-celebration threads filtered at ingestion.

Tag every chunk internal-only or shared-with-client. Cross-pollination is the most common access-control failure mode.

---

**Finance and Billing Data**

- **NetSuite, QuickBooks, Xero, Harvest, Float, Toggl.** Invoiced vs billed vs collected, payment timing, write-offs, margin per account, retainer consumption, freelancer loadout. Time-tracking (Toggl, Harvest, Float) feeds utilisation. Daily refresh for invoicing, weekly for margin.
- **Owner.** CFO or Finance Director with account ops.
- **Sensitivity.** Leadership-only for margin and profitability. AD-and-above for invoiced and collected. Many agencies exclude per-account margin in Year 1.

Makes scope-creep detection and profitability questions answerable, and the source most likely to surface as a client carve-out.

---

**NPS, CSAT, and Survey Data**

- **Delighted, AskNicely, Qualtrics.** Survey responses, NPS scores, CSAT scores, qualitative comments. Vendor API on survey close, weekly trend refresh.
- **Owner.** Account ops or client experience lead. Head of Client Service uses these for cross-portfolio review.
- **Sensitivity.** Aggregated scores account-team visible. Verbatim client comments AD-and-above.

Small volume, high signal density. Especially valuable for the churn-signal Sub Agent.

---

**Status Reports, QBR Decks, and Account Plans**

- **Google Drive, Dropbox, SharePoint, Notion.** Status reports, QBR decks, account plans, account-review decks, internal post-mortems. Drive API with bulk historical backfill at kickoff, then event-triggered refresh on file modification.
- **Owner.** Lead AD on each account owns per-account file hygiene. Account ops owns the pipeline.
- **Sensitivity.** Status reports account-team visible. Internal post-mortems and account-review decks AD-and-above. QBR-decks-with-margin variants leadership-only.

Pair this source with meeting transcripts for full context. The Brain reads decks but cannot infer the reasoning behind a slide.

---

**Per-Client Account Profiles**

The most valuable per-effort static content in the Brain. Built in the Phase 2 kickoff sprint.

- **Format.** One curated markdown bundle per active client: contact roster (role, decision power, sentiment, last interaction), exec-sponsor mapping, contract summary, historical context (kickoff, biggest wins, biggest pain points, escalation history), commercial pattern, stakeholder preferences (meeting cadence, reporting style, what they push back on).
- **Owner.** Lead AD writes the first version through structured interviews with the GAD and account team. Account ops runs the template.
- **Refresh.** Quarterly. Event-triggered on contact-roster changes, contract amendments, at-risk-flagging events.
- **Sensitivity.** AD-and-above. Exec-sponsor mapping and renewal-strategy notes GAD-and-above.

These profiles make the Brain answer "what is the right opening line for this CMO" instead of "what is a generic CMO opener."

---

**Agency Information and Playbook**

- **Internal docs (Notion, Confluence, Google Docs).** Office locations, leadership bios, agency positioning, capability docs, client roster, awards history. Account management playbook: kickoff template, status-report template, QBR framework, change-order template, escalation procedure, renewal motion playbook, exec-sponsor protocol, at-risk recovery procedure, post-mortem template.
- **Owner.** Managing Director or Head of Client Service for agency info. Head of Account Management for the playbook.
- **Refresh.** Quarterly.
- **Sensitivity.** All-staff for agency info. Account-team visible for the playbook. Internal-only on revenue ranges.

---

**Account Team Profiles**

- **Format.** One document per role-holder (MD, Group AD, AD, AM, Account Executive, Account Coordinator, Senior Producer, Strategy Director, Talent Booker). Title, tenure, category strengths, client-type fit, notable accounts, retention track record, NPS and CSAT pattern.
- **Owner.** Account ops with Head of People sign-off.
- **Refresh.** Annual, event triggers on hire, departure, promotion, role change.
- **Sensitivity.** Leadership and account-ops only.

---

**External and Public Data**

- **Internet research (client news, exec moves, public filings, LinkedIn activity).** Same web research connector the Phase 1 Co-Pilot uses. Per-client watchlists scoped to the contacts in the per-client account profile.
- **Owner.** Account ops with lead AD signing off on watchlist scope.
- **Sensitivity.** Public data, but the watchlist itself is internal-only.

Powers exec-move detection in the churn-signal Sub Agent. Easiest source to enable.

---

**Sources Most Agencies Exclude In Year 1**

- Per-account margin and profitability (often added Year 2 with leadership-only retrieval)
- Lost-pitch decks and lost-pitch transcripts (NDA exposure)
- Account-team compensation data
- Slack DMs
- Anything under a client-specific AI carve-out (identified during the MSA audit and scoped out)

Documenting what is excluded matters as much as documenting what is included.

---

**Compliance Anchors To Tag Every Chunk Against**

Every chunk lands with compliance metadata: ASA (UK) and FTC Endorsement Guides (US) on regulated categories (alcohol, gambling, financial services, kids); GDPR and UK GDPR with residency controls; CCPA on California-resident data; CARU and COPPA on kids work; EU AI Act on generative artefacts; competing-brand conflict policy plus NDA walls on accounts with category exclusivity. NDA wall tagging is the single most important Account Management access control.

---

**What This Means For You**

- **For the Head of Account Management and Account Operations.** You own this inventory. The CRM-plus-Workamajig-plus-top-15-transcripts spine gets the Brain to 60 to 70% of value. Sequence the rest as incremental capability and incremental risk.
- **For the Managing Director and Head of Client Service.** The MSA-audit scope, the per-client right-to-delete workflow, and the leadership-only access tag on margin data are the three governance commitments to make explicitly before any data enters the corpus.
- **For Account Directors and Group Account Directors.** Your sign-off is the gate on transcript ingestion, email opt-in, per-client profile depth, and watchlist scope per account. Block calendar for the per-account walk-through.
- **For the CFO and Finance Director.** Decide whether margin and profitability enter the Brain in Year 1. If yes, scope retrieval to leadership only and review quarterly.
- **For Senior Producers and the Head of Studio.** Workamajig hours, utilisation, and retainer consumption are the data points your conversations will start running on. Confirm field mappings match what the studio books to.
- **For the PR Director, Media Director, and Strategy Director.** Cision, Muck Rack, Brandwatch, Sprinklr, Sprout Social, Mediaocean, Google Ads, Meta Ads Manager, LinkedIn Campaign Manager, and TikTok Ads sit in adjacent dept Brains. Flag what you want visible to the AD layer where cross-dept sharing is consented.
- **For the Head of New Business.** Brain-surfaced pitch-and-win patterns from retained accounts become pitch material. Plan for the cross-pollination.

---

**Apply It**

Take this lesson into a 90-minute working session with the Head of Account Management, the account-ops lead, and one senior AD. Walk every source. For each, write the owner name, connector or export method, refresh cadence, and sensitivity tag in a spreadsheet. Mark the three sources you will ingest in wave one (almost always CRM, Workamajig, top-15 transcripts). Mark the sources you are excluding in Year 1 and write why. That spreadsheet is the operational scope of the build. Pair it with the Data Aggregation & Preparation lesson in the by-department view, which walks the four-step prep process (collect, normalise, dedupe, tag) for each source.
