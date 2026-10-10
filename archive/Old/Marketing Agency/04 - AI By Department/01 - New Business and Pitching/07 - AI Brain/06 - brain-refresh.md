**Overview**

A New Business Brain that was built six months ago and never updated is worse than no Brain. Stale data produces confident-but-wrong answers ("here's the win narrative we'd recommend for this prospect" - based on a credentials version from before the agency lost its last two pitches in that category), erodes pitch-team trust, and quietly degrades the dept's hit rate. This lesson is the playbook for keeping the Brain current and accurate over time - refresh cadences per data type, monitoring, quality checks, and the ongoing cost.

---

**Refresh Cadences Per Data Type**

Different data needs different refresh cadences. Building these in from day one is what separates a healthy Brain from one that ages out:

- **CRM activity (hourly).** Real-time activity matters for the dept's common queries ("what's at chemistry stage this week," "which pipeline opportunities have stalled"). Most CRMs expose webhooks or APIs; the Brain processes updates within the hour.
- **RFP-platform activity (hourly).** New RFP arrivals and response progress need to be reflected fast - a new RFP coming in during a chase-committee meeting should be queryable by the time the meeting wraps.
- **Deck library uploads (on completion).** When a new credentials version, case-study deck, or finalised pitch deck lands, it should hit the Brain within minutes. Credentials updates are highest priority because they shift the agency's claim about itself for every subsequent retrieval.
- **Pitch project management (daily).** Asana / Monday / Wrike activity is high-volume and most of it does not need real-time ingestion. Daily refresh is sufficient.
- **Meeting transcripts (on completion).** As soon as the transcript is finalised, it should hit the Brain. Chemistry-meeting, final-pitch, and debrief transcripts are highest priority.
- **Slack / Teams archives (daily).** Lower-value-per-record so daily works. Run overnight. Apply pitch-scoped access tags during ingest so live-pursuit content stays pitch-team-scoped.
- **Email and drive (daily or weekly).** Lower-value-per-record. Run overnight. Senior-partner email needs careful access scoping.
- **Internet research (daily for review-list trackers and CMO movement, weekly for the rest).** R3, Mountain View, intermediary newsletters, AdAge / Campaign / The Drum trade-press feeds. CMO and CCO moves get same-day ingestion because they are the strongest early review-likelihood signal in the industry.
- **Static data (quarterly, plus event-trigger).** Agency info, pitch-team profiles, playbook, KPIs. 30-minute review each quarter with the four category owners. Per-category playbooks get event-triggered refresh on any category-shaping win or loss. Annual deep review of agency positioning.

These are defaults. A high-volume new-business function may push CRM and RFP-platform to a 15-minute cycle; a small function may run everything daily. The principle is: the refresh cadence matches how fast each data type changes in the business.

---

**Quality Monitoring**

A Brain can be running and refreshing on schedule and still be quietly degrading in quality. Build these monitors in:

- **Retrieval freshness.** Spot-check 10 - 20 queries per month. Are the retrieved chunks from the latest credentials version and recent debriefs, or from old indices that never got cleaned up? If freshness slips, ingestion is failing silently and a senior partner is going to walk into a chemistry meeting with a 6-month-old read of the agency's positioning.
- **Answer accuracy.** Pick "known-answer" queries senior partners can verify (past pitch outcomes, debrief content, intermediary history, prospect-buying-signal patterns). Run monthly. If answers drift, something is broken upstream.
- **Citation coverage.** Every Brain answer should cite source chunks. Spot-check that citations are real (pointing to actual debriefs, decks, CRM records, transcript timestamps). A Brain that cannot cite is making things up - especially dangerous in new-business because hallucinated past wins or fabricated prospect history can end up in a chemistry conversation and tank credibility.
- **Cross-pitch leakage check.** Quarterly, run a battery of queries from a junior staffer's permissions on Pitch A and confirm zero content surfaces from Pitch B (where Pitch A and Pitch B are simultaneous pursuits in the same category). The highest-stakes monitor in the dept.
- **User-reported failures.** One-click "flag this answer" mechanism so pitch team members can surface bad outputs. The AI Champion reviews flags weekly. Highest-value monitor because it surfaces failure modes you would not predict - outdated category claims, hallucinated past pitches, stale procurement-Q\&A patterns, dated prospect intelligence.

---

**Pruning And Cleanup**

The Brain's corpus grows continuously. Without pruning, three problems emerge:

- **Stale chunks dilute retrieval.** A 5-year-old pitch deck for a category the agency has substantially repositioned in still gets retrieved on similarity match. Decide a retention window per data type (36 - 60 months for full pitch decks, 24 - 36 months for active CRM-stage records, indefinite for won-pitch reference material, archived-but-deprecated for pre-repositioning credentials).
- **Cost grows linearly.** Every chunk in the vector DB costs storage and query compute. Without pruning, the bill grows with corpus age. New-business corpora are smaller than creative or operations corpora so this is more manageable, but multimodal content (reels, case-study video frames) is the heavier line.
- **Privacy obligations compound.** Every retained chunk is data the agency is responsible for. Declined prospects may invoke right-to-delete; departed senior partners may have email that should be removed under retention policy; NDA expiry windows may force removal of specific prospect material. The pruning workflow needs to support targeted deletion, not just bulk expiry.

