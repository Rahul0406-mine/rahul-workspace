**Overview**

A Creative Brain that was built six months ago and never updated is worse than no Brain. Stale data produces confident-but-wrong answers ("here's the messaging route we'd recommend for this client" - based on a brand book from before the rebrand), erodes creative trust, and quietly degrades the dept's craft quality. This lesson is the playbook for keeping the Brain current and accurate over time - refresh cadences per data type, monitoring, quality checks, and the ongoing cost.

---

**Refresh Cadences Per Data Type**

Different data needs different refresh cadences. Building these in from day one is what separates a healthy Brain from one that ages out:

- **Project management activity (hourly).** Real-time activity matters for the dept's common queries ("what reviews happened this week," "which projects are at risk"). Most tools expose webhooks or APIs; the Brain processes updates within the hour.
- **DAM uploads (on completion).** When a brand book version is published or a finished campaign lands, it should hit the Brain within minutes. Brand-book changes are highest priority because they shift interpretation of every subsequent retrieval for that client.
- **Design tool activity (daily).** Figma and Adobe Creative Cloud activity is high-volume and most of it doesn't need real-time ingestion. Daily refresh is sufficient.
- **Meeting transcripts (on completion).** As soon as the transcript is finalised, it should hit the Brain. Creative-review and client-presentation transcripts are highest priority.
- **Slack / Teams archives (daily).** Lower-value-per-record so daily works. Run overnight. Apply channel-scoped access tags during ingest so client-channel content stays client-scoped.
- **Email and drive (daily or weekly).** Lower-value-per-record. Run overnight.
- **Internet research (weekly).** Trend reports, award shortlists, competitor launches, cultural news, regulatory updates. Weekly digest review by the strategist or creative-ops lead. Cannes / D\&AD / One Show shortlist drops get event-triggered refresh.
- **Static data (quarterly, plus client-trigger).** Agency info, creative profiles, playbook, KPIs. 30-minute review each quarter with the four category owners. Per-client brand systems get event-triggered refresh on rebrand, voice update, or CMO change. Annual deep review of agency positioning.

These are defaults. A high-volume agency may push project management to a 15-minute cycle; a small studio may run everything daily. The principle is: the refresh cadence matches how fast each data type changes in the business.

---

**Quality Monitoring**

A Brain can be running and refreshing on schedule and still be quietly degrading in quality. Build these monitors in:

- **Retrieval freshness.** Spot-check 10 - 20 queries per month. Are the retrieved chunks from the latest brand book and recent reviews, or from old indices that never got cleaned up? If freshness slips, ingestion is failing silently.
- **Answer accuracy.** Pick "known-answer" queries senior creatives can verify (past campaign details, client kill rationale, voice rules). Run monthly. If answers drift, something is broken upstream.
- **Citation coverage.** Every Brain answer should cite source chunks. Spot-check that citations are real (pointing to actual decks, transcripts, brand-book sections). A Brain that cannot cite is making things up - especially dangerous for creative work because hallucinated past concepts can end up in pitch decks.
- **Cross-account leakage check.** Quarterly, run a battery of queries from a Coca-Cola-staffed creative's permissions and confirm zero Pepsi content surfaces, and vice versa across every competitive account pair. The highest-stakes monitor in the dept.
- **User-reported failures.** One-click "flag this answer" mechanism so creatives can surface bad outputs. The AI Champion reviews flags weekly. Highest-value monitor because it surfaces failure modes you would not predict - off-brand outputs, stale voice guidance, dated cultural references, hallucinated past work.

---

**Pruning And Cleanup**

The Brain's corpus grows continuously. Without pruning, three problems emerge:

- **Stale chunks dilute retrieval.** A 5-year-old deck for a client who has since rebranded still gets retrieved on similarity match. Decide a retention window per data type (36 - 60 months for finished campaigns, 24 - 36 months for in-flight work, indefinite for shortlisted work, archived-but-deprecated for pre-rebrand client work).
- **Cost grows linearly.** Every chunk in the vector DB costs storage and query compute. Creative corpora are especially heavy due to multimodal content. Without pruning, the bill grows with corpus age.
- **Privacy obligations compound.** Every retained chunk is data the agency is responsible for. Lost clients may invoke right-to-delete; departed freelancers may have IP that should be removed; MSA changes may force removal. The pruning workflow needs to support targeted deletion, not just bulk expiry.

