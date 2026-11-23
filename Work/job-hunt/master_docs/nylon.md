# Nylon: master document

Written November 19, 2026 in the same eleven sections as the other company documents. Facts come from one research session on November 19, 2026 (hiring board data, company home page, pricing, careers, rebrand notice, blog index, company newsroom item and two trade press articles, all read as page summaries; rival information from search excerpts). Every point is traceable in [the supporting records](../company-research/nylon/) (claims.yaml uses identifiers ny-01 to ny-16). Evidence labels: **observed** (read on a page), **claimed** (a company or third party statement), **inferred** (our reasoning), **unknown**.

Ranking rule for problems: size and impact on the company only. Difficulty and Rahul's experience never lower a problem or its build (decision 237).

Limits of this study, stated first: first pass, no independent reviewer; the study checker and research gate were not run. Not reached: the application form (the page renders by script; only the title came back), LinkedIn and X pages of the company, chief executive and Head of Go-to-Market, Reddit, independent customer reviews (search found none), the benchmark report, the accreditation questionnaire (binary file not decoded), rival pricing pages, employee reviews.

## 1. Verdict and top three problems

Nylon (usenylon.com, formerly Law Cyborg, legal entity Cyborg Limited) sells AI research tools to tax and legal professionals: accountants, solicitors, barristers and tax consultants. Vertical: legal technology and accounting technology. It is based in Auckland, claims more than 2,000 firms in New Zealand, Australia and the United Kingdom, and is raising a 20 million seed round to expand into the United Kingdom and United States (claimed, ny-03, ny-05). It is hiring a GTM Engineer to own its prospect data, enrichment and CRM, in Auckland, onsite, pay not stated.

**Is the role open now: yes.** The board lists it on November 19, 2026, published September 2 (observed, ny-11). The apply form was not seen. A second GTM Engineer posting in Brighton, United Kingdom is also listed.
**Is it onsite or remote: onsite, Auckland.** Board type OnSite; the careers page says in-office. No remote or hybrid wording (observed).

**Verdict: research case, needs clarification.** The title is a core GTM Engineer match and the stack (Clay, n8n, Attio, Metabase, webhooks, Python or JavaScript) is concrete and demonstrable. The posting explicitly invites a note and links to built work, so a proof of work counts. Blockers to resolve: 3 to 5 years asked, which Rahul does not have; the right to work in New Zealand is required and sponsorship is not mentioned; pay is not stated; India eligibility unknown. Location alone does not reject it (decision 207). Applications stay deferred (decision 221). No outreach was drafted.

**Largest conditional stakes, ranked by size and impact (conditional risks, not proven failures):**
1. **Outbound data and consent across three markets with a tiny team.** Size 5, impact 5; observed and inferred.
2. **Incumbent publishers and funded legal AI entering the same markets.** Size 5, impact 4; claimed.
3. **Trust is the product but accuracy proof is self-run.** Size 4, impact 5; claimed and inferred.

## 2. Company at a glance

| Item | What is known | Label and source |
| --- | --- | --- |
| What it is | AI tax and law research with citations and a confidence score, agent, connector into Claude, ChatGPT and Gemini, document review, meeting notetaker | claimed, ny-02, ny-12 |
| Identity | Renamed Law Cyborg; same team and login; entity Cyborg Limited | observed, ny-01 |
| Scale | 2,000+ firms (home page); 1,800 paying customers (August) | claimed, ny-03 |
| Customers named | UHY, William Buck, RSM; two of the Big Four | claimed, ny-10 |
| Team | 22 in New Zealand, 5 in the United Kingdom (August); eight roles listed now | claimed, ny-04 |
| Founder | Andrew Wierda, former tax lawyer at EY Law | claimed, ny-s10 |
| Funding | 2.5 million raised (currency not stated): angels and Blackbird; 20 million seed round opened | claimed, ny-05 |
| Pricing | New Zealand dollars per user per month: Starter 39, Adviser 99, Elite 199, Enterprise custom; new plans announced as coming | observed, ny-07, ny-08 |
| Security | SOC 2 Type 2, ISO 27001 and 42001 (claimed), institute accreditation for the United Kingdom | claimed, ny-09 |
| Offices | Auckland; Brighton and London roles | observed, ny-11 |

## 3. What they are trying to achieve

- **Expand to the United Kingdom and the United States.** The 20 million seed round targets UK expansion and United States product work, which the company calls its biggest opportunity (claimed, ny-05).
- **Widen the product from tax to law.** Now covers all areas of New Zealand and Australian law, adds employment law, an agent and a connector (claimed).
- **Win on trust.** Accreditation, SOC 2 Type 2, a benchmark and a "most accurate research AI" claim (claimed).
- **Why a GTM Engineer now (inferred, ny-16):** new markets need lists, enrichment, consent handling and a clean CRM before more sales development representatives are useful; two postings in two countries fit this.

