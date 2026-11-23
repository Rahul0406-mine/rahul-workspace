# Ciridae: master document

Review update, November 15: bounded competitor-table and changed-passage checks passed. Earlier first-pass review labels describe historical scope; full company-study gates and complete source coverage remain incomplete.

Written November 14, 2026 in the same eleven sections as the other company documents. Facts come from one research session on November 14, 2026: the company home page, the full job board feed, the lead investor essay, the funding press and the Fortune article were read through the fetch tool (summaries, not raw pages); rival and funding directory pages were search excerpts only. Every point carries a claim identifier (ci-) or a source, so it can be checked in [the supporting records](../company-research/ciridae/). Evidence labels: **observed** (read on a page), **claimed** (a company or third party statement), **inferred** (our reasoning), **unknown**.

Ranking rule for problems: size and impact on the company only. Difficulty and Rahul's experience never lower a problem or its build (decision 237).

Limits of this study, stated first: first pass, no independent review; the study checker and research gate were not run. Not reached: the application form (the page renders by script and returned only its title), company and founder posts on LinkedIn and X, employee reviews, headcount, any primary press release, rival sites, pay (not published).

## 1. Verdict and top three problems

Ciridae (ciridae.com, San Francisco, founded 2025) builds AI operating systems for mid-market services businesses such as construction, field service, home services and industrial distribution, starting with private equity backed companies. It raised a 20 million dollar seed in May 2026 led by Accel and says it earned high seven figures in 2025 (claimed, ci-c04, ci-c05). It is hiring its first GTM Engineer to run executive outbound.

