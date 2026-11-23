# Genius AI: master document

Written November 19, 2026 in the same eleven sections as the other company documents. Facts come from one research session on November 19, 2026: the hiring board data (whole), the glossgenius.com careers, about and pricing pages (first parts), the unrelated geniusai.com homepage, and three funding articles read through a page reader (summaries). Reviews, rivals, older job listings and directories are search excerpts only. Every point carries a claim identifier (gg-) or a link, so it can be checked in [the supporting records](../company-research/genius-ai/). Evidence labels: **observed** (read on a page), **claimed** (a company or third party statement), **inferred** (our reasoning), **unknown**.

Ranking rule for problems: size and impact on the company only. Difficulty and Rahul's experience never lower a problem or its build (decision 237).

Limits, stated first: first pass, no independent reviewer. Not reached: the application form and applicant count, LinkedIn and X, Reddit, full review pages, employee reviews, Crunchbase, raw press pages (see section 11).

## 1. Verdict and top three problems

**Which company: Genius AI is the July 2026 rebrand of GlossGenius, a New York software company for appointment based service businesses (beauty, wellness, med spas, health adjacent, fitness).** It is not geniusai.com, which is an unrelated one person IT and drone video service in the Bay Area (observed, gg-c02).

**Is the role open now: yes.** Listed on the company's hiring board on 2026-11-19, published 2026-11-16 (observed, gg-c01). The application form was not opened.
**Where: hybrid in New York City, not remote.** In person, commutable to New York headquarters, in office three to four days, Tuesdays and Thursdays required (observed, gg-c03). The board's remote flag contradicts the text and is not trusted. Location does not reject the role; it is a relocation and work authorization question. India eligibility: unknown (gg-c18).
**Pay:** 150,000 to 170,000 US dollars, no equity stated (observed, gg-c04).

**Verdict: a real, well paid, high bar opening at a large company; keep as a study and proof of work target, not a near term application.** The posting asks for four plus years of hands on ownership of outreach systems, shipped unattended pipelines, and says "if your toolkit is Clay templates and good prompts, it won't be a fit" (observed). Rahul has no field history, so present fit is low (inferred). The role is also the most buildable of the ones in this batch, because its core ask (a data layer with enrichment, scoring and suppression, built in code) can be shown in a public repo.

Top three problems (size and impact, section 7):
1. A shared prospect data layer that stays clean across expanding verticals, with suppression, so operators do not mail customers or each other's lists.
2. Deliverability and complaint risk when mailing independent owners at volume on shared sending infrastructure.
3. Support access and payment hold complaints that may weaken trust in a payments product (low confidence, one anecdote).

## 2. Company at a glance

| Point | What | Label |
| --- | --- | --- |
| What it sells | Booking, payments and point of sale, marketing, client management, payroll, plus AI agents (Growth Analyst, Marketer, Reception) and records for med spas | observed (gg-c11) |
| Customers | Independent beauty and wellness owners, expanding to med spas, physical therapy, fitness | observed, claimed (gg-c10) |
| Scale | About 125,000 businesses (pages say 120,000 to 130,000+) | claimed (gg-c07) |
| Revenue | Nearing 200 million dollars annual run rate | claimed, unaudited (gg-c06) |
| Funding | 44 million Series D at 1.15 billion, Lux Capital lead, July 2026; total raised over 120 or 125 million | claimed (gg-c05) |
| People | 300 (careers page) or 400 (Fortune) | conflict (gg-c08) |
| Founders | Danielle and Leah Cohen-Shohet, twins; Danielle is the chief executive | claimed |
| Founded | 2015, 2016 or 2017 depending on source | conflict (gg-c16) |
| Pricing | 28, 56 and 168 dollars a month on monthly billing; card rate 2.4 percent plus 15 cents | observed (gg-c20) |

How it makes money (inferred from the pricing page): software plans plus a margin on payments, hardware, instant payouts, financing and payroll. The share from payments is not published.

## 3. What they are trying to achieve

- Move from beauty booking software to "the autonomous operating system for service businesses" that runs admin work, fills calendars and retains clients with agents (observed on the careers page, gg-c10).
- Expand into health adjacent verticals starting with med spas, physical therapy and fitness, with a HIPAA compliant product; the company sizes the market at about 8 million US businesses and 2 trillion dollars (claimed, gg-c19; its own about page says 2.5 million, so the number is loose).
- Grow outbound to independent owners: the posting says "outbound is how we reach many of the independent service business owners we're built for" and judges success by signups and activations (observed, gg-c13).
- Rebrand to Genius AI with GlossGenius kept as a product (claimed).

## 4. Customers and buying situations

- **Solo operators and independents** (stylists, lash and nail artists, booth renters): sign up self-serve, free trial, free data transfer from the old tool. Likely switch when a booking tool is clumsy or fees bite (inferred from pricing and the free data transfer offer).
- **Teams of two or more and multi-location owners**: reached with a demo ("Demo for teams, staff of 2 plus", observed on the home page).
- **Med spas and practices**: need records and compliance; higher plans at 168 and 298 dollars (observed).
- **Buying triggers** (inferred): new business opening, no-show losses, a payment tool that holds funds, missed calls.
- Who decides: the owner. Money matters most; the purchase is one person and quick.

