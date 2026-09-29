**Overview**

A Finance & Operations Brain that was built six months ago and never updated is worse than no Brain. Stale data produces confident-but-wrong answers ("here is the client's contribution margin" - based on rate cards and project codes from before the last reorganisation), erodes CFO and partner trust, and quietly degrades the agency's commercial discipline. For a finance function, the maintenance discipline is sharper than for most other departments because the cost of a wrong answer is a misjudged client renegotiation, a wrong board-pack number, or a freelancer-rate decision that locks in lost margin for a year. This lesson is the playbook for keeping the Brain current and accurate over time - refresh cadences per data type, monitoring, quality checks, and the ongoing cost.

---

**Refresh Cadences Per Data Type**

Different data needs different refresh cadences. Building these in from day one is what separates a healthy Brain from one that ages out:

- **Accounting / ERP (daily, hourly during month-end close week).** Real-time entries matter for forecast queries and for the close-week variance review. Most modern accounting platforms (Xero, QuickBooks Online, NetSuite, Sage Intacct) expose APIs; the Brain's ingestion pipeline processes them within the hour during close week when the data turns over fastest.
- **Time-and-billing (hourly during workweek, daily off-peak).** Time entries are submitted continuously and drive every project-economics query. Hourly during the workweek captures in-flight overruns; daily off-peak is sufficient for weekend backfill.
- **Project management activity (daily).** Status changes, scope flags, milestone completion. Overnight refresh works for most queries.
- **Invoicing and AR (daily).** Invoice issuance, payment receipt, ageing transitions. Daily refresh suffices, with weekly deeper review for collections trends.
- **Expense and card spend (daily).** Project-coded expenses and card activity refresh daily. Expense miscoding tends to surface in monthly review cycles.
- **Freelancer engagements (on event - engagement start, fee change, spend-against-fee milestones).** Triggered by source-system events rather than fixed cadence. Fee-cap nearing should trigger Brain ingestion immediately.
- **Meeting transcripts (on completion).** As soon as a transcript is finalised by the transcription vendor, it should hit the Brain's ingestion pipeline - with the correct client and project code and access tier. Typical delay: minutes to hours after the meeting ends.
- **Email and Teams (daily or weekly).** Lower-value-per-record so a daily or weekly refresh works. Run overnight, with tier-scoping tagging applied at ingest.
- **Internet research and industry benchmarks (weekly to monthly).** Holding-co disclosures (quarterly), SoDA / AAAA reports (annual or biannual), freelancer-rate trends (weekly via market scrapes), accounting standard updates (daily for high-impact periods like ASC 606 or IFRS 15 amendments). Curated by the finance ops lead.
- **Static data (quarterly, off-cycle on commercial change).** Agency info, finance and ops team profiles, operating playbook, KPIs, client commercial terms. Calendar a 30-minute review at the start of each quarter with the five category owners (lesson 3). Trigger off-cycle refresh immediately when rate cards change, when the chart of accounts is updated, when a major MSA is signed or renegotiated, or when revenue recognition policy is adjusted.

These are defaults. An agency with heavy retainer concentration may push project-management and time-and-billing refresh to more frequent cadences during forecast-defence weeks; a smaller agency with project-fee-heavy work may run everything daily and lean harder on month-end. The principle is: the refresh cadence matches how fast each data type changes in the business, and the consequences of staleness drive the cadence as much as the rate of change.

---

**Quality Monitoring**

A Brain can be running and refreshing on schedule and still be quietly degrading in quality. For finance, quiet quality drift is the most dangerous failure mode because misattributed margin compounds across forecasts. Build these monitors in:

- **Retrieval freshness.** Spot-check 10 - 20 queries per month. Are the retrieved chunks from the latest rate cards, the current chart of accounts, and the most recent MSAs, or from old indices that never got cleaned up? If freshness slips, the ingestion pipeline is failing silently. Pay particular attention to rate-card and MSA content after a known commercial change.
- **Answer accuracy.** Pick a set of "known-answer" queries the CFO and Financial Controller can verify (current blended rate, current target utilisation by role, current revenue recognition policy by project type, current write-off authority thresholds). Run them monthly. If the Brain's answers drift from the known-correct, something is broken upstream and the CFO needs to know before another forecast or client conversation is based on a wrong answer.
- **Citation coverage.** Every Brain answer should cite the source chunks it retrieved from. Spot-check that citations are real (pointing to actual ledger entries, time entries, MSA clauses, or transcripts), not hallucinated. A Brain that cannot cite is a Brain that is making things up - which in a finance context can lead to a wrong number on a board pack or a wrong commercial position in a client renegotiation.
- **User-reported failures.** Build a one-click "flag this answer" mechanism so the finance and ops team can surface bad outputs. The finance ops lead reviews flags weekly. This is the single highest-value monitor because it surfaces failure modes you would not predict, and finance professionals are well-trained to notice when a number is off.
- **Access-control and tier-scoping audit.** Quarterly, run a "would this user have been able to retrieve this content from the underlying system, and does it respect tier walls" check on a sample of Brain queries. Confirms the access-parity and tier-scoping principles are holding under live conditions. Make the audit log internal-audit-ready - holding-co audit, due-diligence reviewers, or external auditors may ask.

---

**Pruning And Cleanup**

The Brain's corpus grows continuously. Without pruning, three problems emerge:

