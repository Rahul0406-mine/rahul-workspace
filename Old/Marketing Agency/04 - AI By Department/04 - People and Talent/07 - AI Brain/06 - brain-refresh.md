**Overview**

A People & Talent Brain that was built six months ago and never updated is worse than no Brain. Stale data produces confident-but-wrong answers ("here's the comp band for a Senior Designer in London" - based on a band from before the last rebench), erodes HR trust, and quietly degrades the dept's decisioning quality. Worse, for this dept, stale data carries a regulatory dimension: a record the Brain should have deleted after a GDPR erasure request that still surfaces in retrieval is a reportable incident. This lesson is the playbook for keeping the Brain current and accurate over time - refresh cadences per data type, monitoring, quality checks, and the ongoing cost.

---

**Refresh Cadences Per Data Type**

Different data needs different refresh cadences. Building these in from day one is what separates a healthy Brain from one that ages out:

- **ATS activity (hourly).** Real-time pipeline activity matters for the dept's common queries ("which roles are stalling at offer this week," "which interviewer has unsubmitted feedback"). Most ATS tools expose webhooks or APIs; the Brain processes updates within the hour.
- **HRIS changes (daily, event-driven for hires and terminations).** New hires, terminations, and role changes propagate within the day, with terminations event-driven because a terminated employee's access tier changes immediately. Cosmetic field updates batch to overnight.
- **Performance management entries (on submission).** When a review is submitted or a calibration is finalised, it should hit the Brain within minutes. These are the highest-value qualitative records the dept produces.
- **Engagement survey waves (on completion).** As soon as a survey wave closes and aggregated results are available, the Brain ingests. Individual-flagged responses respect the consent and access tier set at survey design.
- **Freelancer roster updates (daily).** Day-rate changes, new freelancers, contractor agreement renewals, recent booking counts. Daily refresh is sufficient.
- **L\&D progress (daily or weekly).** Lower-velocity data, daily is fine.
- **Meeting transcripts (on completion).** Intake meetings, calibration sessions, stay interviews, and exit interviews all hit the Brain within the hour of transcript finalisation. Exit interviews are highest priority because they are highest-value-per-record.
- **HR Slack and email (daily).** Lower-value-per-record so daily works. Run overnight. Apply HR-only access tags during ingest.
- **Internet research (weekly).** Talent-market reports, comp benchmark updates, regulatory updates, competitor news. Weekly digest review by the People-ops lead. Comp benchmark refreshes (Pave, Figures, Ravio) get event-triggered refresh on each rebench.
- **Static data (quarterly, plus event triggers).** Agency info, team profiles, playbook, KPIs. 30-minute review each quarter with the four category owners. Role-family ladders and comp bands get event-triggered refresh on every rebench. Policy library gets event-triggered refresh on every regulation change (pay transparency law, EU AI Act enforcement milestone, GDPR enforcement action, ADA / EEOC guidance update).

These are defaults. A high-volume hiring agency may push ATS to a 15-minute cycle; a small studio may run everything daily. The principle is: the refresh cadence matches how fast each data type changes in the business.

---

**Quality Monitoring**

A Brain can be running and refreshing on schedule and still be quietly degrading in quality. Build these monitors in:

- **Retrieval freshness.** Spot-check 10 - 20 queries per month. Are the retrieved chunks from the latest performance review and recent comp bands, or from old indices that never got cleaned up? If freshness slips, ingestion is failing silently.
- **Answer accuracy.** Pick "known-answer" queries senior HRBPs can verify (specific past hires, comp band for a known level, exit reasons for a known departure). Run monthly. If answers drift, something is broken upstream.
- **Citation coverage.** Every Brain answer should cite source records. Spot-check that citations are real (pointing to actual ATS records, performance docs, exit transcripts). A Brain that cannot cite is making things up - especially dangerous for People & Talent because hallucinated past performance data or fabricated exit themes can end up in a manager calibration deck or a comp decision.
- **Access-control audit.** Quarterly, run a battery of queries from each access tier (manager, HRBP, CPO, employee if applicable) and confirm the retrieved chunks match what that tier should see. Run targeted tests like "as a manager in the design dept, can I retrieve a Senior Strategist's performance review" - the answer must be no. The highest-stakes monitor in the dept.
- **Right-to-erasure verification.** Monthly, sample five past erasure requests and confirm zero retrievable content references those individuals. A failure here is a GDPR reportable incident.
- **User-reported failures.** One-click "flag this answer" mechanism so HRBPs and managers can surface bad outputs. The AI Champion reviews flags weekly. Highest-value monitor because it surfaces failure modes you would not predict - off-policy outputs, stale comp guidance, dated regulatory citations, hallucinated past hires.

---

**Pruning And Cleanup**

The Brain's corpus grows continuously. Without pruning, three problems emerge:

