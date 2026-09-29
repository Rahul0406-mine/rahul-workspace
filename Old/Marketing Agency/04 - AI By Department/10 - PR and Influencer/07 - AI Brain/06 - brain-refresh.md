**Overview**

A PR & Influencer Brain that was built six months ago and never updated is worse than no Brain. Stale data produces confident-but-wrong answers ("here's the right reporter to pitch this story" - based on a contact who moved beats nine months ago; "here's the right holding statement for this scenario" - based on a messaging house the client retired after their last rebrand), erodes team trust, and quietly degrades the dept's media targeting and crisis readiness. This lesson is the playbook for keeping the Brain current and accurate over time - refresh cadences per data type, monitoring, quality checks, and the ongoing cost.

---

**Refresh Cadences Per Data Type**

Different data needs different refresh cadences. Building these in from day one is what separates a healthy Brain from one that ages out:

- **Social listening (near-real-time during active windows, hourly otherwise).** For high-stakes clients, crisis windows, or major launches, social listening refreshes every 5 - 15 minutes. Outside those windows, hourly. Most time-sensitive stream in the dept - missed signals become missed crisis triggers.
- **Media database pitch activity (hourly).** Real-time activity matters for "which pitches went out this week" and "what's our reply rate on this account."
- **Coverage clip feeds (hourly).** New earned coverage needs to land within the hour. Broadcast and podcast coverage may lag a day as transcription completes.
- **Influencer-platform activity (hourly).** Creator deliveries, posts going live, performance updates.
- **Meeting transcripts (on completion).** Crisis war-room and client-status transcripts are highest priority.
- **Slack / Teams archives (daily).** Run overnight with channel-scoped access tags applied at ingest.
- **Email and drive (daily or weekly).** Pitch threads and journalist back-and-forth are the highest-value subset; auto-generated calendar invites and out-of-office replies filtered out at ingest.
- **Internet research (weekly, with event-triggered exceptions).** Competitor launches, journalist moves, platform updates, regulatory news. Regulator announcements and major platform policy shifts get event-triggered refresh.
- **Static data (quarterly, plus client-trigger and post-crisis triggers).** 30-minute review each quarter with the four category owners. Per-client messaging houses get event-triggered refresh on rebrand, CEO change, or regulatory shift. Crisis playbooks refresh post-incident.

These are defaults. A high-volume consumer brand may push social listening to near-real-time even in calm periods; a quiet B2B account may run everything daily. The principle is: the refresh cadence matches how fast each data type changes in the business.

---

**Quality Monitoring**

A Brain can be running and refreshing on schedule and still be quietly degrading in quality. Build these monitors in:

- **Retrieval freshness.** Spot-check 10 - 20 queries per month. Are retrieved chunks from the latest messaging house and recent coverage, or from old indices? Especially important after journalist moves - the Brain should surface the new outlet, not the old.
- **Answer accuracy.** Pick "known-answer" queries senior publicists can verify (past pitch outcomes, journalist-beat history, crisis decisions, creator partnership terms). Run monthly.
- **Citation coverage.** Every Brain answer should cite source chunks. A Brain that cannot cite is making things up - especially dangerous for PR because hallucinated past coverage or invented journalist quotes can end up in a client deck or war-room briefing.
- **Cross-account leakage check.** Quarterly, run queries from a Coca-Cola-staffed publicist's permissions and confirm zero Pepsi content surfaces, and vice versa across every competitive pair. Same exercise for partner-only crisis content reaching non-crisis-team users. Highest-stakes monitor.
- **Embargo enforcement check.** Quarterly (and after every major embargoed launch), confirm embargoed material was not retrievable to non-embargo-team users pre-lift. A single missed embargo can cost an account.
- **User-reported failures.** One-click "flag this answer" mechanism. AI Champion reviews flags weekly. Surfaces failure modes you would not predict - off-message statements, stale messaging guidance, hallucinated coverage, wrong creator-rate calibration.

---

**Pruning And Cleanup**

The Brain's corpus grows continuously. Without pruning, three problems emerge:

- **Stale chunks dilute retrieval.** A 5-year-old pitch to a reporter who has since moved outlets still gets retrieved on similarity match. A messaging house the client retired two rebrands ago still gets surfaced when a publicist asks "what's our line on this topic." Decide a retention window per data type (24 - 36 months for active pitches, 60+ months for landed coverage and crisis archives, indefinite for hall-of-fame campaigns, archived-but-deprecated for pre-rebrand client work).
- **Cost grows linearly.** Every chunk in the vector DB costs storage and query compute. Influencer-video and broadcast-clip content is especially heavy. Without pruning, the bill grows with corpus age.
- **Privacy obligations compound.** Every retained chunk is data the agency is responsible for. Lost clients may invoke right-to-delete; departed influencers may invoke GDPR / CCPA right-to-be-forgotten; talent contracts may have retention caps; legal holds may require selective preservation. The pruning workflow needs to support targeted deletion, not just bulk expiry.

