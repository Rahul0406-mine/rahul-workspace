**Overview**

Dynamic data is the live operational layer of the Strategy Brain. Where static data (lesson 3) tells the Brain who the agency is and what each client's brand and audiences actually are, dynamic data tells the Brain what is happening across the dept right now - which audits are in flight, which positioning work is in review, which pretest just landed, what the cultural zeitgeist looks like today, what competitors just shifted in-category. Without dynamic data the Brain answers from history alone; with it, the Brain becomes a real-time strategic partner that surfaces what changed this morning and what it means for the work in flight.

---

**The Three Streams of Dynamic Data**

Dynamic data for a Strategy & Planning Brain breaks into three streams:

- **Software integrations.** The continuous data flowing in from the tools the dept uses every day - project management activity, research-repository activity, pretest and brand-tracking platform results, survey responses, Slack channels, calendar entries, time-tracking entries. This is the structured, machine-generated layer.
- **Meeting records.** Transcripts and summaries from kickoffs, audit interviews, positioning workshops, pretest debriefs, brand-team presentations, pitch rehearsals, post-launch retros, strategy-creative working sessions. This is the unstructured, human-generated layer that captures the qualitative context - why a frame lived, why a frame died, what the CMO actually said.
- **Internet research.** External signals the dept needs to stay current - category trend reports as they publish, competitor positioning shifts, cultural news, audience behaviour signals (social listening, search-trend data), platform shifts, regulatory updates (FTC, EU AI Act on synthetic media, ASA, Ofcom, GDPR / CCPA enforcement on audience data).

Each stream has its own capture pipeline, refresh cadence, and quality treatment. Below.

---

**Stream 1: Software Integrations**

The structured operational data, pulled continuously from the dept's daily tools:

- **Project management activity.** Brief creation, status transitions, team assignments, deadline shifts, approvals and kills logged. Answers "which strategy projects are at risk this week," "what's the brief-to-positioning cycle time on this client," "which planning directors are over-allocated."
- **Research-repository activity (Dovetail, EnjoyHQ, Aurelius, Reframer).** New interview transcripts, ethnography notes, synthesis docs, tags applied. Keeps the audience-truth corpus current and the planners' working insights queryable in near-real-time.
- **Pretest and brand-tracking results (System1, Kantar Link, Zappi, Latana, Tracksuit, YouGov BrandIndex).** Concept pretest scores landing, brand-health waves publishing, attribute trackers refreshing. The Brain surfaces "this concept just scored 4.2 Star on System1" or "brand consideration is down 3 points this wave" without a planner manually pulling the report.
- **Survey platform responses (Qualtrics, SurveyMonkey, Typeform).** Bespoke client quant landing. The Brain ingests responses on completion and synthesises across waves.
- **Slack / Teams channels.** Client account channels, planning discipline channels, strategy chat (with access scoping). Captures the off-handed observations and in-flight feedback the file system never records.
- **Calendar.** Workshop slots, audit interviews, pretest debrief sessions, pitch rehearsals. Surfaces dept-wide patterns - which planners are running back-to-back workshops, which accounts are eating disproportionate hours.

For each integration, the prep work is: API access (most tools have one), connector configuration through your platform, scope-of-data agreement (what the Brain reads vs ignores - critical for Slack DMs and strategy-leadership channels), and refresh frequency (lesson 6 covers cadences).

---

**Stream 2: Meeting Records**

The unstructured human layer. This is where the most valuable Brain content lives because it contains the strategic reasoning, the client's actual feedback in their actual words, the kill rationale - context that never makes it into a deck or a project management note:

- **Audit interviews.** Stakeholder interviews, CMO 1:1s, brand-team conversations, internal-employee voice work. The audience and brand truths that shape the brief.
- **Positioning workshops.** Internal workshops, client co-creation sessions, brand-architecture sessions. Captures what the room landed on and what was killed.
- **Pretest debriefs (internal and with client).** What the data said, how the planner interpreted it, what the client team agreed and pushed back on. Teaches pattern-recognition - "this CMO consistently weights System1 Spike over Star."
- **Strategy-creative working sessions.** Where strategy hands the brief to creative and the room debates it. The single highest-signal moment for the dept's craft quality.
- **Brand-team presentations.** What the client said, killed, approved. Surfaces client-specific patterns.
- **Post-launch retros.** What happened, what worked, what the team would do differently. The dept's actual lessons-learned corpus.
- **Pitch rehearsals.** The strategic narrative under pressure. Often where the strongest insights crystallise.

