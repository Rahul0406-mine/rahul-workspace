**Overview**

Dynamic data is the live operational layer of the Account Management Brain. Where static data (lesson 3) tells the Brain who the agency is and what each client's account profile actually is, dynamic data tells the Brain what is happening across the book right now - which scopes are creeping, which clients went quiet in the last 30 days, which QBRs landed and which sandbagged, what the procurement market is doing this week. Without dynamic data the Brain answers from history alone; with it, the Brain becomes a real-time retention partner that surfaces what changed this morning and what it means for the accounts in flight.

---

**The Three Streams of Dynamic Data**

Dynamic data for an Account Management Brain breaks into three streams:

- **Software integrations.** The continuous data flowing in from the tools the dept uses every day - CRM activity, agency management system updates, finance and billing events, NPS/CSAT pulses, Slack channels, calendar entries, contract management events. This is the structured, machine-generated layer.
- **Meeting records.** Transcripts and summaries from status calls, QBRs, kickoffs, executive check-ins, escalation conversations, renewal negotiations, internal account reviews. This is the unstructured, human-generated layer that captures the qualitative context - sentiment, concerns, signals, the actual words the client used.
- **Internet research.** External signals the dept needs to stay current - client company news, exec moves on the client side, category procurement trends, client funding events, public-company filings for relevant accounts, regulatory shifts that affect the client's industry.

Each stream has its own capture pipeline, refresh cadence, and quality treatment. Below.

---

**Stream 1: Software Integrations**

The structured operational data, pulled continuously from the dept's daily tools:

- **CRM activity (Salesforce, HubSpot, Pipedrive).** New contacts, opportunity stage changes, renewal-date proximity, account-team changes, logged activities. Answers "which accounts have had no logged activity in 30+ days" and "which renewals are inside the 90-day window."
- **Agency management system events (Workamajig, Function Point, Synergist, Scoro).** New SOWs and change orders, project hour burn rates, retainer consumption pacing, billable utilisation. Surfaces scope creep and at-risk delivery in real time.
- **Finance and billing events (NetSuite, QuickBooks, Xero, Harvest, Float).** Invoices raised, payments received, DSO by account, write-offs, margin pulse. Often the earliest churn signal: payment timing drift before relationship signal.
- **NPS / CSAT pulses (Delighted, AskNicely, Qualtrics).** Quantitative scores plus qualitative comments. Surfaces sentiment shift earlier than relationship-driven signals catch it.
- **Slack / Teams channels.** Internal account channels, client-facing shared channels, Slack Connect channels (with access scoping). Captures the off-handed observations the structured systems never record.
- **Contract management events (Ironclad, ContractWorks, DocuSign CLM).** Renewal-window triggers, amendment workflows, signature status, MSA expiry. Drives the renewal-prep timeline.
- **Calendar.** QBR slots, status calls, exec check-ins, client meeting cadence. Surfaces meeting-frequency drift - one of the strongest leading churn signals.

For each integration, the prep work is: API access (most tools have one), connector configuration through your platform, scope-of-data agreement (what the Brain reads vs ignores - critical for Slack DMs and AD-only channels), and refresh frequency (lesson 6 covers cadences).

---

**Stream 2: Meeting Records**

The unstructured human layer. This is where the most valuable Brain content lives because it contains the qualitative tone of the client relationship, sentiment shifts, the actual words the client used, the unspoken concerns - context that never makes it into a CRM activity log or a status report:

- **Status calls (weekly or bi-weekly).** What was discussed, what concerns the client surfaced. Teaches the Brain to recognise tone shifts week to week.
- **Quarterly business reviews (QBRs).** What the client praised, pushed on, asked for next. Surfaces strategic-level shifts and is the highest-value meeting type to capture systematically.
- **Kickoffs.** Client anxieties, what success looks like to the client team, what the AD team committed to. Grounds every subsequent account decision in the original ambition.
- **Executive check-ins and exec-sponsor calls.** Often the earliest place a churn signal surfaces - a CMO mentions board pressure, a CFO references a CFO-to-CFO conversation with a competing agency. Capture religiously.
- **Escalation conversations and recovery calls.** What went wrong, what the client said in their own words, what the agency committed to do. The most important record type for the post-mortem corpus.
- **Renewal conversations.** Opening positions, push-back patterns, what was traded, what was conceded. Builds the renewal-pattern memory the Brain uses for analogue accounts.
- **Internal account reviews.** Weekly traffic, monthly account-health, quarterly portfolio reviews. The AD team's own assessment, often more honest about risk than client-facing material.

Capture mechanisms are mature in 2025 - 2026: Otter, Granola, Read, Fireflies, Zoom AI summaries, Microsoft Teams summaries. Pick one tool for the agency, get team buy-in (with explicit client consent where required by MSA), and route transcripts to a drive folder the Brain reads. For client-confidential renewal conversations and escalations, route to a per-client access-scoped folder.

