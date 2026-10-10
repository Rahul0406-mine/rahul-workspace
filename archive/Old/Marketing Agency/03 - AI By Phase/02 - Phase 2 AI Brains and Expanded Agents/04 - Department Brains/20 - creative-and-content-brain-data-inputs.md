**Overview**

This is the inventory lesson. The previous lesson (Building the Creative & Content Brain) was the strategic framing; this one is the concrete checklist the creative-ops lead and the technical implementer use to scope ingestion. Every input below has a named tool, an owner role, a refresh cadence, and a sensitivity tag. By the end of this lesson, a Studio Manager or Senior Producer should be able to walk into the build kickoff and list what the Brain ingests from their slice of the dept tomorrow. The architectural treatment of static vs dynamic data and the RAG retrieval pattern lives in the by-department view of this section (see the data aggregation, static data, dynamic data, and RAG architecture lessons).

**The Five Buckets of Brain Input**

The Creative & Content Brain pulls from five buckets:

- Agency identity and playbook (slow-changing static).
- Per-client brand systems (slow-changing static, refreshed on client trigger).
- Project and production operational data (continuous dynamic).
- Creative review and client meeting records (continuous dynamic).
- External research and signals (periodic dynamic).

**Bucket 1: Agency Identity and Playbook**

Small in volume, foundational for every answer.

- **Agency positioning and POV documents.** Notion and Google Drive. Owner: MD and ECD. Quarterly. Internal.
- **Leadership and team profiles.** BambooHR or Personio for the structured spine plus Notion for prose bios. Owner: Head of People. On join / leave / promotion. Internal.
- **Capability map by discipline.** Notion. Owner: ECD with Creative Director input. Quarterly. Internal.
- **Client roster and category mix.** Workamajig or Mediaocean. Owner: Group Account Director and CFO. Weekly via connector. Leadership-scoped.
- **Awards history.** Notion or Pitchly. Owner: Head of New Business and awards lead. Per submission / shortlist. Internal.
- **Creative playbook.** Brief template, concept review protocol, tissue session structure, legal and clearance routing (ASA, FTC influencer disclosure, CARU, EU AI Act on synthetic media), kill-decision pattern, production handover checklist, post-launch retro template. Notion. Owner: Head of Studio with Senior Producer. Quarterly. Internal.
- **Creative KPIs.** Brief-to-internal-review cycle time, internal-review-to-client-share cycle time, concept-acceptance rate by client, route-to-production conversion, awards shortlist rate, retainer GP%, project margin, billable utilization, blended day rate, freelance mix. Workamajig / Harvest / Toggl / Mediaocean / Pitchly. Owner: Head of Studio with CFO. Weekly. Leadership-scoped.

**Bucket 2: Per-Client Brand Systems**

The highest-value-per-effort slice. One curated bundle per active client.

- **Current brand book.** Frontify, Bynder, or Brandfolder plus the client's shared Adobe Creative Cloud Library. Owner: lead Creative Director. On rebrand or quarterly. Client-confidential, account-scoped.
- **Voice and tone document.** Google Doc or Notion. Owner: lead Senior Writer. On client update. Client-confidential.
- **Channel template library.** TVC, OOH, social (Meta Ads Manager and TikTok Ads specs, LinkedIn Campaign Manager specs), audio, experiential, programmatic. Adobe Creative Cloud Libraries, Figma client team library, client DAM. Owner: lead Art Director. Per campaign launch. Client-confidential.
- **Golden and cautionary examples.** Approved work plus killed routes with kill rationale. Frame.io archive, Adobe Creative Cloud Libraries, Otter or Granola post-mortems, Notion. Owner: lead Creative Director. Per major project. Client-confidential, sometimes pitch-NDA-locked.
- **CMO and brand-team preference notes.** "The CMO approves the warm cut over the dark," "the brand director kills celebrity attachments," "they want the founder line buried." Curated in Notion by the Account Director from transcripts. Owner: Account Director. Monthly plus per major presentation. Client-confidential, tightly scoped.
- **Legal and clearance constraints.** Category-specific (financial copy disclosures, CARU / COPPA limits for kids work, alcohol code, pharma constraints), client-specific (talent contracts, competitor mention bans, IP carve-outs). Notion plus clearance log. Owner: PR Director. Per project plus regulatory update. Legally privileged where applicable.
- **Creative carve-outs.** Competing brand conflicts, NDA walls, talent exclusivity. MSA and account SOP in Notion. Owner: Group Account Director. Per MSA cycle. Legally privileged.