The right pattern: a quarterly pruning review where the creative-ops lead removes chunks past retention, processes deletion requests, clears records flagged for removal.

---

**Brain Refresh When Major Things Change**

Some events require a full re-index of part of the Brain's corpus, not just incremental refresh:

- **Client rebrand or voice refresh.** When a client publishes a new brand book or substantially updates voice guidelines, the per-client brand system gets a full re-ingest and old guidance is deprecated. Critical: subsequent retrievals must default to the new system, not the old.
- **Account loss or account win.** Losing an account means processing the client's right-to-delete and removing their content from retrieval (with appropriate archival per MSA terms). Winning an account means a 2 - 4 week project to ingest the new client's brand system and onboarding materials.
- **Agency acquisition or merger.** Add the acquired agency's historical work to the Brain. This is typically a 6 - 12 week project mirroring the initial build for the new corpus, plus a careful access-control review to prevent cross-portfolio leakage.
- **Regulatory change.** FTC influencer disclosure updates, EU AI Act enforcement milestones on synthetic media, ASA / Ofcom / NAD shifts, SAG-AFTRA AI rule changes. The static-data corpus needs a deeper refresh than the quarterly review.
- **Embedding model upgrade.** Embedding models improve over time, especially multimodal models which are advancing fast in 2025 - 2026. When the agency upgrades the embedding model, the entire corpus typically needs re-embedding to stay coherent. Plan this as an annual event with a defined window.

---

**Ongoing Maintenance Cost**

For a 30 - 60 person Creative & Content department, realistic ongoing cost after the initial build:

- **Creative-ops lead time.** 12 - 20 hours per month covering refresh-cycle monitoring, quality checks, user-flag review, cross-account leakage testing, and quarterly pruning. Annual deep review takes additional 3 - 5 days.
- **Infrastructure costs.** Vector DB and LLM API costs continue at the same per-month range from lesson 1 ($450 - $1,700 per month combined for most 30 - 60 person depts, growing with corpus and especially with multimodal content volume).
- **Periodic re-index.** When embedding models upgrade or major changes happen (rebrands, account loss / win, agency M\&A), plan a 1 - 3 week project per event. Typically two to four events per year for an agency of this size.
- **Vendor or in-house support.** If the Brain was built by a vendor or fractional engineer, retainer for ongoing support is typical $1,500 - $6,000 per month for a dept of this size. If built in-house, the equivalent time of an internal creative-ops/IT lead.

Total ongoing run rate: roughly $35K - $95K per year after Year 1, depending on whether the agency runs in-house or with vendor support.

---

**What This Means For You**

- **For the ECD / Head of Creative**: the Brain is a system that needs maintenance, not a product that runs forever. Budget the ongoing cost and creative-ops time from day one. Without a maintenance plan, the Brain reverts to being worse than no Brain within 9 - 12 months.
- **For the Head of Creative Operations / IT**: build monitoring in at construction time, not after the first incident. Quality monitors, cross-account leakage audits, pruning workflows are non-negotiable. The cross-account audit is the single most important recurring task.
- **For Creative Directors and Senior Writers**: your job is to flag bad outputs. Build the habit of clicking "flag this answer" when the Brain is off-brand, off-voice, or surfaces work from the wrong account. Your feedback is what keeps the Brain calibrated.
- **For the AI Champion**: this needs the most ongoing attention. Block recurring time monthly for quality review, quarterly for pruning and leakage testing, annually for embedding-model upgrades.

---

**Apply It**

Before the Brain goes live, the agency should have written-down refresh cadences per data type, defined retention windows, monitoring dashboards including a cross-account leakage check, and a named creative-ops lead with calendar time blocked. Without these, the Brain ages out faster than it pays back. Lesson 7 (Example Brain Workflows) shows what the Brain can do once these foundations are in place.
