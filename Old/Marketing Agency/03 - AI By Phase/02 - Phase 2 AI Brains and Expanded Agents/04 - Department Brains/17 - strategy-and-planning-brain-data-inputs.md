**Overview**

This lesson is the concrete inventory. Not "what is data preparation in principle" (the Data Aggregation and Static Data and Dynamic Data lessons in the by-department view cover that), but the line items: named tool, export or connector pattern, owner role, refresh cadence, sensitivity tag. The Head of Strategy Operations reading this should be able to walk into a 30 minute scoping session tomorrow and list what the Brain ingests, who owns each source, and how often it refreshes.

---

**Source 1: Project Management System**

The spine of the corpus. Who is staffed, what stage, when it shipped.

- **Tool.** Workamajig (most common at independent and mid-size agencies), Asana or Monday for younger shops, Trello at smaller boutiques.
- **Export or connector.** Workamajig API plus CSV export. Asana and Monday have native APIs. Pull project records, status transitions, staffing changes, deadline shifts, kills, plus time entries from Toggl, Harvest, or Float if layered on.
- **Owner role.** Head of Strategy Operations or Studio Manager owns the connector; Account Directors own data quality on their projects.
- **Refresh cadence.** Continuous or hourly.
- **Sensitivity tag.** Per-client access tag. Internal-only on financial fields (margin, rate cards).

---

**Source 2: Strategy Work Archive**

The dept's deliverables. The corpus the Brain reasons over for "what have we done before."

- **Tool.** Google Drive, Dropbox Business, or SharePoint as primary file stores. Notion or Confluence as wiki. Adobe Creative Suite source files (Illustrator architecture maps, Photoshop mood frames). Figma where positioning ladders live there.
- **Export or connector.** Drive APIs (Google Drive, Dropbox, Microsoft Graph for SharePoint). Notion API for wiki. PDF and PPTX extraction at ingest. Figma read API.
- **Owner role.** Strategy Director sets the folder convention and metadata schema. Planning Directors tag at project level; Senior Planners at deliverable level.
- **Refresh cadence.** Continuous via webhook where supported, nightly batch otherwise. Weekly drift checks for new top-level folders.
- **Sensitivity tag.** Per-client access. Non-converted pitch decks get an NDA tag (some MSAs forbid retention).

---

**Source 3: Research Repository**

Where audience-truth content lives in structured form. Highest insight concentration per chunk after the per-client brand systems.

- **Tool.** Dovetail (most common), EnjoyHQ, Aurelius, Reframer.
- **Export or connector.** Dovetail has a full API; EnjoyHQ and Aurelius expose project, insight, and tag exports. Ingest interview transcripts, ethnography write-ups, synthesis docs, tags, linked verbatim media.
- **Owner role.** Senior Strategist or Research Lead owns repository discipline. Junior Planners and freelance researchers tag at capture.
- **Refresh cadence.** Daily.
- **Sensitivity tag.** Per-client access. PII strip at ingest (respondent names, location, employer). Some vendor licences require ingestion-blocked status; tag and respect.

---

**Source 4: Pretest And Brand-Tracking Platforms**

The quant layer pre- and post-launch.

- **Tool.** System1, Kantar Link, Zappi for concept pretest. Latana, Tracksuit, YouGov BrandIndex for brand health.
- **Export or connector.** System1, Kantar Link, and Zappi publish APIs plus scheduled CSV exports. Latana and Tracksuit publish dashboards plus CSV. YouGov BrandIndex API.
- **Owner role.** Strategy Director or Senior Strategist owns interpretation; Head of Strategy Operations owns the connector.
- **Refresh cadence.** Event-driven on concept scoring; weekly batch on brand-tracking waves.
- **Sensitivity tag.** Per-client access. Client-owned trackers route to client-scoped retrieval only.

---

**Source 5: Category And Audience-Data Subscriptions**

