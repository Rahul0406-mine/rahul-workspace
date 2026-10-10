**Overview**

An agency-wide Brain programme built six months ago and never updated is worse than no Brain. Stale data produces confident-but-wrong answers ("here is the average creative-review cycle on our retainer accounts" - from before the new ECD changed the rhythm; "this client has never approved swear words in voiceover" - because the brand-voice guide was refreshed last quarter; "this campaign won bronze at D\&AD" - the entry was withdrawn three months ago), erodes user trust, and quietly degrades decision quality. Worse: a stale Brain citing embargoed work that has been pulled, or a freelancer who has been let go, is a confidentiality and reputational risk. This lesson is the cross-dept playbook for keeping every Brain current - refresh cadences per data type, monitoring, quality checks, pruning, ongoing cost, and the platform-team operating model.

---

**Refresh Cadences Per Data Type, Across Depts**

Different data needs different refresh cadences. Building these in from day one is what separates a healthy Brain from one that ages out:

- **Ad-platform performance (minutes to hourly).** Meta, Google, TikTok, LinkedIn, DV360. Broadcast and OOH pacing. "Right now" queries refresh within minutes for Media, hourly for most others.
- **Project tooling activity (hourly).** Asana / Monday / Wrike, HubSpot / Salesforce, Frame.io / Wipster, Bynder / Brandfolder. Webhooks plus Bulk API, processed within the hour.
- **Meeting transcripts (on completion).** Otter, Granola, Read, Fireflies, Avoma, Zoom AI summaries feed 10 - 30 minutes after the meeting ends - subject to client-NDA and consent filters.
- **Resourcing and time data (nightly).** Float / Resource Guru / Runn bookings, Harvest / Toggl / Replicon time entries. Nightly rollups for utilisation and capacity queries.
- **Asset events (real-time on publish).** Bynder, Brandfolder, Air, Adobe CC fire on event. The Creative Brain's casebook stays current with finals.
- **Finance close and AP / AR (daily to weekly).** Xero / QuickBooks / NetSuite daily. Project profitability tools weekly during close. Retainer reconciliations on billing cycle.
- **Slack and email channels (daily).** Lower signal-per-message but useful in aggregate. Overnight. Filter bot noise and studio-banter channels.
- **Social listening (daily to weekly).** Brandwatch, Sprinklr, Talkwalker. Daily for active campaigns, weekly for category monitoring.
- **Internet research (weekly).** Cultural trends, award shortlists, holdco movement, CMO changes, platform algorithm updates. Major events (a CMO firing on a target prospect, a platform policy change affecting live campaigns) trigger immediate ingest.
- **Static data (quarterly).** Agency info, charters, playbooks, KPI books, craft principles, POV. Annual deep review for positioning, POV, rate card, craft principles.
- **Event-driven refresh for high-stakes static.** Rate card - immediate on Operations update. Client brand-voice guide - immediate on client approval. Conflict matrix - immediate on pitch win / loss. A stale rate card prices the wrong number into a SOW; a stale voice guide lands the wrong tone; a stale conflict matrix surfaces the wrong client's work.

---

**Quality Monitoring**

Every Brain can be refreshing on schedule and still be quietly degrading. Build these monitors in from day one:

- **Retrieval freshness.** Spot-check 10 - 20 queries per Brain per month. If freshness slips, the pipeline is failing silently. Common causes: Asana custom-field change, HubSpot pipeline rename, Frame.io workspace migration, Bynder taxonomy edit, ad-platform API rotation.
- **Answer accuracy.** Pick "known-answer" queries the dept lead can verify (gross margin on the Dove account last quarter, freelancer day rate for a senior writer in London, named ECD on Account X, brand-voice principles for Client Y). Run monthly.
- **Citation coverage.** Every answer cites source chunks. Spot-check citations are real, not hallucinated.
- **Client-partition integrity.** Quarterly, run a "would this user retrieve this from the client folder directly" check. Particularly important for cross-client queries to confirm the conflict matrix is enforcing.
- **User-reported failures.** One-click "flag this answer" across every dept. AI Champion reviews weekly. Plus the agency-specific failure mode: "this surfaced something it should not have" - a live-pitch leak, a competitor-client cross-reference, a confidential commercial term.
- **Access-control audit.** Quarterly, sample queries across user tiers (junior, senior, partner, freelancer-on-loan) to confirm the filter enforces source-system permissions and the conflict matrix.

Platform team carries the monitoring; dept leads provide the known-answer queries; the COO or General Counsel reviews the client-partition and conflict-matrix audits.

---

**Pruning And Cleanup**

The corpus grows continuously. Without pruning, three problems compound:

- **Stale chunks dilute retrieval.** A 30-month-old creative review for a lost client, a 4-year-old pitch deck for a rebranded brand, a 3-year-old freelancer profile for someone gone in-house - all still retrieved on similarity match. Set retention: 24 - 36 months for call transcripts, indefinite for awards-cleared casebook entries, 12 - 18 months for unconverted pitch material, 12 - 24 months for freelancer pipeline data, 24 months for project closeouts, 7 years for financial transactions.
- **Cost grows linearly.** Every chunk costs storage and query compute. Without pruning, the monthly bill grows with corpus age.
- **Confidentiality obligations compound.** Every retained chunk is data the agency is responsible for under MSAs, GDPR, CCPA, AU / UK privacy acts. Lost-client material has to come out fast - retaining a former client's data while pitching their competitor is a clear breach. The pruning workflow has to support targeted deletion, not just bulk expiry.

