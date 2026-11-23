# Sainapse: master document

Written November 19, 2026, first pass, in the same eleven sections as the other company documents. Evidence labels: **observed** (read on a page), **claimed** (a company or third party statement), **inferred** (our reasoning), **unknown**. Claim identifiers (sn-) refer to `../company-research/sainapse/`.

Ranking rule for problems: size and impact on the company only. Difficulty and Rahul's experience never lower a problem or the build proposed for it (decision 237).

Limits, stated first: first pass, no independent review, the study checker and the research gate were not run. The company homepage, about, pricing, Freshworks and Ford stories, two comparison pages, the account intelligence page, blog index and sitemap were read through a page reader. The application form did not render. Funding, founders and headcount rest on directory excerpts that conflict. Social channels, reviews and independent coverage were not reached (section 11).

## 1. Verdict and top three problems

Sainapse (sainapse.ai, Sainapse Inc, founded 2021 per its own page) sells AI software for customer operations: one engine with three workflows, customer support ticket resolution, document and order processing, and account intelligence, running inside the customer's own systems (ServiceNow, Salesforce, SAP, Freshdesk, Oracle) with people reviewing uncertain cases (sn-01, sn-04). It names Freshworks, Ford and Avery Dennison as customers. It is hiring its first GTM engineer, on site in San Francisco, 100K to 200K US dollars plus 0.2 to 0.5 percent equity, with visa sponsorship stated, to build the customer-acquisition system and reach 5 to 7 qualified demos a week by day 90 (posting-snapshot.md).

**Role status:** open on 2026-11-19 (Ashby board listed, published 2026-09-10, about ten weeks old). The apply form was not read.

**Verdict: research case, needs clarification.** The title matches the accepted GTM Engineer title and the pay is inside the band. The posting wants evidence of pipeline or revenue, which Rahul does not have from employment, but it also says output matters more than credentials and names no tools, so a proof of work route is open. On site location does not reject (decision 207); the sponsorship line helps but its reach is unknown. Not ready to apply; applications stay deferred.

**Largest conditional stakes, ranked by size and impact** (conditional, not proven company failures):
1. **Pipeline for a heavy enterprise sale starts from almost nothing.** Size 5, impact 5; inferred. First hire, founders own every major call.
2. **Three workflows, three buyers, no settled first customer.** Size 5, impact 5; inferred. The posting asks for an outcome based ideal customer profile.
3. **Only vendor written proof in a crowded market.** Size 4, impact 5; observed absence. No independent reviews, empty blog, rivals Decagon, Sierra and Fin.

## 2. Company at a glance

| Item | What is known | Label and source |
| --- | --- | --- |
| Identity | Sainapse Inc, sainapse.ai; the board text matches the homepage. No other company with the name sells this; directories describe an older Atlanta "System of Intelligence" with the same product family, likely a predecessor or earlier description | observed and inferred, sn-01, company.yaml |
| What it sells | "The intelligence layer for customer operations": reads tickets, orders and documents, decides, writes back into existing systems; own cloud option; human review; gated, logged actions | claimed, sn-01 |
| Vertical | Customer operations and AI support automation, plus document and order work | claimed |
| Customers | Freshworks (93 percent accuracy by day 90, 400 person support team), Ford (four years, 250K+ tickets a year), Avery Dennison (110,000 orders a week, 95 percent automation), an unnamed logistics firm, a pharma purchase order case, Glenmark, Mindsprint | claimed, vendor pages, sn-02 |
| Pricing | Starter 500 a month (1,000 tickets), Growth 2,000 (5,000 tickets), Enterprise custom annual; 0.50 per extra ticket; no seats; hard cap | observed, sn-03 |
| Founders | Not named on company pages. Directories name Avijit Biswas (chief executive), Partha Pratim Ghosh, Girish Koppar; other sources name different chiefs | conflict, sn-05 |
| Funding | Seed 3.5 million (2021) or Series A, Accel per directories; none on company pages | conflict, sn-06 |
| Size and place | Directories: 11 to 50, Atlanta, India and United States; jobs board: all six roles San Francisco | conflict, sn-07 |
| Open roles | Six: Member of Technical Staff, Forward Deployed Engineer, Member of Marketing Staff, Enterprise Customer Success Manager (remote), Solutions Engineer Enterprise AI (remote), GTM Engineer | observed, sn-08 |
| Public presence | About 100 page site refreshed August 2026, blog empty, nine rival comparison pages | observed, sn-09 |

## 3. What they are trying to achieve

- **Win large enterprises by fitting into their stack rather than replacing it.** "embeds inside ServiceNow and leaves it as the system of record" (s-09). Claimed.
- **Be the layer beside front door agents.** Positions against Fin, Decagon and Sierra as an internal resolution layer (s-08). Claimed.
- **Productise internal workflows into a third product, account intelligence.** The posting says "also building" it and that the new hire should "turn proven internal workflows into product". Observed.
- **Turn the August 2026 site refresh into pipeline.** Search shaped comparison and learning pages exist; the people to run demand work were advertised in September (inferred).
- **Why hire now (inferred):** reference customers and a new website exist; what is missing is a repeatable way to find the next ones.

