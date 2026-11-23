# Wordsmith: master document

Review update, November 15: bounded competitor-table and changed-passage checks passed. Earlier first-pass review labels describe historical scope; full company-study gates and complete source coverage remain incomplete.

Written November 14, 2026 in the same eleven sections as the other company documents. Facts come from one research session on November 14, 2026: the hiring board data (read in full), the company home page, blog index and comparison page, a trade press article and a research firm profile (read in full through a fetch tool), plus search excerpts. Every point carries an identifier (ws-) or a link, checkable in [the supporting records](../company-research/wordsmith/). Evidence labels: **observed**, **claimed**, **inferred**, **unknown**.

Ranking rule for problems: size and impact on the company only. Difficulty and Rahul's experience never lower a problem or its build (decision 237).

Limits, stated first: first pass, no independent reviewer. Not reached: the application form (renders by script), company and executive posts on LinkedIn and X, employee reviews, customer review sites, a pricing page (none found), a trust centre, independent revenue figures, the identity of the chief marketing officer.

## 1. Verdict and top three problems

Wordsmith (wordsmith.ai, Edinburgh based, offices in New York and London) sells artificial intelligence for in-house legal teams: a "legal front door" that takes requests from the business, routes them, and drafts or reviews the work (ws-01). Identity was checked from its own site: the home page and the Ashby board match the posting text; other firms called Wordsmith exist and are not this one.

**Is the role open now: yes.** The board lists it on November 14, 2026, published October 21 (observed, ws-c01). Apply page: https://jobs.ashbyhq.com/wordsmith/aa12e108-7c0f-4fb4-bdba-9dc600d7d8b0 (form not read).
**Onsite or remote: onsite, New York.** Board workplace type OnSite, not remote; no remote wording (observed, ws-c02).

**Verdict: research case, needs clarification.** Strong company signal (70 million dollar Series B in June 2026, about 100 million total or more, more than 500 customers), top pay, a new function with a real budget. But it asks for 5+ years building GTM systems plus production code and agents, which is the biggest experience gap in the set; it is onsite in the United States with sponsorship unstated; India eligibility is unknown. Location alone does not reject it (decision 207). Applications stay deferred (decision 221). No outreach drafted.

**Largest conditional stakes, ranked by size and impact (conditional risks, not proven failures):**
1. **First hire building and governing GTM systems while headcount may go from about 130 to 300.** Size 5, impact 5; claimed and inferred.
2. **Product usage and integration signals may not reach pipeline systems; current joins are unknown.** Size 4, impact 5; inferred.
3. **Larger rivals moving into in-house legal, raising the cost of slow lead response.** Size 4, impact 5; claimed.

## 2. Company at a glance

| Item | What is known | Label and source |
| --- | --- | --- |
| What it is | AI platform for in-house legal: intake, routing, review, drafting, research, agents | claimed, ws-01 |
| Founders | Ross McNairn (chief executive, former lawyer), Volodymyr Giginiak, Robbie Falkenthal; chief revenue officer Tim Dorris since October 2025 | claimed, ws-02 |
| Funding | 5M seed 2024, 25M Series A 2025, 70M Series B June 2026, reported 14M extension August 2026 | claimed, ws-03 |
| Scale | More than 500 organisations; revenue undisclosed | claimed, ws-04 |
| Team | About 130 (June 2026) planning about 300; workspace record says 161 | claimed, ws-05 |
| Locations | Edinburgh headquarters; hiring in New York, London, Munich | observed, ws-06 |
| Pricing | Not published; about 350 pounds per seat per month reference | claimed, weak, ws-07 |
| Security | SOC 2 Type II, GDPR, zero training (secondary source only) | claimed, ws-08 |
| Customers | BT, Canva, Starling, Trustpilot, Trip.com, Financial Times, Sage, Ebury | claimed, ws-04 |

## 3. What they are trying to achieve

- **Own the in-house legal operations layer**, not law firm work (claimed, press).
- **Grow the United States**: the Series B is partly for American go to market; the United States was about 30 percent of revenue in mid 2025 (claimed, Sacra).
- **Scale people**: about 130 to about 300 (claimed). Fourteen GTM listings and five recruiter listings are open (observed).
- **Why a GTM engineer now (inferred):** new sellers in three regions and a wide product need one trusted data model and automated routing; the posting says the first hire sets up the function.

## 4. Customers and buying situations

Buyer: general counsel or legal operations lead; users in commercial, privacy and procurement legal plus sales, HR and security (claimed, Sacra). Purchase goes through a demo request (observed, only call to action). Sales channel partner Morae added May 2026 (claimed). What customers say first hand: not reached; only company published results (Trustpilot 85 percent faster review, claimed). Who approves budgets at customers: unknown.

## 5. Market and competitors

Market in one line: legal AI is led by heavily funded broad platforms moving into in-house work, with contract lifecycle incumbents and narrow review tools around them (claimed, inferred).

Fifteen entries in `competitors-long-list.yaml`, all excerpts or interested comparisons.

| Alternative | Group | Note |
| --- | --- | --- |
| Harvey, Legora | Broad legal AI | Large; Legora reported at Barclays in-house |
| Spellbook, Ivo, GC AI, LegalOn | Contract review and assistants | Narrower |
| Ironclad, LawVu, LinkSquares, Juro | Lifecycle and operations | Installed base; some are partners |
| Checkbox, Coheso, Streamline AI | Legal front door | Direct category rivals |
| Claude Cowork with a legal plugin, outside counsel | General or status quo | Real incumbents per Wordsmith |