**Is the role open now: yes.** The job board feed lists it on November 14, 2026, published October 10 (observed, ci-c01).
**Remote, hybrid or onsite: onsite, San Francisco.** Board workplace type OnSite and remote flag false; no remote or hybrid wording in the text (observed, ci-c02). All seven open roles are onsite.
**Apply page:** [jobs.ashbyhq.com/ciridae/7d44aeaa-f41d-4060-8769-7622c3fdc1e8/application](https://jobs.ashbyhq.com/ciridae/7d44aeaa-f41d-4060-8769-7622c3fdc1e8/application). The form was not opened.
**Pay:** not stated.

**Verdict: research case, needs clarification.** The title is a core GTM Engineer match and the work (agents, enrichment, outbound infrastructure, a new agentic customer relationship system) is exactly the field. But it asks for three or more years and a production agent, a measured campaign history and deliverability work; Rahul has none of these yet. It is onsite in the United States, work authorization and India eligibility are unknown, and pay is unstated. Location alone does not reject it (decision 207). Applications stay deferred (decision 221). No outreach was drafted.

**Largest conditional problems, ranked by size and impact (hypotheses, not proven failures):**
1. **The posting says the planned executive outbound motion starts this quarter; whether earlier outreach was repeatable is unknown.** Size 5, impact 5; observed and inferred.
2. **Delivery capacity (embedded engineers per customer) may cap growth, so lead fit matters as much as lead volume.** Size 5, impact 4; inferred.
3. **Two different buyers, private equity firms and operating company executives, need different messages.** Size 4, impact 4; inferred.

## 2. Company at a glance

| Item | What is known | Label and source |
| --- | --- | --- |
| What it is | AI operating systems plus embedded deployment for services businesses | claimed, ci-c06 |
| Product | Ciridae OS (job record from estimate to invoice), internal platform Crucible | claimed, company.yaml |
| Engagement | Three day bootcamp, three week first workflow, three month full system | claimed, site |
| Funding | 20 million seed, May 2026, Accel lead; Andreessen Horowitz, General Catalyst, Sunflower Capital, Backcountry Ventures | claimed, ci-c04 |
| Revenue | High seven figures in 2025; over 20 partners | claimed, ci-c05 |
| Founders | Jack Soslow (former Andreessen Horowitz partner), Jack Weissenberger (machine learning lead; prior employers conflict) | claimed, ci-c11 |
| Customers on site | Onyx Fire and Life Safety, Knight Commercial, Atom, WWEX Group, Vertex Service Partners, LQR, DMD, ATI | claimed, ci-c07 |
| Headcount | unknown | unknown |
| Open roles | Seven, six engineering and one GTM, all onsite San Francisco | observed, ci-c09 |
| Pricing | none shown | observed |

## 3. What they are trying to achieve

- **Rebuild services businesses around AI.** "The next twenty years belong to services businesses rebuilt from the ground up around AI" (site, claimed). Accel: "AI adoption isn't a tooling problem, it's an implementation problem."
- **Win private equity portfolios first.** Initial focus is private equity backed companies (claimed, press).
- **Turn a written go-to-market plan into running outbound this quarter.** (observed, ci-c10)
- **Grow engineering.** Use of funds is engineers and platform (claimed); six of seven open roles.

## 4. Customers and buying situations

**Segments named:** construction, field service, home services, restoration, logistics, industrial distribution, fire and life safety (claimed). Example from press: a Dallas commercial construction firm whose customer relationship, project management and working capital tools were replaced by one AI system (claimed, Fortune).

**How a purchase happens (inferred):** a private equity firm or an operating company executive buys an engagement that starts with a short bootcamp and grows into a full system. The posting names the buyers as chief executives, chief financial officers and operating partners (observed). Contract size and approval steps are unknown.

**What customers say first hand:** two short quotes on the company site (Knight Commercial chief financial officer, DMD chief executive), selected by the company. No independent customer reviews reached.

## 5. Market and competitors

**Market in one line:** AI deployment for mid-market operations is contested by consultancies, embedded engineer programs from large firms and AI led roll ups, while many companies do nothing (inferred, excerpts only).

Ten entries are in `competitors-long-list.yaml`; no rival's own site was opened, and no source names Ciridae's direct rivals.

| Alternative | Note |
| --- | --- |
| Large consultancies | Slow and costly for mid-market (claimed, excerpt) |
| Palantir style embedded engineering | Enterprise focus (excerpt) |
| Frontier lab and private equity ventures | Embedded engineers in portfolios (excerpt, small outlets) |
| Long Lake and AI led roll ups | Named in Fortune as the trend; not opened |
| Vertical software with AI features | Installed base, fixed product (inferred) |
| Workflow tools and integrators | Cheap glue, no single record (inferred) |
| Other forward deployed AI startups | Names not found |
| Doing nothing | Main rival in practice (inferred) |

## 6. The role and what the employer needs

Source: [Ashby board feed](https://api.ashbyhq.com/posting-api/job-board/ciridae), full text in `posting-snapshot.md`.
- Owns outbound infrastructure (cousin domains, warmed mailboxes, list verification), list building and enrichment, agent built campaign pipeline, the agentic customer relationship system Monaco (live since September 2026), measurement (GA4, Search Console), content and events.
- Measured on positive reply rate, meetings booked, pipeline sourced by outbound. First campaign live in one vertical with a hold-out group inside 90 days.
- Asks for three or more years at seed to about 50 million dollar software companies, a running production agent, attribution dashboard, A/B testing at scale, event campaigns. Nice to have: Clay, Explorium, n8n, Zapier, Claude Code, Python, TypeScript, SQL, portfolio.
- Onsite San Francisco, pay not stated, reporting line not stated.
- Core GTM Engineer title match.

### Evidence about Rahul and requirements

- **Experience:** three plus years and a production agent are mandatory; Rahul has no field experience (clear gap). Portfolio and content are asked, which his proof of work can address.
- **Technical:** tools named (Clay, n8n, Zapier, Claude Code, Python, SQL) are in scope for his workspace practice.
- **Location and authorization:** onsite San Francisco; work authorization and visa position not stated (unknown). India eligibility unknown.
- **Pay:** unknown; cannot test against the accepted band.
- **Company attractiveness:** strong funding and investors; no employee reviews reached.

## 7. Ranked problems and gaps

Ranked by size and impact only (`problems-and-builds.yaml`).

| Rank | Problem | Size and impact | Candidate design, not a selection |
| --- | --- | --- | --- |
| 1 | Planned executive outbound launch; prior repeatability unknown | 5 and 5 | Outbound pipeline for one vertical with hold-out group and weekly report |
| 2 | Delivery capacity may cap growth | 5 and 4 | Lead fit qualification with capacity aware routing |
| 3 | Two buyer types, one message | 4 and 4 | Two sequence families on a shared account map |
| 4 | Proof is logos and quotes | 3 and 4 | One page case study template |
| 5 | No posts found in inspected blog view | 3 and 3 | Content engine plan with measured loop |
| 6 | Sending infrastructure from zero, data moving to new system | 3 and 3 | Deliverability checklist and migration spec |

Adversarial test (`adversarial-test.yaml`): the open and onsite findings hold; revenue and the trillion dollar assets claim stay claimed; the delivery capacity problem partly challenges the rank one problem; company attractiveness is unknown.

### Strengths, weaknesses and evidence limits

**Strengths (claimed):** top tier investors; high seven figure revenue in year one; founders from a venture firm and machine learning; named customers; a platform that shortens deployment.

**Weaknesses and gaps (hypotheses, `product-gaps.yaml`):** planned outbound launch; current implementation unverified; thin public proof and no blog posts; no pricing; delivery capacity may limit growth; two buyer types.

## 8. Conditional build proposals, Rahul fit and learning gaps

Selected problem ranks: 1, 2 and 3. The first three candidates cover launching the stated executive outbound motion, matching demand to deployment capacity and separating private equity from operating-company buyers. Later rows remain candidates, not selected builds.

Selected designs: executive outbound pipeline with human approval and a holdout; capacity-aware qualification and routing; separate message families linked through a private-equity portfolio account map. These correspond to ranks 1, 2 and 3.

Other candidate design sketches remain beside their problems in section 7. They are not selected for implementation.

These are conditional designs, not work started or proof of company need. Current workflow and baseline remain unknown unless explicitly stated. Real company records and permission are needed to establish commercial value. Public material can describe a proxy; labelled synthetic events can test rule execution and recovery only. The commercial test asks whether the named burden exists and matters after operating cost. The policy test compares the decision with a simpler existing or manual rule on representative history. The technical test checks joining, replay, retries and failure alerts. A technical pass proves neither commercial need nor lift. A company owner, access agreement and measured success criterion must be named before implementation. Stop if the existing process already handles the burden or the proposed intervention fails to improve the agreed measure. Rahul's learning needs never lower impact rank; assistant work remains separate from his own execution and explanation.

Learning needs follow the role requirements in section 6; none establishes current proficiency.

## 9. Content and channels

Details in `content-analysis.yaml`. The site is thesis led with logos and two quotes; the blog link shows no posts. Third parties (Accel, Fortune, funding press) carry the story. Company and founder posts on LinkedIn and X were not reached. The posting itself asks for an AI managed content engine, a portfolio and a social following. Angle ideas for Rahul are designs and checklists with invented sample data, not claims about Ciridae internals.

## 10. Open questions and next actions

**Unknown or conflicting:** pay; headcount; application form contents and work authorization; whether outbound has ever run before; Weissenberger's prior employers (sources conflict); the 1.3 trillion dollar assets claim (single source); employee experience; rival names.

**Next steps (drafts only, nothing sent):**
1. Open the application form in a browser to read its fields and any authorization question.
2. Read company and founder posts on LinkedIn and X.
3. Find a primary press release and one named rival to compare.
4. Decide whether to build the sample outbound pipeline as proof of work (Rahul's call).

## 11. Source map and research record

Supporting records: [company evidence](../company-research/ciridae/), including the posting snapshot, source and claim ledgers, ranked problems, content sample and adversarial test. Historical first-pass retrieval limits are preserved above. Bounded correction review covers document structure, the stated role requirements, conditional wording and proposal selection; it is not a full source-entailment or company-study gate pass. Review trail: `.machine/archive/Building Archive/yesterday-completion/review/`.