The syndicated layer. The licence audit here is the tightest in the whole inventory.

- **Tool.** WARC, Mintel, Kantar, Nielsen, GWI, YouGov, Statista, Pitchly (B2B firmographic). Social listening: Brandwatch, Sprinklr, Sprout Social, Hootsuite Insights.
- **Export or connector.** Most publish APIs but licence terms on AI ingestion differ per platform. Some forbid vector-DB persistence; some allow internal-analysis-only retrieval; a few allow full ingestion.
- **Owner role.** Strategy Director plus Group Account Director plus Finance Director read every licence before ingestion. Head of Strategy Operations runs the connector once cleared.
- **Refresh cadence.** Weekly batch for WARC and Mintel; daily for social listening; event-driven on regulatory feeds.
- **Sensitivity tag.** Per-licence ingestion-permitted plus internal-analysis-only where applicable. Cross-account access on non-rivalrous panel data.

---

**Source 6: Meeting Transcripts**

The unstructured human layer. Where the reasoning decks never capture lives.

- **Tool.** Granola, Otter, Read AI, Fireflies, Zoom AI summaries, Microsoft Teams summaries. Loom for async walk-throughs.
- **Export or connector.** Granola, Otter, Fireflies all expose APIs and webhooks. Zoom and Teams via Zoom API and Microsoft Graph. Loom via Loom API.
- **Owner role.** Senior Producer or Studio Manager owns the capture habit per session type. Strategy Director owns audit-interview pipeline (different consent requirements). Account Managers own client-meeting consent at booking.
- **Refresh cadence.** Continuous at the vendor; Brain ingest daily.
- **Sensitivity tag.** Per-client access. PII strip on audit interviews and consumer conversations. Internal-only on pitch rehearsals, post-mortems, career conversations. Explicit consent gate where the MSA requires it.

---

**Source 7: Slack And Teams Archives**

The in-flight chatter.

- **Tool.** Slack (most common at independents), Microsoft Teams (holding-company subsidiaries).
- **Export or connector.** Slack export plus Slack Connect; Teams via Microsoft Graph. Scope to client account channels and planning discipline channels. Exclude DMs and leadership channels.
- **Owner role.** Head of Strategy Operations owns scoping; Strategy Director sets the inclusion list.
- **Refresh cadence.** Daily batch.
- **Sensitivity tag.** Per-client channel scoping. Internal-only on planning discipline channels. Explicit exclude on DMs and any People-team or Finance-team channel.

---

**Source 8: Survey And Custom Quant Platforms**

Where bespoke client quant lives.

- **Tool.** Qualtrics, SurveyMonkey, Typeform, Pollfish.
- **Export or connector.** Qualtrics and SurveyMonkey both publish APIs. Typeform via webhook. Pollfish via the platform's reporting layer.
- **Owner role.** Senior Strategist plus the lead Planner on each engagement.
- **Refresh cadence.** Event-driven on wave completion.
- **Sensitivity tag.** Per-client access. PII strip on respondent identifying fields.

---

**Source 9: Media And Influencer Platforms**

Included where the dept owns comms architecture and media-mix planning.

- **Tool.** Google Ads, Meta Ads Manager, LinkedIn Campaign Manager, TikTok Ads, Mediaocean for plan-and-bill. Tagger and Aspire for influencer history. Cision and Muck Rack for PR.
- **Export or connector.** Each platform publishes API and CSV exports. Mediaocean has its own connector network.
- **Owner role.** Media Director or PR Director where the dept includes those leads; otherwise the lead Account Director.
- **Refresh cadence.** Daily batch on spend, performance, and PR pickup. Weekly on creator history.
- **Sensitivity tag.** Per-client access. Cross-account on syndicated (Cision outlet data); per-client only on owned (campaign spend, influencer history).

---

**Source 10: External Web And Regulatory Feeds**

The category-watch layer.