The right pattern: a quarterly pruning review where the PR-ops lead removes chunks past retention, processes deletion requests from clients and influencers, clears records flagged for removal, and coordinates with legal on any active holds.

---

**Brain Refresh When Major Things Change**

Some events require a full re-index of part of the Brain's corpus, not just incremental refresh:

- **Client rebrand or CEO change.** New messaging house or new on-the-record voice triggers full re-ingest of the per-client static corpus and deprecation of the old. Subsequent retrievals must default to the new.
- **Major crisis.** Post-incident after-action review feeds the crisis playbook; the messaging house may be updated. Peer-agency crises observed externally get added to the lessons-learned corpus.
- **Account loss or win.** Losing means processing right-to-delete and removing content (with archival per MSA and legal-hold obligations). Winning means a 2 - 4 week project to ingest the new client's messaging house, crisis playbook, and historical materials.
- **Agency acquisition or merger.** 6 - 12 week project mirroring the initial build for the new corpus, plus careful access-control review for cross-portfolio leakage between newly competitive client rosters.
- **Major outlet shifts.** Editor changes, masthead reshuffles, outlets folding, beats consolidating. Media-database integration catches most; a quarterly review catches what fell through.
- **Regulatory change.** FTC disclosure rule updates, EU DSA milestones, ASA / CMA shifts, FDA promotional review changes for pharma, SEC Reg FD updates. Static corpus needs a deeper refresh than the quarterly.
- **Embedding model upgrade.** Multimodal models are advancing fast in 2025 - 2026. Upgrading typically means re-embedding the entire corpus. Plan as an annual event.

---

**Ongoing Maintenance Cost**

For a 25 - 50 person PR & Influencer department, realistic ongoing cost after the initial build:

- **PR-ops or influencer-ops lead time.** 10 - 20 hours per month covering refresh-cycle monitoring, quality checks, user-flag review, cross-account leakage testing, embargo-enforcement audits, and quarterly pruning. Annual deep review takes additional 3 - 5 days.
- **Infrastructure costs.** Vector DB and LLM API costs continue at the same per-month range from lesson 1 ($450 - $1,600 per month combined for most 25 - 50 person depts, growing with corpus and especially with multimodal influencer-content volume).
- **Periodic re-index.** When embedding models upgrade or major changes happen (rebrands, account loss / win, agency M\&A), plan a 1 - 3 week project per event. Typically two to four events per year for an agency of this size.
- **Vendor or in-house support.** If the Brain was built by a vendor or fractional engineer, retainer for ongoing support is typically $1,500 - $6,000 per month for a dept of this size. If built in-house, the equivalent time of an internal PR-ops / IT lead.

Total ongoing run rate: roughly $35K - $90K per year after Year 1, depending on whether the agency runs in-house or with vendor support.

---

**What This Means For You**

- **For the Head of PR / Head of Influencer**: the Brain is a system that needs maintenance, not a product that runs forever. Budget the ongoing cost and PR-ops time from day one. Without a maintenance plan, the Brain reverts to being worse than no Brain within 9 - 12 months. The journalist-mobility problem and the messaging-house-drift problem are unique to PR and they age the Brain faster than most other depts realise.
- **For the Head of PR Operations / IT**: build monitoring in at construction time, not after the first incident. Quality monitors, cross-account leakage audits, embargo-enforcement audits, and pruning workflows are non-negotiable. The cross-account audit and the embargo audit are the two most important recurring tasks in this dept.
- **For Senior Publicists and Influencer Managers**: your job is to flag bad outputs. Build the habit of clicking "flag this answer" when the Brain is off-message, points at a journalist who has moved beats, surfaces creator-rate guidance that is stale, or pulls embargoed material early. Your feedback is what keeps the Brain calibrated.
- **For the AI Champion**: this needs the most ongoing attention. Block recurring time monthly for quality review, quarterly for pruning and leakage / embargo testing, annually for embedding-model upgrades.

---

**Apply It**

Before the Brain goes live, the agency should have written-down refresh cadences per data type (with near-real-time for social listening during crisis windows), defined retention windows, monitoring dashboards including cross-account leakage and embargo-enforcement checks, and a named PR-ops lead with calendar time blocked. Without these, the Brain ages out faster than it pays back. Lesson 7 (Example Brain Workflows) shows what the Brain can do once these foundations are in place.
