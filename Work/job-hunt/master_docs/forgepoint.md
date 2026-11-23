# Forgepoint: master document

Written 2026-11-19, first pass. Evidence labels: **observed** (read on a page or interface), **claimed** (company or interested third party), **inferred** (our reasoning), **unknown**. Claim identifiers (fp-) and source identifiers (s-) point to [the supporting records](../company-research/forgepoint/). Problems are ranked only by size and impact on the company (decision 237).

Limits first: no independent reviewer checked this; the study checker and research gate were not run. The apply form was not opened (the page rendered the title only). Rival pages, reviews, LinkedIn, X and 11 of 28 blog posts were not reached; rival facts are search excerpts. Section 11 lists what is missing.

## 1. Verdict and top three problems

Forgepoint (forgepoint.ai) is a New York startup that sells artificial intelligence workers to manufacturers' back offices. Its first product, Frank, is an "AI Inside Sales Rep" that handles request for quote to purchase order for metal shops, foundries, molders and similar plants. It is not Forgepoint Capital, the cybersecurity investor (fp-c10). It raised a 9.8 million dollar seed on 2026-10-14 led by Primary Venture Partners and a16z speedrun, and says it reached seven-figure annual recurring revenue within six months of launch (claimed, fp-c04, fp-c05).

The GTM Engineer role is live (Ashby, published 2026-09-11, observed 2026-11-19), onsite five days a week in New York City, 160K to 200K base plus 45K to 100K a year equity (observed). It is a builder role: outbound and enrichment systems, customer relationship management data, internal artificial intelligence tools.

**Verdict: research case, strong role match, needs clarification.** Core title, pay above the accepted range (160K to 200K against a 150K top; above the band is not a rejection), scope is exactly outbound plus data plus artificial intelligence tooling. Costs: five days in person in New York City, India eligibility and sponsorship unknown, and a real technical bar (scripting, interfaces, production ownership) against Rahul's basic, mostly assisted coding. Location alone does not reject. No application drafted; Rahul sends anything.

**Largest conditional stakes, ranked by size and impact (conditional, not proven):**
1. **Crowded, funded quoting field and bundling by enterprise resource planning vendors.** Size 5, impact 5; inferred (Paperless Parts, Uptool and others, section 5).
2. **Founder-led sales across fragmented verticals with no visible outbound system.** Size 5, impact 4; inferred from the posting and 11 open roles.
3. **Thin public proof.** Size 4, impact 4; one named customer quote, company-only metrics that disagree (91 percent versus over 55 percent faster).

## 2. Company at a glance

| Item | What is known | Label and source |
| --- | --- | --- |
| What it is | Artificial intelligence quoting and sales coordination for manufacturers; Frank qualifies, quotes, closes and tracks | claimed, fp-01 |
| Vertical | Manufacturing back office software (metal service centers, foundries, injection molding, fabrication, stamping, machining, forging) | observed, fp-09 |
| Founders | Jack Strauss (chief executive; Northrop Grumman, Bain, Xwing go-to-market) and Alex Pareto (chief technology officer; Meta, Brex Spend Management) | claimed, fp-04 |
| Funding | 9.8 million dollar seed, 2026-10-14; Primary Venture Partners and a16z speedrun; angels tied to OpenAI, Brex, Vercel, SoFi. One outlet headline says 98 million (typo) | claimed, fp-02 |
| Traction | Seven-figure annual recurring revenue in six months; hundreds of weekly users | claimed, fp-03 |
| Metrics | Throughput up 30 percent, time to quote down over 55 percent (article); 91 percent faster, 40+ hours saved per rep a month (homepage) | claimed, conflict, fp-c06, fp-c07 |
| Customers | Nine logos including SIP Manufacturing, Excal, Gamma Foundries | claimed, fp-05 |
| Integrations | Epicor, NetSuite, SAP, Sage, Infor, Syspro, Acumatica, Synchro plus 50 more; live in under 30 days | claimed, fp-06 |
| Compliance | SOC 2 Type II | claimed, fp-c08 |
| Pricing | Not published; demo request only | observed, fp-07 |
| Team | Size not disclosed; 11 open roles, all New York City onsite | observed, fp-08 |
| Reviews | None found | unknown |

## 3. What they are trying to achieve

