**Overview**

Dynamic data is the live operational layer of every dept's Brain. Where static data (lesson 2) tells each Brain who the agency is, dynamic data tells it what is happening right now - which review rounds came back from the client this morning, which pitches moved this week, which jobs are tracking over budget, which freelancer is rolling off next Friday, which media campaign is under-pacing this quarter, which AP run is short of cash to clear. Without dynamic data the Brains answer from history alone; with it, every dept's Brain becomes a real-time intelligence partner that surfaces what changed and what it means. This lesson is the agency-level playbook for the three streams of dynamic data, how they differ by dept, and how the AI Champion stands up capture pipelines without burying the studio operations team.

---

**The Three Streams Every Brain Inherits**

Dynamic data across every dept breaks into the same three streams. Only the source systems and refresh cadences differ:

- **Software integrations.** The structured, machine-generated data flowing in from the dept's daily tools. Asana / Monday / Wrike activity, Frame.io / Wipster review rounds, Bynder / Brandfolder asset events, HubSpot / Salesforce CRM activity, Float / Resource Guru bookings, Harvest / Toggl time entries, ad platform exports, Xero / QuickBooks transactions. Each Brain ingests its dept's stack.
- **Meeting records.** Transcripts and summaries from the meetings the dept runs - briefings and creative reviews for Creative, client status and review calls for Account, pitch chemistry sessions and rehearsals for New Business, strategy workshops for Strategy, production PPMs and wrap meetings for Production, resourcing huddles for Studio Ops, media pacing reviews, finance close. The unstructured human layer.
- **Internet research.** External signals the dept needs to stay current - cultural moments and trend signals for Creative and Strategy, competitor campaign launches for New Business, platform algorithm changes for Media, talent and freelancer market intel for Studio Ops, awards-show shortlists for Creative, holdco M\&A and movement for everyone, regulatory and ad-standards changes for Account and Legal.

Each stream has its own capture pipeline, refresh cadence, and quality treatment. The platform team builds the shared infrastructure; the dept ops leads configure their dept's sources.

---

**Stream 1: Software Integrations By Dept**

The continuous structured data, by dept and source:

- **Creative.** Frame.io / Wipster (review rounds, client comments), Figma / Adobe CC activity, Bynder / Brandfolder / Air (asset publishes), awards platforms (D\&AD, Cannes, One Show). Queries: "which campaigns went past round 5 of revisions and why."
- **Strategy.** Social-listening (Brandwatch, Sprinklr, Talkwalker), survey tools (Qualtrics, SurveyMonkey, Pollfish), brand-tracker dashboards, search-trend tools. Queries: "what category conversation shifted in the last 30 days for the Dove territory."
- **Account.** HubSpot / Salesforce (client activity, NPS, renewal dates), Asana / Monday (project rollups), status decks, contact-report logs. Queries: "which retainer accounts have escalation patterns matching prior near-loss accounts."
- **New Business.** HubSpot / Pipedrive / Salesforce (pitch pipeline, RFP intake), RFP-tracking platforms, chemistry-session calendars, ad-trade-press feeds. Queries: "which pitches match the win patterns we have closed in CPG."
- **Production.** Asana / Monday / Wrike (job movement), shoot call sheets, vendor booking systems, post-house schedules, completion-report intake. Queries: "which jobs are tracking 10%+ over budget this week."
- **Studio Ops.** Float / Resource Guru / Runn (bookings, utilisation), Harvest / Toggl / Replicon (time), freelancer-onboarding, equipment-register events. Queries: "which roles are over-booked in week 38."
- **Media.** Meta / Google / LinkedIn / TikTok / DV360 (campaign performance), measurement platforms (Northbeam, Triple Whale, Funnel.io), attribution outputs. Queries: "which Meta campaigns are under-pacing benchmarks by 20%+."
- **Finance.** Xero / QuickBooks / NetSuite (GL, AP / AR), project-profitability tools (Productive, Scoro, Magnetic), retainer-reconciliation outputs. Queries: "which projects shifted from green to amber on margin this month."

