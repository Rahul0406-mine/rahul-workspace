# Innovamat: master document

Review update, November 15: bounded competitor-table and changed-passage checks passed. Earlier first-pass review labels describe historical scope; full company-study gates and complete source coverage remain incomplete.

Written November 14, 2026 in the same eleven sections as the other company documents. Facts come from one research session on November 14, 2026: the company hiring page and jobs list (read in full), the WestEd study (read in full), one newspaper article (read in full); funding, California adoption, reviews and rivals were read as search excerpts only. Every point carries a claim identifier (in-) or a source, checkable in [the supporting records](../company-research/innovamat/). Evidence labels: **observed** (read on a page), **claimed** (a company or third party statement), **inferred** (our reasoning), **unknown**.

Ranking rule for problems: size and impact on the company only. Difficulty and Rahul's experience never lower a problem or its build (decision 237).

Limits of this study, stated first: first pass, no independent reviewer; the study checker and research gate were not run. Not reached: the public site innovamat.com (it returned only a loading script to every fetch), the application form, LinkedIn and X posts, employee reviews, product and school reviews, annual accounts, pricing, the California adoption report in full, rival pages (section 11).

## 1. Verdict and top three problems

Innovamat is a Barcelona company, founded in 2017, that sells schools a complete mathematics program from early childhood to secondary: curriculum, teacher training, assessment, intervention and a classroom platform. It says it reaches 720,000 students in 3,300 schools in nine countries, and in November 2025 it became the only non-American publisher among fifteen on California's adopted math list (in-c04, in-c05, in-c07). It is hiring a GTM Operations Engineer in Sant Cugat del Valles, Spain (in-c01).

**Is the role open now: yes, probably.** The page is live on November 14, 2026 with an apply button, listed among 20 openings, posted November 5 (observed, in-c01). The application form was not opened.
**Is it remote, hybrid or onsite: hybrid.** The page label and its Remote status field both say Hybrid; office days per week are not stated (observed, in-c02).
**Apply page:** https://careers.innovamat.com/jobs/8676244-gtm-operations-engineer (company hiring page, direct apply).

**Verdict: research case, weak fit today, not an application candidate yet.** The title is a GTM title, but the work is software engineering for revenue systems (integrations, Salesforce Apex, pipelines, incident handling) and it asks for 5+ years of professional software development, Spanish, and on site presence in Spain. Pay is not published. India eligibility and Spanish work authorization are unknown. Location alone does not reject it (decision 207). The sibling role AI Builder Engineer, Marketing OS on the same board was not read and may fit the GTM engineer pattern better. Applications stay deferred (decision 221). No outreach was drafted.

**Largest conditional stakes, ranked by size and impact (conditional risks, not proven failures):**
1. **Revenue systems built from no-code flows and hybrid profiles must carry a larger company and a new United States motion.** Size 5, impact 5; claimed and inferred.
2. **United States district selling needs different data and routing than Spanish school selling.** Size 4, impact 5; inferred.
3. **Efficacy claims carry the sales story and rest on one moderate study.** Size 4, impact 4; observed.

## 2. Company at a glance

| Item | What is known | Label and source |
| --- | --- | --- |
| Identity | Careers site structured data names Innovamat, Avinguda de la Generalitat 216, Sant Cugat del Valles; press confirms Barcelona 2017 | observed, in-c04 |
| What it sells | Research based math program, teacher training, assessment, intervention, classroom platform | claimed, in-c10 |
| Scale | 3,300+ schools, 31,000+ teachers, 720,000+ students, 9 countries (posting); 2,600 schools and 500,000 students in December 2025 press | claimed, in-c05 |
| Funding | Series A 20 million euros (about 21 million dollars), March 2023, led by Reach Capital; no later round found | claimed, in-c06, in-c12 |
| Team | 387 per the posting record, not verified elsewhere | unverified, in-c11 |
| Leadership | Andreu Dotti chief executive, with Isaac Sayol and Alex Espinet | claimed, press excerpt |
| California | Thinking Math! kindergarten to grade 5 adopted November 6, 2025 | observed in excerpts, in-c07 |
| United States | 58 schools on an undated about page; 40,000 students March 2026 per a directory | claimed, weak, in-c09 |
| Evidence | WestEd study, May 2026, about 460 students, two New Jersey districts, effect size 0.24 | observed, in-c08 |
| Reviews | Not reached | unknown |

