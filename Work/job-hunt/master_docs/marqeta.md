# Marqeta: master document

Written November 19, 2026 in the same eleven sections as the other company documents. First pass from one research session. Claims carry identifiers (mq-) in [the supporting records](../company-research/marqeta/). Evidence labels: **observed** (read on a page), **claimed** (company or third party statement), **inferred** (our reasoning), **unknown**.

Ranking rule for problems: size and impact on the company only. Difficulty and Rahul's experience never lower a problem or its build (decision 237).

Limits, stated first: first pass, no independent reviewer, study checker not run. Public filings were read at a light level: the annual report (business and risk factors, about two thirds) through a reader summary; the third quarter 2026 earnings release only as excerpts and a news summary. Not reached: apply form and applicant count, LinkedIn and X, Reddit and review sites, the earnings call, annual report financial statements and sales and marketing expense, the second part of the hiring board, hiring manager.

## 1. Verdict and top three problems

Marqeta, Inc. (marqeta.com, NASDAQ: MQ) sells card issuing and processing to companies that run card programs. It is hiring a GTM Engineer, remote in the United States, 108,200 to 135,200 dollars base in the National tier, plus bonus and public company equity (mq-c01 to mq-c04).

**Is the role open now: yes.** The hiring board lists it on November 19, 2026, published September 9 (observed). The apply page rendered only a title, so the form was not read.

**Verdict: research case, needs clarification.** Core title, pay inside the accepted band, a real public company with a real go-to-market shift. Two blockers: it asks for 4+ years in the field and a record of shipped AI workflows, and it is remote only in the United States with no stated route for other countries (India eligibility unknown). Neither rejects the role; both must be addressed in any application.

Top three problems (conditional, inferred from public sources):
1. One customer, Block, was 45 percent of 2025 revenue and new Cash App card issuance is reported to fall to almost nothing, with Q3 2026 revenue up only 8 percent (mq-c05, mq-c07, mq-c08).
2. The push toward enterprise, credit and Europe needs account-by-account selling into unpredictable deal cycles (mq-c11, mq-c12).
3. Stack-embedded rivals (Stripe, Adyen) and developer-first issuers win buyers on convenience, and Marqeta's price is not public (mq-c10).

## 2. Company at a glance

- Legal entity Marqeta, Inc., listed since 2021, 938 employees at end of 2025 (observed, mq-c09).
- Offer: issuing and processing core, credit services, accounts and money movement, risk and fraud, program management (observed, home page).
- Scale: about 383 billion dollars processed in 2025, net revenue 625 million, up 23 percent, GAAP net loss 14 million, adjusted EBITDA 110 million (earnings release excerpt).
- Q3 2026: net revenue 176 million (up 8 percent), gross profit up 7 percent, guidance cut to 11 to 12 percent revenue growth; GAAP profit inflated by a 107 million dollar non-cash tax benefit (third party summary of the 8-K).
- Named customers: Ramp, DoorDash, Block (home page and annual report).
- Identity verified from the company site, hiring board and SEC filings: yes.

## 3. What they are trying to achieve

- Diversify away from Block: new programs, portfolio migrations (fourth in 24 months per news summary), Square credit card on a new card network, Coinbase stablecoin card (claimed).
- Move into Fortune 500 enterprises through bundled offerings (management statements, claimed, mq-c12).
- Expand credit and Europe: credit issuing released October 2023; TransactPay acquired July 2025 (observed).

## 4. Customers and buying situations

- Buyers: companies launching or expanding card programs in expense management, commercial banking, supplier payments, credit, digital banking and consumer credit (observed).
- Buying trigger (inferred): a company wants to add a financial product to an existing customer base, or move an existing card portfolio.
- 75 percent of top customers expanded beyond their first program (company claim, 2025).
- One customer dominates revenue: Block 45 percent (observed). A small number of customers account for a large percentage of revenue (observed).
- How buyers choose and what they pay: unknown; pricing is quote-based per comparison guides (interested sources).

## 5. Market and competitors

Annual report names Fiserv, Fidelity National Information Services, Galileo, i2c, Visa DPS, Adyen and Stripe (observed). Comparison guides add Lithic, Highnote and white-label vendors (interested excerpts). Full list with sources: `competitors-long-list.yaml`. Product gaps are conditional, not tested: young credit product, one issuing bank carrying 64 to 76 percent of volume, rivals strong inside existing stacks (`product-gaps.yaml`).

### Strengths and weaknesses

Strengths (observed): scale in processing volume, public company transparency, 99.99 percent claimed uptime, named customers, adjusted EBITDA positive, profit on adjusted basis.
Weaknesses: customer concentration, slowing growth, a single issuing bank, limited credit experience, thin visible demand generation content (blog front page only).

## 6. The role and what the employer needs

Reads as a defined Clay-centred systems job in Marketing Operations: enrichment and waterfall sourcing, scoring, signal-triggered agents (funding, hiring, tech stack, Gong insights), ad platform orchestration (LinkedIn, Demandbase Ads, Reddit), account-based marketing against a target list, workflow health, documentation and version control, and evaluating AI tools. Tools: Clay, Apollo, Marketo, Salesforce, Demandbase, Gong, Chilipiper. Code bar: APIs, webhooks, basic JavaScript, Python or JSON. No portfolio asked. Team and manager unknown. Other open roles seen: Director, GTM Operations; Senior Director, Sales (partial board read).