## 4. Customers and buying situations

**Segments named:** SaaS and technology support organisations (Freshworks), large manufacturers and automotive IT (Ford), order heavy operations (Avery Dennison), pharma and logistics (sn-02, sitemap). Enterprise IT and customer operations leaders are the apparent buyers; the posting says founders own commercial talks.

**How a purchase happens (observed and inferred):** Starter and Growth appear purchasable with a hard spend cap, tickets metered; Enterprise needs security and deployment review, as the Ford page shows (dedicated machine, chosen model endpoint). Who signs is not stated.

**Customer voice:** one named executive quote, Freshworks SVP Murali Krishnan: "Sainapse is the copilot our 400-strong support team actually uses [quote not matched in the saved evidence]" (vendor page, interested). No independent reviews were found. Customer feelings and authority are not invented.

**Funnel visible:** book a demo, security review request, pricing page, comparison pages. Conversion unknown.

## 5. Market and competitors

**Market in one line:** AI that resolves support and operations work has split into front door agents (Fin, Decagon, Sierra), native desk AI (ServiceNow, Zendesk, Freshworks) and cross-system layers like Sainapse (inferred from s-08, s-09).

| Alternative | Offer and price | Edge or limit | Label and source |
| --- | --- | --- | --- |
| Intercom Fin | 0.99 per outcome, 50 outcome minimum, 14 day trial | Public price, works with existing helpdesk; front door | claimed by Sainapse, s-08 |
| Decagon | No public rate; per conversation or resolution | Chat and voice; demo only | claimed by Sainapse |
| Sierra | No public rate; outcome based; third party estimate about 150,000 a year, unconfirmed | Branded front door | claimed by Sainapse |
| ServiceNow Now Assist | Bundled into tiers; custom agents Prime only | Native, no list price | claimed by Sainapse, s-09 |
| Zendesk AI, Freshworks Freddy | Native helpdesk AI | Freshworks keeps Freddy and runs Sainapse beneath it | claimed |
| Document tools (Hyperscience, Rossum, Instabase) and in-house builds | Not read | For the document workflow | names only, unchecked |

Long list of 14 in `vertical-research/competitors-long-list.yaml`; first five from the company's own compare pages (interested), the rest names without pages read.

**Beliefs the category takes for granted:** accuracy figures measured by the vendor are comparable; per outcome pricing aligns incentives; a layer beside the desk is easier to buy than replacement. **Blind spots:** no independent accuracy benchmark; funding and size unresolved. **Product gaps:** five candidates in `product-gaps.yaml` with competing explanations, none treated as open.

## 6. The role and what the employer needs

**The role:** GTM Engineer, San Francisco, on site, full time, first GTM engineering hire, works directly with the founders. Duties: ideal customer profile system; research, messaging, sequences and booking with attribution; experiments across outbound, search, content, paid, events and partnerships; a converting website; internal workflows productised; self-serve demos and paths into proof of concept; join calls and write account briefs and return-on-investment materials. Success: 2 to 4 qualified demos a week by day 60, 5 to 7 by day 90. Full text in `posting-snapshot.md`.

**What the employer needs (inferred):** a builder who can run a measured acquisition system alone and feed the founders only worthwhile conversations.

**Application rules:** no deadline, stages or tools stated; sponsorship stated available. The form did not render. Rahul sends anything; nothing drafted.

**Rahul fit map. Not applicant readiness:**