## 3. What they are trying to achieve

- **Scale operations across markets.** "As we scale across markets, we need someone who brings real software engineering discipline to Operations" (posting, observed).
- **Grow in the United States.** Open roles include GTM Strategy B2C (US Relocation), Growth Manager District Partnerships and several English language Math Instructional Coaches (observed, in-c13).
- **Keep Latin America and Brazil moving.** Sales roles in Sao Paulo and Mexico City (observed).
- **Why hire this role now (inferred):** the posting says business systems were run by hybrid profiles; more markets and districts raise integration load and failure cost.

## 4. Customers and buying situations

**Buyers:** schools, school groups and, in the United States, districts. Teachers are the daily users; students the learners (claimed, posting).

**How a purchase happens (inferred):** in the United States, state adoption lists and district review cycles open the door (81 percent of California districts were in or about to start a K-8 math adoption, EdWeek excerpt); in Spain it is school by school, with a third of Catalan centres already using it (Ara, December 2025). Who signs inside a district is unknown; not filled from imagination.

**What customers say first hand:** nothing independent reached. Company quoted a New Jersey STEM supervisor (excerpt, claimed).

**What keeps customers (inferred):** teacher training and coaching plus classroom platform habits; switching cost not measured.

## 5. Market and competitors

**Market in one line:** school math curricula are sold by large publishers and open curricula through state adoption lists and district cycles, with long replacement cycles (inferred).

Fifteen entries are in `competitors-long-list.yaml`. All are excerpts; no rival page was read in full.

| Alternative | Offer | Edge or limit |
| --- | --- | --- |
| Eureka Math Squared California (Great Minds) | Core K to 8 | Well known in the United States |
| Illustrative Mathematics via Kiddom, McGraw Hill Reveal Math, Savvas Experience Math, Big Ideas, Carnegie, Bridges, IXL Takeoff, HMH | Core curricula on the same California list | Incumbent publishers with sales forces |
| Zearn, Amplify | Curriculum with training or assessment | Not verified here |
| Spanish publishers (Santillana, SM, Edebe, Anaya) | Textbooks plus digital | Home market incumbents, not verified |
| Keep current materials | No change | 71 percent of California districts use six year old or older materials (excerpt) |

## 6. The role and what the employer needs