For each integration the prep is: API access, connector configuration through the shared platform, scope-of-data agreement, refresh cadence. The Phase 1 Co-Pilot's connector work carries forward.

---

**Stream 2: Meeting Records By Dept**

The unstructured human layer, where the highest-density qualitative content lives. Agencies run more meetings than almost any other industry, and the transcripts are gold for the Brain:

- **Creative.** Internal creative reviews, client presentations, brand-voice working sessions, edit reviews, post-mortems. Queries: "what feedback patterns emerged across our last 30 creative reviews."
- **Strategy.** Strategy workshops, immersion days, client co-creation, planning offsites. Queries: "what audience insights came out of the last 10 immersion sessions and which made it into a campaign."
- **Account.** Weekly status calls, QBRs, annual planning, escalation calls, renewal discussions. Highest-density single source for renewal-risk patterns.
- **New Business.** Chemistry sessions, RFP debrief calls, pitch rehearsals, tissue sessions, win/loss interviews. Highest-value-per-minute corpus.
- **Production.** PPMs, production timing reviews, wrap meetings, post-mortems on shoots that went off-rails. Queries: "what went wrong on the last 5 jobs that overran by more than 15%."
- **Studio Ops.** Resourcing huddles, freelancer roll-on / roll-off conversations, capacity reviews.
- **Media.** Pacing reviews, optimisation calls, partner check-ins, post-campaign read-outs.
- **Finance.** Monthly close, project-profitability reviews, retainer reconciliations, board prep.
- **Cross-dept.** All-hands, partner meetings, leadership offsites. The cross-Brain corpus for agency-level queries.

Capture mechanisms are mature: Otter, Granola, Read, Fireflies, Avoma, Zoom AI summaries, Microsoft Teams summaries, Google Meet Gemini summaries, Tactiq, Fathom. Most agencies standardise on one or two (e.g. Granola for internal, Otter or Fireflies for client-facing). The Brain ingests from existing transcript exports rather than introducing a new transcription stack. Critical agency caveat: client meetings under NDA may not be transcribable at all - the static governance frame from lesson 1 dictates which calls feed the Brain.

---

**Stream 3: Internet Research By Dept**

External signals each dept needs without an internal source:

