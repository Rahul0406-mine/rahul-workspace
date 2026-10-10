**Overview**

This lesson is the concrete inventory. An Account Director, Head of PR Operations, or fractional AI engineer should be able to read it and walk into a working session tomorrow with the source list, the owners, the connector patterns, refresh cadence, and sensitivity tags. For the architectural reasoning behind why static and dynamic data are split, chunking, and RAG retrieval, see the Data Aggregation, Static Data, and Dynamic Data lessons in the by-department view.

Every source carries five fields: named tool, connector, owner, cadence, tag. Five tags: public, dept, account-team, partner-only, legal-hold. The retriever filters on tag before similarity search.

**Static Inputs: The Slow-Changing Foundation**

Static data ingests once and refreshes quarterly or on event triggers. Lower volume, higher value per document. Around 300 to 700 documents for a 25 to 50 person dept.

- **Agency information (offices, capabilities, positioning, awards history).** Notion or agency wiki via Notion API. Owner: Head of New Business with Managing Director sign-off. Refresh: quarterly plus event-triggered on rebrand. Tag: dept for the public face, partner-only for pitch decks and win-loss.
- **Publicist, PR Director, Media Director profiles and specialisations.** HR system (BambooHR, Lattice) via CSV export plus manual interview write-ups. Owner: Head of People with PR Director and Head of Influencer input. Refresh: annually with hire / departure triggers. Tag: partner-only because the relationship inventory is a competitive asset.
- **Influencer manager and Talent Booker profiles.** Same source pattern as above. Owner: Head of Influencer. Refresh: annually. Tag: partner-only.
- **PR & Influencer playbook (pitch templates, embargo protocol, war-room convening, statement legal-review routing, FTC #ad enforcement, post-campaign measurement).** Notion or shared Drive via file watcher. Owner: PR Director with Group Account Director. Refresh: quarterly plus event-triggered post-mortem updates. Tag: dept.
- **KPI definitions and targets (reply rate by tier, pitch-to-coverage rate, share of voice, sentiment, message pull-through, influencer cost per engagement, creator repeat rate, contract close cycle time, crisis first-statement time).** One Notion doc per KPI via Notion API. Owner: PR Director or measurement lead. Refresh: quarterly. Tag: dept.
- **Per-client messaging house, holding statements, approved-spokesperson roster, no-comment policies, regulator-sensitive topics, embargo conventions.** Per-client Drive or SharePoint folder via file watcher (top 25 clients). Owner: senior Account Director per account. Refresh: client trigger (rebrand, CEO change, regulatory shift) plus quarterly review. Tag: account-team with partner override; cross-account retrieval blocked.
- **Per-client crisis playbook and after-action archive.** Per-client crisis subfolder via file watcher plus manual post-mortem upload. Owner: PR Director or crisis specialist on the account. Refresh: post-incident plus quarterly check. Tag: partner-only and legal-hold where litigation is foreseeable.
- **Agency POV documents and awards entries (Sabres, PRWeek, Cannes PR, Cannes Social and Influencer, Effies).** Drive POV folder via file watcher. Owner: ECD with PR Director and Head of Influencer. Refresh: as published. Tag: dept.

**Dynamic Inputs: The Live Operational Stream**

Dynamic data refreshes continuously or on a fast cadence. Higher volume, lower value per record, compounding as the corpus grows.

- **Pitch CRM activity (sent pitches, opens, replies, declines, coverage outcomes).** Cision and Muck Rack via native API; Cision supplemented by daily CSV pull. Owner: PR Director with PR Operations. Refresh: hourly Muck Rack, daily Cision. Tag: account-team plus dept aggregates.
- **Earned coverage clip feed.** Cision, Muck Rack, Brandwatch via API and RSS. Owner: PR Operations. Refresh: hourly. Tag: account-team with dept aggregates.
- **Social listening (mentions, sentiment, share of voice, anomaly alerts, crisis triggers).** Brandwatch, Sprinklr, Sprout Social, Hootsuite via native API. Owner: Media Director or social listening lead. Refresh: near real-time during crisis windows, otherwise every 15 minutes. Tag: account-team; crisis-window data partner-only for the war room duration.
- **Influencer platform activity (creator outreach, briefings, content delivered, posts live, performance, payment).** Tagger, Aspire via native API plus internal roster sheet. Owner: Head of Influencer with Talent Booker. Refresh: hourly. Tag: account-team plus talent-roster dept aggregates.
- **Talent contract and deal records.** Ironclad or DocuSign API plus manual upload for non-standard deals. Owner: PR Operations or Finance Director. Refresh: on execution. Tag: account-team and partner-only for deal economics.
- **Project management activity (campaign milestones, status transitions, deadline shifts).** Workamajig, Asana, Monday, or Trello via native API. Owner: Senior Producer or Studio Manager. Refresh: hourly. Tag: account-team.
- **Time and utilisation (billable hours, retainer burn).** Toggl, Harvest, Float, or Workamajig timesheets via API. Owner: Finance Director or PR Operations. Refresh: daily. Tag: partner-only at individual level, dept aggregates.
- **Creative asset versions (release imagery, video deliverables, influencer edits).** Adobe Creative Suite outputs in Frame.io plus Figma brand libraries via API. Owner: Head of Studio with ECD. Refresh: on publish. Tag: account-team; embargoed assets carry an embargo-end timestamp.
- **Paid amplification logs (influencer whitelisting, paid social against earned, search defence).** Meta Ads Manager, LinkedIn Campaign Manager, TikTok Ads, Google Ads, Mediaocean via native APIs plus Mediaocean export. Owner: Media Director. Refresh: daily. Tag: account-team.
- **Slack channels.** Account channels, war rooms, influencer-ops via Slack API with channel-level scoping. Owner: PR Operations with Group Account Director sign-off on channels in scope. Refresh: daily. Tag: account-team for client channels, partner-only for war rooms, never DMs.
- **Calendar (status calls, war rooms, talent calls, press lunches, embargo briefings).** Google Workspace or Microsoft 365 via native API. Owner: PR Operations. Refresh: hourly. Tag: account-team with partner-only for war rooms.
- **Meeting transcripts (status calls, war rooms, talent briefings, journalist meetings, post-mortems, awards interviews).** Granola, Otter, Read AI, Loom, Zoom AI, Teams AI via per-tool API drop to the transcript folder with consent metadata. Owner: Senior Producer or meeting host. Refresh: on completion. Tag: account-team, partner-only on war rooms, legal-hold on litigation-adjacent meetings.
- **New business pitch decks, win-loss records, prospect Slack channels.** Notion and Drive via file watcher. Owner: Head of New Business. Refresh: per pitch cycle. Tag: partner-only.
- **Pitchly content library and Pendo creative ops data.** Native APIs. Owner: Studio Manager and Head of New Business. Refresh: daily. Tag: dept for templates, account-team for client-specific content.

**External Research Inputs**

A thin layer of external signal so the Brain can answer questions in context.

- **Journalist moves (reporters changing outlets, beats, leaving the industry).** Muck Rack and Cision alerts plus manual analyst tagging via API and RSS. Owner: PR Director or media-relations lead. Refresh: daily. Tag: dept.
- **Competitor brand coverage and launches.** Brandwatch and Sprinklr competitor watchlists via API. Owner: Media Director with Strategy Director. Refresh: daily. Tag: account-team and dept.
- **Platform algorithm and policy shifts (Reels, TikTok creator-fund, YouTube Shorts monetisation, Threads, LinkedIn creator weighting).** Paid newsletters, platform announcements, Sprinklr platform updates via RSS plus analyst tagging. Owner: Head of Influencer or social listening lead. Refresh: weekly. Tag: dept.
- **Regulatory updates (FTC #ad disclosure, ASA rulings, EU DSA, EU AI Act generative-content disclosure, GDPR / UK GDPR, CCPA, CARU, COPPA, FDA promotional review, SEC Reg FD).** Regulator sites, IAB updates, BBB National Programs, law-firm bulletins via RSS plus analyst tagging. Owner: PR Director with legal director input. Refresh: weekly with same-day flag on enforcement letters. Tag: dept.
- **Influencer economy benchmarks and category rate cards.** Influencer Marketing Hub, Tagger and Aspire benchmarks, Sprout Social Index via PDF ingest and RSS. Owner: Head of Influencer or measurement lead. Refresh: monthly. Tag: dept.
- **Cultural and news context (music, sport, politics, breaking news).** Curated RSS bundle plus Brandwatch trending topics. Owner: Strategy Director or Senior Strategist. Refresh: daily. Tag: dept.

**What Gets Deliberately Excluded**

What stays out matters as much as what comes in:

- **HR records beyond role and tenure.** Compensation, performance reviews, personal contact details. The Head of People owns the line.
- **Legal-privileged content unless flagged for legal-hold ingestion.** Outside counsel communications, litigation-strategy memos. The legal director sets the line per matter.
- **Client content from accounts without an AI-ingestion addendum.** The Head of New Business and Group Account Director maintain the in-scope client list, refreshed per MSA review.
- **Talent content from creators or talent agents without an AI-ingestion addendum.** Head of Influencer and Talent Booker maintain the in-scope talent list.
- **Competitor brand confidential information leaked via hires from other agencies.** Conflict policy and NDA walls hold; the Brain enforces them at the access tag layer.
- **Personal Slack DMs and non-business calendar entries.** Hard line.

The retriever filters on these tags before doing similarity search, so a query from a junior publicist on account A cannot surface account B's crisis playbook even if the question semantically matches.

**What This Means For You**

- **For the Head of PR Operations**: this inventory is your build map. Walk it source by source, confirm the connector, name the owner, lock the cadence, set the tag. Static inputs ingest first. For the static-then-dynamic reasoning, see the Data Aggregation lesson in the by-department view.
- **For the PR Director and Head of Influencer**: most sensitive sources sit under your roles. Your sign-off on the access tag matrix is what stops cross-account leakage and competing-brand conflict surfacing.
- **For Account Directors and Group Account Director**: you own per-client static inputs (messaging house, crisis playbook, approved spokespersons) and per-client dynamic feeds (status transcripts, account Slack). Your discipline here decides how good the Brain is on your account.
- **For the Finance Director and Senior Producer**: Workamajig, Toggl, Harvest, Float carry the commercial reality (retainer GP%, billable utilisation, project margin) the Brain needs for roster, ramp, and pitch-economics questions.
- **For the Head of Studio and ECD**: Adobe Creative Suite, Frame.io, Figma, and Pitchly feed in too. Confirm embargo timestamp tagging and per-client asset scoping.
- **For PR Operations**: cross-check this list against the Example PR & Influencer Brain Workflows lesson in the by-department view to confirm the Brain can serve the strategic queries you have committed to.

**Apply It**

Set up a two-hour working session this week with Head of PR Operations, PR Director, Head of Influencer, Group Account Director, and Finance Director. Walk every source, confirm owner, cadence, and tag, and flag any source where the connector is not yet known. The output is a Notion page that becomes the build plan for weeks one to six.
