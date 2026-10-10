**Overview**

An Account Management Brain that was built six months ago and never updated is worse than no Brain. Stale data produces confident-but-wrong answers ("this client is healthy" - based on CRM activity from before the CMO transitioned), erodes AD trust, and quietly degrades retention quality. This lesson is the playbook for keeping the Brain current and accurate over time - refresh cadences per data type, monitoring, quality checks, and the ongoing cost.

---

**Refresh Cadences Per Data Type**

Different data needs different refresh cadences. Building these in from day one is what separates a healthy Brain from one that ages out:

- **CRM activity (hourly).** Real-time activity matters for the dept's common queries ("which accounts have gone quiet this week"). Most CRMs expose webhooks or APIs; updates process within the hour.
- **Agency management system events (daily).** New SOWs, change orders, hour-burn, retainer pacing. On-completion ingestion for new SOWs and signed change orders so the Brain has contract state by next morning.
- **Finance and billing events (daily).** Invoiced, billed, collected, DSO, write-offs. Aligns with most agencies' finance close cadence. Margin data, if ingested at all, gets restricted refresh and access scope.
- **NPS / CSAT pulses (on completion).** Sentiment shift is one of the earliest leading indicators of churn - within the hour.
- **Meeting transcripts (on completion).** Status calls, QBRs, escalation calls, and renewal conversations are highest priority. Escalation transcripts especially - they shift the interpretation lens for every subsequent query about that account.
- **Slack / Teams archives (daily).** Lower-value-per-record. Run overnight with channel-scoped access tags.
- **Email and drive (daily or weekly).** Lower-value-per-record. Run overnight.
- **Internet research - client news, exec moves (daily).** Exec-moves signal is too high-value to refresh weekly - a CMO transition found three days late costs renewal preparation time. Category-procurement-trend research is weekly.
- **Static data (quarterly, plus event trigger).** Agency info, account-team profiles, playbook, KPIs. 30-minute quarterly review with the four category owners. Per-client account profiles get event-triggered refresh on contact-roster changes, contract amendments, and account-status changes.

These are defaults. A high-volume agency may push CRM activity to a 15-minute cycle; a small studio may run everything daily. The principle is: the refresh cadence matches how fast each data type changes in the business.

---

**Quality Monitoring**

A Brain can be running and refreshing on schedule and still be quietly degrading in quality. Build these monitors in:

- **Retrieval freshness.** Spot-check 10 - 20 queries per month. Are the retrieved chunks from this quarter's QBR and recent status calls, or from old indices that never got cleaned up? If freshness slips, ingestion is failing silently.
- **Answer accuracy.** Pick "known-answer" queries senior ADs can verify (past renewal terms, exec-sponsor history, escalation outcomes, contract clauses). Run monthly. If answers drift, something is broken upstream.
- **Citation coverage.** Every Brain answer should cite source chunks. Spot-check that citations are real (pointing to actual QBR decks, transcripts, contract sections, CRM records). A Brain that cannot cite is making things up - especially dangerous for renewal recommendations because hallucinated past terms or fabricated client quotes can end up in proposals.
- **Cross-account leakage check.** Quarterly, run a battery of queries from a Coca-Cola-staffed AD's permissions and confirm zero Pepsi content surfaces, and vice versa across every competitive account pair. The highest-stakes monitor in the dept.
- **Role-based access leakage check.** Quarterly, query as a junior AM and confirm no margin data, no leadership-only renewal strategy, and no AD-and-above exec-sponsor notes surface. The second-highest-stakes monitor.
- **User-reported failures.** One-click "flag this answer" mechanism so ADs can surface bad outputs. The AI Champion reviews flags weekly. Highest-value monitor because it surfaces failure modes you would not predict - misread sentiment, stale contact-roster references, hallucinated past renewals, dated category context.

---

**Pruning And Cleanup**

The Brain's corpus grows continuously. Without pruning, three problems emerge:

- **Stale chunks dilute retrieval.** A 5-year-old QBR for a client whose CMO has since changed twice still gets retrieved on similarity match. Decide a retention window per data type (60 - 84 months for contracts, 36 - 60 months for QBR decks and transcripts, indefinite for renewal-strategy artefacts on still-active accounts, archived-but-deprecated for churned-account data).
- **Cost grows linearly.** Every chunk in the vector DB costs storage and query compute. Without pruning, the bill grows with corpus age.
- **Privacy obligations compound.** Every retained chunk is data the agency is responsible for. Lost clients may invoke right-to-delete; MSA changes may force removal; data-protection regulators may require deletion at account end for certain categories. The pruning workflow needs to support targeted deletion (by client tag), not just bulk expiry.

