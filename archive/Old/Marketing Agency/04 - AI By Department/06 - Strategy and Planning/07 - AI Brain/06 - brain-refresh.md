**Overview**

A Strategy Brain that was built six months ago and never updated is worse than no Brain. Stale data produces confident-but-wrong answers ("here's the positioning frame we'd recommend for this client" - based on a brand book from before the rebrand, or a segmentation that has since been superseded), erodes planner trust, and quietly degrades the dept's craft quality. This lesson is the playbook for keeping the Brain current and accurate over time - refresh cadences per data type, monitoring, quality checks, and the ongoing cost.

---

**Refresh Cadences Per Data Type**

Different data needs different refresh cadences. Building these in from day one is what separates a healthy Brain from one that ages out:

- **Project management activity (hourly).** Real-time activity matters for the dept's common queries ("what audits are in flight," "which positioning work is at risk"). Most tools expose webhooks or APIs; the Brain processes updates within the hour.
- **Research-repository activity (on save).** When a planner saves a new interview transcript, theme, or synthesis doc in Dovetail / EnjoyHQ / Aurelius, it should hit the Brain within minutes. The freshness here directly compounds into the Brain's audience-truth answer quality.
- **Pretest and brand-tracking results (on wave publication).** When System1, Kantar, Zappi, Latana, or Tracksuit publishes a wave or a pretest read, ingest immediately. Stale brand-tracking data is one of the highest-risk content types because planners use it to ground recommendations.
- **Survey platform responses (daily during fielding, on close).** Bespoke quant fielding daily; final dataset and synthesis on close.
- **Meeting transcripts (on completion).** Audit interviews, positioning workshops, pretest debriefs, and strategy-creative handover sessions are highest priority.
- **Slack / Teams archives (daily).** Lower-value-per-record. Run overnight. Apply channel-scoped access tags during ingest.
- **Email and drive (daily or weekly).** Lower-value-per-record. Run overnight.
- **Internet research (weekly).** Trend reports, competitor positioning shifts, cultural news, audience-behaviour signals, regulatory updates. Major category events get event-triggered refresh.
- **Static data (quarterly, plus client-trigger).** Agency info, planner profiles, playbook, KPIs. 30-minute review each quarter with the four category owners. Per-client brand systems and audience frameworks get event-triggered refresh on rebrand, new segmentation wave, brand-tracking refresh, or CMO change. Annual deep review of agency positioning and discipline capabilities.

These are defaults. A high-volume strategy dept may push project management to a 15-minute cycle; a small studio may run everything daily. The principle is: the refresh cadence matches how fast each data type changes in the business.

---

**Quality Monitoring**

A Brain can be running and refreshing on schedule and still be quietly degrading in quality. Build these monitors in:

- **Retrieval freshness.** Spot-check 10 - 20 queries per month. Are the retrieved chunks from the latest brand-tracking wave and recent audits, or from old indices that never got cleaned up? If freshness slips, ingestion is failing silently.
- **Answer accuracy.** Pick "known-answer" queries senior planners can verify (past positioning details, client kill rationale, segmentation specifics, pretest scores). Run monthly. If answers drift, something is broken upstream.
- **Citation coverage.** Every Brain answer should cite source chunks. Spot-check that citations are real (pointing to actual audits, transcripts, brand-tracking waves, pretest reads). A Brain that cannot cite is making things up - especially dangerous for strategy work because a hallucinated insight or segmentation finding can compound into creative briefs and pitch decks.
- **Cross-account leakage check.** Quarterly, run a battery of queries from a Coca-Cola-staffed planner's permissions and confirm zero Pepsi content surfaces, and vice versa across every competitive account pair. Run the same check on panel-licence boundaries. The highest-stakes monitor in the dept.
- **Respondent-PII leakage check.** Quarterly, sample audit-interview retrievals and confirm respondent names, locations, and sensitive disclosures are pseudonymised. Required for research-vendor compliance and GDPR / CCPA.
- **User-reported failures.** One-click "flag this answer" mechanism so planners can surface bad outputs. The AI Champion reviews flags weekly. Highest-value monitor because it surfaces failure modes you would not predict - stale positioning guidance, superseded segmentation referenced as current, hallucinated past pretest scores.

---

**Pruning And Cleanup**

The Brain's corpus grows continuously. Without pruning, three problems emerge:

