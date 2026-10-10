**Overview**

Dynamic data is the live operational layer of the Production Brain. Where static data (lesson 3) tells the Brain who the agency is and what each vendor's track record actually is, dynamic data tells the Brain what is happening across the dept right now - which bids are out, which shoots are in pre-production, which edits are in client review, which invoices just landed, what union or insurance bulletin dropped this morning, what reels are circulating that the team should know. Without dynamic data the Brain answers from history alone; with it, the Brain becomes a real-time production partner that surfaces what changed today and what it means for the jobs in flight.

---

**The Three Streams of Dynamic Data**

Dynamic data for a Production & Studio Brain breaks into three streams:

- **Software integrations.** The continuous data flowing in from the tools the dept uses every day - production-management activity, bid versions, project management activity, edit and post-tool activity, DAM uploads, Frame.io and Wipster review threads, Slack channels, calendar entries, vendor invoices, time-tracking entries. This is the structured, machine-generated layer.
- **Meeting records.** Transcripts and summaries from PPMs, dailies reviews, rough-cut reviews, fine-cut reviews, wrap meetings, post-shoot debriefs, vendor post-mortems, reconciliation reviews. This is the unstructured, human-generated layer that captures the qualitative context - why a shoot day went long, why a vendor underperformed, what the client actually said about cut three, what the post supervisor flagged at handover.
- **Internet research.** External signals the dept needs to stay current - new director reels, post-house and animation-studio sizzle reels, location-service company offerings, union bulletins (SAG-AFTRA, ACTRA, PACT, Equity, IATSE), insurance bulletins, music-licensing market shifts, AI tooling shifts in production and post, regulatory updates (FTC influencer disclosure, EU AI Act on synthetic media, child-talent protections by jurisdiction).

Each stream has its own capture pipeline, refresh cadence, and quality treatment. Below.

---

**Stream 1: Software Integrations**

The structured operational data, pulled continuously from the dept's daily tools:

- **Production-management / budgeting activity.** Bid version creation, line-item changes, schedule shifts, contingency draws, vendor PO issuance, reconciliation entries. Answers "which bids are running over template," "what's the bid-to-actual variance on this client across 18 months," "which line items consistently come in hot."
- **Project management activity.** Job status transitions, milestone shifts, assigned producers, deadline shifts, approvals and kills logged. Answers "which jobs are at risk this week," "which EPs are over-allocated."
- **DAM uploads and finished work.** Hero films, finishing masters, photography, behind-the-scenes content landing in the asset library. Keeps the "what we made" corpus growing.
- **Edit and post-tool activity (Frame.io, Wipster, Iconik, Avid bin activity).** Edit version uploads, client and EP review comments, revision counts, approval flags, post timeline data. Surfaces in-flight post context that never makes it into a transcript or a written report.
- **Slack / Teams channels.** Job channels, vendor channels, on-set group chats, post-supervisor channels (with access scoping). Captures the off-handed observations and in-flight problems the file system never records - "the DOP is asking for an extra grip day because the gimbal kit isn't what was specced."
- **Calendar.** Shoot days, PPMs, dailies reviews, client reviews, wrap meetings. Surfaces dept-wide patterns - which EPs are running back-to-back shoots, which accounts are eating disproportionate hours.
- **Vendor invoice activity.** Invoices arriving, POs being closed out, variance flags. Real-time signal on overage and on-budget health.
- **Time-tracking entries.** Producer and crew hours by job. The signal underneath utilisation and over-allocation metrics.

