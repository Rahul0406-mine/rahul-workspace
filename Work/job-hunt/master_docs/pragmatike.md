# Pragmatike (GTM Engineer, Pacific Time): company reading document

Status: first pass, 2026-11-19, no independent review. Supporting records: `company-research/pragmatike/` (company.yaml, opportunity.yaml, posting-snapshot.md, raw/, vertical-research/, content-analysis.yaml, problems-and-builds.yaml).

## 1. Verdict and top three problems

Verdict: do not treat this as a company study yet. Pragmatike is a recruiting agency, not the employer. The GTM Engineer role is a real, open, well specified search for an unnamed Y Combinator backed AI training data marketplace. The role fits GTM engineering by its duties, but pay, contract form, employer name and India eligibility are all unknown, and it asks for 2+ years of professional software engineering. Next step if pursued: ask the recruiter who the client is, the pay, the contract form and whether India is eligible (a question for Rahul to send; nothing was sent).

Top three problems of the hidden client (conditional, from role text, ranked by size and impact only):
1. Supply side sourcing of data providers by a lean commercial team with no stated sourcing system.
2. No single source of truth joining CRM, marketplace and product data for pipeline, listings and revenue.
3. Listing quality and rights checks that may be manual.

## 2. Company at a glance

- Pragmatike: remote tech talent agency. Claims "the largest remote tech job platform", 10K+ vetted specialists, 48 hour hiring, 60+ countries, 50+ brands (claimed, pragmatike.com, read 2026-11-19). Job boards say Paris based, founded 2022, about 9 to 11 employees (weak, possibly stale). Founders not found.
- Name check: Pragmatiko, Pragmatech and PragmatiQa are different names and were not mixed in.
- Its Ashby board lists 52 openings on 2026-11-19 for unnamed clients (infrastructure, hardware, Japan launch, French engineering, sales, research) (observed).
- The client (unnamed): "a fast-growing AI company building reliable, fair and open infrastructure for AI training data", a two sided marketplace connecting data providers with AI labs, startups and Fortune 500 companies, backed by investors including Y Combinator, offices in San Francisco and Singapore (claimed, posting).
- Hypothesis only: the client may be HUD with its DataVendor marketplace (public beta 2026-10-22). No source links them; Luel, Datacurve and others also match loosely. Do not rely on it.

## 3. What they are trying to achieve

The client wants to scale a marketplace where AI labs state the data they need and the commercial team finds businesses and individuals who can supply it. The posting says focus is shifting to building systems to scale this efficiently (claimed, posting). Pragmatike itself wants fast placements: 48 hours, flat hourly pricing of 31 to 59 euros against 60 to 170 for freelancers (claimed).

## 4. Customers and buying situations

- Pragmatike customers: software as a service and financial technology firms needing remote engineers (home page FAQ); testimonials from Hivenet, Digital Virgo, HQ, Cosai Studio, Screenshot Labs (claimed).
- Client customers: AI labs buying training data; client suppliers: data providers (posting). Buying trigger is a lab stating a data need. Nothing more is known; the client product was not read.

## 5. Market and competitors

Client side (AI training data marketplaces, vendor directory and search excerpts, none read in full): Protege, Luel, David AI, Datacurve, Human Native, Sapien, Kled AI, Troveo, Sieve, Human Archive, and large managed vendors such as Scale AI, Surge AI and Mercor (general knowledge). Funding figures are directory claims. HUD DataVendor is also a possible rival or the client. Recruiter side: Toptal, Turing, Deel and Remote, remote job boards. Full lists: `vertical-research/competitors-long-list.yaml`.

### Strengths and weaknesses

Strengths: hot category, Y Combinator backing claimed, sales and engineering hired together, role close to Rahul target (engineering first GTM with founders, agents allowed).
Weaknesses: hidden employer, hidden pay, possible contractor terms, high software engineering bar, recruiter in the middle, small agency with little public proof.

## 6. The role and what the employer needs

GTM Engineer (Pacific Time), posted 2026-11-11, open on 2026-11-19 (observed, Ashby posting api). Apply: https://jobs.ashbyhq.com/pragmatike/ab6d458d-545c-4fb3-a93d-0bde67be11d3/application (form fields not opened). Fully remote on Pacific business hours, offices in San Francisco and Singapore, stack Python, TypeScript, SQL. Duties: own the GTM tooling stack, scrapers and enrichment pipelines to find providers, a source of truth across CRM, marketplace and product data, internal tools for provider research, listing quality checks and forecasting, workflow automation, AI agents where clear, build versus buy. Asked: 2+ years software engineering, internal tools and pipelines experience; nice to have RevOps or growth engineering, LLM agents in production, startup or founder history, familiarity with RL environments, evaluations and benchmarks. Pay not shown. Full text: `posting-snapshot.md`.