- **Tool.** Web search via an enterprise search API; agency-curated news feeds in Notion or Slack; regulatory feeds for the Advertising Standards Authority (UK), FTC Endorsement Guides (US), CARU, BBB National Programs, EU AI Act guidance for generative artefacts, COPPA, GDPR and CCPA enforcement updates, IAB standards, AdChoices, GARM brand-safety frameworks.
- **Export or connector.** Web search via vetted API. Regulator feeds via RSS or site polling.
- **Owner role.** Strategy Director plus PR Director on regulatory feeds; Senior Strategist or AI Champion on web-search scope.
- **Refresh cadence.** Daily on regulatory feeds; on-demand on web search at query time.
- **Sensitivity tag.** None at ingest. Per-query tagging if the search retrieves client-sensitive context.

---

**Sensitivity Tagging Convention**

Every chunk gets at least three tags before it lands in the vector store. The retriever filters on them before similarity search runs.

- **Per-client access tag.** Client code from the project management system. Drives competitive-account separation.
- **Per-role access tag.** Org-admin, AI-lead, Strategy Director, Planning Director, Senior Planner, Junior Planner, Researcher, Head of People, Finance Director. Drives sensitive-content scoping.
- **Per-licence tag.** Internal-analysis-only, vector-DB-permitted, no-AI-ingestion. Drives panel-licence and MSA compliance.

A fourth tag on respondent-facing content: PII-stripped flag confirming removal at ingest. If absent, retrieval refuses the chunk.

---

**Refresh Cadence Summary**

To make scheduling concrete:

- **Continuous or hourly.** Project management system, strategy work archive webhooks, meeting transcript vendor sync.
- **Daily batch.** Research repository, social listening, Slack and Teams archives, media platforms, transcript ingest into the Brain, regulatory feeds.
- **Event-driven.** Pretest scoring landings, brand-tracking wave publishes, custom quant wave completions.
- **Weekly batch.** Syndicated category subscriptions (WARC, Mintel), Tagger and Aspire creator history, drift checks on schema and folder conventions.
- **Quarterly.** Static data refresh on agency information, planner profiles, the strategic playbook, the dept's KPIs. Plus client-event-triggered refresh on per-client brand systems.

Maintenance discipline lives in the Brain Refresh & Maintenance lesson in the by-department view.

---

**What This Means For You**

- **For the Chief Strategy Officer**: the panel-licence audit and the MSA audit are the two non-negotiables before ingestion. Greenlight only after legal has read both.
- **For the Strategy Director / Head of Planning**: the metadata schema is yours. Folder convention, deliverable types, audience tagging, status, planner-lead tagging. Without it the Brain cannot retrieve precisely.
- **For the Head of Strategy Operations / Studio Manager**: you own the connector build, refresh schedules, drift checks, and sensitivity-tag convention. Sources 1, 2, 3, 6, 7 are week one; 4, 5, 8 follow once licences are cleared.
- **For the Senior Strategists and Planning Directors**: per-client brand system tagging, audit-transcript PII scoping, pretest schema run through you. Block weeks 2 to 4 of the build.
- **For the Group Account Directors and Account Directors**: client consent on transcription and MSA carve-outs sit with you. No ingestion until consent is recorded.
- **For the AI Champion**: validate that the chosen connectors actually support the cadences above. Some Workamajig and Mediaocean integrations are batch-only; plan accordingly.
- **For the Skeptical Veteran Planner**: nothing about your daily work changes. The inventory exists so the Brain knows where to look when a Sub Agent queries it.

---

**Apply It**

Run a 90 minute inventory session this week with the Head of Strategy Operations, the Strategy Director, and the AI Champion. Walk the 10 sources. For each: confirm the tool, name the owner, agree the cadence, set the sensitivity tags. Output is a one-page table the build team works from. Lesson 3 covers the workflows that result; the Data Aggregation, Static Data, and Dynamic Data lessons in the by-department view hold the depth.