### Evidence about fit and blockers

- Years: 4+ in the field asked; Rahul has none: blocker to disclose, not a rejection.
- Track record of shipped AI workflows: asked; must be shown through proof of work.
- Location: remote within the United States only; Rahul's eligibility unknown, to be asked of the recruiter, not assumed.
- Pay inside the band. Role age ten weeks. Competition unknown (applicant count not shown).
- Strong proof of work direction: public-data signal engine for payments buyers, labelled hypothetical.

## 7. Ranked problems and gaps

Ranked only by size and impact on the company. Difficulty and Rahul's experience never lower a rank or the build (decision 237). All are conditional risks inferred from public sources, not proven failures.

Full detail in company-research/marqeta/problems-and-builds.yaml. Ranked by size and impact only.

1. One customer, Block, was 45 percent of 2025 revenue and new Cash App card issuance is reported falling to almost nothing, so growth slowed to 8 percent in Q3 2026 and 2027 growth was not framed. New customer revenue must replace it. (size 5; impact 5; observed concentration, third party reported shift, inferred consequence)
2. The move to Fortune 500 enterprises, credit and Europe needs account-by-account selling into long deal cycles, while the company says new customer performance is hard to predict and it launched fewer programs than planned in 2024. (size 4; impact 4; claimed strategy, observed risk factor, inferred)
3. Rivals with a built-in distribution advantage (Stripe, Adyen) and developer-first issuers win buyers who are already in their stack, and Marqeta's price is not public. (size 3; impact 4; inferred from interested sources)
4. A large marketing technology stack (Clay, Apollo, Marketo, Salesforce, Demandbase, Gong, ad platforms) wired through one orchestration layer is fragile unless data quality and change control are managed; the posting itself lists documentation and version control as duties. (size 3; impact 3; observed in posting, inferred risk)
5. Public content on the blog front page is product and industry news with no visible demand generation topics, so inbound education for the new enterprise and credit audience may be thin. (size 2; impact 2; observed on 13 titles only; weak)

## 8. Conditional build proposals

Full ranked list in `problems-and-builds.yaml`. Highest: a hypothetical target account engine for card program buyers (signals, Clay scoring, seller routing), then an enterprise account map for one vertical, then a competitive stack signal monitor. All on public data and labelled hypothetical; none proves anything about Marqeta internals. The adversarial test weakened the claim that a go-to-market engineer moves deal flow in long enterprise cycles (`adversarial-test.yaml`).

(Original heading of this section: Problems and proposed builds.)

## 9. Content and channels

Blog front page: 13 posts, stablecoin cards, business credit, embedded finance, event coverage; no sales or marketing topics. Channels not read: LinkedIn, X, YouTube. Medium grade from titles only (`content-analysis.yaml`).

## 10. Open questions and next actions

Unknown: whether non-US candidates may apply, the hiring manager, existing Clay maturity, true size of the Cash App decline, sales and marketing spend, applicant count.
Next: read the third quarter 2026 filing and call, read LinkedIn and X, ask the recruiter about eligibility, then decide whether to draft an application. Nothing has been sent or drafted.

## 11. Source map and research record

Facts, claims and sources are kept in company-research/marqeta/ (company.yaml, opportunity.yaml, posting-snapshot.md, vertical-research/). No independent review and no research gate run yet; this is a first pass.

### Source links

Links come from the company's evidence folder (vertical-research/sources.yaml, opportunity.yaml, company.yaml). A link shows where a statement came from, not that the page was fully read; the read column says how.

- s-01  (first 100000 of 777597 characters, through a reader summary; saved summary in raw/ashby-board-extract.md): https://api.ashbyhq.com/posting-api/job-board/marqeta-inc
- s-02  (title only; page renders by script): https://jobs.ashbyhq.com/marqeta-inc/54266b1f-83c0-45d5-9e7e-088a969586c1
- s-03  (full page via reader summary; raw/marqeta-home-extract.md): https://www.marqeta.com/
- s-04  (characters 0 to 200000 of 294307 via reader summary; financial statements not read): https://www.sec.gov/Archives/edgar/data/1522540/000152254026000017/mq-20251231.htm
- s-05  (search excerpt and news summary only): https://www.sec.gov/Archives/edgar/data/0001522540/000152254026000076/mqearningsrelease-q3x2026.htm
- s-06  (full article via reader summary): https://finviz.com/news/415016/marqetas-profit-beat-comes-with-a-trimmed-revenue-guide-and-a-cash-app-warning-for-2027
- s-07  (front page via reader summary, dates not shown): https://www.marqeta.com/blog
- s-08  (full page via reader summary): https://www.marqeta.com/company/salaryzones
- s-09  (search summary only): https://www.barchart.com/story/news/1731183/mq-q1-deep-dive-platform-expansion-and-product-diversification-shape-outlook
- s-10  (search excerpts only): https://dashdevs.com/blog/marqeta-card-issuing-and-its-top-10-alternatives-for-modern-payment-solutions-1/ and other comparison guides