- **Creative.** Cultural trend signals (TikTok, Reddit, niche newsletters, Are.na), award shortlists (Cannes, D\&AD, One Show, AWARD, Effies), competitor launches (Ads of the World, Adland, Adweek).
- **Strategy.** Category research (Kantar, Mintel, Euromonitor, WARC, GWI), consumer-trend reports, cultural-moment monitoring, semiotics feeds.
- **Account.** Client-side leadership changes (incoming CMOs who often trigger review), client news (M\&A, profit warnings, exec changes that telegraph budget shifts).
- **New Business.** Pitch-trigger signals (CMO movement, AOR reviews in trade press, RFP databases), category landscape, holdco competitor activity.
- **Production.** Vendor news, post-house capability changes, broadcast-spec changes, location and permit news, talent-agency rate moves.
- **Studio Ops.** Freelancer-market intel (Working Not Working, The Dots), salary benchmarks (Major Players, Sphere Digital, IPA / 4A's reports), tool-pricing changes.
- **Media.** Platform algorithm changes (Meta, TikTok, Google, LinkedIn), iOS / Android privacy updates, ad-policy changes, measurement landscape shifts, OOH inventory pricing.
- **Finance.** Agency benchmarks (R3, COMvergence, IPA Bellwether), holdco quarterly results (WPP, Publicis, IPG, Omnicom, Stagwell), labour-rate and inflation data.

Capture pipelines: RSS feeds, trade-press alerts (Adweek, Campaign, Little Black Book, Contagious, AdAge), award-show APIs / scraped feeds, social-listening exports, salary-benchmark APIs, LLM-based news summarisation. Volume is lower than the other two streams; quality and recency matter more.

---

**Best Practices For Dynamic Data**

- **Wave-1 streams pay back fastest.** Software integrations plus meeting records are 80% of the value. Social listening, ad-platform exports, internet research come in waves 2 - 3.
- **Set refresh cadences explicitly.** CRM and project tooling hourly. Review platforms and asset publishes on event. Transcripts on completion. Media performance daily (hourly for live optimisation). Finance and timesheets nightly. Internet research weekly.
- **Filter the noise.** Not every Asana update matters (system events, automation traffic). Not every Frame.io comment matters (timestamp markers without content). Filter aggressively to keep signal-to-noise high.
- **Handle privacy and client-confidentiality at ingest.** Strip PII from external research. Confirm recording consent before ingesting client transcripts in two-party-consent states. Apply GDPR lawful-basis tags. Apply client-NDA tags so retrieval cannot cross client boundaries.
- **One platform team, one connector library.** Each new Brain plugs into existing pipelines rather than re-implementing Asana, Frame.io, HubSpot, or Harvest connectors.
- **Plan for failure.** Connectors break. APIs rate-limit. HubSpot custom fields change without notice. Build monitoring so the platform team knows when freshness is degrading before the dept notices.

---

**The Sub Agent Angle**

Sub Agents are the cross-phase worker - they exist in all three phases. In Phase 1 the first 4 scoped Sub Agents per dept ship alongside the Co-Pilot rollout with tight human-in-the-loop, consuming whatever connector data Phase 1 has wired up. In Phase 2 the Sub Agent set expands and starts consuming the richer dynamic-data streams below; dynamic-data ingestion itself is a passive pipeline (the Brain reads continuously and is queried on demand), and Sub Agents take action on top of those same streams. In Phase 3 those same Sub Agents are coordinated by orchestrators into Multi-Agent Systems against end-to-end workflows. A Creative Sub Agent watching Frame.io might draft the response to a client comment in the right brand voice. An Account Sub Agent watching Asana might draft the weekly status note. A Studio Ops Sub Agent watching Float might draft the freelancer outreach for a forecast capacity gap. A New Business Sub Agent watching the RFP intake feed might draft the first-pass credentials response. The Phase 2 dynamic pipelines are the substrate Sub Agents run on - cleaner across the phases the further they go. Clean, well-tagged ingestion now pays back across all three phases.

---

**What This Means For You**

- **For the MD / Founding Partner**: dynamic data is where each Brain's operational value lives. The Phase 1 Co-Pilot connector work carries forward; Phase 2 dynamic ingestion is the extension. Once these pipelines run reliably, operational advantage compounds daily across every dept.
- **For the COO**: the connector library, ingestion reliability, schema-change detection, and monitoring are shared-infrastructure problems your platform team (or fractional partner) owns. Resist letting each dept stand up its own ingestion.
- **For dept leadership**: get your team into the habit of running every external meeting through the note-taking tool (where the client permits), every job through Asana cleanly, every review round through Frame.io rather than email PDFs. The Brain's learning depends on data discipline.
- **For the AI Champion**: wave 1 streams (Frame.io + creative-review transcripts for Creative, HubSpot + chemistry-session transcripts for New Business, HubSpot + Asana + status transcripts for Account) carry the early wins. Push the platform team to nail these first.
- **For Individual Contributors**: assume your work surfaces in the Brain. Your review comments, transcripts, status notes, post-mortems all become Brain content. The bar is "would I be comfortable if the MD read this."

---

**Apply It**

For each wave 1 dept, pick the two highest-value dynamic streams and stand up the capture pipelines on the shared platform substrate. Set refresh cadences. The Brains become operationally useful the day these pipelines run reliably. Lesson 4 covers how the Brains retrieve from this data.