## 4. Customers and buying situations

**Segments:** accounting firms, law firms and tax consultancies in New Zealand, Australia and the United Kingdom; large networks (mid-tier and Big Four) down to small specialist practices (claimed).

**How a purchase happens (observed, inferred):** a practitioner books a demo through Calendly or starts on a per-seat plan (Starter 39 a month); a professional body offers one month free (claimed, search result). Larger firms buy Enterprise with single sign-on and custom data terms. Who approves at large firms is unknown.

**What customers say first hand:** one vendor-selected quote on the home page; no independent review found. Not filled from imagination.

**What keeps customers (inferred):** citations, engagement management and document integrations; switching cost not measured.

## 5. Market and competitors

**Market in one line:** research publishers (Thomson Reuters, LexisNexis) are adding generative AI to their content, funded legal AI (Harvey) sells to the biggest firms, and general AI tools are cheap (inferred).

Twelve entries are in `competitors-long-list.yaml`; all from excerpts or general knowledge.

| Alternative | Position | Edge or limit |
| --- | --- | --- |
| Thomson Reuters (Westlaw Advantage, CoCounsel, ONESOURCE+) | Incumbent publisher, AI launched in Australia, New Zealand planned | Owns content and subscriptions |
| LexisNexis (Lexis+ AI, Lexis+ New Zealand) | Incumbent publisher | Existing contracts |
| Harvey | Funded legal AI, tax models built with PwC | Large firm reach |
| Blue J, CoCounsel Tax | Tax research AI | Mostly North America |
| ChatGPT and Claude | Cheap general tools; Nylon also connects into them | Accuracy claim is Nylon's own benchmark |
| Wolters Kluwer CCH, Bloomberg Tax | Incumbents (general knowledge, unchecked) | Installed base |

### Strengths and weaknesses

**Strengths (claimed unless noted):** specialised in tax and law of three jurisdictions; accreditation and certificates; named mid-tier customers; per-seat pricing with a low entry price; recent funding round and Blackbird backing; modern, concrete GTM stack (observed).

**Weaknesses and gaps (hypotheses, `product-gaps.yaml`):** small go-to-market team; self-run accuracy proof; incumbents arriving; pricing in transition; public content paused after October 8.

## 6. The role and what the employer needs