- **Stale chunks dilute retrieval.** A 5-year-old segmentation for a client who has since re-segmented still gets retrieved on similarity match. Decide a retention window per data type (36 - 60 months for finished positioning work, 12 - 24 months for active audit interviews, 6 - 18 months for pretest reads tied to specific concepts, indefinite for category POVs and methodology docs, archived-but-deprecated for pre-rebrand or pre-resegmentation client work).
- **Cost grows linearly.** Every chunk in the vector DB costs storage and query compute. Without pruning, the bill grows with corpus age.
- **Privacy obligations compound.** Every retained chunk is data the agency is responsible for. Lost clients may invoke right-to-delete; departed planners may have IP that should be removed; respondent consent windows may expire; MSA changes may force removal; panel-licence renewals may change permissible ingestion. The pruning workflow needs to support targeted deletion, not just bulk expiry.

The right pattern: a quarterly pruning review where the strategy-ops lead removes chunks past retention, processes deletion requests, clears records flagged for removal, and re-checks respondent consent expiry.

---

**Brain Refresh When Major Things Change**

Some events require a full re-index of part of the Brain's corpus, not just incremental refresh:

- **Client rebrand or repositioning.** When a client publishes a new brand book, repositions, or runs a fresh segmentation, the per-client brand system and audience framework get a full re-ingest. Critical: subsequent retrievals must default to the new system, not the old.
- **Account loss or account win.** Losing an account means processing the client's right-to-delete. Winning an account means a 2 - 4 week project to ingest the new client's brand audit, segmentation, JTBD library, and onboarding materials.
- **Agency acquisition or merger.** Add the acquired agency's historical strategy work to the Brain. Typically a 6 - 12 week project plus access-control review to prevent cross-portfolio leakage.
- **Panel or syndicated-data licence change.** When a research vendor (WARC, Mintel, Kantar, Nielsen, GWI, YouGov, System1, Tracksuit) updates their AI-ingestion terms, the ingestion pipeline and access tags need review. Put a calendar reminder against each major vendor's licence anniversary.
- **Regulatory change.** EU AI Act enforcement milestones, GDPR / CCPA changes on segmentation and audience data, FTC influencer disclosure, ASA / Ofcom shifts. The static-data corpus needs a deeper refresh than the quarterly review.
- **Embedding model upgrade.** When the agency upgrades the embedding model, the entire corpus typically needs re-embedding to stay coherent. Plan this as an annual event.

---

**Ongoing Maintenance Cost**

For a 15 - 40 person Strategy & Planning department, realistic ongoing cost after the initial build:

- **Strategy-ops lead time.** 10 - 18 hours per month covering refresh-cycle monitoring, quality checks, user-flag review, cross-account leakage testing, respondent-PII spot-checks, and quarterly pruning. Annual deep review takes additional 3 - 5 days.
- **Infrastructure costs.** Vector DB and LLM API costs continue at the same per-month range from lesson 1 ($400 - $1,400 per month combined for most 15 - 40 person depts, growing with corpus).
- **Periodic re-index.** When embedding models upgrade or major changes happen (rebrands, resegmentations, account loss / win, agency M\&A, panel-licence shifts), plan a 1 - 3 week project per event. Typically two to four events per year for an agency of this size.
- **Vendor or in-house support.** If the Brain was built by a vendor or fractional engineer, retainer for ongoing support is typically $1,500 - $5,000 per month for a dept of this size. If built in-house, the equivalent time of an internal strategy-ops / IT lead.

Total ongoing run rate: roughly $30K - $80K per year after Year 1, depending on whether the agency runs in-house or with vendor support.

---

**What This Means For You**

- **For the Chief Strategy Officer / Head of Planning**: the Brain is a system that needs maintenance, not a product that runs forever. Budget the ongoing cost and strategy-ops time from day one. Without a maintenance plan, the Brain reverts to being worse than no Brain within 9 - 12 months.
- **For the Head of Strategy Operations / IT**: build monitoring in at construction time, not after the first incident. Quality monitors, cross-account leakage audits, respondent-PII spot-checks, and pruning workflows are non-negotiable. The cross-account and PII audits are the single most important recurring tasks.
- **For Planning Directors and Senior Planners**: your job is to flag bad outputs. Build the habit of clicking "flag this answer" when the Brain references superseded segmentations, stale brand-tracking, or work from the wrong account. Your feedback is what keeps the Brain calibrated.
- **For the AI Champion**: this needs the most ongoing attention. Block recurring time monthly for quality review, quarterly for pruning, leakage testing, and PII spot-checks, annually for embedding-model upgrades and panel-licence re-audit.

---

**Apply It**

Before the Brain goes live, the agency should have written-down refresh cadences per data type, defined retention windows, monitoring dashboards including a cross-account leakage check and a respondent-PII spot-check, and a named strategy-ops lead with calendar time blocked. Without these, the Brain ages out faster than it pays back. Lesson 7 (Example Brain Workflows) shows what the Brain can do once these foundations are in place.