| Requirement | What exists | Status |
| --- | --- | --- |
| Evidence your work created pipeline or revenue, with baseline | None from employment; Secfix demonstration is synthetic | gap |
| Build and improve systems with agents, APIs, scripts, data | Basic, mostly assisted coding (Rahul's confirmed answer, decision 221) | partial |
| Experimental and analytical judgment | Not recorded | unknown |
| Customer conversations and account briefs | None recorded | unknown |
| 3 to 6 years of experience (a guide) | None; the posting says output beats credentials | gap, softened |
| In person in San Francisco | Rahul in India; sponsorship stated, reach unknown | unknown, not a rejection |

## 7. Ranked problems and gaps

Score is the stakes if the problem is material, not proven loss. Full records in `problems-and-builds.yaml`.

| Rank | Problem | Size | Impact | Label |
| --- | --- | --- | --- | --- |
| 1 | Pipeline for a heavy enterprise sale starts from almost nothing | 5 | 5 | inferred |
| 2 | Three workflows and buyers, no settled first customer | 5 | 5 | inferred |
| 3 | Only vendor written proof, no independent reviews, empty blog | 4 | 5 | observed absence |
| 4 | Self-serve Starter may not connect to the enterprise path | 4 | 4 | inferred |
| 5 | Company facts conflict across public sources | 3 | 3 | observed |
| 6 | Role listed about ten weeks | 2 | 4 | observed date |

**1. Pipeline from almost nothing.** Support: first GTM hire, founders own major calls, success counted in qualified demos (posting). Mechanism: a long, heavy sale needs many conversations before one deployment. Alternative: founders have a warm network. Evidence that changes it: how the first customers were found, current demo count.

**2. Three workflows, three buyers.** Support: homepage; the posting asks for an outcome based ideal customer profile. Alternative: support already dominates revenue. Evidence that changes it: revenue by workflow.

**3. Vendor-only proof.** Support: no reviews or coverage found, blog says "The first posts are close", accuracy method undefined (s-06, s-11, s-15). Alternative: enterprise buyers use references and security review. Evidence that changes it: how buyers verify before a demo.

**4 to 6.** See `problems-and-builds.yaml`.

## 8. Conditional build proposals and the evidence decision

Hypothetical, public data only, no internal Sainapse data, not shown to the company; they illustrate method and prove nothing about results.

1. **Outcome scored ideal customer profile on public lists** (problems 1, 2): accounts running ServiceNow or SAP with large support or order operations; documented scoring and a definition of a qualified demo. Does not prove that the accounts buy.
2. **Dated, source-linked price and positioning comparison** (problems 3, 5): Fin, Decagon, Sierra, ServiceNow, Sainapse from public pages. Does not prove deal prices.
3. **Mock qualification flow recommending Starter, Growth or Enterprise** (problem 4): from the published tiers. Does not prove conversion.

**Evidence decision:** this study supports proceeding to a research case; it does not support an application. Secfix stays the active demonstration.

## 9. Content and channels

Observed: blog empty, 11 learning pages, 9 comparison pages, 8 customer stories, markdown mirrors on every page (answer engine friendly, inferred). Social channels (LinkedIn, X @sainapseai) not read: unknown. Gaps: no benchmark or measurement post, rival price data dated 2026-08-18. Angles for Rahul, hypothetical and drafts only, are in `content-analysis.yaml`.

## 10. Open questions, reclassified candidates and next actions

- Does the posting still accept applications? Open the form in a browser.
- Who are the founders and who is the current chief executive? Read LinkedIn and Crunchbase.
- Is the funding Series A with Accel, a seed, or neither? Find a primary announcement.
- Is this the same company as the older Atlanta Sainapse? Check company history on LinkedIn.
- Does the sponsorship line apply to hires from outside the United States? Unknown.
- Next, if Rahul chooses to continue: read the security page, the Customer Support and Document Intelligence workflow pages, the Avery Dennison and logistics stories and the two other compare pages; run the study checker.

## 11. Source map and research record

Full list with read status in `vertical-research/sources.yaml`. Read through a page reader: company homepage, about, pricing, Freshworks story, Ford story, Fin versus Decagon versus Sierra comparison, ServiceNow comparison, account intelligence page, blog index, sitemap, Promptloop directory, and the Ashby board response (saved in `raw/`). Search excerpts only: Seedtable (403 on direct fetch), CB Insights, Crunchbase, Tracxn. Not reached: application form fields, security page, most customer, workflow and compare pages, LinkedIn, X, reviews, Reddit, Hacker News, independent coverage. A search for reviews and 2026 news found nothing about Sainapse. No independent review was run.

### Source links

Links come from the company's evidence folder (vertical-research/sources.yaml, opportunity.yaml, company.yaml). A link shows where a statement came from, not that the page was fully read; the read column says how.

- s-01 Ashby public job board response: https://api.ashbyhq.com/posting-api/job-board/sainapse
- s-02 Apply and posting page: https://jobs.ashbyhq.com/sainapse/a2359ef0-9eff-4cfa-baf5-acaa8c524980
- s-03 Homepage: https://www.sainapse.ai
- s-04 About page: https://www.sainapse.ai/about
- s-05 Pricing page: https://www.sainapse.ai/pricing
- s-06 Freshworks customer story: https://www.sainapse.ai/customers/freshworks-full-ticket-lifecycle
- s-07 Ford customer story: https://www.sainapse.ai/customers/ford-cross-system-deployment
- s-08 Compare page Fin versus Decagon versus Sierra: https://www.sainapse.ai/compare/fin-vs-decagon-vs-sierra
- s-09 Compare page ServiceNow alternatives: https://www.sainapse.ai/compare/servicenow-ai-alternatives
- s-10 Account Intelligence workflow page: https://www.sainapse.ai/workflows/account-intelligence
- s-11 Blog index: https://www.sainapse.ai/blog
- s-12 Sitemap: https://www.sainapse.ai/sitemap.md
- s-13 Search summary for funding and leaders (Seedtable: https://www.cbinsights.com/company/bayestree-intelligence
- s-14 Promptloop directory profile: https://www.promptloop.com/directory/what-does-sainapse-do
- from opportunity.yaml: https://jobs.ashbyhq.com/sainapse/a2359ef0-9eff-4cfa-baf5-acaa8c524980/application