## 6. The role and what the employer needs

Source: [Ashby posting](https://jobs.ashbyhq.com/wordsmith/aa12e108-7c0f-4fb4-bdba-9dc600d7d8b0); text in `posting-snapshot.md`.
- Senior, hands on, first hire of a new GTM engineering function, reporting to the chief marketing officer; owns stack, tooling budget, data model, integrations, website systems, signal based pipeline systems and AI agents in shadow mode, plus governance (observed).
- Asks 5+ years, production Python or JavaScript, SQL, APIs, CRM and marketing automation data models, agents in production.
- Pay 170K to 230K dollars; equity offered, amount not stated. Onsite New York.
- Process not stated.

### Evidence about Rahul and requirements

- **Experience:** 5+ years asked, Rahul has none (large gap).
- **Technical:** the highest bar seen: production code, SQL, data models, agents.
- **Location and authorization:** onsite New York; sponsorship not stated; India eligibility unknown.
- **Pay:** top of the range, above the 150K band top; accepted.
- **Company attractiveness:** strong funding signal; employee view not reached.

## 7. Ranked problems and gaps

Ranked by size and impact only (`problems-and-builds.yaml`).

| Rank | Problem | Size and impact | Candidate design, not a selection |
| --- | --- | --- | --- |
| 1 | Scaling GTM systems for a hiring surge | 5 and 5 | Stack audit, one data model, routing rules for new sellers |
| 2 | Usage and integration signals may not reach pipeline systems | 4 and 5 | Usage to scoring feed via reverse ETL |
| 3 | Larger rivals moving in-house | 4 and 5 | Signal scoring, rival aware seller brief, research agent in shadow mode |
| 4 | Data handling must pass legal buyers | 3 and 4 | Permissions, retention and audit documentation |
| 5 | Thin public proof | 3 and 3 | Customer outcome library tied to CRM |

Adversarial test (`adversarial-test.yaml`): open and onsite findings hold; identity holds; funding total partly holds; the new function claim holds as stated, though a GTM Legal Engineer role also exists in New York.

### Strengths, weaknesses and evidence limits

Strengths (claimed): fast funding, large named customer base, focus on in-house, wide integrations, quick product releases, security claims.
Weaknesses (hypotheses, `product-gaps.yaml`): thin public proof (blank headline metrics, one lead case study), no published pricing, widening product surface, larger rivals.

## 8. Conditional build proposals, Rahul fit and learning gaps

Selected problem ranks: 1, 2 and 3. The first three candidates link the first engineering hire to a shared data model, usage signals and rival-aware account work. Later rows remain candidates, not selected builds.

Selected designs: a shared account, contact and pipeline model with seller routing; a product-usage signal feed into lifecycle decisions; a rival-aware account brief and research agent running in shadow mode. These correspond to ranks 1, 2 and 3.

Other candidate design sketches remain beside their problems in section 7. They are not selected for implementation.

These are conditional designs, not work started or proof of company need. Current workflow and baseline remain unknown unless explicitly stated. Real company records and permission are needed to establish commercial value. Public material can describe a proxy; labelled synthetic events can test rule execution and recovery only. The commercial test asks whether the named burden exists and matters after operating cost. The policy test compares the decision with a simpler existing or manual rule on representative history. The technical test checks joining, replay, retries and failure alerts. A technical pass proves neither commercial need nor lift. A company owner, access agreement and measured success criterion must be named before implementation. Stop if the existing process already handles the burden or the proposed intervention fails to improve the agreed measure. Rahul's learning needs never lower impact rank; assistant work remains separate from his own execution and explanation.

Learning needs follow the role requirements in section 6; none establishes current proficiency.

## 9. Content and channels

Details in `content-analysis.yaml`. Blog index: five posts in two weeks (October 28 to November 12), mostly product launches and one customer news item, plus long comparison and buyer guide pages aimed at rival names. Company and executive social posts not reached. Rahul can write design notes on routing and agent evaluation for a regulated buyer, as designs, not claims about Wordsmith internals.

## 10. Open questions and next actions

**Unknown:** application form and any authorization question; sponsorship; real revenue; who the chief marketing officer is; employee experience; whether the 114 million total or 100 million is right; security certifications from a primary source.

**Next steps (drafts only, nothing sent):**
1. Open the apply form in a browser to read fields.
2. Read the trust centre and one customer story for primary proof.
3. Find the chief marketing officer and read company and executive posts.
4. Decide with Rahul whether a 5+ year onsite United States role is worth pursuing; also assess the GTM Legal Engineer role on the same board.
5. If pursued, prepare a small data model and routing design as a preview.

## 11. Source map and research record

Supporting records: [company evidence](../company-research/wordsmith/), including the posting snapshot, source and claim ledgers, ranked problems, content sample and adversarial test. Historical first-pass retrieval limits are preserved above. Bounded correction review covers document structure, the stated role requirements, conditional wording and proposal selection; it is not a full source-entailment or company-study gate pass. Review trail: `.machine/archive/Building Archive/yesterday-completion/review/`.