- **Stale chunks dilute retrieval.** A 5-year-old rate-card document still gets retrieved on similarity match, even though the agency's current rate card has moved on. Decide a retention window per data type that respects regulator and contract retention minimums while pruning anything no longer commercially relevant (typically full accounting record retention for ledger data per local rules, with rate-card-superseded content moved to historical-reference tier rather than removed).
- **Cost grows linearly.** Every chunk in the vector DB costs storage and (potentially) query compute. Without pruning, the Brain's monthly bill grows with corpus age and time-entry volume.
- **Confidentiality obligations compound.** Every retained chunk is data the agency is responsible for. When clients depart, employees leave, freelancers exit the roster, or tier walls shift, the pruning workflow needs to support targeted deletion and access-tier transitions, not just bulk expiry.

The right pattern: schedule a quarterly pruning review where the finance ops lead, working with the Financial Controller and Head of People, moves chunks past commercial relevance to historical-reference tier, processes deletion requests (departed employees with personal-data flags, opted-out clients, ended freelancer engagements past retention), and validates that tier-scoping is still intact.

---

**Brain Refresh When Major Things Change**

Some events require a full re-index of part of the Brain's corpus, not just incremental refresh:

- **Accounting / ERP migration.** Move from one accounting platform to another (Xero to NetSuite, on-premise to cloud, etc.). Re-index the ledger and project corpus against the new system's chart of accounts and project structure, preserving tier-scoping metadata.
- **Time-and-billing platform change.** Move from one resource-management or time-tracking system to another (Harvest to Workamajig, Float to Forecast). Re-index time entries with the new schema, reconciling old project codes to new.
- **Chart of accounts restructure.** When the chart of accounts is rebuilt (often after acquisition or holding-co alignment), the entire ledger corpus needs re-tagging against the new structure.
- **Rate card overhaul.** When rate cards are materially restructured (new discipline tiers, new seniority bands, new blended-rate calculation), the static-data corpus needs immediate refresh and the dynamic corpus may need historical-rate metadata added so the Brain can distinguish "at the time" from "at current rates."
- **Agency M\&A event.** Acquisition of a studio or merger into a holding-co subsidiary. Add the acquired entity's historical financial and operational data to the Brain. Typically a 6 - 12 week project mirroring the initial build for the new corpus, with confidentiality and access-tier reconciliation as the hardest part.
- **Embedding model upgrade.** Embedding models improve over time. When the agency upgrades the embedding model, the entire corpus typically needs re-embedding to stay coherent. Plan this as an annual event with a defined window, ideally outside month-end close.

---

**Ongoing Maintenance Cost**

For a 60 - 200 person agency, realistic ongoing cost after the initial build:

- **Finance ops / BizOps lead time.** 12 - 22 hours per month covering refresh-cycle monitoring, quality checks, user-flag review, benchmark-feed review with the CFO, and quarterly pruning. Annual deep review takes additional 3 - 5 days, ideally scheduled outside month-end and year-end.
- **CFO and Head of People time.** 2 - 4 hours per quarter for the access-control and tier-scoping audit, plus rate-card and MSA refresh review.
- **Infrastructure costs.** Vector DB and LLM API costs continue at the same per-month range from lesson 1 ($600 - $1,900 per month combined for most 60 - 200 person agencies, with close-week and forecast-cycle spikes), growing with corpus and time-entry volume.
- **Periodic re-index.** When embedding models upgrade or major commercial changes happen (rate-card overhaul, COA restructure, M\&A), plan a 1 - 4 week project per event. Typically one or two such events per year.
- **Vendor or in-house support.** If the Brain was built by a vendor or fractional engineer, retainer for ongoing support is typically $2,000 - $6,000 per month for an agency of this size. If built in-house, the equivalent time of an internal finance-ops or IT lead.

Total ongoing run rate: roughly $40K - $100K per year after Year 1, depending on whether the agency runs in-house or with vendor support and how heavily commercial changes land in a given year.

---

**What This Means For You**

- **For the CFO / Finance Director**: the Brain is a system that needs maintenance, not a product that runs forever. Budget the ongoing cost and the finance-ops lead time from day one. A Finance & Operations Brain without an ongoing maintenance plan reverts to being worse than no Brain within 9 - 12 months, and in a finance context that can mean a wrong number on a board pack or a misjudged client renegotiation.
- **For the Financial Controller / Head of Finance Operations**: build the monitoring in at construction time, not after the first incident. Quality monitors, access-control and tier-scoping audits, citation-coverage validation, and pruning workflows are non-negotiables - and the audit trail of all of them should be internal-audit-ready.
- **For the COO / Head of People**: your job in the maintenance loop is the access-tier audit on employee data and the rate-card and people-cost refresh trigger. Block recurring time quarterly.
- **For the Finance Ops / BizOps Lead**: this is the part of the Brain that needs the most ongoing attention. Block recurring time monthly for quality review, quarterly for pruning and access audits, and outside month-end for the annual embedding-model and commercial-rules refresh.
- **For Finance Managers and Resource Managers**: your job is to flag bad outputs. Build the habit of clicking the "flag this answer" button when the Brain's output is off rate-card or off the current client situation. Your feedback is what keeps the Brain calibrated, and your professional judgement is the final check before any Brain output influences a forecast or a client conversation.

---

**Apply It**

Before the Brain goes live, the agency should have written-down refresh cadences per data type, defined retention windows aligned with accounting-record retention rules, monitoring dashboards, an internal-audit-ready audit log, and a named finance-ops lead with calendar time blocked and CFO alignment. Without these, the Brain ages out faster than it pays back and can become a commercial liability. Lesson 7 (Example Brain Workflows) shows what the Brain can do once these foundations are in place.
