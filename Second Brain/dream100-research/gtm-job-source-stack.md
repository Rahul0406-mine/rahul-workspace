# GTM Job Source Stack — Where GTM/SDR/BDR/Automation Roles Actually Surface

Reconstructed 2026-08-28 from a 2026-08-14 session (`605e61c8`) that was never saved anywhere — 497 messages of real, tool-verified testing sat only in the raw transcript for two weeks. Re-verified spot checks 2026-08-28 (Wellfound/GTMfund/nRev live via WebSearch; opencli LinkedIn search cross-checked separately). This page exists so that research never gets lost a third time.

## The core finding

**GTM Engineer is too niche a title for general job boards.** Tested and confirmed empty: WeWorkRemotely (0 of 319 remote listings were GTM), Remotive (0 of 18), Careerjet (76-day stale tail, 0 postings under 24h old, IP-whitelist breaks on ISP rotation — cut entirely). Indeed's Publisher API has been dead since 2024, no self-serve access exists in 2026.

The real inventory sits in two places: **niche GTM-specific boards**, and **company ATS boards directly**.

## The definitive stack (ranked, all free)

| Layer | Source | Why | Verified |
|---|---|---|---|
| 1. Ground truth | **ATS-direct**: Greenhouse, Lever, Ashby, Workable public JSON APIs (no key) | Only thing that knows a role is open *right now* — closed roles vanish from the endpoint instantly. Aggregators keep dead listings for weeks. Proven on Meesho: every paid/aggregator source called a 2-month-old onsite role "posted 2.1 hours ago, remote" — only Lever's own API had the truth. | 2026-08-14 |
| 2. GTM discovery | **GTM Pulse** (`gtm-engineer-jobs.com`) | Best single niche board found. 2,537 total jobs, 437 live, open **unauthenticated JSON API**, daily refresh, closed-job detection, 55% of its own data is ATS-direct. | 2026-08-14, still reachable |
| 3. Geo gap (India/intl) | **RemoteRocketship** (free daily alert) | Only source that reliably surfaces India/international remote roles nothing else found (e.g. Smart Working's India-remote GTM Engineer role, found nowhere else). | 2026-08-14 |
| 4. Backstop | **JobsPipe** free tier (1,000 jobs/mo, our whole GTM universe is ~300/mo) | 30+ ATS in one schema, real-time webhooks on new postings. Broadest net for companies outside the GTM-niche boards. | 2026-08-14 — key was pasted in plaintext that session, rotate before reusing |
| 5. URL resolution | **Exa** | Turns company + title into the real ATS apply link | ongoing |

## Confirmed dead / not worth it

Careerjet, WeWorkRemotely, Remotive, FlexJobs (paywalled), Google Jobs/JSearch (dates are crawl-time not post-time except when `job_publisher == LinkedIn`), Tavily/general web search for discovery, Glassdoor. Indeed and LinkedIn combined are only **9% of where GTM roles actually come from** — treat them as the weakest channels, not the primary ones.

## Where GTM roles actually come from (2,537-posting breakdown, GTM Pulse dataset)

| Source | Share |
|---|---|
| Greenhouse | 27.7% |
| Ashby | 22.1% |
| Company career page | 7.3% |
| GTM Engineer School newsletter | 5.4% |
| LinkedIn | 5.2% |
| Lever | 4.1% |
| Indeed | 3.7% |
| Community/user submission | 2.0% |
| Glassdoor email | 1.8% |
| Workable | 1.2% |
| Clay job board | 0.9% |
| Y Combinator | 0.4% |
| gtmjobs.xyz | 0.3% |

**ATS-direct = 57% of the whole market. Aggregators (Indeed+LinkedIn+Glassdoor) = 9%.** Most job searches (including the one this reconstructs) start in the 9% by habit and conclude the market is thin. It isn't — it's just not there.

## Other niche boards (verified reachable 2026-08-14)

| Site | What it is | API/feed |
|---|---|---|
| gtmjobs.xyz | "No generalists, no noise" — filterable **by required tool** (165 Salesforce roles, 33 Apollo roles). Free weekly digest. | SSR only, no open API |
| revopscareers.com | RevOps-focused | not tested |
| gtme.jobs | Small, GTM-engineer-only | not tested |
| clay.com/job-board | Official Clay board, wants Clay experience | no API |

**New 2026-08-28 (not in the original session, verified live today):**
- **jobs.gtmfund.com** — GTMfund's own board for its VC portfolio companies (funded B2B SaaS, exactly the "leadership vocal, fast-moving, funded" profile Ritu's kit screens for).
- **nrev.ai/gtm-jobs** — dedicated GTM Engineer/RevOps/Growth board, explicitly built to avoid agency-spam/paywall noise.