- **Become the artificial intelligence layer for manufacturing back offices, starting with quoting.** Posting: workers for "quoting, purchasing, invoicing, and sales coordination"; the press says expansion into other back-office functions (claimed).
- **Ride reshoring and tariff demand.** Their posts argue demand is coming and back offices cannot quote it fast enough (observed, content-analysis.yaml).
- **Scale go-to-market now.** Account Executive, Strategic Partnerships Manager, Brand and Content Manager, Founding Recruiter, Solutions Engineer and this role are open together (observed). Why a GTM Engineer now (inferred): the chief executive has run founder-led sales and the first systems layer is missing.

## 4. Customers and buying situations

Buyers are estimators, sales coordinators, owners and finance leaders at small and mid-sized United States manufacturers (inferred from post topics such as "Hiring an estimator in 2025" and "The CFO's case for faster quoting"). A purchase starts with a demo request (15 minutes), integration with the shop's enterprise resource planning system, and a go-live under 30 days (claimed). Human approval of every quote is part of the pitch ("sends to humans for approval").

First-hand voice is one quote from SIP Manufacturing's founder: he approves a drafted quote in about two minutes (claimed, company published). No independent reviews were found; customer feelings are not guessed. The company itself writes that prospects ask a trust question first ("The same question every prospect asks us").

## 5. Market and competitors

Market in one line: manufacturers still quote by spreadsheet, email and phone, and several funded artificial intelligence entrants plus established quoting platforms are going after it (inferred).

| Alternative | Offer | Edge or limit | Label |
| --- | --- | --- | --- |
| Paperless Parts | Quoting platform with Wingman assistant and Requirements Review | Established, reads prints and models | excerpt, s-10 |
| Uptool | Quoting for machine and fabrication shops, 6 million dollar seed February 2026 | Same stage, narrower | excerpt, s-09 |
| AMFG | Quoting for precision machining and additive manufacturing | Comparison page by AMFG | excerpt, s-11 |
| Cableteque, 3D Spark, Emanate | Adjacent verticals or earlier stage | Little detail | excerpt |
| Enterprise resource planning vendors | Quoting modules and artificial intelligence inside systems the customer owns | Bundling risk; Forgepoint integrates with them | inferred |
| Estimators and in-house staff | Hired people | The incumbent alternative | observed (their posts) |

Ten entries in `competitors-long-list.yaml`; none read in full and none confirmed as a stage peer. Blind spots: no head to head win or loss data, no reviews, no customer counts. Product gaps (public pages, hypotheses only): no public pricing, two different speed figures, thin proof, heavy integration load (`product-gaps.yaml`).

## 6. The role and what the employer needs

GTM Engineer, GTM department, full time, New York City onsite five days a week. Apply: https://jobs.ashbyhq.com/forgepoint/db69c972-8872-4943-8dc6-960e10a7e603 (form not read). Duties: outbound from sourcing and enrichment to outreach, routing and follow-up; customer relationship management and data plumbing with deduplication and pipeline reporting; turn founder sales workflows into systems; build artificial intelligence tools and agents; experiments and conversion measurement; own production reliability (observed, `posting-snapshot.md`). Bonus: Clay, Apollo, enrichment providers, TypeScript, NodeJS, PostgreSQL.

What the employer needs (inferred): a technical builder who turns founder-led sales into repeatable systems, with room to experiment and own what ships. No years of experience stated; no contact rule, deadline, interview stages or sponsorship statement on the page.