The right pattern: a quarterly pruning review where the account-ops lead removes chunks past retention, processes deletion requests, clears records flagged for removal.

---

**Brain Refresh When Major Things Change**

Some events require a full re-index of part of the Brain's corpus, not just incremental refresh:

- **Client exec transition (CMO, CFO, head of procurement, exec sponsor).** The per-client account profile gets a full refresh and old context (preferences, historical pattern with the prior person) gets deprecated. The Brain must default to the new exec's emerging pattern, not the old one.
- **Contract renewal or amendment.** A new MSA, addendum, or re-papered SOW means the per-client account profile and contract corpus need a refresh. Old terms get archived but tagged as historic.
- **Account loss or account win.** Losing an account means processing the client's right-to-delete (with appropriate archival per MSA terms). Winning means a 2 - 4 week project to ingest the new client's contract, brief, and onboarding artefacts.
- **Agency acquisition or merger.** Add the acquired agency's historical accounts. Typically a 6 - 12 week project, plus an access-control review to prevent cross-portfolio leakage where the two agencies held competing accounts.
- **Major scope or pricing model change.** When the agency moves a category of accounts from project-based to retainer (or vice versa), the playbook and per-client account profiles need refreshing.
- **Embedding model upgrade.** When the agency upgrades the embedding model, the entire corpus needs re-embedding to stay coherent. Plan this as an annual event.

---

**Ongoing Maintenance Cost**

For a 20 - 50 person Account Management department, realistic ongoing cost after the initial build:

- **Account-ops lead time.** 10 - 18 hours per month covering refresh-cycle monitoring, quality checks, user-flag review, cross-account and role-based leakage testing, and quarterly pruning. Annual deep review takes additional 3 - 5 days.
- **Infrastructure costs.** Vector DB and LLM API costs continue at the same per-month range from lesson 1 ($400 - $1,400 per month combined for most 20 - 50 person depts, growing modestly with corpus and especially with transcript volume).
- **Periodic re-index.** When embedding models upgrade or major changes happen (acquisitions, large account losses or wins, agency M\&A), plan a 1 - 3 week project per event. Typically two to four events per year for an agency of this size.
- **Vendor or in-house support.** If the Brain was built by a vendor or fractional engineer, retainer for ongoing support is typically $1,200 - $5,000 per month for a dept of this size. If built in-house, the equivalent time of an internal account-ops/IT lead.

Total ongoing run rate: roughly $30K - $85K per year after Year 1, depending on whether the agency runs in-house or with vendor support. For comparison: a 1-point lift in retention on a $30M book is worth $300K of annual revenue. The Brain pays back many times over from retention alone if the maintenance discipline is in place.

---

**What This Means For You**

- **For the Managing Director / Head of Client Service**: the Brain is a system that needs maintenance, not a product that runs forever. Budget the ongoing cost and account-ops time from day one. Without a maintenance plan, the Brain reverts to being worse than no Brain within 9 - 12 months - and worse for an Account Management Brain than a creative Brain because account states change weekly.
- **For the Head of Account Management / Account Operations**: build monitoring in at construction time, not after the first incident. Quality monitors, cross-account leakage audits, role-based access leakage audits, pruning workflows are non-negotiable. Both leakage audits run quarterly and are the most important recurring tasks.
- **For Account Directors and Group Account Directors**: your job is to flag bad outputs. Build the habit of clicking "flag this answer" when the Brain is misreading sentiment, surfacing stale contact-roster references, or returning content from an account you are not staffed on. Your feedback is what keeps the Brain calibrated.
- **For the AI Champion**: this needs the most ongoing attention. Block recurring time monthly for quality review, quarterly for pruning and both leakage tests, annually for embedding-model upgrades.

---

**Apply It**

Before the Brain goes live, the agency should have written-down refresh cadences per data type, defined retention windows, monitoring dashboards including both leakage checks (cross-account and role-based), and a named account-ops lead with calendar time blocked. Without these, the Brain ages out faster than it pays back. Lesson 7 (Example Brain Workflows) shows what the Brain can do once these foundations are in place.