## Communities (free unless noted — join these before relying on aggregators)

| Community | Access | Why |
|---|---|---|
| Clay Slack (clay.com/slack-community) | Free | "Share Jobs" channel + private GTM feed + official board. Where Adrian Santhosh (case study below) posted. |
| GTM Engineer School (gtm-engineer-school.com) | Paid cohort | Its newsletter alone is the **4th-largest GTM job source on earth** (136 postings, beats LinkedIn and Indeed individually) |
| WizOps (wizops.org) | Private Slack, free | 300+ companies, explicitly built to "identify openings early and apply quickly" |
| RevOps Co-op (revopscoop.com) | Free tier | Slack + job board + weekly newsletter |
| RevGenius (community.revgenius.com) | Free | Job board + hiring threads — live-verified 2026-08-28 (active SDR/GTM Generalist threads found) |
| Pavilion | Paid | GTM leaders, director/C-suite. Highest quality, least accessible. |

## The strategic insight worth keeping

993 unique companies posted those 2,537 roles. Breakdown:
- **171 companies** posted 4+ GTM roles — Apollo.io (48), Clay (32), OpenAI (19), Cresta (18), Airtable (17), Vercel (17), etc. Built GTM engineering as a function, hires from inside the communities above. Saturated, highest competition.
- **245 companies** posted 2-3 roles — building the function now.
- **577 companies (58%)** posted **exactly one role** — hiring their first-ever GTM engineer. No community pipeline into talent, no incumbent applicant pool, often the founder is the actual decision-maker. This is the highest-opportunity segment for Ritu's exact method: no ATS wall of 400 applicants, and the target company has publicly admitted (in writing) it has the gap being solved for it.

Filtering to `ATS source = ashby` AND `single-role company` is a working proxy for "funded startup hiring its first GTM engineer" — the profile most likely to actually reply.

## Case study: someone already ran this exact play

**Adrian Santhosh**, posted in Clay community's `gtm-career-advice` section (`community.clay.com/x/gtm-career-advice/8hd25yohu429`). 30-day signal-based outbound campaign for a GTM Engineer role, skipped ATS applications entirely:
- 117 contacts → 11 interviews (9.4% contact-to-interview) → 4 project evaluations → 1 offer (a London consulting client, not a job — his blocker was geography, not skill)

Also worth reading: **Saravanan R.**, same community — built a portfolio piece instead of applying (installed Warmly on his own site, ran personalized outreach off it). Line: "Tools don't create pipeline. Systems do."

## What went wrong last time (why this is being rebuilt now)

1. **Nothing was ever written to disk.** The entire stack above, the 2,537-row dataset breakdown, the case study — all of it lived only in one chat session's raw transcript. Confirmed mid-session: "Nothing written to the workspace yet." Two weeks later, none of it was recoverable except by grepping raw session `.jsonl` files directly.
2. **The session drifted into a client-acquisition reframe** ("invert Adrian's funnel, sell consulting instead of applying for jobs") because CLAUDE.md at the time still carried "land the first paying client" as an active goal. That goal is dropped as of the 2026-08-27 pivot — no company, no offer, no clients. This page is scoped back to the literal job-search reading, which is what the 2026-08-14 session was asked to do before it drifted.
3. **The Meesho application** (the one concrete live match found — GTM Engineer, Bangalore onsite, 2-3yr Python/Zapier/n8n/Clay, exact stack fit) was never resolved. Bangalore-onsite yes/no was asked five times and never answered.
4. A JobsPipe API key was pasted in plaintext into that session (`jp_live_...`) — rotate it before reusing, per the flag raised at the time.

## No ATS-poller was ever built

The recommended architecture (pull GTM Pulse's company list → poll their Greenhouse/Lever/Ashby endpoints every 2 hours → diff against last run → catch roles within hours of going live, before any aggregator) was designed but never implemented. Still the highest-leverage unbuilt piece if this becomes a recurring pipeline rather than a one-time company hunt.
