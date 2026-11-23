# Endor Labs: master document

Written 2026-11-19 in the same eleven sections as the other company documents. First pass from one research session: the saved posting, job page, job board, home page, pricing page, blog listing, about page and the Series B post were read through fetch summaries. Funding, rivals, analyst recognition and reviews are from search excerpts only. No independent reviewer has checked this. Supporting evidence: `Work/job-hunt/company-research/endor-labs/` (after placement; first pass copy in `Building/batch-eight-research/endor-labs/company-research/endor-labs/`).

Ranking rule for problems: size and impact on the company only. Difficulty and Rahul's experience never lower a problem or the build proposed for it (decision 237).

## 1. Verdict and top three problems

Endor Labs (endorlabs.com) sells application security and software supply chain security, now marketed as "agentic application security": its product AURI sits inside coding agents (Cursor, Claude Code, Codex, Copilot) through hooks, skills and a Model Context Protocol server, and uses a code context graph to show which vulnerabilities are reachable. Founded 2021 in Palo Alto; 70 million dollar Series A (2023) and 93 million dollar Series B (April 2025); the posting says 163 million dollars raised in total (claimed; totals vary across databases).

**Verdict: research case, apply decision is Rahul's, with a hard gap to weigh.** The role is open now and the apply page works. It is Remote US, pay is not stated (tag unknown), and India eligibility is unknown. The title is GTM Engineer, but the work is an internal AI transformation role for the chief executive and executive staff: find use cases across Sales, Marketing, Business Development, BizOps and general and administrative, build agent workflows with Claude and Gemini, connect Salesforce and HubSpot, and run change management. It asks for 5 plus years and enterprise sales cycle knowledge, which Rahul does not have. The tools named match his workspace work closely. The posting also says to apply even without every requirement.

**Largest conditional stakes, ranked by size and impact.** Conditional risks, not proven failures.

1. **A crowded category where agent vendors and large platforms may bundle security.** Size 5, impact 5; inferred.
2. **A sales hiring spree with internal systems that must scale across functions.** Size 5, impact 4; observed jobs, inferred need.
3. **Free no account developer usage may never reach sales systems.** Size 4, impact 5; inferred.

**Immediate scope.** Nothing is drafted for outreach. A hypothetical internal agent workflow demonstration on synthetic data is the proof of work option (section 8).

## 2. Company at a glance

| Item | Fact | Evidence |
| --- | --- | --- |
| Product | AURI, agentic application security platform; modules for coding agent governance, AI static analysis, secrets, dependencies, package firewall, container images | claimed, home page 2026-11-19 |
| Vertical | Application security and software supply chain security | observed |
| Founded | 2021, Palo Alto; founders Varun Badhwar (chief executive) and Dimitri Stiliadis | claimed, about page |
| Offices | Palo Alto, Delft, Bengaluru | claimed, about page |
| Funding | Series A 70 million (2023), Series B 93 million (April 2025, DFJ Growth, Salesforce Ventures); posting says 163 million total; databases list 188 and 208 million | claimed, conflict across sources |
| Revenue | 30 times annual recurring revenue growth in 18 months, 166 percent net revenue retention; no absolute number | claimed, company blog |
| Headcount | Not stated on any page read | unknown |
| Open jobs | 42 on the Greenhouse board (2026-11-19) | observed |
| Reviews | G2 4.8 from 9 reviews; Gartner Peer Insights 4.7 from 4 | observed in search summaries |

Identity check: the posting, the Greenhouse board slug and the company site agree on AURI, Varun Badhwar and the investors. Other companies named Endor were not searched; identity risk is low.

## 3. What they are trying to achieve

Stated aim in the posting: make sure the world can trust software as AI writes more of it. Stated bottleneck: code generation is solved, security and safety are not (posting claims over 65 percent of agent written lines are insecure and vulnerabilities pile up 16 times faster than fixes; claimed, unverified). The company is moving its positioning from open source dependency scanning to governing coding agents (new Sandbox Posture feature announced 2026-11-18; Forrester Leader claim 2026-11-04). Internally it wants "AI transformation": automate work across every non-engineering function (claimed, posting).

## 4. Customers and buying situations