## 5. Market and competitors

Long list in [competitors-long-list.yaml](../company-research/genius-ai/vertical-research/competitors-long-list.yaml). All entries are search excerpts or vendor blogs; prices conflict.

- **Booking and payments:** Vagaro (cheap, direct), Square Appointments (free tier, strong with solos), Fresha (per seat, marketplace), Booksy, Boulevard (upmarket), Mangomint, Mindbody (fitness incumbent), Zenoti (multi-location, publishes "alternatives" pages), Pabau (medspa).
- **AI receptionist:** Goodcall, Rosie, Slang.ai, Smith.ai, Reception.ai (an ElevenLabs product that shares the name of Genius AI's Reception).
- **AI run practices:** Corner Health (25 million raised, named by Fortune).
- **Substitutes:** paper, social messages, Google booking links, human receptionists.
- Who wins and why (inferred): GlossGenius competes on brand and design with beauty owners and on a bundle; Vagaro and Square win on price and free tiers.

## 6. The role and what the employer needs

Observed in the posting (full text in posting-snapshot.md):
- Builds "the outreach infrastructure the whole ABM team runs on": data layer (sourcing, enrichment, scoring, suppression), sequencing and orchestration "without engineering help", on Clay, Smartlead and internal tools, with custom code.
- Owns the solo-operator motion end to end to prove the systems work; ships new segments weekly; reports in SQL.
- Reports to the Director, Growth Operations. Partners with analytics and engineering.
- Asks: 4 plus years; shipped scrapers or enrichment or sequencing in Python or JavaScript that ran unattended; SQL (joins, dedup); version control; deliverability, send sizing, suppression, negative reply control; "why you built rather than bought".

What the employer needs (inferred): a person who can make outbound self-running and safe at a scale where one operator's mistake affects the shared sending reputation. The company is hiring many engineers and managers (17 open roles), so it is in a growth phase.

Honest fit for Rahul (inferred): meets none of the years bar yet; the proof ask is buildable. No application priority assigned here.

## 7. Ranked problems and gaps

Full records: [problems-and-builds.yaml](../company-research/genius-ai/problems-and-builds.yaml) and [product-gaps.yaml](../company-research/genius-ai/vertical-research/product-gaps.yaml). Ranked by size and impact only.

1. **Prospect data layer across expanding verticals** (size 5, impact 5, inferred from the posting). Without shared enrichment, scoring and suppression, operators mail customers and duplicate lists. Evidence that would settle it: the current list sources and suppression rules.
2. **Deliverability and complaint risk at volume** (size 4, impact 5, inferred). Independent owners often use consumer mailboxes; a bad campaign harms shared infrastructure.
3. **Support access and payment hold complaints** (size 4, impact 4, claimed by reviewers, one anecdote of about 11,000 dollars frozen, January 2026). Ratings are about 4.8 from about 350 reviews, so this is a minority view.
4. **Message to signup attribution** (size 4, impact 4, inferred): the posting asks to "trace a message to the conversion it drove".
5. **Rebrand search confusion** (size 3, impact 3, observed): geniusai.com, Reception.ai and GlossGenius compete for the same searches.
6. **Health adjacent expansion needs compliant, separate lists and claims** (size 3, impact 4, claimed and inferred).
7. **Impact counters differ across pages** (size 2, impact 3, observed): 106 million versus 112 million hours; 300 versus 400 people.

Adversarial test: [adversarial-test.yaml](../company-research/genius-ai/vertical-research/adversarial-test.yaml). Outcome: identity, open status and hybrid workplace hold with stated caveats; scale holds only as claimed; the support complaint problem was weakened to a hypothesis. No independent review.

## 8. Build proposals with Rahul fit and learning gaps

All conditional; each needs a public or synthetic data version because Rahul has no access to company systems. Any demonstration is hypothetical, on synthetic or public data, and does not prove anything about this company.

- **Problem 1: prospect pipeline in code.** Python and SQL: ingest public business listings for one niche, enrich, dedupe, score by fit, suppress a synthetic customer list, export a sender file. Tests, version control, a written "why built, not bought" note. Learning gaps: Clay and Smartlead mechanics, large table SQL dedup, scraping limits. Fit: high; it answers the posting's proof ask directly. This is the recommended first build.
- **Problem 2: sending health monitor** on a synthetic event log with pause and kill rules. Learning gaps: deliverability practice, real sender logs. Fit: medium.
- **Problem 4: message to signup attribution join** in SQL with a weekly report. Fit: high for the SQL ask.
- **Problems 3, 5, 6, 7:** small public monitors and registers, design level only; none justified as a first build.

## 9. Content and channels

Detail: [content-analysis.yaml](../company-research/genius-ai/content-analysis.yaml). Only the company site was read.
- Strong long running search blog aimed at independent owners, plus alternatives pages on both sides (observed, inferred purpose).
- Careers page shows named employee builds and live counters (observed).
- Heavy July 2026 press push for the rebrand and Series D (observed in results).
- LinkedIn, X, paid social: not reached; grade unknown.
- Angles for Rahul: a suppression design on public data; a public pipeline repo on synthetic data; the name clash note.

## 10. Open questions and next actions

Open questions:
- Does the application form ask anything about work authorization or location? (not read)
- Is the Director, Growth Operations named, and what is the team size? (unknown)
- Does the company sponsor visas or hire from India? (unknown)
- Is the earlier Outbound Marketing Associate role filled? (aggregator excerpt)
- Real headcount and customer count (300 or 400; 120,000 to 130,000)?

Next actions (drafts only, no outreach):
1. Open the apply page in a browser and record the form fields and any work authorization question.
2. If Rahul wants this role, build problem 1's pipeline in public first; do not apply before there is a working repo.
3. Search LinkedIn for the Director of Growth Operations and the ABM team through the workspace's normal people research route with evidence tiers.
4. Rank the role against other openings in the batch.

## 11. Source map and research record

- Sources, with what was and was not read: [sources.yaml](../company-research/genius-ai/vertical-research/sources.yaml).
- Claims: [claims.yaml](../company-research/genius-ai/vertical-research/claims.yaml). Findings: [findings.yaml](../company-research/genius-ai/vertical-research/findings.yaml). Rivals: [competitors-long-list.yaml](../company-research/genius-ai/vertical-research/competitors-long-list.yaml).
- Company and role records: [company.yaml](../company-research/genius-ai/company.yaml), [opportunity.yaml](../company-research/genius-ai/opportunity.yaml), [posting-snapshot.md](../company-research/genius-ai/posting-snapshot.md), raw board data in [raw](../company-research/genius-ai/raw/).
- Review status: first pass by one researcher on 2026-11-19; adversarial test run by the same researcher; no independent review; the study checker and research gate were not run.
- Not reached: application form and applicant count; LinkedIn and X; Reddit; full Trustpilot, Capterra and G2 pages; employee reviews; Crunchbase; raw text of Fortune, Pulse 2 and Techstars; Better Business Bureau complaints cited by one aggregator (unverified, not used).

### Fact check notes (2026-11-19)

First pass review against saved evidence. Items not fixed in place:

- Pay of 150K to 170K is above the 60K to 150K band, which is not a rejection. The blog described as strong and long running was not read beyond its topics.

### Source links

Links come from the company's evidence folder (vertical-research/sources.yaml, opportunity.yaml, company.yaml). A link shows where a statement came from, not that the page was fully read; the read column says how.

- gg-s01 Ashby board programming interface, board geniusai (full response saved at raw/ashby-board.json): https://api.ashbyhq.com/posting-api/job-board/geniusai?includeCompensation=true
- gg-s02 Apply page (page fetch returned the title only (renders by script); form not read): https://jobs.ashbyhq.com/geniusai/c730cbe4-b8d1-4f51-b5fc-cee684075ca5
- gg-s03 geniusai.com (unrelated company check) (homepage text, whole): https://geniusai.com
- gg-s04 glossgenius.com careers page (first part (team stories, counters, values); open roles list not read): https://glossgenius.com/careers
- gg-s05 glossgenius.com about page (whole text): https://glossgenius.com/about
- gg-s06 glossgenius.com pricing page (first part (plans, rates); add ons partly): https://glossgenius.com/pricing
- gg-s07 glossgenius.com home page (navigation and first sections): https://glossgenius.com
- gg-s08 Fortune, rebrand and Series D (through a page reader (summary), not raw text): https://fortune.com/2026/07/21/glossgenius-rebrand-genius-ai-small-businesses-beauty-unicorn-series-d/
- gg-s09 Pulse 2, rebrand and Series D press release rewrite (through a page reader (summary)): https://pulse2.com/genius-ai-announces-series-d-at-1-15-billion-valuation-and-rebrands-from-glossgenius/
- gg-s10 Techstars blog on the rebrand (through a page reader (summary)): https://www.techstars.com/blog/startup-spotlight/glossgenius-becomes-genius-ai-inside-the-dollar115b-bet-on-the-physical-economy
- gg-s11 Review sites (Trustpilot, Capterra, GetApp, Software Advice) for GlossGenius (search excerpts only; pages not opened): https://www.capterra.com/p/174830/GlossGenius/reviews/
- gg-s12 Vendor comparison blogs (Zenoti, Salonist, Mio Salon, Pabau, thesalonbusiness) on rivals (search excerpts only; interested sources): https://thesalonbusiness.com/glossgenius-alternatives/
- gg-s13 AI receptionist comparison pages (Goodcall, Rosie, Slang, Reception.ai) (search excerpts only): https://dupple.com/learn/best-ai-receptionists
- gg-s14 Older job listings by the same company (Outbound Marketing Associate, Senior Manager Growth Operations, Growth Lead) (search excerpts only): https://builtin.com/job/outbound-marketing-associate/6997101
- gg-s15 glossgenius.com blog front page (topic menu only; post list not read. Sitemap lists 200 locations.): https://glossgenius.com/blog
- from opportunity.yaml: https://jobs.ashbyhq.com/geniusai/c730cbe4-b8d1-4f51-b5fc-cee684075ca5/application
