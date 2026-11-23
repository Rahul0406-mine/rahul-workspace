# Legalist: master document

Written November 19, 2026, first pass, eleven sections. Facts come from one research session: the company homepage, about page, careers page, news list and the gtmjobs.xyz posting were opened (as fetch summaries); press, rival and market sources were search excerpts only. Claim identifiers (ll-) point to `company-research/legalist/vertical-research/claims.yaml`. Evidence labels: **observed**, **claimed**, **inferred**, **unknown**.

Ranking rule: problems are ranked by size and impact on the company only (decision 237). No independent reviewer has checked this study.

## 1. Verdict and top three problems

Legalist (legalist.com) is an investment firm in legal finance: it invests its own funds in litigation, government payments owed to contractors and restructuring situations. It is not a software company (ll-01, ll-04, observed). It manages about 2.0 billion dollars and closed a 415 million dollar fund in April 2026 (ll-02, ll-03, claimed). Its GTM Engineer role in New York is a mid-level Clay and outbound automation job asking 2 to 4 years and required Clay experience (ll-08, observed).

Verdict: a real company and a real, probably open role (medium confidence). Title qualifies as core. Readiness is the issue, not the company: Clay experience is required and Rahul has none to show yet. Next step is a Clay proof of work, then a recheck that the role is still open. Remote status and India eligibility are unknown.

Top three problems (all inferred, see section 7):
1. Reaching a small, relationship-led set of institutional investors for fund raising (lower confidence: may be outside this role).
2. Finding and scoring cases, law firms and government contractors before rivals.
3. Messy legal and government entity data that breaks enrichment.

## 2. Company at a glance

| Item | Fact | Evidence |
| --- | --- | --- |
| What | Alternative asset manager, legal assets | observed |
| Vertical | Legal finance, alternative credit | observed |
| Founded | 2016, out of Y Combinator per the posting | claimed |
| Leaders | Eva Shang and Christian Haigh, General Partners | observed |
| Size | about 2.0 billion assets, Fund IV 415 million, about 40 staff | claimed |
| Investors | endowments, foundations, family offices | claimed |
| Track record | more than 650 investments, more than 300 realized | claimed |

Identity check: other things share the name; the own site matches the posting intro, so this is the company. Details in `company.yaml`.

## 3. What they are trying to achieve

Stated: invest "at the intersection of law, finance, and technology", using algorithms that scan court dockets, public filings and government records (ll-06, claimed). Direction visible in news: stay a niche player in litigation finance (Bloomberg Law headline, 2026-05-01) and extend into lending to government contractors (2025 press, ll-10). Why a GTM Engineer now is unknown (inferred: outbound is being built or scaled).

## 4. Customers and buying situations

Two sides, both inferred from the strategies listed: (a) capital providers, institutional investors who buy into funds; (b) deal sources, plaintiffs, law firms and government contractors who need capital. The case size per a search excerpt is 50,000 to 5 million dollars (claimed). Which side the GTM Engineer serves is not stated in the posting.

## 5. Market and competitors

Litigation finance assets under management were 16.1 billion dollars mid-2024 per Westfleet, and new commitments rose about 23 percent in 2025 (ll-12, claimed from a search excerpt; market research firm totals disagree widely and are not used). Competitor long list, all inferred and unfetched: Burford Capital, Omni Bridgeway (named in a search excerpt), Parabellum, Longford, Fortress, Bench Walk, LCM, Therium, plus contractor lenders and case marketplaces. Legalist positions as a technology-led niche. See `competitors-long-list.yaml`.

## 6. The role and what the employer needs

Source: saved description and live gtmjobs.xyz page (2026-11-19). Build Clay workflows for prospecting, enrichment and lead scoring; enrichment from Clearbit, Apollo, ZoomInfo, Sales Navigator; CRM sync with Salesforce or HubSpot and sequencers (Instantly, Smartlead, Outreach); scoring and segmentation; APIs, webhooks, light Python or JavaScript; deliverability and reporting. Asks 2 to 4 years; financial or legal data a plus. Location New York; remote unknown (aggregators conflict); pay not disclosed; India eligibility unknown. Open now: probably. The Greenhouse job address redirects to the employer careers page, but the fetched careers text lists no roles and Apply buttons go to a contact form; one aggregator copy is dated 23 September (ll-09). Posting text merges two company intros (1.7 and 2.0 billion).