Named customers on the site: Egnyte, AppLovin, Mysten Labs, Peloton, Edelman Financial Engines, Five9, Netskope, ABC Fitness, MileIQ, Rubrik, Astronomer, Atlassian, Glean; the posting adds OpenAI, SpaceX, DoorDash, Dropbox, MongoDB, Snowflake, Robinhood (claimed; logos prove a relationship, not spend). Customer stories are published about once a quarter (Cursor, Rubrik, Astronomer, Egnyte).

Buying situations (inferred): a security team replacing a noisy scanner; a compliance deadline (FedRAMP, the Cyber Resilience Act and SOC 2 pages exist); a platform team adopting coding agents and needing governance; a developer who installs the free tool first. Buyers are application security and product security leaders, plus developers. Sold through AWS, Azure and Google Cloud marketplaces (observed on the pricing page).

## 5. Market and competitors

Long list in `vertical-research/competitors-long-list.yaml` (13 entries, all from excerpts or vendor blogs, no rival page read in full). The main set: Snyk (incumbent; reachability reported for Java and JavaScript only by one review site), Semgrep (static analysis, function level reachability), Socket (malicious package detection), Aikido (all in one, free tier), Checkmarx and Veracode (legacy enterprise), Mend, Arnica, plus code hosts (GitHub, GitLab) and coding agent vendors (Anthropic, OpenAI) who could bundle controls. Wiz and Palo Alto Networks are adjacent platforms.

Position (claimed): leader in the Forrester Wave for Agentic Development Security (12 providers, 29 criteria), Visionary in the Gartner Magic Quadrant for Software Supply Chain Security. Reports were not read, and rival placements are unknown. Endor Labs publishes "Snyk alternatives" pages targeting rival customers.

## 6. The role and what the employer needs

Role: GTM Engineer (the body says AI GTM Engineer), Revenue Operations department, Remote US, no pay stated, no posted date shown. Apply page https://grnh.se/cv5hf4zg5us (final address job-boards.greenhouse.io/endorlabs/jobs/4749829005), open on 2026-11-19 with a form asking name, email, phone, country, city, resume and LinkedIn (required) and website. No proof of work field.

Duties (observed): AI opportunity roadmap with department heads and the chief executive; build agent workflows (multi-step agents, retrieval knowledge systems, content pipelines, CRM enrichment) from prototype to production; integrate Salesforce, HubSpot, Slack and Google Workspace; run training, champions and adoption metrics.

Asks (observed): 5 plus years in software engineering, data science, AI engineering or technical operations; production AI systems used daily; understanding of enterprise sales cycles; change management; startup builder mindset.

What the employer needs (inferred): one person to turn the chief executive's AI intent into working systems for sales, marketing and operations, while the sales team grows by about 12 open roles. The employer is the buyer of the build. India eligibility unknown; the location rule applies: Remote US is a question to ask, not a rejection.

## 7. Ranked problems and gaps

Full detail in `problems-and-builds.yaml` and `vertical-research/product-gaps.yaml`. All conditional.

1. **Crowded category with bundling risk.** Size 5, impact 5; inferred. Snyk, Semgrep, Socket, Aikido, Checkmarx and the agent vendors overlap; the company's customers include the agent vendors.
2. **Sales hiring spree with systems that must scale.** Size 5, impact 4; observed jobs, inferred need.
3. **Free no account developer tier gives no lead record.** Size 4, impact 5; inferred; the pricing page confirms no account is needed.
4. **Content volume without visible pipeline attribution.** Size 4, impact 4; inferred.
5. **No published prices and layered meters (seats, scan quotas, add-on credits).** Size 4, impact 3; observed pricing page.
6. **Thin public reviews and self reported headline numbers.** Size 3, impact 3; observed counts, claimed metrics.

### Adversarial test and changes

Run by the same researcher, not independent (`vertical-research/adversarial-test.yaml`). Held with caveats: role open (posted date unknown, form not submitted); funding (no 2026 round found, totals differ); crowding (analyst report unread). Unverified: the free tier blind spot (telemetry may exist), review counts (pages not opened), and the posting's Cursor and SpaceX 60 billion dollar claim, which is not used as fact.

