# ChiroHD: master document

Written November 19, 2026 in the same eleven sections as the other company documents. First pass.

Ranking rule for problems: size and impact on the company only. Difficulty and Rahul's experience never lower a problem or the build proposed for it (decision 237).

Limits of this study, stated first: no independent reviewer has checked it; the study checker and research gate were not run. Opened in full (fetch summary): the apply page, www.chirohd.com home, the Mainsail funding release, the chief executive change release, the SKED and Spark page, the May 2026 newsletter. Search excerpts only: funding totals, reviews on Capterra and G2, rival lists. Not reached: ChiroHD pricing page and blog (404), Capterra and one review site (403 or expired certificate), LinkedIn, X, YouTube, Reddit, the apply form, rival sites. Headcount, revenue and total customer count are not public. Supporting records: `Work/job-hunt/company-research/chirohd/`.

## 1. Verdict and top three problems

ChiroHD (chirohd.com, Georgia, United States) sells cloud practice management and electronic health record software for chiropractors. It raised 26 million dollars of growth capital from Mainsail Partners (April 2025), bought SKED and Spark (messaging and artificial intelligence engagement) in autumn 2025, and named Jon Belmonte chief executive on February 9, 2026.

**Verdict: research case, needs clarification.** The role is a core GTM Engineer title, remote, United States, probably open, with no pay figure. It reads like a Revenue Operations engineer: deep HubSpot, SQL, Python, billing data (Stripe, Maxio), warehouse, Claude workflows, and 3 to 6+ years asked. Pay band and India eligibility are unknown. The years and HubSpot depth are the main gate. Applying is Rahul's call.

**Largest conditional problems, ranked by size and impact (conditional, not proven failures).**
1. **Data split across record, SKED and Spark after acquisitions.** Size 5, impact 5; inferred.
2. **Outbound growth into many small practices needs accurate enrichment, scoring and routing.** Size 4, impact 5; claimed by the posting.
3. **Billing complaints and beta stage artificial intelligence against an incumbent assistant risk renewals.** Size 4, impact 4; claimed (reviews, newsletter).

**Immediate scope.** Public data cannot show conversion, churn or pipeline. Any demonstration uses synthetic data, labelled hypothetical.

## 2. Company at a glance

| Item | What is known | Label and source |
| --- | --- | --- |
| What it is | Browser based practice management and electronic health record for chiropractors: scheduling, charting, billing, insurance, texting, patient app | claimed, s-02, s-03 |
| Identity check | Matches the posting, site and releases; one third party lists the legal entity as ADIO Software LLC. No second ChiroHD found | observed and inferred |
| Customers | Over 1,500 practitioners and 5,000+ users claimed; support rating 4.9 claimed | claimed, s-02 |
| Founders and leaders | Gabriel Doty and Luke Doty; Jon Belmonte chief executive since 2026-02-09; Doty now chief strategy officer | claimed, s-04 |
| Funding | 26 million dollars growth capital, Mainsail, 2025-04-29; 34 million total per CB Insights (one source); Ridgepeak also listed | claimed, s-03, s-07 |
| Acquisitions | SKED, Spark (Spark dated 2025-09-24 by third party); ChiroBilling on one site line only | claimed, s-05, s-02 |
| Artificial intelligence | AI SOAP note builder (up to 60 percent charting time cut, claimed); voice agent Alina in limited beta; drip campaigns beta | claimed, s-06 |
| Pricing | Not published on pages reached (pricing page 404); rivals shown at 54 to 159 a month | unknown, s-08 |
| Reviews | Capterra 4.8 from 132, G2 4.7 from 9 | independent, excerpt, s-08 |
| Headcount, revenue | Not disclosed | unknown |
| Open role | GTM Engineer, remote United States, full time, no pay listed | observed, s-01 |

## 3. What they are trying to achieve

- **Become the connected platform for chiropractors.** "Three products create a connected ecosystem" (s-05). Claimed.
- **Scale with operational discipline under a new chief executive.** Belmonte's stated goal (s-04). Claimed.
- **Add artificial intelligence features.** Funding use included exploring AI (s-03); AI notes and voice agent followed (s-06). Claimed.
- **Scale an outbound led growth engine.** Posting wording (s-01). Claimed.
- **Why hire a GTM Engineer now (inferred).** Revenue Operations built working data and AI tools and needs production grade ownership; a post acquisition product set needs one view of each account.

## 4. Customers and buying situations

**Segments:** single doctor chiropractic offices through multi location groups and franchises (s-03). Chiropractic coaching brands (The Remarkable Practice, The Pediatric Experience) act as distribution partners. Claimed.

**How a purchase happens (inferred):** account executives and business development reps run outbound and demos (posting); webinars, quizzes and beta offers feed leads (s-06). Implementation takes long in reviewer words (s-08).