Capture mechanisms are mature in 2025 - 2026: Otter, Granola, Read, Fireflies, Zoom AI summaries, Microsoft Teams summaries. Pick one tool for the agency, get team buy-in (with explicit client consent where required by MSA), and route transcripts to a drive folder the Brain reads. For audit interviews with end-consumers or sensitive stakeholders, route to a research-scoped folder with appropriate access tags and PII stripping at ingest.

---

**Stream 3: Internet Research**

External signals the dept needs without an internal source:

- **Category trend reports.** WARC, Mintel, Edelman Trust Barometer, Kantar BrandZ, IPA Effectiveness Awards database, Nielsen, Statista, GWI. Synthesises into category context for audits and kickoffs. Note: many of these have AI-ingestion clauses that need licence review per lesson 2.
- **Competitor positioning shifts.** New brand campaigns, new corporate positioning, repositioning announcements, M\&A signals. Useful for "this competitor just shifted from a value frame to a premium frame, what does that mean for our brief?"
- **Cultural news and zeitgeist.** Music, sport, social platforms, news, internet culture, generational sentiment data. Answers "is this insight still on the right side of the cultural moment, or has it dated since the audit was written."
- **Audience behaviour signals.** Social listening data (Brandwatch, Sprinklr, Talkwalker, Pulsar), search-trend data (Google Trends, Exploding Topics), Reddit / forum mining, podcast / creator landscape shifts.
- **Platform shifts.** TikTok format changes, Reels algorithm shifts, YouTube Shorts monetisation, Threads vs X dynamics. Keeps comms planning aligned with current platform reality.
- **Regulatory updates.** FTC influencer disclosure, EU AI Act on synthetic media, ASA / Ofcom / NAD guidance, GDPR / CCPA enforcement on audience data and segmentation.

Capture pipelines: RSS feeds, purchased data subscriptions, manual flagging by the planner or strategy-ops lead, careful web scraping (with care for terms-of-service and panel licensing). Volume is lower than the other two streams; quality and recency are what matter.

---

**Best Practices for Dynamic Data**

- **Start with the two streams that pay back fastest.** For most agencies, software integrations (project management + research repository + pretest data) and meeting records (audit interviews + positioning workshops + pretest debriefs) are the highest value. Internet research comes in waves 2 - 3 of the rollout.
- **Set refresh cadences explicitly.** Project management activity refreshes hourly. Research-repository updates on save. Pretest and brand-tracking results refresh on wave publication. Meeting transcripts on completion. Slack archives daily. Internet research weekly. Lesson 6 covers maintenance in detail.
- **Filter the noise.** Not every project management activity record matters (auto-status syncs, system-generated reminders). Not every Slack message needs ingestion (lunch threads, gifs). Not every meeting transcript needs ingestion (5-minute scheduling calls). Filter aggressively so the Brain's signal-to-noise ratio stays high.
- **Handle client and respondent confidentiality at ingest, not later.** Apply consent flags to meeting transcripts where the client or respondent has not consented to AI processing. Strip or pseudonymise respondent PII in audit-interview transcripts at ingest. Apply per-client access tags so cross-account leakage is impossible (a planner on the Coca-Cola business should not be able to retrieve Pepsi audit work). Lesson 5 covers how this is implemented.
- **Plan for failure.** Connectors break. Transcripts fail to upload. Pretest platforms get rate-limited. Build monitoring so the strategy-ops lead knows when the Brain's freshness is degrading.

---

**What This Means For You**

- **For the Chief Strategy Officer / Head of Planning**: dynamic data is where the Brain's operational value lives. The investment is mostly capture infrastructure - meeting transcription, research-repository and pretest connector wiring. Once set up, the Brain stays current automatically.
- **For the Head of Strategy Operations / IT**: this is the heavier engineering part. Connector configuration, transcript pipelines, Slack access scoping, cross-account access control, PII stripping at ingest, monitoring, refresh cadences. Cross-account leakage and respondent-PII leakage are the highest-stakes failure modes - build access tags and PII stripping into ingest, not retrieval.
- **For Planning Directors and Senior Planners**: get the team into the habit of routing audit-interview, positioning-workshop, and pretest-debrief transcripts to the Brain folder. The agency's institutional learning depends on it.
- **For Researchers and Junior Planners**: assume your audit-interview and workshop transcripts go into the Brain. Practise saying things on call you'd be comfortable having captured - same standard as if the CSO were in the room. Respondent PII is stripped at ingest, but consider what the client could read.

---

**Apply It**

Pick the two highest-value dynamic streams (project management + research repository + pretest data, then audit interview and positioning workshop transcripts) and stand up the capture pipelines. Set refresh cadences for each. The Brain becomes operationally useful the day these pipelines run reliably. Lesson 5 (RAG Architecture) covers how the Brain retrieves from this data to answer questions.