For each integration, the prep work is: API access (most tools have one - Showbiz exports, Frame.io API, Wipster API, Slack API, the project management vendor's API), connector configuration through your platform, scope-of-data agreement (what the Brain reads vs ignores - critical for Slack DMs and post-supervisor channels), and refresh frequency (lesson 6 covers cadences).

---

**Stream 2: Meeting Records**

The unstructured human layer. This is where the most valuable Brain content lives because it contains the production reasoning, the client's actual feedback in their actual words, the kill rationale, the wrap-meeting candor - context that never makes it into a deck or a project management note:

- **PPMs (pre-production meetings).** Director attendance, client questions and concerns, the line producer's risk callouts, contingency rationale. Teaches pattern-recognition - "in this studio, EPs consistently push back on stunt-day contingency and locations the line producer hasn't been to."
- **Dailies and rough-cut reviews.** What the EP / CD / client praised, killed, sent back. Surfaces director-specific patterns - "this director's first cut is always 20% long; this editor consistently nails comedic timing on first pass."
- **Wrap meetings and post-shoot debriefs.** What happened on set, what went wrong, what would the team do differently. Highest-value content per minute because it is the studio's actual lessons-learned corpus.
- **Vendor post-mortems.** Honest after-the-fact reviews of how a production company, post house, casting director, or music supervisor performed on a specific job. Feeds the vendor / crew master quality notes.
- **Reconciliation reviews.** What the budget did versus the bid, line-by-line, with root-cause notes. The numerical truth of the job.

Capture mechanisms are mature in 2025 - 2026: Otter, Granola, Read, Fireflies, Zoom AI summaries, Microsoft Teams summaries. Pick one tool for the studio, get team buy-in (with explicit client and vendor consent where required by MSA or vendor contract), and route transcripts to a drive folder the Brain reads. For client-confidential reviews and union-sensitive shoot debriefs (e.g. on-set incidents, SAG-AFTRA flagged conditions), route to access-scoped folders with appropriate tags.

---

**Stream 3: Internet Research**

External signals the dept needs without an internal source:

- **Director and DOP reels.** Smuggler, Anonymous, Stink, Pulse, Caviar, Park Pictures, Biscuit, MJZ, Hungry Man, etc. Captures who is shooting what, in which categories, with what production company. Strategist or EP flags monthly.
- **Post-house and animation-studio reels.** Framestore, MPC, The Mill, Method, Buck, Psyop, Tendril, Block & Tackle, Imaginary Forces, etc. Updates the dept's craft awareness for finishing, VFX, design, and animation.
- **Location-service companies.** New territory openings, incentive shifts (Iceland, Spain, Hungary, Australia, New Zealand, Mexico, Colombia, Georgia rebates and tax credits). Affects bid economics.
- **Union bulletins.** SAG-AFTRA (US), ACTRA (Canada), PACT (UK), Equity (UK / Australia), IATSE (US / Canada). Rate changes, agreement updates, AI-and-talent-likeness provisions, hazardous-work codes.
- **Insurance bulletins.** Production insurance market shifts (Allianz, Chubb, Tokio Marine HCC, Front Row), war / weather / pandemic exclusion changes. Affects bid contingency and shoot location selection.
- **Music-licensing market.** Sync rights pricing trends, AI-music licensing developments, library and publisher consolidations.
- **AI-tooling shifts.** Generative AI craft moves (image, video, voice models), production-tool integrations (Runway, Sora, ElevenLabs, Midjourney, virtual production / LED-volume tooling). Keeps the team's craft current and signals when the in-house studio's capability set should expand.
- **Regulatory updates.** FTC influencer disclosure, EU AI Act on synthetic media, ASA / Ofcom / NAD guidance, MRC measurement, SAG-AFTRA AI rules, jurisdiction-specific child-talent and on-set safety laws (California Coogan, NSW WorkCover, etc.).

Capture pipelines: RSS feeds, industry-pub subscriptions (Shoot Online, Little Black Book, Campaign, AdWeek), purchased data subscriptions (Variety Production Database), manual flagging by the production-ops lead or EP, web scraping (with care for terms-of-service). Volume is lower than the other two streams; quality and recency are what matter.

---

**Best Practices for Dynamic Data**

- **Start with the two streams that pay back fastest.** For most studios, software integrations (production-management + project management) and meeting records (PPMs + wrap meetings + reconciliation reviews) are the highest value. Internet research comes in waves 2 - 3 of the rollout.
- **Set refresh cadences explicitly.** Production-management activity refreshes hourly. DAM uploads refresh on completion. Meeting transcripts on completion. Slack archives daily. Vendor invoices on receipt. Internet research weekly. Lesson 6 covers maintenance in detail.
- **Filter the noise.** Not every production-management activity record matters (auto-status syncs, system-generated reminders). Not every Slack message needs ingestion (lunch threads, gifs, courier-arrival pings). Not every meeting transcript needs ingestion (5-minute scheduling calls, talent-call confirmations). Filter aggressively so the Brain's signal-to-noise ratio stays high.
- **Handle client confidentiality and union sensitivity at ingest, not later.** Apply consent flags to meeting transcripts where the client has not consented to AI processing. Apply per-client access tags so cross-account leakage is impossible. Tag union-sensitive content (talent rates, minor-talent records, on-set incidents) so it is access-scoped to senior EPs and HR. Lesson 5 covers how this is implemented.
- **Plan for failure.** Connectors break. Transcripts fail to upload. Showbiz exports get rate-limited. Build monitoring so the production-ops lead knows when the Brain's freshness is degrading.

---

**What This Means For You**

- **For the Head of Production / Executive Producer**: dynamic data is where the Brain's operational value lives. The investment is mostly capture infrastructure - PPM and wrap-meeting transcription, production-management and project management connector wiring, Frame.io and Wipster review ingestion. Once set up, the Brain stays current automatically.
- **For the Head of Studio Operations / IT**: this is the heavier engineering part. Connector configuration, transcript pipelines, Slack access scoping, cross-account access control, monitoring, refresh cadences. Cross-account leakage and union-sensitive content scoping are the highest-stakes failure modes - build access tags into ingest, not retrieval.
- **For Senior Line Producers and Post Supervisors**: get the team into the habit of routing PPM, wrap, and reconciliation-review transcripts to the Brain folder. The dept's institutional learning depends on it - and the vendor / crew master quality notes that you and your peers update post-shoot are the highest-leverage feedback loop in the system.
- **For Junior Producers and Production Coordinators**: assume your PPM and wrap transcripts go into the Brain. Practise saying things on call you'd be comfortable having captured - same standard as if the EP were in the room. Freelance crew content gets ingested only where contract terms permit; talent performance content has stricter rules.

---

**Apply It**

Pick the two highest-value dynamic streams (production-management + project management activity, then PPM + wrap meeting + reconciliation transcripts) and stand up the capture pipelines. Set refresh cadences for each. The Brain becomes operationally useful the day these pipelines run reliably. Lesson 5 (RAG Architecture) covers how the Brain retrieves from this data to answer questions.
