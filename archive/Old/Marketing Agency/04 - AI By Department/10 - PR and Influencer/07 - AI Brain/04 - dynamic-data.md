**Overview**

Dynamic data is the live operational layer of the PR & Influencer Brain. Where static data (lesson 3) tells the Brain who the agency is and what each client's messaging is, dynamic data tells it what is happening right now - which pitches are live, which coverage just dropped, which creator content posted overnight, what social sentiment looks like this hour, which embargoed launch is at risk. Without dynamic data the Brain answers from history alone; with it, the Brain becomes a real-time PR partner that surfaces what changed this morning.

---

**The Three Streams of Dynamic Data**

Dynamic data for a PR & Influencer Brain breaks into three streams:

- **Software integrations.** The continuous data flowing in from the tools the dept uses every day - media database pitch logs, coverage clip feeds, influencer-platform activity, social listening alerts, project management activity, Slack channels, calendar entries. This is the structured, machine-generated layer.
- **Meeting records.** Transcripts and summaries from client status calls, crisis war rooms, talent and influencer briefings, journalist relationship meetings, post-mortems, awards-entry interviews. This is the unstructured, human-generated layer that captures the qualitative context - why a pitch angle was chosen, what the client actually said in the war room, why a creator partnership ended.
- **Internet research.** External signals the dept needs to stay current - competitor launches, regulator news, journalist moves between outlets, platform algorithm shifts, influencer-economy trend reports, industry benchmarks, regulatory updates (FTC disclosure, EU DSA, ASA / CMA on advertising standards, ARPP, MRC measurement standards).

Each stream has its own capture pipeline, refresh cadence, and quality treatment. Below.

---

**Stream 1: Software Integrations**

The structured operational data, pulled continuously from the dept's daily tools:

- **Media database pitch activity (Cision, Muck Rack, Meltwater, Prowly).** Pitches sent, opens, replies, declines, coverage outcomes. Answers "what is our reply rate at the WSJ this quarter," "which beat reporters are we over-pitching," "which outlets have gone dark on this client."
- **Coverage clip feeds.** New earned coverage as it lands - print, online, broadcast, podcast. Feeds workflows like sentiment trending, message pull-through, and share of voice.
- **Influencer-platform activity (CreatorIQ, Tagger, Aspire, GRIN).** Creator outreach, briefings sent, content delivered, posts going live, performance data, payment status. Surfaces the in-flight influencer pipeline that never makes it into a status report.
- **Social listening (Brandwatch, Talkwalker, Sprinklr, Sprout Social).** Real-time mentions, sentiment shifts, share of voice, anomaly alerts, crisis-trigger signals. Highest urgency stream because it carries the early signals of crises before they hit mainstream coverage.
- **Project management activity (Asana, Monday, Wrike).** Campaign milestones, status transitions, account-team assignments, deadline shifts.
- **Slack / Teams channels.** Client account channels, account-team rooms, crisis war rooms, influencer-ops channels (with access scoping). Captures the in-flight reactions the file system never records - "the CMO just texted me she's nervous about the embargo holding."
- **Calendar.** Client status calls, war rooms, talent calls, press events. Surfaces dept-wide patterns - which senior leads are running back-to-back war rooms, which accounts are eating disproportionate hours.

For each integration, the prep work is: API access (most tools have one; some media databases lag here), connector configuration through your platform, scope-of-data agreement (what the Brain reads vs ignores - critical for Slack DMs, partner-only channels, and crisis-team rooms), and refresh frequency (lesson 6 covers cadences).

---

**Stream 2: Meeting Records**

The unstructured human layer. This is where the most valuable Brain content lives because it contains the reasoning, the client's actual feedback in their actual words, the journalist's actual question, the creator's actual ask - context that never makes it into a status doc:

- **Client status calls.** What the client said, killed, approved, asked for next. Surfaces client-specific patterns - "this CMO consistently wants to be quoted in the lead paragraph or not at all."
- **Crisis war rooms.** What was on the table, what was killed, what was approved, what the rationale was, what the legal posture was. The single highest-value transcript type in the dept because crisis decisions are the ones the dept needs to remember verbatim years later.
- **Talent and influencer briefings.** What the creator was briefed on, what they pushed back on, what was renegotiated. Surfaces creator-specific patterns - "this talent agent will not move on rate but flexes on deliverables."
- **Journalist relationship meetings.** Press lunches, beat-reporter check-ins, exclusive offers. What the reporter cares about, what they have signalled they will and won't cover.
- **Post-mortems and awards-entry interviews.** Lessons-learned corpus plus strategic reasoning captured for craft-recognition submissions.