Source: [Ashby apply page](https://jobs.ashbyhq.com/nylon/680fc0f6-d81b-4f39-b62e-117583def599), full text in `posting-snapshot.md`.
- Owns the data layer: prospect lists in NZ, AU and UK, waterfall enrichment with Clay or Apollo, consent and data quality, the Attio CRM design and hygiene, integrations with JustCall, Calendly, Stripe, Metabase and Meta Ads, SQL reporting. Reports to the Head of Go-to-Market.
- Asks for 3 to 5 years in revenue operations, sales operations, growth engineering or data; Clay experience; Python or JavaScript; SQL; practical LLM use; right to work in New Zealand.
- Process: CV plus a short note about one data or automation problem solved for a sales team, links to anything built welcome. Interview steps not stated.
- Pay: not stated. Tagged unknown, not rejected.

### Evidence about fit and blockers

- **Experience:** 3 to 5 years asked; Rahul has none in the field (gap). The posting values built links, which can partly offset.
- **Technical:** Clay, webhooks and n8n and a scripting language are required; SQL and CRM data modelling are named. Close to what a public build can show.
- **Location and authorization:** onsite Auckland; right to work in New Zealand required; sponsorship unknown; India eligibility unknown. Location does not reject.
- **Pay:** unknown.
- **Company attractiveness:** not assessed; no employee reviews reached.

## 7. Ranked problems and gaps

Ranked only by size and impact on the company. Difficulty and Rahul's experience never lower a rank or the build (decision 237). All are conditional risks, not proven failures.

Full detail in company-research/nylon/problems-and-builds.yaml. Ranked by size and impact only.

1. Three-market and soon four-market outbound with a very small go-to-market team: lists, enrichment, consent rules across the Privacy Act, Australian Privacy Principles and UK GDPR, and a CRM that must be trusted by reps in several countries. (size 5; impact 5; observed (posting asks for it) and inferred)
2. Incumbents (Thomson Reuters, LexisNexis, Harvey, Blue J) are launching AI research in the same markets and have the content and the contracts. (size 5; impact 4; claimed, search excerpts)
3. Trust is the product but accuracy claims rely on a self-run benchmark; a single public error would be costly. (size 4; impact 5; claimed, inferred)
4. Pricing is changing and deep research credits add a usage layer to a per-seat model, so upgrade timing from Starter to Adviser is hard to see. (size 3; impact 4; observed)
5. Public content stopped after October 8 and does not reach buyers searching for outbound tools or practice questions. (size 3; impact 3; observed)

## 8. Conditional build proposals

Ranked by size and impact only (`problems-and-builds.yaml`).

| Rank | Problem | Size and impact | Proposed build |
| --- | --- | --- | --- |
| 1 | Three-market outbound with a tiny team and three privacy regimes | 5 and 5 | Public-data pipeline: register to enriched, consent-flagged, deduplicated list into a CRM |
| 2 | Incumbents entering the same markets | 5 and 4 | Rival tracker for sellers with sources |
| 3 | Trust claims rely on a self-run benchmark | 4 and 5 | Customer proof library design |
| 4 | Pricing in transition, credits added | 3 and 4 | Usage to upgrade signal feed (design) |
| 5 | Content paused since October 8 | 3 and 3 | Search question content calendar |

Adversarial test (`adversarial-test.yaml`): identity and onsite findings hold; role-open holds with the form unseen; funding and the work authorization gate stay unresolved; the accuracy lead is treated as a claim.

(Original heading of this section: Problems and proposed builds.)

## 9. Content and channels

Details in `content-analysis.yaml`. The blog has five posts between July 12 and October 8 on trust (benchmark, certificates, accreditation), product and regulation, none since. Company and founder posts on LinkedIn and X were not reached. Rahul can write about building a consent-aware outbound list for professional firms from public registers, as a method on public data, not claims about Nylon internals.

## 10. Open questions and next actions

**Unknown or conflicting:** apply form fields and any authorization question; pay; sponsorship; whether the round has closed; headcount now; the Head of Go-to-Market's name; customer count differs by source (1,500, 1,800, 2,000+).

**Next steps (drafts only, nothing sent):**
1. Open the apply form in a browser to read fields.
2. Decide with Rahul whether a New Zealand onsite role is worth pursuing given the work authorization question and the years asked.
3. Read company and Head of Go-to-Market posts on LinkedIn and X.
4. If pursued, build the public-data outbound pipeline (rank 1) as the take-home preview and draft the requested note.

## 11. Source map and research record

Facts, claims and sources are kept in company-research/nylon/ (company.yaml, opportunity.yaml, posting-snapshot.md, vertical-research/). No independent review and no research gate run yet; this is a first pass.

### Fact check notes (2026-11-19)

First pass review against saved evidence. Items not fixed in place:

- Single sign-on and custom data terms for Enterprise are not in the saved evidence, which says only Enterprise custom.

### Source links

Links come from the company's evidence folder (vertical-research/sources.yaml, opportunity.yaml, company.yaml). A link shows where a statement came from, not that the page was fully read; the read column says how.

- ny-s01 Apply page (2026-11-19): https://jobs.ashbyhq.com/nylon/680fc0f6-d81b-4f39-b62e-117583def599
- ny-s02 Hiring board data, 8 listed roles (2026-11-19): https://api.ashbyhq.com/posting-api/job-board/nylon?includeCompensation=true
- ny-s03 Company home page (2026-11-19): https://www.usenylon.com/
- ny-s04 Rebrand notice, published November 12, 2026 (2026-11-19): https://www.usenylon.com/rebrand?from=lawcyborg
- ny-s05 Pricing page (2026-11-19): https://www.usenylon.com/pricing
- ny-s06 Careers page (2026-11-19): https://www.usenylon.com/careers
- ny-s07 Blog index (2026-11-19): https://www.usenylon.com/blog
- ny-s08 Company newsroom item on funding, byline date August 6, 2026 (2026-11-19): https://www.usenylon.com/newsroom/tax-law-ai-start-up-nylon-raises-millions-from-industry-veterans-targets-20m-for-uk-and-us-push
- ny-s09 Trade press on the 20 million seed round, August 6, 2026 (2026-11-19): https://itbrief.co.uk/story/nylon-opens-20m-seed-round-after-law-cyborg-rebrand
- ny-s10 Founder profile and benchmark claim, October 30, 2026 (2026-11-19): https://www.accountantsdaily.com.au/technology/23049-how-a-former-tax-lawyer-is-taking-on-accounting-s-global-giants
- ny-s11 Institute accreditation questionnaire, May 2026 (2026-11-19): https://www.icaew.com/-/media/corporate/files/members/offers-and-discounts/accreditation-reports/icaew-questionnaire-nylon-may-2026.ashx