**Bucket 3: Project and Production Operational Data**

The structured spine of what is happening across the dept right now.

- **Project management activity.** Workamajig, Asana, Monday, or Trello. Brief creation, status transitions, team assignments, deadline shifts, approvals, kills, discipline tags via API. Owner: Studio Manager. Hourly. Internal, project-scoped.
- **Time and capacity tracking.** Toggl, Harvest, or Float. Current allocation per CD, writer, designer, motion lead. Feeds the Casting Sub Agent. Owner: Studio Manager. Daily. Leadership-scoped.
- **Creative ops dashboards.** Pendo (where used) and Pitchly. Owner: Head of Studio. Daily. Confidential.
- **Design tool activity.** Figma file activity and comments via API. Adobe Creative Suite (Photoshop, Illustrator, After Effects, Premiere) via Creative Cloud Libraries. Frame.io review comments, approval flags, version stamps. Owner: Studio Manager and Senior Producer. Hourly. Client-confidential per file.
- **Slack channels.** Client account channels, project channels, discipline channels (Copy, Design, Motion, Strategy, Production, Post). Slack API for Enterprise Grid. Owner: Head of Studio with Head of People for access scoping. Daily. Channel-scoped. DMs and CD-only channels excluded by default.
- **Calendar.** Review slots, client presentations, kickoffs, tissue sessions. Google Calendar or Outlook via OAuth. Owner: Studio Manager. Hourly. Internal.
- **DAM uploads of finished work.** Frontify, Bynder, or Brandfolder webhook. Owner: Studio Manager. On upload. Client-confidential per asset.
- **Loom recordings.** Internal walk-throughs and async creative reviews. Owner: Senior Producer. On creation. Client-confidential per recording.

**Bucket 4: Creative Review and Client Meeting Records**

The unstructured human layer. The highest-value qualitative content.

- **Internal creative reviews.** ECD review, CD review, tissue sessions, internal critiques. Otter, Granola, or Read AI (pick one). Owner: Senior Producer for setup, Studio Manager for routing. On completion. Internal, project-scoped.
- **Client presentations and kickoffs.** Same tool, routed to client-scoped folder. Consent flag required per MSA. Owner: Account Director. Per session. Client-confidential, consent-gated.
- **Post-launch retros.** Transcript plus structured Notion page. Owner: Senior Producer with lead CD. Per launched campaign. Client-confidential.
- **Awards-entry interviews.** Loom or transcription tool. Owner: Head of New Business with awards lead. Per entry cycle. Internal until publication.
- **New business pitch reviews and debriefs.** Same tool, NDA-locked folder. Owner: Head of New Business. Per pitch. NDA-locked.

**Bucket 5: External Research and Signals**

Outside-the-agency context.

