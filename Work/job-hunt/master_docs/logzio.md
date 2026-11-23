# Logz.io: master document

Review update, November 15: bounded competitor-table and changed-passage checks passed. Earlier first-pass review labels describe historical scope; full company-study gates and complete source coverage remain incomplete.

Review status: first pass, written 2026-11-14, no independent review claimed. Company claims, hypotheses and open questions keep their labels.

Evidence labels: **observed** (read on a page), **claimed** (a company, rival or third party statement), **inferred** (our reasoning), **unknown**. Supporting records are in `company-research/logzio/`. Problems are ranked by size and impact only (decision 237).

Limits, stated first: the posting page, apply page and the employer board data were read in full. The company pages (home, pricing, about, newsroom, blog index) were read through a fetch tool that returns summaries, not raw pages. Two rival comparison pages were read. Review sites, funding databases, LinkedIn, X, Reddit, Hacker News, Glassdoor, case studies and OrionIQ product pages were not opened; the Reddit and Hacker News search returned nothing from those sites, which does not prove absence.

## 1. Verdict and top three problems

Current source recheck: the [Lever board](https://api.lever.co/v0/postings/logz?mode=json) lists the same posting identifier as **Marketing AI Specialist**. The title changed from the saved November 14 GTM Engineer label. Duties still include HubSpot, account scoring, signal routing and marketing agents. This is a title correction, not evidence that the role closed or that hiring intent is verified. The historical posting snapshot is retained.

Logz.io (logz.io, legal entity Logshero Ltd. per the site footer) sells an observability platform (logs, metrics, traces, security analytics) and now leads with agentic observability under the name OrionIQ. Its own site confirms it is the company behind the Lever board `logz` (observed).

**Verdict: open now, worth a deeper look, with two blockers to settle before any application work.** The role is live (observed 2026-11-14; created 2026-11-04). Blocker one: the role is hybrid in Tel Aviv and the number of office days and any remote option from India are not stated. Location never rejects the role, but it is a presence question to ask. Blocker two: the posting asks for 3 or more years in marketing operations or GTM engineering at a business software company, and deep HubSpot experience; Rahul has no such record, and the posting says real builds matter more than certificates. No pay is stated, so pay is tagged unknown. No drafts or outreach exist.

**Largest conditional problems, by size and impact** (hypotheses, not proven failures):
1. Larger rivals, above all Datadog, may pull ahead while Logz.io repositions to agentic observability with unproven public results. Size 5, impact 5; inferred. This is context, not something the hire can fix.
2. Four price meters, a monthly premium of 1.2 times and an overage of 1.4 times may make bills hard to forecast. Size 4, impact 4; claimed.
3. The 2027 account-based engine and the marketing to revenue operations handoff may be undefined. Size 4, impact 4; claimed from the posting.

## 2. Company at a glance

| Item | What is known | Label and source |
| --- | --- | --- |
| What it is | Observability platform: log management, infrastructure monitoring (Prometheus), distributed tracing (Jaeger), Cloud SIEM, agents for root cause analysis. Headline: "Innovate Faster, Recover Quicker, Get Automated Insights" | claimed, home page (lz-01) |
| Founded and where | 2014, Tel Aviv; Boston office opened 2018 as United States headquarters | claimed, about page (lz-02) |
| Leadership | Tomer Levy, chief executive and co-founder (named in a February 2026 release); co-founder Asaf Yigal | observed (release), claimed (founder pair from a snippet) |
| Funding | About page: four rounds, 8, 16, 23, 52 million dollars (2015 to 2019), sum 99 million. Aggregators: 115 to 143 million including a 2020 Series E. No 2025 or 2026 round found | claimed, conflict (lz-conflict-funding) |
| Size | Posting record says about 100 people; no page confirms it | unverified |
| Pricing | Per ingested gigabyte per day 0.92 dollars (logs, 7 days retention); 0.40 per 1,000 time series per day; 0.16 per million spans per day; agentic observability 10 dollars per million tokens or per invocation; monthly billing 1.2 times annual; overage 1.4 times; free trial 14 days | observed, pricing page (lz-05) |
| Recent products | OrionIQ launch 2026-04-09; agent mesh and incident triage 2026-05-27; eBPF integration 2026-01-20 | claimed (lz-06) |
| Customers | Bright Data, ZipRecruiter, Dish Network, Snyk, The Economist, Siemens, Schneider Electric, iFood; one unnamed customer above 1 trillion dollars market capitalisation (2026-02-18) | claimed (lz-07) |
| Analyst | Visionary in the 2024 Gartner Magic Quadrant for Observability Platforms | claimed, newsroom |
| Open roles | Three on Lever: this role, Head of Business Operations (Tel Aviv), Solution Engineer (Boston) | observed (lz-09) |

## 3. What they are trying to achieve

- Become the agentic observability platform: agents that investigate incidents, not only dashboards. Launch dated 2026-04-09, an agent mesh on 2026-05-27 and connections to more than 600 platforms (August 2026 per a search result) (claimed).
- Win customers from rivals on cost and openness: its own Datadog comparison page of 2026-10-12 says Datadog users can trim 40 to 90 percent of their bill and that Logz.io is built on OpenTelemetry, Prometheus and ELK compatible parts (claimed, interested).
- Build a "sharper, account-based go-to-market engine for 2027" with the marketing side owned by this hire (observed in the posting; it proves requested work, not a failing process).
- Move up to very large customers: the first customer above 1 trillion dollars market capitalisation, unnamed (claimed).

## 4. Customers and buying situations

- Buyers are engineering, platform and site reliability teams; the posting says "engineering teams at cloud scale". The company also sells to security teams through Cloud SIEM (claimed).
- Triggers, inferred from content: a rising logging bill (cost management posts, rivals' pages), incidents that take too long to diagnose (the 2 a.m. wake up line in a launch quote), adoption of OpenTelemetry and Kubernetes, and artificial intelligence workloads needing tracing.
- Buying unit: an evaluator trials the product (14 days free) or books a demo; finance appears at renewal because of volume pricing. The decision making unit is not described publicly (unknown).
- Customer quotes on the home page are company chosen (claimed). Independent review summaries cite cost, dashboards, integrations and setup as cons and log management and support as strengths (claimed, weak; G2 not opened).

## 5. Market and competitors

Long list of eighteen entries in `vertical-research/competitors-long-list.yaml`; detailed subset: Datadog, Coralogix, New Relic, Grafana Cloud, and the self hosted Logstash substitute. All rival information is from interested comparison pages or search snippets; no rival own page was opened, and price units differ so no totals are compared.

- **Datadog**: broad, priced across many meters; its June 2026 launches are said to centre on the Bits agent suite (claimed by Logz.io).
- **Coralogix**: the closest in structure; per gigabyte tiers 0.60, 1.80 and 0.22 dollars as stated by Better Stack; top traffic overlap with logz.io in January 2026 per a search summary.
- **New Relic**: sibling vertical in this workspace; see the comparison below.
- **Grafana Cloud, Elastic Cloud, Dash0, Better Stack**: open source and OpenTelemetry native rivals; Dash0 and Better Stack publish "Logz.io alternatives" pages calling Logz.io costly or heavy at scale (claimed, interested).
- **Doing it yourself**: self hosted open source logging. Cost is labour, unknown.

**Comparison with New Relic (workspace study, unreviewed first pass).**

| Point | Logz.io | New Relic |
| --- | --- | --- |
| Role status | open now, created 2026-11-04 | most likely closed, removed 2026-11-04 per a third party |
| Role centre | marketing side: HubSpot, scoring, account-based marketing, events; revenue operations owns Salesforce | revenue operations and Salesforce, forecasting, many tools through Clay and Boomi |
| Location | hybrid Tel Aviv | United States, in office or remote per a third party copy |
| Pay | not stated | estimated 95,000 to 119,000 dollars, third party |
| Ownership and size | venture funded, about 100 people (unverified) | private equity owned, about 2,999 people (unverified) |
| Price unit | per gigabyte per day plus three other meters | per gigabyte, 0.40 dollars, 100 free per month |
| Biggest shared problem | pressure from Datadog while repositioning to agents | same |
| Employer page read | yes, in full | no |

Reading: both companies face the same Datadog pressure and the same agent repositioning, so that problem does not separate them (the specificity test failed for problem 1). What separates them is the role. Logz.io is the smaller, more build from scratch role with a clearer marketing automation scope; New Relic is the larger revenue operations role, probably gone.

## 6. The role and what the employer needs

- **Is it open?** Yes. Lever page read 2026-11-14 shows the Apply for this job button; the board data lists it with creation time 2026-11-04T11:34 UTC (observed). Applicant count not shown.
- **Apply page (read):** optional Apply with LinkedIn; resume upload; required full name, email, phone; optional location and company; links to LinkedIn, Twitter, GitHub, portfolio and other site; consent to be contacted about future roles for up to 4 years; no screening questions. A notice says artificial intelligence tools may review applications and flag inconsistencies; humans decide. No contact rule is stated.
- **Workplace:** hybrid, Tel Aviv (observed); office days not stated; remote from India not stated, so eligibility unknown.
- **Pay:** none stated (observed absent in the page and the data). Tag: pay unknown.
- **Current title:** Marketing AI Specialist. The same Lever posting identifier remains listed; the November 14 record called it GTM Engineer - Marketing. Responsibilities still match marketing systems engineering, so retain it for responsibility-based screening; do not mark it closed solely for a title change.
- **Duties, quoted in `posting-snapshot.md`:** HubSpot workflows, nurture, forms, lifecycle stages and campaign tracking; artificial intelligence agents for marketing with Clay or n8n; scoring on fit and intent; target account lists with enrichment and buying committee mapping; signals to owners; attribution and dashboards; the HubSpot and Salesforce sync, routing and data standards with revenue operations.
- **Requirements:** 3 or more years in marketing operations or GTM engineering at a business software company; deep HubSpot; application programming interfaces, webhooks and tools such as Clay, n8n, Make or Zapier; practical use of language models such as Claude; enrichment, cleaning, deduplication, spreadsheets, basic Structured Query Language; fluent English. Advantages: Salesforce, Python or JavaScript, enrichment and intent tools, account-based marketing in North America and Europe, Middle East and Africa, observability products.
- **Measures:** tiered lists worked, signals reaching owners, programs tied to meetings and pipeline, weekly time saved by agent workflows.
- **What the employer needs, inferred:** a builder who can stand up marketing automation and a signal to meeting path while revenue operations keeps Salesforce. The sentence "RevOps owns Salesforce... own everything up to the handoff" makes the handoff the key design.
- **Fit note:** the years requirement is a stated barrier. Real HubSpot builds and a shared working system are what the posting says count; none exists yet.

## 7. Ranked problems and gaps

All are conditional; titles keep the uncertainty. Full reasoning for each score is in `problems-and-builds.yaml`.

| Rank | Id | Problem | Size | Impact | Label |
| --- | --- | --- | --- | --- | --- |
| 1 | lz-p01 | May lose ground to larger rivals while repositioning to agentic observability | 5 | 5 | inferred |
| 2 | lz-p02 | Four meters and surcharges may make bills hard to forecast | 4 | 4 | claimed |
| 3 | lz-p03 | Account-based engine and marketing to revenue operations handoff may be undefined | 4 | 4 | claimed |
| 4 | lz-p04 | Public proof for automated root cause claims may be thin | 3 | 4 | observed and unknown |
| 5 | lz-p05 | Website and engagement signals may reach sellers late or without context | 4 | 3 | inferred |
| 6 | lz-p06 | Event follow up may be manual and under use partner events | 3 | 3 | inferred |
| 7 | lz-p07 | Rival alternatives pages may hold search results for comparisons | 3 | 3 | claimed |

Short blocks:
- **1.** Evidence: Datadog scale claims and 100 plus features (claimed by Logz.io), unnamed trillion dollar customer. Rival explanation: the agentic bet may already be working. Would be disproved by win rate and renewal data. Survives the adversarial test only as context; a marketing hire cannot fix it.
- **2.** Evidence: pricing page meters and surcharges (observed), cost as top complaint in weak sources. Rival explanation: normal consumption pricing; fixed cost annual option claimed. Needs real customer words.
- **3.** Evidence: posting. Rival explanation: a rebuild of something that works. Needs the current routing and who held the work before.
- **4 to 7.** See the file; each is thin and labelled.

**Adversarial test.** Problem 1 narrowed to context, problem 2 narrowed to "may", problem 3 survived with a stated fit risk, problem 5 narrowed to website and engagement signals on target accounts (the posting does not name trial usage). The test was done by the same researcher; no independent review.

**Product gaps** (five, in `vertical-research/product-gaps.yaml`): meter complexity, cost and onboarding at scale, query context switching, proof, and the path from trial to sales. Each is a hypothesis; the changelog and documentation were not read.

## 8. Conditional build proposals and the evidence decision

Selection departs from rank order: problem 1 is a product and capital matter, problem 2 needs customer words and billing access, problem 4 needs customer permission. Builds follow problems 3 and 5, which match the posting. No claim of proven need.

**Build for problem 3: target account engine.** A working small system: take a public list of observability buyers, enrich with firmographic and technographic fields in Clay, score on fit and intent, map a buying committee, write to HubSpot objects through n8n or Make, and write a one page handoff rule as if agreed with revenue operations. Hard part: account matching, a score that is not company size, a handoff that revenue operations accepts. Data levels: real company data only if invited; public proxies (public lists, job postings as a technology signal); synthetic accounts, labelled, proving only that rules run. Tests kept apart: commercial needs company data; policy compares the score to a simple size rule on labelled data; technical replays the same inputs. Stop condition: the company says the engine exists and works. Learning needed: HubSpot custom objects and workflows, Clay, deduplication, Salesforce sync. Baselines are unknown.

**Build for problem 5: signal to owner router.** Website and engagement events for target accounts get account context and an owner within a minute and land in HubSpot and chat. Hard part: identity resolution from anonymous visits, alert fatigue, capacity aware assignment. Only synthetic events are possible without access. Stop if signals already route fast with context.

Assistant work is recorded separately from Rahul's; nothing here is Rahul's until he builds, changes and explains it. Share work before applying; the posting states no contact rule.

## 9. Content and channels

Sample: company newsroom, ten items dated 2024-08-27 to 2026-11-12 (about one item every two to three months, four in the first five months of 2026), and the first ten blog titles (no dates shown). Themes: agent launches, AWS partnership, one large customer, cost management, security explainers, a preview of AWS re:Invent 2026, a ranked roundup of language model observability tools, and a comparison against Datadog dated 2026-10-12.

Grade for this sample only: **mixed**, low to medium confidence. Specific on product and pricing, and topic fit with cost and agent buyers is apparent; the Datadog comparison makes unverified claims about a rival; no customer numbers beyond company claims. Traffic, leads and attribution are unknown. Not read: LinkedIn, X, YouTube, webinars, the video series, founder posts. Details in `content-analysis.yaml`.

## 10. Open questions and next actions

1. How many days a week in the Tel Aviv office, and is any remote or visa path possible for a candidate in India? (unknown)
2. What is the pay? (unknown)
3. Does Rahul meet "3 or more years" in any reading? The honest reading is no; decide if a shared build counts as the posting suggests.
4. Who does the hire report to, and who held this work before? (unknown)
5. Does a Salesforce and HubSpot sync already run? Which scoring exists?
6. Funding conflict: 99 million (about page) versus 115 to 143 million (aggregators). Resolve before any text mentions funding.
7. Open Crunchbase, G2 reviews, case studies and OrionIQ pages to firm problems 2 and 4 (next research round).
8. Read Logz.io and Datadog own pages to check the pricing comparison.

Next actions, all drafts for Rahul: decide on blockers one and two; if he proceeds, build the target account engine sample first (problem 3). No outreach has been made. Applications stay Rahul's to send.

## 11. Source map and research record

- Posting: https://jobs.lever.co/logz/55b2afb6-9b40-4e34-a2f7-f5821177e19b (read); apply page `/apply` (read); Lever board and posting data saved in `company-research/logzio/raw/`.
- Company pages read: logz.io, /pricing/, /about-us/, /newsroom/, /blog/ (list only), the 2026-02-18 trillion dollar customer release, the 2026-10-12 Datadog comparison.
- Rival pages read: Better Stack (updated 2026-03-16), Dash0 (2026-08-26).
- Search only (snippets): funding aggregators, G2 summary (171 reviews, 4.5 average, unverified), alternatives lists, chief executive and OrionIQ coverage, Reddit and Hacker News search (nothing found).
- Workspace: `Work/job-hunt/master_docs/new-relic.md` (first sixty lines).
- Not reached: G2, Capterra, Trustpilot, Glassdoor, LinkedIn, X, Reddit, Hacker News, case studies, careers beyond Lever, Gartner report, OrionIQ pages.
- Evidence files: `company.yaml`, `opportunity.yaml`, `posting-snapshot.md`, `content-analysis.yaml`, `problems-and-builds.yaml`, and under `vertical-research/`: `sources.yaml`, `claims.yaml`, `findings.yaml`, `competitors-long-list.yaml`, `product-gaps.yaml`, `adversarial-test.yaml`.
- Review: none independent. No study manifest or gate was run for this first pass.
