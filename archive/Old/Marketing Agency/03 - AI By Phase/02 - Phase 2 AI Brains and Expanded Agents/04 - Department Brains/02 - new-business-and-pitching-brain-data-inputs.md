**Overview**

This lesson is the concrete inventory of what feeds the New Business & Pitching Brain. The by-department view of New Business & Pitching Brain splits this into two longer lessons (static data and dynamic data) with the theory, prep process, and privacy considerations. This one is more operational: tool, export pattern, owner role, refresh cadence, sensitivity tag, for each input. The Account Director, new-business operations lead, or Senior Strategist reading this should be able to write tomorrow's data-prep ticket list.

---

**How To Read This Inventory**

Every input has five fields: tool, connector / export pattern, owner role, refresh cadence, sensitivity (public / internal / restricted / pitch-team-only / leadership-only). Sensitivity tags drive the access scoping covered in the RAG architecture lesson in the by-department view. Restricted and pitch-team-only inputs route to access-controlled vector partitions so a junior Account Manager's Co-Pilot query cannot retrieve a live competitive-pitch artefact they are not staffed on.

---

**Static Inputs (Slow-Changing, Quarterly Refresh)**

The agency's identity, playbook, and per-category memory. Low volume, highest value per record.

- **Agency credentials decks and capabilities one-pagers.** Google Drive or SharePoint. Native folder-scoped connector. Owner: Head of New Business with Group Account Director review. Refresh: quarterly plus on-publish. Sensitivity: internal.
- **Pitch-team profiles and specialisations.** A structured Notion doc set, one per senior partner. Notion API with workspace-scoped token. Owner: new-business operations lead with CGO sign-off. Refresh: quarterly plus on partner movement. Sensitivity: leadership-only. Effectively a senior-partner performance dossier, access-scoped to the CGO, Head of People, and new-business operations lead.
- **Per-category pitch playbooks.** Notion folder per category (fintech, retail, FMCG, healthcare, automotive, B2B tech, luxury, public sector, DTC). Notion API. Owner: lead pitch partner for each category. Refresh: quarterly plus on category-shaping wins or losses. Sensitivity: internal, with kill-reason and procurement-Q\&A patterns tagged restricted.
- **The new-business playbook.** Notion or Google Docs. RFP triage protocol, chase-committee structure, chemistry design templates, pricing build process, debrief template, decline-rationale documentation. Owner: CGO or Head of New Business. Refresh: semi-annual plus event-triggered. Sensitivity: internal.
- **New-business KPIs and targets.** Structured Notion KPI doc linked to source dashboards. Hit rate by pitch type, average billings won per pitch, conversion rate at each stage, pitch-cost-to-win-billings ratio, average discount from pitched fee. Notion API with linked CRM and finance exports. Owner: new-business operations lead with CFO partnership. Refresh: monthly for values, quarterly for definitions. Sensitivity: leadership-only on absolute numbers, internal on definitions.
- **Chase / decline criteria.** Notion. Owner: CGO. Refresh: quarterly. Sensitivity: leadership-only.
- **Awards-revenue narrative and case-study library.** Google Drive case-study folder plus Adobe Creative Suite source files for award reels, with Frame.io for video metadata (Brain reads transcripts and metadata, not the binary video). Owner: PR Director with Executive Creative Director review. Refresh: quarterly plus on award announcements. Sensitivity: public for published, internal for unpublished.

---

**Dynamic Inputs (Continuous, Daily-To-Hourly Refresh)**

The live operational layers: pipeline state, meeting context, external signal. Higher volume, lower value per record, but together they make the Brain real-time.