**Who decides (inferred):** the chiropractor owner; front desk and billing staff are heavy users. No source names an approver.

**What customers say first hand (small sample, excerpts):** support praised as fast; billing, insurance reports and learning curve criticised; price called high by some. One user left for a rival over physical therapy needs. Independent but thin.

## 5. Products, pricing and how it works

Core record (scheduling, charting, insurance, payments), engagement add-ons (Insurance, Engagement, Marketing), SKED (reminders, intake, automation), Spark (website chatbot, reactivation), AI note builder. Pricing unknown. Marketing claims are the company's own.

## 6. Market and competitors

Competitors are excerpts from aggregators, not read in full (see `vertical-research/competitors-long-list.yaml`). Chiropractic specific: ChiroTouch (most named, incumbent, AI assistant Rheo), ChiroSpring, Genesis, Platinum, ChiroFusion. Horizontal: Jane (cheaper, from about 54 a month), DrChrono, NextGen, Kareo, Practice Fusion, OmniMD. SKED and Spark rivals were not researched. Position claimed by ChiroHD: vertical, cloud, chiropractic specific.

## 7. Hiring signals and the role

Posting text in `posting-snapshot.md`. Sits in Revenue Operations; customers are account executives, business development reps, customer success and leaders. Stack: HubSpot, Maxio, Stripe, Intercom, data platform, Snowflake or BigQuery with dbt, n8n, Clay, Temporal, Claude. Six duties: data layer and identity, event driven integrations, trusted reporting, production AI tools, signals to action, measurement. Explicit exclusions: no-code only admins, product engineers, task takers. Open: probable, form not opened. Pay: none listed. India: unknown.

## 8. Content and public voice

Product and webinar led, scarcity prompts, coaching partnerships, case study and quiz lead capture. No buyer comparison content found. Blog and social not reached. Detail: `content-analysis.yaml`.

## 9. Product gaps and weaknesses

Billing and insurance report complaints, long implementation, price against cheaper rivals, beta AI against ChiroTouch, possible split data across acquisitions. All hypotheses (`product-gaps.yaml`).

## 10. Problems and proposed builds, ranked by size and impact

1. **Split data after acquisitions** (size 5, impact 5). Build: unified account view on synthetic data with identity matching and a monitored sync.
2. **Outbound routing quality** (size 4, impact 5). Build: Claude and Python signal to task workflow with a rep hours saved measure.
3. **Renewal risk from billing complaints and beta AI** (size 4, impact 4). Build: churn risk signal for customer success.
4. **Trusted funnel reporting** (size 3, impact 4). Build: warehouse funnel model with tests.

All builds are hypothetical, synthetic data, no claim about ChiroHD internals.

## 11. Uncertainties, next steps and adversarial test

**Adversarial test summary** (`vertical-research/adversarial-test.yaml`, no independent reviewer): open status holds with caveat; identity holds; Belmonte, not Doty, is chief executive; funding total conflicts (26 versus 34 million); ChiroBilling weak; fit against 3 to 6+ years undecidable from public data; India eligibility unknown.

**Uncertainties:** Maxio and Stripe relation to the business; headcount; apply form; posting date; pay.

**Next steps (drafts only):** ask Rahul about HubSpot depth and whether to pursue a Revenue Operations style role; check pricing and blog by another route; research SKED and Spark rivals; confirm ChiroBilling; draft a question about eligibility outside the United States. No outreach is sent.

### Fact check notes (2026-11-19)

First pass review against saved evidence. Items not fixed in place:

- Stack line mixes core tools with nice to have tools (Snowflake or BigQuery, dbt, n8n, Clay, Temporal are nice to have).

### Source links

Links come from the company's evidence folder (vertical-research/sources.yaml, opportunity.yaml, company.yaml). A link shows where a statement came from, not that the page was fully read; the read column says how.

- s-01  (full page via fetch summary and saved description): https://chirohd.breezy.hr/p/1c8fe50f9815-gtm-engineer
- s-02  (full page via fetch summary): https://www.chirohd.com/
- s-03  (full via fetch summary): https://mainsailpartners.com/chirohd-raises-26m-of-growth-capital-from-mainsail-partners/
- s-04  (full via fetch summary): https://www.prweb.com/releases/chirohd-names-jon-belmonte-ceo-as-founder-gabriel-doty-transitions-into-strategic-leadership-role-302682230.html
- s-05  (full via fetch summary): https://www.chirohd.com/web/landing-pages/chirohd-expands
- s-06  (full via fetch summary): https://content.chirohd.com/newsletter-may-2026
- s-10  (both returned 404): https://www.chirohd.com/pricing and /blog