The right pattern: a quarterly pruning review where the new-business operations lead removes chunks past retention, processes deletion requests, clears NDA-expired prospect material, and removes pitches the agency would no longer cite (badly-aged work that misrepresents current capability).

---

**Brain Refresh When Major Things Change**

Some events require a full re-index of part of the Brain's corpus, not just incremental refresh:

- **Credentials repositioning or major capability shift.** When the agency reframes its positioning (new founder narrative, new capability launch, new office, holding-co change) or sunsets a discipline, the agency-info static layer gets a full re-ingest and old framing is deprecated. Critical: subsequent retrievals must default to the new positioning, not the old.
- **Major win or major loss in a category.** A category-shaping pitch outcome triggers a refresh of the per-category playbook. A major win means new reference material is canonical; a major loss means the prior win narrative needs honest revision.
- **Senior partner departure or arrival.** Pitch-team profiles get updated within the week. A departing partner's prospect-history and pitch-team-fit data needs to be archived in a way that the Brain can still surface "we did pitch this prospect in 2023" without surfacing the departing partner as a current resource.
- **Agency acquisition, merger, or holding-co restructure.** Add the acquired entity's historical new-business work to the Brain. This is typically a 6 - 12 week project mirroring the initial build for the new corpus, plus a careful access-control review to prevent cross-portfolio leakage where one acquired agency's prospect intelligence should not be visible to another's pitch team.
- **NDA expiry or revocation.** When a prospect's NDA expires or is revoked, their material gets a targeted refresh - either purged if the NDA required it, or retention-extended where the agency has a continuing relationship.
- **Embedding model upgrade.** Embedding models improve over time, especially multimodal models which are advancing fast in 2025 - 2026. When the agency upgrades the embedding model, the entire corpus typically needs re-embedding to stay coherent. Plan this as an annual event with a defined window.

---

**Ongoing Maintenance Cost**

For a 10 - 25 person new-business function, realistic ongoing cost after the initial build:

- **New-business operations lead time.** 10 - 16 hours per month covering refresh-cycle monitoring, quality checks, user-flag review, cross-pitch leakage testing, and quarterly pruning. Annual deep review takes additional 2 - 4 days.
- **Infrastructure costs.** Vector DB and LLM API costs continue at the same per-month range from lesson 1 ($370 - $1,300 per month combined for most 10 - 25 person new-business functions, growing with corpus and especially with multimodal content volume).
- **Periodic re-index.** When embedding models upgrade or major events happen (repositioning, M\&A, major category shifts), plan a 1 - 3 week project per event. Typically two to three events per year for an agency of this size.
- **Vendor or in-house support.** If the Brain was built by a vendor or fractional engineer, retainer for ongoing support is typical $1,200 - $5,000 per month for a function of this size. If built in-house, the equivalent time of an internal operations / IT lead.

Total ongoing run rate: roughly $30K - $80K per year after Year 1, depending on whether the agency runs in-house or with vendor support. Compare to the value of one additional won pitch per year - the ROI math holds even on conservative assumptions.

---

**What This Means For You**

- **For the Chief Growth Officer / Head of New Business**: the Brain is a system that needs maintenance, not a product that runs forever. Budget the ongoing cost and operations time from day one. Without a maintenance plan, the Brain reverts to being worse than no Brain within 9 - 12 months - and a chemistry meeting prepped against stale data costs more than the entire annual maintenance budget.
- **For the New Business Operations Lead / IT**: build monitoring in at construction time, not after the first incident. Quality monitors, cross-pitch leakage audits, pruning workflows are non-negotiable. The cross-pitch audit is the single most important recurring task because the same agency frequently pursues simultaneous live opportunities in the same category.
- **For Pitch Partners and Senior Strategists**: your job is to flag bad outputs. Build the habit of clicking "flag this answer" when the Brain is off-positioning, surfacing dated category claims, or returning content from a pitch you know was archived. Your feedback is what keeps the Brain calibrated. Also: write your debriefs within a week of decision - the Brain's craft compounds on the quality of your debrief writing.
- **For the AI Champion**: this needs the most ongoing attention. Block recurring time monthly for quality review, quarterly for pruning and leakage testing, annually for embedding-model upgrades.

---

**Apply It**

Before the Brain goes live, the agency should have written-down refresh cadences per data type, defined retention windows, monitoring dashboards including a cross-pitch leakage check, and a named new-business operations lead with calendar time blocked. Without these, the Brain ages out faster than it pays back. Lesson 7 (Example Brain Workflows) shows what the Brain can do once these foundations are in place.