### Evidence about fit and blockers

- Title class: core GTM Engineer; by duties it qualifies.
- Remote: yes, but tied to Pacific hours; remote is never an automatic rejection.
- India eligibility: unknown. The role locations listed are United States, Colombia, Canada, Costa Rica, Mexico; the sales twin names the same region. Not proof of exclusion; ask.
- Pay: unknown, so the 60k to 150k test cannot be run. Contract form unclear (sales roles say Independent Contractor).
- Blocker to check: the 2+ years of professional software engineering requirement against Rahul record (he has no GTM record; his engineering record is his to state).
- Posting says it is open to candidates who do not meet every requirement.

## 7. Ranked problems and gaps

Ranked only by size and impact on the client. Difficulty and Rahul experience never lower a rank or build (decision 237). All are conditional, from role text, not proven failures.

Full detail in company-research/pragmatike/problems-and-builds.yaml. Ranked by size and impact only.

1. Supply side sourcing: the marketplace needs many data providers listed against specific lab demand, with a lean commercial team and no stated sourcing system, so growth is capped by manual research. (size 5; impact 5; claimed (posting) and inferred)
2. No single source of truth joining CRM, marketplace and product data for pipeline, listings and revenue, so forecasting and routing run on partial views. (size 4; impact 5; claimed and inferred)
3. Listing quality checks may be manual, risking low quality or rights unclear listings that damage buyer trust. (size 4; impact 4; inferred)
4. Anonymous recruiter-led hiring hides the employer, so strong candidates may skip the role. (size 3; impact 3; observed)

## 8. Conditional build proposals

All hypothetical, on public or synthetic data, not claiming any client access (`problems-and-builds.yaml`):
1. Provider sourcing and enrichment pipeline, scored and routed to a sales sheet.
2. SQL source of truth joining mock CRM, listings and revenue with a pipeline and forecast view.
3. Listing quality scorer with a pass, fix or reject queue.
4. Hidden employer is a fact to weigh, not a build.
Gaps list and adversarial test: `vertical-research/product-gaps.yaml`, `adversarial-test.yaml` (the claim that the client is HUD failed the test and stays a hypothesis).

(Original heading of this section: Problems and proposed builds.)

## 9. Content and channels

Pragmatike has a marketing site (2024 footer) and consistent posting templates; no blog, founder voice, LinkedIn or X was reached. It posted Content Writer, Social Media Manager, Influencer and Brand Creator roles on 2026-11-03 and 2026-11-19. The client is unnamed, so its content cannot be judged. See `content-analysis.yaml`.

## 10. Open questions and next actions

Not reached: client name; Pragmatike LinkedIn, Crunchbase, French registry, founders, reviews; Singapore Time twin country list; the application form; the DataVendor page itself (returned 403).
Next steps for Rahul to decide: (1) ask the recruiter, via a drafted question, for client name, pay, contract form and India eligibility; (2) if the client is named, run a full company study on it; (3) meanwhile treat as low priority until pay and eligibility are known. No outreach was drafted or sent. No independent review was done.

## 11. Source map and research record

Facts, claims and sources are kept in company-research/pragmatike/ (company.yaml, opportunity.yaml, posting-snapshot.md, vertical-research/). No independent review and no research gate run yet; this is a first pass.

### Source links

Links come from the company's evidence folder (vertical-research/sources.yaml, opportunity.yaml, company.yaml). A link shows where a statement came from, not that the page was fully read; the read column says how.

- s-01 Pragmatike home page, read in full (text saved raw/pragmatike-home-2026-11-19.txt): https://www.pragmatike.com/
- s-02 Pragmatike employer page with pricing table: https://www.pragmatike.com/business
- s-03 Jobgether profile and Built In job listings for Pragmatike (founded 2022, Paris, small headcount): https://jobgether.com/company/pragmatike/profile
- s-04 Ashby board api (52 postings) and the GTM, SDR, Account Executive and Research Engineer descriptions: https://jobs.ashbyhq.com/pragmatike/ab6d458d-545c-4fb3-a93d-0bde67be11d3
- s-05 Aggregator page, HTTP 200, short summary: https://gtm-engineer-jobs.com/jobs/pragmatike-gtm-engineer-pacific-time-ab6d458d
- s-06 DataVendor by HUD coverage, plus search excerpts from aitrainer.work and a DEV post: https://fourweekmba.com/ai-hud-opens-datavendor-so-companies-can-sell-private-ai-data/
- s-07 Directory of AI training data marketplaces with funding (vendor directory, interested): https://www.extruct.ai/data-room/ai-training-data-marketplaces/
- from opportunity.yaml: https://jobs.ashbyhq.com/pragmatike/ab6d458d-545c-4fb3-a93d-0bde67be11d3/application