Capture mechanisms are mature in 2025 - 2026: Otter, Granola, Read, Fireflies, Zoom AI summaries, Microsoft Teams summaries. Pick one tool for the agency, get team buy-in (with explicit client consent where required by MSA and explicit talent consent where required by contract), and route transcripts to a drive folder the Brain reads. For crisis war rooms and litigation-adjacent calls, route to a partner-only scoped folder with appropriate access tags and legal-hold flags where required.

---

**Stream 3: Internet Research**

External signals the dept needs without an internal source:

- **Competitor launches and competitive coverage.** What rival brands are announcing, how the press is covering them, what messaging is winning the news cycle. Critical for share-of-voice context.
- **Journalist moves.** Reporters changing outlets, beats, or leaving the industry. Critical for keeping the media database current and for noticing when a friendly contact lands somewhere strategically valuable.
- **Platform algorithm and policy shifts.** Instagram Reels reach, TikTok creator-fund updates, YouTube Shorts monetisation, Threads vs X dynamics, LinkedIn creator weighting. Keeps influencer-led campaigns aligned with current platform reality.
- **Influencer-economy benchmarks.** Influencer Marketing Hub, Sprout Social Index, Tagger and CreatorIQ benchmark reports. Sets the calibration for "is this creator rate reasonable" and "what is the category benchmark for engagement on a beauty Reel."
- **Cultural and news context.** Music, sport, politics, breaking news cycles. Answers "is this launch landing into the right cultural moment, or are we about to drop into a news cycle that will bury us."
- **AI-tooling shifts.** Generative AI capabilities for image, video, voice; deepfake detection; synthetic-media disclosure. Critical for both influencer content authenticity and crisis-comms preparedness against synthetic-media attacks.
- **Regulatory updates.** FTC influencer disclosure (#ad, material connection rules), EU DSA, ASA / CMA on advertising standards, MRC measurement, SEC Reg FD for IR-adjacent comms, FDA promotional review for pharma. Catches them so a missed update does not become an enforcement letter or client-call disaster.

Capture pipelines: RSS feeds, purchased data subscriptions (Cision and Muck Rack carry some of this natively), manual flagging by the PR-ops lead or research analyst, web scraping (with care for terms-of-service). Volume is lower than the other two streams; quality and recency are what matter.

---

**Best Practices for Dynamic Data**

- **Start with the two streams that pay back fastest.** Software integrations (media database + coverage + influencer + social listening) and meeting records (status calls + war rooms) are the highest value. Internet research comes in waves 2 - 3 of the rollout.
- **Set refresh cadences explicitly.** Social listening near-real-time during crisis windows; coverage and influencer activity hourly; transcripts on completion; Slack daily; internet research weekly. Lesson 6 covers maintenance in detail.
- **Filter the noise.** Not every Cision auto-sync, social bot mention, Slack lunch thread, or 5-minute scheduling-call transcript belongs in the Brain. Filter aggressively so signal-to-noise stays high.
- **Handle confidentiality at ingest, not later.** Apply consent flags, per-client and per-talent access tags, partner-only crisis tags, and embargo-end timestamps at ingest. Cross-account leakage between competitive clients is impossible if access tags are right. Lesson 5 covers implementation.
- **Plan for failure.** Connectors break. Cision exports rate-limit. Social listening platforms throttle. Build monitoring so a crisis-window outage in social listening is visible within minutes, not hours.

---

**What This Means For You**

- **For the Head of PR / Head of Influencer**: dynamic data is where the Brain's operational value lives. The investment is mostly capture infrastructure - meeting transcription, media-database connectors, social-listening API wiring, influencer-platform sync. Once set up, the Brain stays current automatically.
- **For the Head of PR Operations / IT**: this is the heavier engineering part. Connector configuration, transcript pipelines, Slack access scoping, cross-account access control, monitoring, refresh cadences. Cross-account leakage between competitive clients (think Meta vs TikTok, Pepsi vs Coke, Pfizer vs Moderna) is the highest-stakes failure mode - build access tags into ingest, not retrieval.
- **For Senior Publicists and Influencer Managers**: get the team into the habit of routing client-status, war-room, and talent-briefing transcripts to the Brain folder. The agency's institutional learning depends on it. For crisis war rooms in particular, this is the difference between a 5-year-old playbook and a living one.
- **For Junior Publicists and Influencer Coordinators**: assume your client and creator-call transcripts go into the Brain. Practise saying things on call you would be comfortable having captured - same standard as if the senior partner were in the room. Freelancer-led work gets ingested only where contract terms permit.

---

**Apply It**

Pick the two highest-value dynamic streams (media database plus coverage plus influencer plus social listening, then client status calls plus war-room transcripts) and stand up the capture pipelines. Set refresh cadences for each. The Brain becomes operationally useful the day these pipelines run reliably. Lesson 5 (RAG Architecture) covers how the Brain retrieves from this data to answer questions.
