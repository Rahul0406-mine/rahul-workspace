**Overview**

Dynamic data is the live operational layer of the New Business Brain. Where static data (lesson 3) tells the Brain who the agency is and how the agency wins, dynamic data tells the Brain what is happening across the pipeline right now - which RFPs just landed, which pitches are in chemistry this week, which debriefs were written yesterday, what the search-consultant chatter looks like today, which CMOs just moved to a new brand. Without dynamic data the Brain answers from history alone; with it, the Brain becomes a real-time pitch partner that surfaces what changed this morning and what it means for the work in flight.

---

**The Three Streams of Dynamic Data**

Dynamic data for a New Business & Pitching Brain breaks into three streams:

- **Software integrations.** The continuous data flowing in from the tools the dept uses every day - CRM activity, RFP-response platform activity, pitch project management, deck-library uploads, calendar entries, Slack channels, time-tracking. This is the structured, machine-generated layer.
- **Meeting records.** Transcripts and summaries from chemistry meetings, RFP-clarification calls, final pitches, debriefs, intermediary briefings (search consultants), and internal chase-committee meetings. This is the unstructured, human-generated layer that captures the qualitative context - why a prospect leaned in or pulled back, what they actually said in chemistry, what the debrief revealed about why we lost.
- **Internet research.** External signals the dept needs to stay current - CMO and CCO movement (LinkedIn changes, AdAge / Campaign / Adweek / The Drum reporting), review-list trackers (R3, Mountain View, intermediary newsletters), competitor wins and losses, parent-co M\&A activity that signals account consolidation risk, procurement-trend reporting, category news that prospect CMOs will be reading.

Each stream has its own capture pipeline, refresh cadence, and quality treatment. Below.

---

**Stream 1: Software Integrations**

The structured operational data, pulled continuously from the dept's daily tools:

- **CRM activity (Salesforce, HubSpot, Pipedrive, Copper).** Pipeline stage transitions, new prospect records, opportunity creation and closure, lost / won reason coding, billings-at-decision entry, account-team assignments. Answers "what's in the pipeline at chemistry stage right now," "what's our hit rate trending at this quarter," "which prospects have stalled at RFP stage longer than our usual cycle."
- **RFP-response platform activity (Loopio, Responsive, RFPIO, internal repositories).** New RFP arrivals, response section assignments, draft completion status, final submission timestamps, content library updates. Keeps the live RFP corpus current and the response-time KPI accurate.
- **Pitch project management (Asana, Monday, Workamajig, Wrike).** Pitch project creation, team assignment, milestone status (RFP submitted, chemistry scheduled, final rehearsed, decision received), in-flight tasks. Surfaces project-level health in real time.
- **Deck library uploads (Google Drive, Dropbox, SharePoint).** New pitch decks, new credentials updates, new leave-behind materials. Brain ingests on arrival so the next query has the latest version.
- **Slack / Teams channels.** Pitch-specific channels, new-business operations channel, the CGO's chase-committee channel. Captures the in-flight chatter - "the CMO's chief of staff just texted asking for the deck a day early" - that the CRM never records. Access-scoped so a junior team member's Co-Pilot does not retrieve content from a live competitive pitch they are not staffed on.
- **Calendar.** Chemistry-meeting slots, final pitch slots, intermediary briefings, internal rehearsals, debrief sessions. Surfaces dept-wide patterns - which senior partners are stacked back-to-back, which weeks are pitch-heavy.