- **Stale chunks dilute retrieval.** A 5-year-old comp band still gets retrieved on similarity match. Decide a retention window per data type aligned to the agency's HR retention policy (candidate records 2 - 4 years post last interaction, employee records 6 - 7 years post departure driven by statute-of-limitations, exit interviews aligned to employee records, freelancer roster active plus 2 - 3 years, performance reviews aligned to employee records, engagement surveys aggregated indefinitely / individual per policy).
- **Cost grows linearly.** Every chunk in the vector DB costs storage and query compute. Without pruning, the bill grows with corpus age.
- **Privacy obligations compound.** Every retained chunk is data the agency is responsible for. Individual right-to-erasure requests must be processed promptly (GDPR sets 30 days as the standard window). The pruning workflow needs to support targeted deletion at the individual level, not just bulk expiry.

The right pattern: a weekly individual-deletion workflow for inbound erasure requests, plus a quarterly bulk pruning review where the People-ops lead removes chunks past retention, processes legal-hold releases, and clears records flagged for removal.

---

**Brain Refresh When Major Things Change**

Some events require a full re-index of part of the Brain's corpus, not just incremental refresh:

- **HRIS migration.** When the agency moves from one HRIS to another (BambooHR to HiBob, HiBob to Workday, etc), the entire employee data corpus needs a full re-ingest under the new system's IDs and field names. Plan a 4 - 8 week project mirroring the initial build for the new corpus.
- **ATS migration.** Same pattern, scoped to ATS data. Candidates and pipelines re-ingest.
- **Comp rebench.** When comp bands are rebenched (typically semi-annually or annually), the full comp section of the static-data corpus gets re-ingested and the old bands are deprecated. Critical: subsequent retrievals must default to the new bands, not the old.
- **Reorg or major restructuring.** Manager hierarchy changes, dept structure changes, role-family ladder updates. The current-state lens of the Brain needs to reflect the new structure within days, not weeks.
- **Acquisition.** When the agency acquires another agency or merges, the acquired entity's HRIS, ATS, and performance data either ingest under a unified access model or are kept separate with explicit cross-portfolio access control. Typically a 6 - 12 week project plus a careful access review.
- **Regulatory change.** Pay transparency law passes in a new jurisdiction. EU AI Act enforcement milestone. NYC LL 144 amendment. The static-data policy library gets a deeper refresh than the quarterly review, and counsel-led review confirms the Brain's outputs still meet the new bar.
- **Embedding model upgrade.** Embedding models improve over time. When the agency upgrades the embedding model, the entire corpus typically needs re-embedding to stay coherent. Plan this as an annual event with a defined window.

---

**Ongoing Maintenance Cost**

For a 100 - 250 person agency with a 4 - 10 person People & Talent function, realistic ongoing cost after the initial build:

- **People-ops lead time.** 10 - 16 hours per month covering refresh-cycle monitoring, quality checks, user-flag review, access-control audits, erasure-request processing, and quarterly pruning. Annual deep review takes additional 3 - 5 days.
- **Infrastructure costs.** Vector DB and LLM API costs continue at the same per-month range from lesson 1 ($350 - $1,300 per month combined for most agencies of this size).
- **Periodic re-index.** When embedding models upgrade or major changes happen (HRIS migration, comp rebench, reorg, acquisition), plan a 1 - 8 week project per event. Typically two to four events per year for an agency of this size.
- **Vendor or in-house support.** If the Brain was built by a vendor or fractional engineer, retainer for ongoing support is typical $1,500 - $5,000 per month for a dept of this size. If built in-house, the equivalent time of an internal HR-ops/IT lead.
- **Counsel review cycle.** Annual counsel review of the Brain's data flows, access tiers, retention windows, and audit logs against the current regulatory landscape. Budget 1 - 3 days of employment counsel time per year, plus event-triggered reviews on each regulatory change.

Total ongoing run rate: roughly $30K - $80K per year after Year 1, depending on whether the agency runs in-house or with vendor support.

---

**What This Means For You**

- **For the CPO / Head of People**: the Brain is a system that needs maintenance, not a product that runs forever. Budget the ongoing cost and People-ops time from day one. Without a maintenance plan, the Brain reverts to being worse than no Brain within 9 - 12 months - and for this dept, "worse than no Brain" can mean a regulatory incident.
- **For the Head of HR Operations / IT**: build monitoring in at construction time, not after the first incident. Quality monitors, access-control audits, erasure-request workflows, audit logging are non-negotiable. The access-control audit and the erasure-verification monitor are the single most important recurring tasks.
- **For HRBPs and Senior Recruiters**: your job is to flag bad outputs. Build the habit of clicking "flag this answer" when the Brain is off-policy, off-band on comp, or surfaces something it should not. Your feedback is what keeps the Brain calibrated and the access tiers honest.
- **For the AI Champion**: this needs the most ongoing attention. Block recurring time monthly for quality review, quarterly for pruning, access audits, and erasure verification, annually for embedding-model upgrades and counsel review.

---

**Apply It**

Before the Brain goes live, the dept should have written-down refresh cadences per data type, defined retention windows, monitoring dashboards including a quarterly access-control audit and a monthly erasure-verification check, a defined erasure-request workflow with a 30-day SLA, and a named People-ops lead with calendar time blocked. Without these, the Brain ages out faster than it pays back. Lesson 7 (Example Brain Workflows) shows what the Brain can do once these foundations are in place.