- **CRM activity.** Salesforce, HubSpot, Pipedrive, or Copper. Native connector with field-level scoping (pipeline stage, opportunity record, lost / won reason coding, billings-at-decision, account-team assignment). Owner: new-business operations lead with CRM admin. Refresh: hourly. Sensitivity: internal, with live competitive pitches tagged pitch-team-only.
- **RFP-response platform activity.** Loopio, Responsive, or RFPIO. Native API. Owner: new-business operations lead. Refresh: hourly. Sensitivity: internal, live RFPs pitch-team-only.
- **Pitch project management.** Workamajig, Asana, or Monday. Pitch project creation, team assignment, milestone status (RFP submitted, chemistry scheduled, final rehearsed, decision received). Native API. Owner: Senior Producer or new-business operations lead. Refresh: hourly. Sensitivity: internal.
- **Deck library uploads.** Google Drive, Dropbox, or SharePoint, plus Figma source files for decks designed in Figma rather than Keynote / PowerPoint. Brain reads exported PDF or text, not live Figma file structure. Owner: Head of Studio with new-business operations lead. Refresh: on completion. Sensitivity: internal.
- **Chemistry-meeting transcripts.** Otter, Granola, Read, Fireflies, or Zoom AI summaries (pick one and standardise). Webhook to a drive folder the Brain reads. Owner: Senior Strategist or Account Director, with prospect consent capture. Refresh: on completion. Sensitivity: pitch-team-only with prospect consent flag.
- **RFP-clarification call transcripts and final pitch transcripts.** Same transcription stack and webhook. Owner: Senior Strategist for clarification calls, Senior Producer for final pitches. Refresh: on completion. Sensitivity: pitch-team-only, with leadership-only access on the chemistry-room read for finals.
- **Internal debrief documents.** Google Docs or Notion. Owner: lead pitch partner with new-business operations lead review. Refresh: on completion, within a week of decision. Sensitivity: internal, kill-reason analysis tagged restricted.
- **Prospect-solicited win / loss debriefs.** Structured Notion template. Owner: Group Account Director or CGO. Refresh: on completion. Sensitivity: restricted, prospect-consent-bound.
- **Intermediary briefings.** Notion folder per intermediary (R3, Mountain View, the agency's regular search consultants). Owner: Head of New Business. Refresh: on completion of each briefing call. Sensitivity: restricted, intermediary-confidentiality-bound.
- **Slack: pitch-specific and chase-committee channels.** Native Slack connector, channel-scoped, channel-owner approved. Owner: new-business operations lead. Refresh: daily archive. Sensitivity: pitch-team-only for pitch channels, leadership-only for chase-committee. Brain filters out lunch threads, scheduling, and emoji noise at ingest.
- **Senior partner email archives.** Gmail or Outlook, account-scoped, limited to prospect-keyword threads, general counsel sign-off. Owner: each senior partner with new-business operations lead oversight. Refresh: daily. Sensitivity: restricted, leadership-only retrieval. Intermediary-relationship history pre-dating the CRM lives here.
- **Calendar.** Google Calendar or Outlook. Native. Owner: new-business operations lead. Refresh: hourly. Sensitivity: internal.
- **Finance billings data and contract terms.** Xero, NetSuite, or agency finance system plus contract repository. Billings-at-signing, discount-from-pitched-fee ratio, scope-creep history, retention curves. Native finance connector with field scoping. Owner: CFO or Finance Director. Refresh: monthly. Sensitivity: leadership-only.
- **Time-tracking data.** Toggl, Harvest, or Float. Pitch-team hours per pitch, partner allocation, weekly load. Native. Owner: Head of Studio or new-business operations lead. Refresh: weekly. Sensitivity: internal, per-partner load tagged leadership-only.
- **Loom rehearsal video metadata.** Loom API for transcript and metadata only. Owner: Senior Producer. Refresh: on completion. Sensitivity: pitch-team-only.

---

**External Inputs (Lower Volume, Higher Recency)**

The signal-detection layer. Catches what is moving in the market before the dept hears it through the rumour mill.

- **CMO and CCO movement tracking.** LinkedIn position-change via Sales Navigator plus AdAge, Campaign, Adweek, The Drum coverage. RSS for trade press; LinkedIn export for position-change. Owner: Senior Strategist or new-business operations lead. Refresh: daily. Sensitivity: public.
- **Review-list trackers.** R3, Mountain View, intermediary newsletters, ANA pitch-process reporting. Subscription feed plus manual flag from Head of New Business. Owner: Head of New Business. Refresh: daily. Sensitivity: internal, intermediary-shared intel tagged restricted.
- **Social listening on prospect brands.** Brandwatch, Sprinklr, Sprout Social, or Hootsuite. Native API. Owner: Senior Strategist with Media Director input. Refresh: daily. Sensitivity: public.
- **Earned media monitoring.** Cision or Muck Rack for prospect PR coverage. Native API. Owner: PR Director. Refresh: daily. Sensitivity: public.
- **Influencer activity signal.** Tagger or Aspire for influencer-program tracking on prospect brands. Native API. Owner: PR Director or Senior Strategist. Refresh: weekly. Sensitivity: public.
- **Paid-media spend signal.** Mediaocean or Pathmatics. Captures whether a prospect is increasing or decreasing media weight (a review-likelihood signal). Subscription feed. Owner: Media Director. Refresh: weekly. Sensitivity: internal.
- **Regulatory updates.** ASA, FTC, IAB, AdChoices, CARU, BBB National Programs, COPPA trackers, GDPR / UK GDPR digest, EU AI Act tracker for generative-artefact obligations. Owner: new-business operations lead with Strategy Director input. Refresh: weekly. Sensitivity: public.
- **Parent-co M\&A activity.** Industry news subscriptions plus Pitchly for agency-relationship intelligence. Owner: Head of New Business. Refresh: weekly. Sensitivity: public.

---

**What Gets Excluded (And Why)**

Three categories get carved out before ingest:

- **Prospect material under NDAs forbidding AI processing.** Caught in the NDA audit (by-department view's data aggregation lesson). General counsel signs off the exclusion list per prospect.
- **Pitches the agency declined without commercial relationship.** Pollutes pattern analysis. Keep the chase-committee record of why declined; carve out the prospect material.
- **Incumbent-agency intelligence shared informally by search consultants.** Often has intermediary-confidentiality terms. Carve out unless the source has explicitly approved AI ingestion.

---

**What This Means For You**

- **For the CGO / Head of New Business:** the inventory above is your scope document. Walk it with general counsel to confirm NDA-audit carve-outs. Sign off on leadership-only sensitivity tags. Scoping is yours.
- **For the new-business operations lead:** this is the data-prep ticket list. Owner per source, cadence per source, sensitivity per source. The data-flow document (mandated in the by-department view's data aggregation lesson) builds directly from this inventory.
- **For the Strategy Director, Executive Creative Director, and Group Account Director:** the per-category playbooks, pitch-team profiles, and chemistry-transcript inputs are where your judgement lands. Confirm the Notion templates capture what you carry in your head. Block the interview time.
- **For the Senior Producer and Head of Studio:** the pitch project management, deck library, and Loom inputs are yours. The Brain's pipeline-health views are only as accurate as the Workamajig / Asana / Monday status field.
- **For the CFO / Finance Director:** the finance billings and contract terms inputs are leadership-only and the most sensitive numeric layer. Confirm field-scoping on the finance connector before data flows.
- **For the PR Director and Media Director:** the external signal inputs (Cision, Muck Rack, Brandwatch, Sprinklr, Mediaocean) are the dept's situational awareness layer. Keep the prospect brand list current.
- **For the IT lead:** every connector above is named. Set up access scoping and audit logging before data flows. The RAG architecture lesson in the by-department view covers the access-control implementation.

---

**Apply It**

Take this inventory into a 90-minute working session with the new-business operations lead, the CGO, and general counsel. For each input, confirm tool, owner, cadence, sensitivity. Walk the NDA-audit exclusion list. Decide which three inputs the build starts with (almost always CRM, RFP-response platform, and debrief documents). The data-prep work is then a 6 to 8 week project the new-business operations lead owns. Pair this lesson with the static data and dynamic data lessons in the by-department view of New Business & Pitching Brain for the deeper preparation and privacy treatment.