Source: [company hiring page](https://careers.innovamat.com/jobs/8676244-gtm-operations-engineer), full text summary in `posting-snapshot.md`.
- Owns integrations between Salesforce, Iterable, the Classroom Manager platform, Jira, the data warehouse and billing, with retries, idempotency and monitoring.
- Develops on Salesforce (Apex, Lightning Web Components, Flows), builds data pipelines, internal tools, and takes part in incidents.
- Asks for 5+ years of professional software development, fluent English and conversational Spanish; Salesforce, Make, Zapier, n8n, Databricks, dbt, Metabase, Iterable, AWS are plus points.
- Hybrid in Sant Cugat del Valles; pay not shown; recruiter named on the page, process not described.
- Not a founding title; a GTM title over a systems engineering job.

### Evidence about Rahul and requirements

- **Experience:** 5+ years of software development asked; Rahul has none in the field (clear gap). "Demonstrated ability above all" applies to degrees, not to years.
- **Technical:** integration reliability, Apex and incident work; well above scripts and no-code.
- **Location and authorization:** hybrid in Spain; work authorization not addressed (unknown); Spanish required; India eligibility unknown.
- **Pay:** not published; band check impossible.
- **Company attractiveness:** not assessed; no employee reviews reached. A mission driven education company with real scale.

## 7. Ranked problems and gaps

Ranked by size and impact only (`problems-and-builds.yaml`).

| Rank | Problem | Size and impact | Candidate design, not a selection |
| --- | --- | --- | --- |
| 1 | No-code and hybrid profile systems must carry multi market scale | 5 and 5 | Integration reliability layer: retries, idempotency, alerts, drift monitor, incident log |
| 2 | United States district selling needs different data and routing | 4 and 5 | District account and adoption calendar feed routed to partnership managers |
| 3 | Efficacy claims rest on one moderate study | 4 and 4 | Claims library with source, sample and limits attached |
| 4 | Usage data may not reach sales, success and finance | 4 and 4 | Usage to renewal risk scoring and tasks |
| 5 | Inconsistent public numbers | 2 and 3 | Dated fact sheet for templates |

Adversarial test (`adversarial-test.yaml`): live and hybrid findings hold with caveats; the systems engineering reading holds; United States scale and headcount stay unresolved; the experience gap holds.

### Strengths, weaknesses and evidence limits

**Strengths (claimed unless noted):** California adoption; outside study with a positive effect (observed); one third of Catalan schools; platform plus training in one system; funding reported in 2023.

**Weaknesses and gaps (hypotheses, `product-gaps.yaml`):** a request for stronger integration engineering in the posting; existing failure rates unknown; modest evidence base in the United States; small United States footprint; dependence on coaching capacity; little independent voice found.

## 8. Conditional build proposals, Rahul fit and learning gaps

Selected problem ranks: 1 and 2. Reliability and district account routing address the posting and the United States expansion mechanism. The efficacy library and remaining ideas stay in the inventory pending stronger evidence and an owner.

Selected designs: an integration reliability layer with retries, idempotency, drift checks and incident handling; a district account and adoption-calendar feed routed to partnership managers. These correspond to ranks 1 and 2.

Other candidate design sketches remain beside their problems in section 7. They are not selected for implementation.

These are conditional designs, not work started or proof of company need. Current workflow and baseline remain unknown unless explicitly stated. Real company records and permission are needed to establish commercial value. Public material can describe a proxy; labelled synthetic events can test rule execution and recovery only. The commercial test asks whether the named burden exists and matters after operating cost. The policy test compares the decision with a simpler existing or manual rule on representative history. The technical test checks joining, replay, retries and failure alerts. A technical pass proves neither commercial need nor lift. A company owner, access agreement and measured success criterion must be named before implementation. Stop if the existing process already handles the burden or the proposed intervention fails to improve the agreed measure. Rahul's learning needs never lower impact rank; assistant work remains separate from his own execution and explanation.

Learning needs follow the role requirements in section 6; none establishes current proficiency.

## 9. Content and channels

Details in `content-analysis.yaml`. The company publishes efficacy studies, a California curriculum review rubric and regional sites in several languages. Nothing public about its operations or data systems was found; company and founder posts on LinkedIn and X were not reached. Rahul could write general designs on keeping a CRM, marketing automation and billing in sync, as designs and not as claims about Innovamat internals.

## 10. Open questions and next actions

**Unknown or conflicting:** office days per week; pay; whether the role is still open at the form; Spanish work authorization and India eligibility; true headcount; revenue; whether a funding round exists after 2023; United States customer count; employee experience.

**Next steps (drafts only, nothing sent):**
1. Open the application form in a browser to read fields and any authorization question.
2. Read the sibling role AI Builder Engineer, Marketing OS and the district partnerships role.
3. Read the public site in a browser, company and Head of Operations posts on LinkedIn and X.
4. Decide with Rahul whether a 5 year engineering ask in Spain is worth pursuing; if not, keep this as a proof of work topic.
5. If pursued, prepare a small integration reliability design as the preview.

## 11. Source map and research record

Supporting records: [company evidence](../company-research/innovamat/), including the posting snapshot, source and claim ledgers, ranked problems, content sample and adversarial test. Historical first-pass retrieval limits are preserved above. Bounded correction review covers document structure, the stated role requirements, conditional wording and proposal selection; it is not a full source-entailment or company-study gate pass. Review trail: `.machine/archive/Building Archive/yesterday-completion/review/`.