For each integration, the prep work is: API access (most tools have one), connector configuration through your platform, scope-of-data agreement (what the Brain reads vs ignores - critical for the CGO's email and pitch-specific Slack channels), and refresh frequency (lesson 6 covers cadences).

---

**Stream 2: Meeting Records**

The unstructured human layer. This is where the most valuable Brain content lives because it contains the prospect's actual words, the chemistry-room dynamic, the debrief rationale - context that never makes it into a deck or CRM note:

- **Chemistry meetings.** What the prospect said, the questions they asked, the moments they leaned in, the slides that triggered follow-up, the body-language reads where the pitch team noticed disengagement. Teaches pattern-recognition - "in fintech chemistry, CMOs consistently ask these four questions in the first 20 minutes."
- **RFP-clarification calls.** What the procurement team asked, what the marketing team prioritised, the explicit and implicit weighting hints. Surfaces what to write the response toward.
- **Final pitches.** What landed, what didn't, the questions the committee asked, the post-pitch conversations the senior partner had walking out. Highest-value content for win-pattern analysis.
- **Debriefs (internal post-decision).** What the team thinks happened, the senior partner's read of why won / why lost, the specific moves that worked or backfired, what to do differently next time. The highest-value content per minute when written within a week of the decision.
- **Win/loss debriefs with the prospect (where solicited).** What the prospect actually said about why they decided as they did. Available only when the prospect is willing, but uniquely valuable when it exists.
- **Intermediary briefings (search consultants).** What the consultant said about the prospect's situation, the scope, the budget reality, the competitive set. Often the most directionally honest information the agency gets pre-pitch.
- **Chase-committee meetings.** Why the agency decided to chase vs decline a given RFP, what the senior partners' chase rationale was. Surfaces the agency's actual chase discipline - and the gap between the documented chase criteria and what really happens.

Capture mechanisms are mature in 2025 - 2026: Otter, Granola, Read, Fireflies, Zoom AI summaries, Microsoft Teams summaries. Pick one tool for the agency, get team buy-in (with explicit prospect consent where required by NDA), and route transcripts to a drive folder the Brain reads. For procurement-confidential calls and intermediary briefings, route to a more restrictive access-scoped folder.

---

**Stream 3: Internet Research**

External signals the dept needs without an internal source:

- **CMO and CCO movement.** LinkedIn position-change tracking, AdAge / Campaign / Adweek / The Drum announcements, marketer-mover newsletters. A new CMO inside 12 months is one of the strongest review-likelihood signals in the industry; the Brain surfaces them before they go to review.
- **Review-list trackers.** R3, Mountain View, intermediary-newsletter content, ANA pitch-process reporting, US and EMEA pitch trackers. Captures which accounts are about to go to review and which agencies have been invited.
- **Competitor wins and losses.** Trade-press reporting on agency wins and losses. Useful for spotting category momentum and for understanding which agencies the agency is up against in which categories.
- **Parent-co M\&A activity.** Holding-company moves, brand portfolio consolidations, divestitures. Often precedes account-consolidation reviews 6 - 12 months later.
- **Procurement-trend reporting.** ANA / ISBA pitch-process reports, marketing-procurement conference summaries, agency-of-record trend pieces. Catches structural shifts in how prospects buy agencies.
- **Category news that prospect CMOs are reading.** Trade press for the categories the agency pursues (Adweek's retail desk, Campaign's fintech coverage, etc). Keeps chemistry-meeting cultural relevance current.
- **Regulatory updates.** FTC influencer-disclosure rules that affect category pursuit, EU AI Act on synthetic media used in pitch reels, GDPR shifts that affect prospect data handling, anti-trust developments that affect M\&A-driven consolidation. Catches them so a missed update does not become a credibility hit mid-pitch.

Capture pipelines: RSS feeds, purchased data subscriptions (R3, Mountain View, industry trackers), manual flagging by the new-business operations lead or strategist, web scraping (with care for terms-of-service). Volume is lower than the other two streams; quality and recency are what matter.

---

**Best Practices for Dynamic Data**

- **Start with the two streams that pay back fastest.** For most agencies, software integrations (CRM + RFP platform + deck library) and meeting records (chemistry transcripts + debriefs) are the highest value. Internet research comes in waves 2 - 3 of the rollout.
- **Set refresh cadences explicitly.** CRM activity refreshes hourly. RFP-platform activity refreshes hourly. Deck library uploads on completion. Meeting transcripts on completion. Slack archives daily. Internet research daily for review-list trackers and CMO movement, weekly for the rest. Lesson 6 covers maintenance in detail.
- **Filter the noise.** Not every CRM activity record matters (auto-status syncs, system-generated reminders). Not every Slack message needs ingestion (lunch threads, gifs). Not every meeting transcript needs ingestion (5-minute scheduling calls). Filter aggressively so the Brain's signal-to-noise ratio stays high.
- **Handle pitch-team confidentiality at ingest, not later.** Apply per-pitch access tags so live-pitch material is visible only to the staffed pitch team and senior leadership. Apply consent flags to chemistry transcripts where the prospect has not consented to AI processing. Lesson 5 covers how this is implemented.
- **Plan for failure.** Connectors break. Transcripts fail to upload. CRMs get rate-limited. Build monitoring so the new-business operations lead knows when the Brain's freshness is degrading - especially around live pitches where stale data can mean a pitch team going into chemistry without yesterday's intel.

---

**What This Means For You**

- **For the Chief Growth Officer / Head of New Business**: dynamic data is where the Brain's operational value lives. The investment is mostly capture infrastructure - meeting transcription, CRM and RFP-platform connectors, search-consultant feed setup. Once set up, the Brain stays current automatically and the pitch team walks into chemistry with the freshest possible read.
- **For the New Business Operations Lead / IT**: this is the heavier engineering part. Connector configuration, transcript pipelines, Slack access scoping, per-pitch access tagging, monitoring, refresh cadences. Per-pitch leakage (a junior on Pitch A retrieving Pitch B content) is the highest-stakes failure mode - build access tags into ingest, not retrieval.
- **For Pitch Partners and Senior Strategists**: get the team into the habit of routing chemistry, final-pitch, and debrief transcripts to the Brain folder, and writing debriefs within a week of decision. The agency's institutional learning depends on it. A debrief written a month after the decision is half as useful as one written within a week.
- **For Junior New Business Team Members**: assume your chemistry and rehearsal transcripts go into the Brain. Practise saying things on call you'd be comfortable having captured - same standard as if the CGO were in the room. Live-pitch confidentiality means you only see records you are staffed on.

---

**Apply It**

Pick the two highest-value dynamic streams (CRM + RFP platform + deck library, then chemistry and debrief transcripts) and stand up the capture pipelines. Set refresh cadences for each. The Brain becomes operationally useful the day these pipelines run reliably. Lesson 5 (RAG Architecture) covers how the Brain retrieves from this data to answer questions.