- **Category trend reports.** WARC, Mintel, Edelman Trust Barometer, Kantar BrandZ, IPA, Nielsen. Subscription downloads. Owner: Strategy Director. Monthly. Subscription-licensed.
- **Award show shortlists and case studies.** Cannes Lions, D\&AD, One Show, Effies, AICP, Webby, Clio. Owner: Head of New Business. Per cycle. Public.
- **Competitor and brand monitoring.** Brandwatch, Sprinklr, Sprout Social, Hootsuite, Cision, Muck Rack. Owner: Strategy Director with PR Director. Daily. Public.
- **Influencer and talent intelligence.** Tagger or Aspire. Owner: Talent Booker with PR Director. Weekly. Confidential where it touches deal terms.
- **Cultural and platform signals.** TikTok format shifts, Reels algorithm changes, YouTube Shorts moves, LinkedIn Campaign Manager updates, Meta Ads Manager / TikTok Ads / Google Ads policy shifts. Platform changelog feeds plus Senior Strategist digest. Owner: Senior Strategist. Weekly. Public.
- **AI tooling shifts.** Runway, Sora, ElevenLabs, Midjourney, Adobe Firefly. Owner: Head of Studio. Weekly. Internal.
- **Regulatory updates.** ASA, FTC influencer disclosure, EU AI Act on synthetic media, IAB standards, AdChoices, CARU, COPPA, BBB National Programs, brand-safety frameworks. Regulator newsletters plus Notion log. Owner: PR Director with legal. Weekly. Internal.

**Sensitivity Tags At Ingest**

Three tiers run through every input above:

- **Internal.** Visible to anyone in the dept with Brain access.
- **Leadership-scoped.** Visible to Managing Director, ECD, Group Account Director, Head of Studio, CFO, and the relevant Creative Director. The skills inventory, billable utilization, financial KPIs, pitch debriefs, and talent contract carve-outs live here.
- **Client-confidential, account-scoped.** Visible only to the staffed account team plus leadership. Largest tier; highest-stakes failure mode is cross-account leakage. A creative on the Pepsi business cannot retrieve Coca-Cola content. Engineered at ingest with per-client access tags, not at retrieval. The RAG architecture lesson in the by-department view covers the implementation.

A fourth tag (NDA-locked or legally privileged) applies to unconverted pitches, talent contracts, and legal correspondence. Separately scoped, reviewed quarterly.

**Refresh Cadence Discipline**

Three rules keep the Brain useful:

- **Continuous (hourly to daily) for operational dynamic data.** Workamajig, Figma, Frame.io, Slack, calendar, DAM uploads. Stops refreshing, goes stale within a week.
- **On completion for meeting records.** Transcripts route the moment the tool finishes processing. A two-week backlog of unrouted transcripts is the most common failure mode.
- **Quarterly for static, plus client triggers.** Agency identity, playbook, KPIs. Per-client triggers on rebrand, voice update, MSA change. The refresh and maintenance lesson in the by-department view covers the calendar.

**What This Means For You**

- **For the Head of Creative Operations**: this lesson is the source-of-truth list. Walk through each input with the named owner and confirm source, connector, cadence, sensitivity. The implementer cannot stand up ingest until this list is locked.
- **For the Studio Manager**: most operational inputs land on you. Connector access on Workamajig, Figma, Adobe Creative Cloud, Frame.io, Slack, calendar, DAM. Block a fortnight with the implementer.
- **For the Group Account Director**: the per-client brand systems bucket is the highest-value-per-effort. Drive each Account Director to nominate the systems going in on day one. Confirm consent for each.
- **For Creative Directors and Senior Writers**: the per-client CMO and brand-team preference notes are where your tribal knowledge lands. Block the interview time with the Account Director on each account.
- **For the Strategy Director and Senior Strategist**: the external research bucket is yours. The Brain becomes a strategic partner only if cultural and category signals flow cleanly.
- **For the PR Director**: regulatory updates land on you. The clearance log keeps the Brain from suggesting an off-regulation route.
- **For the CFO and Finance Director**: the leadership-scoped KPI bucket needs your sign-off on the dashboard the Brain reads from.

**Apply It**

This week, the Head of Creative Operations walks through each of the five buckets with the named owner and produces a single document listing every input, source tool, owner, cadence, and sensitivity tag. By end of week, the implementer has a complete ingest scope. Inputs that cannot be confirmed (no owner, no consent, no connector path) defer to wave two rather than blocking the build. The Example Creative & Content Brain Workflows lesson is next and shows how these inputs combine into the queries the Brain answers on day one.