| Requirement | What exists | Status |
| --- | --- | --- |
| Script, call interfaces, wire tools into production | Basic coding, mostly assisted (Rahul's answer) | gap |
| Fluent with large language model tooling | Daily use in this workspace | partial, not measured |
| Clay, Apollo, enrichment, customer relationship management | Not recorded | unknown |
| Five days a week in New York City | Not recorded | unknown |
| Work authorization or visa | Not stated by the posting | unknown |

## 7. What is working and what is risky

Working (claimed): seed funding led by a venture firm together with an accelerator, founders with manufacturing and go-to-market backgrounds, reshoring demand narrative, 11 open roles. Risks (conditional): rival crowding, thin proof, implementation load, content bursts. Nothing here is a proven failure.

## 8. Content and public voice

Seventeen of 28 posts visible, 2025-01-10 to 2026-04-02: pain-led education (quote speed, tariffs, reshoring, estimator hiring, human-in-the-loop). Seven posts landed on 2026-04-01 and 2026-04-02 and none are visible after, so it looks like batch publishing (observed and inferred). A Brand and Content Manager role is open. LinkedIn and X were not reached. Detail: `content-analysis.yaml`.

## 9. Problems and build ideas, ranked by size and impact

1. Crowded field and bundling (size 5, impact 5). Build: rival and category watch feeding battlecards.
2. No visible outbound system across fragmented verticals (size 5, impact 4). Build: outbound system by vertical from public data, enrichment, fit scoring, routing, reporting, demonstrated on a hypothetical public list.
3. Thin proof (size 4, impact 4). Build: proof library workflow with a consistent metric definition.
4. Heavy implementation (size 3, impact 4). Build: integration readiness qualifier.
5. Content bursts with no attribution (size 3, impact 3). Build: content to demo tracking.

Any demonstration uses public or synthetic data and is labelled hypothetical; it claims nothing about Forgepoint's systems or results. Detail: `problems-and-builds.yaml`.

## 10. Uncertainties and conflicts

- Funding: 9.8 million versus 98 million (one headline typo, resolved by body text).
- Speed claims: 91 percent faster (homepage) versus over 55 percent (article); basis unstated.
- Posting age: published 2026-09-11, before the funding news; its angel list (Brex, Xwing, Betterment) differs from the press list (OpenAI, Brex, Vercel, SoFi), so the text was not refreshed.
- Annual recurring revenue figure not disclosed; headcount unknown; the 78 percent first-responder statistic unsourced.
- India eligibility, sponsorship, interview stages and application questions: unknown.
- Adversarial test results: `vertical-research/adversarial-test.yaml`; several conclusions held only with caveats.

## 11. Evidence limits and next steps

Not reached: the application form (script rendered), forgepoint.ai/about (404), 11 blog posts, LinkedIn and X, SIP Manufacturing case study, security page, independent reviews, rival pages in full, Forgepoint Capital (not researched). Next steps: open the form in a browser; read the case study and security page; review company LinkedIn and X; test Rahul's technical level against the TypeScript and interface scope; decide on a proof of work from section 9. Nothing drafted; applications stay Rahul's.

### Fact check notes (2026-11-19)

First pass review against saved evidence. Items not fixed in place:

- Evidence file opportunity.yaml sets inside_accepted_band to yes; pay is above the band.

### Source links

Links come from the company's evidence folder (vertical-research/sources.yaml, opportunity.yaml, company.yaml). A link shows where a statement came from, not that the page was fully read; the read column says how.

- s-01  (full response saved to ../raw/ashby-board.json): https://api.ashbyhq.com/posting-api/job-board/forgepoint?includeCompensation=true
- s-02  (page fetch returned title only (script rendered)): https://jobs.ashbyhq.com/forgepoint/db69c972-8872-4943-8dc6-960e10a7e603
- s-03  (full page via fetch tool summary): https://forgepoint.ai
- s-04  (17 of 28 posts (load more not expanded)): https://forgepoint.ai/insights
- s-05  (full; roles load from Ashby): https://forgepoint.ai/careers
- s-06  (full via fetch tool summary; contributed article, so company authored): https://thenextweb.com/news/forgepoint-9-8m-seed-ai-quoting-manufacturers-frank
- s-07  (search excerpt only): https://aimagazine.com/globenewswire/3380766
- s-08  (search excerpt only; headline says 98 million, body and other sources say 9.8 million): https://hackernoon.com/forgepoint-raises-$98m-from-primary-and-a16z-speedrun-to-give-factories-an-ai-sales-team
- s-09  (search excerpt only): https://pulse2.com/uptool-6-million-seed-funding-closed-for-helping-u-s-shops-quote-10x-faster/amp/
- s-10  (search excerpt only): https://www.paperlessparts.com/demos/llms-vs-manufacturing-aware-ai/
- s-11  (search excerpt only): https://www.amfg.ai/amfg-vs-paperlessparts
- s-12  (title only in search results, not opened): https://www.designnews.com/artificial-intelligence/ai-tools-for-engineers-frank
- s-13  (HTTP 404): https://forgepoint.ai/about
- from opportunity.yaml: https://jobs.ashbyhq.com/forgepoint/db69c972-8872-4943-8dc6-960e10a7e603/application