## 8. Conditional build proposals and the evidence decision

Builds are conditional on someone at the company confirming the problem; nothing claims access to their systems. Any demonstration is hypothetical, on synthetic or public data.

1. **Competitor and win loss tracker** on public data (problem 1): dated rival claims for sellers.
2. **New seller first ninety days agent workflows** (problem 2): account research brief, call preparation, CRM hygiene, follow up drafts, on synthetic accounts. Closest to the posting and the best proof of work candidate.
3. **Developer signal to account map** (problem 3): design only, joins public developer activity to account lists with approval before outreach.
4. **Content to account signal map** (problem 4).
5. **Quote explainer** for the seat and quota model (problem 5).
6. **Customer proof library process** (problem 6).

Evidence decision: the study has not shown that a build is wanted. Recommend only the second build as a possible demonstration if Rahul chooses to apply. It does not prove anything about Endor Labs actual systems, data or adoption.

## 9. Content and channels

Read: blog and resource listing only (`content-analysis.yaml`). Eight posts in 16 days (2026-11-03 to 2026-11-18), about one every two days: AI static analysis guides, a Coding Agent Governance launch, named vulnerability research (Docker Sandboxes, OpenJDK), an OpenAI collaboration, the Forrester Leader post. Four ebooks (August to October 2026), four customer stories (August 2025 to July 2026), four solution briefs (all 2026-07-27), videos quiet since 2025-09. Not reached: LinkedIn, X, YouTube, podcasts. Pattern: research and analyst recognition as a lead engine (inferred); customer proof lags post volume.

## 10. Open questions, reclassified candidates and next actions

Open questions for Rahul (nothing goes out until he decides):
- Does Remote US require US work authorisation? Not stated.
- Pay range: not stated.
- Posted date and how long the role has been open: not shown.
- Is 5 plus years a firm filter? The posting invites applicants who do not fit every requirement.
- Who is the manager? Not named (the vice president of revenue operations is Casey Moore per the about page; no source ties this person to this role).

Next actions (suggested, nothing sent): decide whether to apply; if yes, draft a resume angle around agent workflows and a hypothetical seller workflow demonstration; re-check the page before applying.

## 11. Source map and research record

Sources, read depth and what was not reached are in `vertical-research/sources.yaml`. Key pages: Greenhouse job page and board; endorlabs.com home, pricing, blog, about us and the Series B post (fetch summaries, 2026-11-19); search summaries for funding, rivals, Forrester and Gartner recognition and reviews. Claims are in `claims.yaml` and findings in `findings.yaml`, each with an evidence label.

Not reached: endorlabs.com/company (404), LinkedIn, X, YouTube, podcasts, Reddit, full review pages, the Forrester and Gartner reports, headcount, pay, posted date. No independent review; not graded by the study checker.

### Fact check notes (2026-11-19)

First pass review against saved evidence. Items not fixed in place:

- Section 1 pay and role facts match the posting. Casey Moore's link to the role is unestablished.

### Source links

Links come from the company's evidence folder (vertical-research/sources.yaml, opportunity.yaml, company.yaml). A link shows where a statement came from, not that the page was fully read; the read column says how.

- s-01  (saved description read in full; job page read through a fetch summary (open, form fields, no pay, no posted date)): https://grnh.se/cv5hf4zg5us (saved record) and https://job-boards.greenhouse.io/endorlabs/jobs/4749829005
- s-02  (full board list via fetch summary, 42 jobs): https://job-boards.greenhouse.io/endorlabs
- s-03  (home page via fetch summary): https://www.endorlabs.com
- s-04  (full page via fetch summary): https://www.endorlabs.com/pricing
- s-05  (listing page via fetch summary, posts and resources with dates): https://www.endorlabs.com/blog
- s-06  (full page via fetch summary): https://www.endorlabs.com/about-us
- s-07  (full page via fetch summary (published 2025-04-23, updated 2026-06-10)): https://www.endorlabs.com/learn/why-we-raised-a-93m-series-b-in-this-market
- from opportunity.yaml: https://grnh.se/cv5hf4zg5us
- from opportunity.yaml: https://job-boards.greenhouse.io/endorlabs/jobs/4749829005