---

**Stream 3: Internet Research**

External signals the dept needs without an internal source:

- **Client company news (Google Alerts, Crunchbase, news APIs, Feedly).** Funding rounds, exec hires, product launches, layoffs, M\&A, earnings calls, 10-K and 10-Q filings. Affects retention probability and informs QBR talking points.
- **Exec moves on the client side (LinkedIn Sales Navigator, news monitoring).** CMO transitions, CFO moves, head-of-procurement changes. The biggest predictor of an at-risk renewal: a new CMO almost always re-evaluates incumbent agencies in the first 6 months.
- **Category procurement trends and rate cards.** What agencies are charging, what RFPs are circulating, what procurement-pressure stories are surfacing. Calibrates renewal asks.
- **Competitive agency activity.** Which agencies are winning and losing in the category, which have leadership turnover. Useful for "who else is the client likely talking to."
- **Regulatory shifts that affect the client's industry.** Banking, healthcare, food and beverage, gaming, public sector all have regulatory dynamics that change marketing posture. Catches them so a missed shift does not become a renewal surprise.
- **Industry awards and recognition for clients.** When a client's CMO gets shortlisted, when the brand wins external recognition. Material for QBR narrative and renewal pitch.

Capture pipelines: RSS feeds, purchased data subscriptions (Crunchbase, ZoomInfo, Sales Navigator), manual flagging by account-ops or the AD on each top account, news monitoring tools (Google Alerts, Feedly, Brandwatch). Volume is lower than the other two streams; quality and recency are what matter, especially for the exec-moves signal which can shift renewal probability by 20 - 40 points.

---

**Best Practices for Dynamic Data**

- **Start with the two streams that pay back fastest.** For most agencies, software integrations (CRM + agency management + finance) and meeting records (status calls + QBRs) are the highest value. Internet research comes in waves 2 - 3 of the rollout, with the exec-moves signal prioritised first because it shifts retention probability most.
- **Set refresh cadences explicitly.** CRM activity refreshes hourly. Agency management system events daily. Finance events daily. NPS/CSAT pulses on completion. Meeting transcripts on completion. Slack archives daily. Internet research daily for client news, weekly for category trends. Lesson 6 covers maintenance in detail.
- **Filter the noise.** Not every CRM activity record matters (auto-status syncs, system-generated reminders). Not every Slack message needs ingestion (lunch threads, gifs). Not every meeting transcript needs ingestion (5-minute scheduling calls). Filter aggressively so the Brain's signal-to-noise ratio stays high.
- **Handle client confidentiality at ingest, not later.** Apply consent flags to meeting transcripts where the client has not consented to AI processing. Apply per-client access tags so cross-account leakage is impossible (an AD on the Coca-Cola account should not retrieve Pepsi content under any retrieval pattern). Lesson 5 covers how this is implemented.
- **Plan for failure.** Connectors break. Transcripts fail to upload. CRM rate-limits exports. Build monitoring so the account-ops lead knows when the Brain's freshness is degrading - because a Brain that thinks an account has gone quiet when it has actually gone busy is worse than no Brain.

---

**What This Means For You**

- **For the Managing Director / Head of Client Service**: dynamic data is where the Brain's operational value lives, especially for churn detection. The investment is mostly capture infrastructure - meeting transcription, CRM and agency management connector wiring, exec-moves monitoring. Once set up, the Brain stays current automatically and surfaces signals you would otherwise miss.
- **For the Head of Account Management / Account Operations**: this is the heavier engineering part. Connector configuration, transcript pipelines, Slack access scoping, cross-account access control, monitoring, refresh cadences. Cross-account leakage is the highest-stakes failure mode - build access tags into ingest, not retrieval.
- **For Account Directors and Group Account Directors**: get into the habit of routing status-call and QBR transcripts to the Brain folder. The agency's retention intelligence depends on it. Also be honest in internal account reviews - the Brain learns from them.
- **For Account Managers and Account Coordinators**: assume your client transcripts go into the Brain. Practise saying things on call you'd be comfortable having captured - same standard as if your GAD were in the room. The Brain only sees records you would have access to, but team-wide visibility on AD-flagged signals is the design.

---

**Apply It**

Pick the two highest-value dynamic streams (CRM + agency management + finance, then status-call and QBR transcripts) and stand up the capture pipelines. Set refresh cadences for each. The Brain becomes operationally useful the day these pipelines run reliably. Add the exec-moves monitoring signal in week 4 - it pays back the fastest of any dynamic data stream on retention. Lesson 5 (RAG Architecture) covers how the Brain retrieves from this data to answer questions.