## 7. Ranked problems and gaps

Ranked by size and impact only. All inferred.

1. Institutional investor reach (lf-01). Fund raising depends on few allocators. Caveat: may be handled outside this role; adversarial test lowered confidence.
2. Origination targeting (lf-02). The firm scans dockets; the outreach layer on top is the open gap.
3. Entity matching on legal and government names (lf-03).
4. Deliverability and reputation in a regulated field (lf-04).
5. Attribution from outbound to funded deal (lf-05).

Public gaps seen: careers page shows no readable roles, no owned content channels, no public explanation of how to apply for funding (`product-gaps.yaml`).

## 8. Conditional build proposals and the evidence decision

All hypothetical, on public data, proving method only (`problems-and-builds.yaml`). Builds in order: investor target list and scoring method (list only, no outreach, regulated field); contractor and court filing scoring workflow; entity matching workflow with measured match rate. Evidence decision: because Clay experience is a hard requirement, build the second and third in Clay and show failures. No claim of Legalist data or results.

## 9. Content and channels

Observed: press links and founder podcasts, irregular, about 19 items over three years, no newsletter or social links on the site. LinkedIn and X were not reached. A GTM Engineer would inherit little owned content (inferred). See `content-analysis.yaml`.

## 10. Open questions, reclassified candidates and next actions

- Is the role open on the employer Greenhouse board? Open the careers page in a real browser.
- Which side does the role serve: investors, deal sources, or both?
- Remote allowed? India eligibility? Pay? Reports to whom?
- Is there an existing GTM team?
- Adversarial test result: investor reach lowered to lower confidence.
- Next: build Clay proof of work, then recheck. No outreach drafted in this pass.

## 11. Source map and research record

Pages opened (summaries): legalist.com, /about, /careers, /news, gtmjobs.xyz posting. Search excerpts only: ABA Journal, Bloomberg Law (paywalled), CB Insights, Westfleet market report, aggregators. Not reached: Built In (403), the Greenhouse form, LinkedIn, X, Reddit, Hacker News, Glassdoor, rival sites. Files: `company-research/legalist/` (company.yaml, opportunity.yaml, posting-snapshot.md, raw/, vertical-research/, content-analysis.yaml, problems-and-builds.yaml). Zero tool spend. No independent review claimed.

### Fact check notes (2026-11-19)

First pass review against saved evidence. Items not fixed in place:

- Mid-level is our reading, not observed. Omni Bridgeway is claimed, not inferred. Size row figures are observed on the site.

### Source links

Links come from the company's evidence folder (vertical-research/sources.yaml, opportunity.yaml, company.yaml). A link shows where a statement came from, not that the page was fully read; the read column says how.

- ls-01  (2026-11-19; fetched, summary by small model): https://www.legalist.com
- ls-02  (2026-11-19; fetched, summary): https://www.legalist.com/about
- ls-03  (2026-11-19; fetched, summary; listings did not render): https://www.legalist.com/careers/
- ls-04  (2026-11-19; fetched, summary): https://www.legalist.com/news
- ls-05  (2026-11-19; fetched, summary, plus saved description in current-postings.jsonl): https://gtmjobs.xyz/jobs/gtm-engineer-legalist-recrzia9r47yhirrk
- ls-06  (2026-11-19; paywalled, excerpt only): https://news.bloomberglaw.com/litigation/legalist-closes-415-million-legal-fund-stays-true-to-mission
- ls-07  (2026-11-19; search excerpt only, not opened): https://www.abajournal.com/news/article/legalist-continues-to-back-lawsuits-with-415m-fund/
- ls-08  (2026-11-19; search excerpt only): https://news.bgov.com/litigation-finance/big-litfi-report-is-a-bit-skinnier-this-year-litigation-finance
- ls-09  (2026-11-19; search excerpt only): https://www.cbinsights.com/company/legalist
- ls-10  (2026-11-19; 403, not reached): https://www.builtinnyc.com/job/gtm-engineer/11279756
- from opportunity.yaml: https://www.legalist.com/careers?gh_jid=6254045004