Quarterly pruning review per Brain. Dept ops lead removes chunks past retention, processes deletion requests, clears flagged records.

---

**Refresh When Major Things Change**

Some events trigger a full re-index of part of a Brain's corpus:

- **Client win or loss.** A new retainer brings in volumes of brand material, voice guides, audience research, historical work. A lost retainer triggers a partition-purge cycle per the MSA's data-return-or-destroy clause.
- **Pitch win triggering a conflict.** New conflict tag added; existing competing client partitions re-tagged; retrieval boundaries re-tested.
- **CRM or PM migration.** HubSpot to Salesforce, Asana to Monday. Re-index against the new schema.
- **DAM migration.** Bynder to Brandfolder, or local file servers to Air. Breaks Creative Brain ingestion until re-aligned.
- **Holdco rollover.** When an independent is acquired (or a holdco shop is spun out), substrates, vendor contracts, and client partitions get re-architected.
- **Major rebrand of the agency itself.** New POV, voice, craft principles. Reset the agency-general layer of every Brain.
- **Embedding model upgrade.** Models improve every 12 - 18 months. Re-embed the substrate to stay coherent.
- **New dept Brain online.** Platform team validates schema, access tags, client partitions, conflict tags, cross-Brain queries.

---

**Ongoing Maintenance Cost**

For a 150 - 250 person agency with 4 - 6 Brains live and 2 - 4 in build, realistic ongoing cost after the substrate is in:

- **Dept ops lead time.** 8 - 16 hours per dept per month covering monitoring, quality checks, flag review, quarterly pruning, confidentiality evidence. Annual deep review per Brain adds 2 - 4 days.
- **Platform team time.** 0.4 - 0.8 FTE platform / data engineer (or fractional partner) on the shared substrate (connector reliability, schema-change detection, monitoring, embedding upgrades, MCP evolution).
- **Infrastructure costs.** Vector DB hosting, embedding API, LLM inference, monitoring. Typically $2,000 - $10,000 / month at this scale - lower than tech because corpus volume is lower.
- **Periodic re-index events.** Embedding upgrades, CRM migrations, client wins / losses, acquisitions. 3 - 6 events per year at an active agency, 1 - 3 weeks each.
- **AI Champion time.** 5 - 10 hours / month covering cross-dept governance, flag triage, quarterly audits, wave-planning for new Brains.
- **COO / General Counsel time.** 2 - 4 hours / quarter on client-partition and conflict-matrix audits. Higher when active pitch volumes are up.

Total ongoing run rate at this scale: roughly $200K - $500K / year inclusive of headcount allocation, dropping on a per-seat basis as adoption scales.

---

**The Sub Agent Implication**

In Phase 2, Brains are queried on demand by humans through their Co-Pilots. In Phase 3, Sub Agents query the same Brains continuously. A Sub Agent drafting creative-review responses queries the Creative Brain on every thread. A Sub Agent drafting status notes queries the Account Brain on every retainer. A Sub Agent drafting credentials responses queries the New Business Brain on every RFP.

Two implications: query volume rises sharply (plan for vector DB and LLM bills to grow), and quality monitoring becomes more critical (a bad answer to a Sub Agent produces an automated action, not a flagged response). A Brain built sloppily in Phase 2 becomes a hazardous autonomous-action substrate in Phase 3 - at an agency, "hazardous" can mean a client-confidentiality breach written into an automated reply.

---

**What This Means For You**

- **For the MD / Founding Partner**: each Brain is a system that needs maintenance, not a product that runs forever. Budget ongoing cost from day one. A Brain programme without a maintenance plan reverts to worse than no Brain within 9 - 12 months. A well-maintained Brain becomes one of the few things a holdco peer cannot trivially replicate.
- **For the COO**: the platform team's ongoing scope is real - 0.4 - 0.8 FTE plus dept ops leads. Build monitoring at construction time. Quality monitors, access audits, client-partition integrity, pruning, schema-change detection, embedding upgrades, audit logging are non-negotiables.
- **For dept leadership**: your dept ops lead carries ongoing maintenance. Block monthly for quality review, quarterly for pruning and audit, annually for deep review.
- **For the AI Champion**: weekly flag-review and quarterly cross-dept access-audit are standing commitments. Platform team handles technical maintenance; you handle governance. COO co-signs the client-partition audit.
- **For Individual Contributors**: flag bad outputs. Especially when they surface something they should not have (a client you do not work on, a pitch you are not on, a competitor's brand voice). The feedback keeps the Brain calibrated.

---

**Apply It**

Before any dept's Brain goes live, the agency should have: written-down refresh cadences per data type, defined retention windows per source and per client MSA, monitoring dashboards on the shared platform, deletion-request workflows, client-partition integrity checks, named dept ops leads with calendar time blocked, and an AI-Champion-led weekly flag-review cadence. Without these, every Brain ages out faster than it pays back - and at an agency, the failure mode is not just stale, it is a confidentiality breach. The next section of the Phase 2 module covers what each dept's Brain can actually do once these foundations are in place.
