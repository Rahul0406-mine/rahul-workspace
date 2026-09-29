**Overview**

A Production Brain that was built six months ago and never updated is worse than no Brain. Stale data produces confident-but-wrong answers ("here's the production company we'd recommend for this scope" - based on a vendor track record from before the key creative left and the studio's qualitative shifted), erodes production trust, and quietly degrades the dept's bid quality and vendor selection. This lesson is the playbook for keeping the Brain current and accurate over time - refresh cadences per data type, monitoring, quality checks, and the ongoing cost.

---

**Refresh Cadences Per Data Type**

Different data needs different refresh cadences. Building these in from day one is what separates a healthy Brain from one that ages out:

- **Production-management and project management activity (hourly).** Real-time activity matters for the dept's common queries ("which bids are out this week," "which shoots are at risk," "where is overage emerging"). Most tools expose webhooks or APIs; the Brain processes updates within the hour.
- **DAM uploads and finishing masters (on completion).** When a hero film lands or a photography master is finalised, it should hit the Brain within minutes. Reconciliation milestone events are highest priority because they're the moment bid-to-actual variance becomes ground truth.
- **Edit and post-tool activity (daily).** Frame.io and Wipster review activity is high-volume and most of it doesn't need real-time ingestion. Daily refresh is sufficient. Edit version uploads at fine-cut or finishing stage warrant on-completion refresh.
- **Meeting transcripts (on completion).** As soon as a PPM, wrap meeting, or reconciliation review transcript is finalised, it should hit the Brain. Wrap meetings and reconciliation reviews are highest priority because they carry the studio's lessons-learned content.
- **Slack / Teams archives (daily).** Lower-value-per-record so daily works. Run overnight. Apply channel-scoped access tags during ingest so client-channel and post-supervisor-channel content stays scoped.
- **Vendor invoices (on receipt).** High-signal-per-record. Variance signals trigger immediately.
- **Email and drive (daily or weekly).** Lower-value-per-record. Run overnight.
- **Internet research (weekly).** Director and post-house reels, location-service updates, union and insurance bulletins, music-licensing market shifts, AI-tooling shifts. Weekly digest review by the production-ops lead. Union-bulletin drops (SAG-AFTRA rate changes, AI-and-talent-likeness provisions) get event-triggered refresh.
- **Static data (quarterly, plus event-trigger).** Agency info, production profiles, playbook, KPIs. 30-minute review each quarter with the four category owners. Vendor / crew master gets event-triggered refresh on key-creative departures, vendor acquisitions, freelance status changes, or client-CMO kill events. Annual deep review of studio positioning and capability set.

These are defaults. A high-volume studio may push production-management to a 15-minute cycle; a small in-house operation may run everything daily. The principle is: the refresh cadence matches how fast each data type changes in the business.

---

**Quality Monitoring**

A Brain can be running and refreshing on schedule and still be quietly degrading in quality. Build these monitors in:

- **Retrieval freshness.** Spot-check 10 - 20 queries per month. Are the retrieved chunks from the latest reconciled budgets and recent wrap meetings, or from old indices that never got cleaned up? If freshness slips, ingestion is failing silently.
- **Answer accuracy.** Pick "known-answer" queries senior EPs can verify (past bid totals, reconciliation variance, vendor track-record claims, kill rationales). Run monthly. If answers drift, something is broken upstream.
- **Citation coverage.** Every Brain answer should cite source chunks. Spot-check that citations are real (pointing to actual bids, transcripts, scorecards). A Brain that cannot cite is making things up - especially dangerous for production work because hallucinated vendor track records, fabricated overage rationales, or invented talent rate history can end up in a bid that goes to client.
- **Cross-account leakage check.** Quarterly, run a battery of queries from a Coca-Cola-staffed producer's permissions and confirm zero Pepsi vendor cost data surfaces, and vice versa across every competitive account pair. Also run the parallel check for union-sensitive content (talent rates, minor-talent records, on-set incident reports) from a junior coordinator's permissions. The highest-stakes monitor in the dept.
- **User-reported failures.** One-click "flag this answer" mechanism so producers can surface bad outputs. The AI Champion reviews flags weekly. Highest-value monitor because it surfaces failure modes you would not predict - out-of-date vendor reputation, missed key-creative departure, stale rate-card data, fabricated post-house claims.

---

**Pruning And Cleanup**

The Brain's corpus grows continuously. Without pruning, three problems emerge:

- **Stale chunks dilute retrieval.** A 5-year-old bid for a production company that has since lost its key director still gets retrieved on similarity match. Decide a retention window per data type (36 - 60 months for finished jobs, 24 - 36 months for in-flight bids and budgets, indefinite for awards-shortlisted work, archived-but-deprecated for vendors no longer in the pool).
- **Cost grows linearly.** Every chunk in the vector DB costs storage and query compute. Production corpora are especially heavy due to multimodal content (rushes, edits, contact sheets). Without pruning, the bill grows with corpus age.
- **Privacy and contractual obligations compound.** Every retained chunk is data the agency is responsible for. Lost clients may invoke right-to-delete; departed freelance crew may have IP that should be removed; talent contracts may have AI-and-likeness sunset clauses; MSA changes may force removal. The pruning workflow needs to support targeted deletion, not just bulk expiry.

The right pattern: a quarterly pruning review where the production-ops lead removes chunks past retention, processes deletion requests, clears records flagged for removal, and verifies any talent-likeness sunset windows have been honoured.

---

**Brain Refresh When Major Things Change**

Some events require a full re-index of part of the Brain's corpus, not just incremental refresh:

- **Key-creative departure or vendor acquisition.** When a key director leaves a production company, when a post house gets acquired and its leadership turns over, when a DOP signs exclusively elsewhere - the vendor / crew master needs an event-triggered update and the qualitative track record needs to be re-scoped to "old leadership team" so the Brain doesn't keep recommending on a now-stale reputation.
- **Account loss or account win.** Losing an account means processing the client's right-to-delete and removing their content from retrieval (with appropriate archival per MSA terms). Winning an account means a 2 - 4 week project to ingest the new client's history, brand-side production preferences, and category context.
- **Studio acquisition or merger.** Add the acquired studio's job archive and vendor pool to the Brain. This is typically a 6 - 12 week project mirroring the initial build for the new corpus, plus a careful access-control review to prevent cross-portfolio leakage.
- **Union or regulatory change.** SAG-AFTRA rate changes, AI-and-talent-likeness provisions, ACTRA / PACT / Equity equivalents, FTC influencer disclosure updates, EU AI Act enforcement milestones on synthetic media, jurisdiction-specific child-talent and on-set safety law shifts. The static-data corpus needs a deeper refresh than the quarterly review.
- **Embedding model upgrade.** Embedding models improve over time, especially multimodal models which are advancing fast in 2025 - 2026. When the studio upgrades the embedding model, the entire corpus typically needs re-embedding to stay coherent. Plan this as an annual event with a defined window.

---

**Ongoing Maintenance Cost**

For a 20 - 50 person Production & Studio department, realistic ongoing cost after the initial build:

- **Production-ops lead time.** 12 - 20 hours per month covering refresh-cycle monitoring, quality checks, user-flag review, cross-account and union-sensitivity leakage testing, and quarterly pruning. Annual deep review takes additional 3 - 5 days.
- **Infrastructure costs.** Vector DB and LLM API costs continue at the same per-month range from lesson 1 ($450 - $1,700 per month combined for most 20 - 50 person depts, growing with corpus and especially with multimodal content volume).
- **Periodic re-index.** When embedding models upgrade or major changes happen (vendor acquisitions, account loss / win, studio M\&A, union rate-card overhauls), plan a 1 - 3 week project per event. Typically two to four events per year for a studio of this size.
- **Vendor or in-house support.** If the Brain was built by a vendor or fractional engineer, retainer for ongoing support is typical $1,500 - $6,000 per month for a dept of this size. If built in-house, the equivalent time of an internal production-ops / IT lead.

Total ongoing run rate: roughly $35K - $90K per year after Year 1, depending on whether the studio runs in-house or with vendor support.

---

**What This Means For You**

- **For the Head of Production / Executive Producer**: the Brain is a system that needs maintenance, not a product that runs forever. Budget the ongoing cost and production-ops time from day one. Without a maintenance plan, the Brain reverts to being worse than no Brain within 9 - 12 months - and a stale vendor / crew master is the failure mode that hurts most.
- **For the Head of Studio Operations / IT**: build monitoring in at construction time, not after the first incident. Quality monitors, cross-account leakage audits, union-sensitivity scoping audits, pruning workflows are non-negotiable. The cross-account and union-sensitivity audits are the single most important recurring tasks.
- **For Senior Line Producers and Post Supervisors**: your job is to flag bad outputs. Build the habit of clicking "flag this answer" when the Brain is recommending a director the studio has already killed twice, citing a stale rate card, or referencing a post house under different leadership than what's recorded. Your feedback is what keeps the Brain calibrated.
- **For the AI Champion**: this needs the most ongoing attention. Block recurring time monthly for quality review, quarterly for pruning, vendor-master refresh, and leakage testing, annually for embedding-model upgrades.

---

**Apply It**

Before the Brain goes live, the studio should have written-down refresh cadences per data type, defined retention windows, monitoring dashboards including a cross-account and union-sensitivity leakage check, and a named production-ops lead with calendar time blocked. Without these, the Brain ages out faster than it pays back. Lesson 7 (Example Brain Workflows) shows what the Brain can do once these foundations are in place.
sson 6 (Brain Refresh & Maintenance) covers what happens after the Brain is live.
