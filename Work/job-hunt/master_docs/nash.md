# Nash: master document

Written November 14, 2026 in the same eleven sections as the other company documents. Facts come from one research session: the job board feed, the homepage, the Series A post and five later blog posts were opened in full; the posting body was read from the retained extraction of the Ashby feed, not from the page; funding totals, customers, reviews, rivals and analyst mentions are search excerpts. Claim identifiers (ns- sources, nv- market evidence, nn- findings, ns-f company facts) point into [the supporting records](../company-research/nash/). Evidence labels: **observed** (read on a page), **claimed** (company, rival or third party statement), **inferred** (our reasoning), **unknown**.

Ranking rule for problems: size and impact on the company only. Difficulty and Rahul's experience never lower a problem or its build (decision 237).

Limits, stated first: first pass. No independent reviewer, no checker run, no gate. G2 was blocked (403) and seen only as excerpts; Reddit and driver forums returned nothing relevant; X, LinkedIn, YouTube, the application form, the Nash documentation and the Gartner report were not read (section 11).

## 1. Verdict and top three problems

Nash (nash.ai, formerly usenash.com) sells software that decides which courier, driver or fleet should carry each delivery and then manages it to completion: dispatch and live control, planning, fleet tools, tracking, and a network of 250+ delivery providers, offered by API, an MCP server and a dashboard (ns-f01). It was founded in 2021 in San Francisco, raised a 20 million dollar Series A led by Andreessen Horowitz in July 2022, and has 27.8 million dollars total from that post; the "28 million Series A" in our brief is the total, not the round (ns-f02). Walmart, Urban Outfitters, 7-Eleven and Woolworths are named customers in the posting (ns-f04). In May 2026 it repositioned as an "autonomic logistics platform" in private beta (ns-f06).

The role is GTM Engineer, published October 30, 2026, listed on November 14; hiring intent not independently verified, remote United States, full time, no pay shown. It builds and runs the agents, account context layer, CRM and sending systems of a go-to-market stack that, the posting says, already exists in production under an internal platform called GTM OS (nv-01, nv-02, nv-05).

Verdict: **needs clarification**. In scope by title (decision 210) and by responsibilities; the stack (Claude, agents, MCP style integrations, Python or TypeScript, evals) matches Rahul's direction, and the application accepts a Loom or a prototype of a GTM agent instead of a cover letter. Open: pay is unknown, India eligibility is unknown (the posting says Remote, US and lists benefits for US employees; no visa statement; the United States location label remains a restriction), and the posting asks for proof Rahul does not yet have (outbound reply rates, pipeline produced, paid budgets run, software kept running for others). Applications are not drafted here; research case only.

Top three problems (size and impact, section 7):
1. The autonomic platform has little public proof (no customers, volumes or results on the homepage; targets labelled illustrative), so enterprise sales depends on sellers carrying evidence (inferred).
2. Signals and account context across six verticals and seven regions may not reach the right seller in time (inferred).
3. Company facts that outreach agents would quote disagree across pages: 250+ providers (2026) against 1,000+ in 15+ countries (excerpt) and 957 cities in 2 countries (2022) (observed conflict).

## 2. Company at a glance

| Item | What we know | Label |
| --- | --- | --- |
| Product | Orchestrate, Planning, Fleet, Experience, Agent, Network of 250+ providers plus own fleet, Vision; REST API, MCP server; Shopify and Square integrations | observed, homepage |
| Founded, base | 2021, San Francisco; Mahmoud Ghulman and Aziz Alghunaim (ex-Palantir) | claimed |
| Funding | Series A 20 million dollars, a16z lead, July 25, 2022; total 27.8 million including a 7.8 million seed; no later round found | observed post, trackers 27.9 to 29.1 million |
| Customers | Walmart, Urban Outfitters, 7-Eleven, Woolworths, Shopify, Toast (posting); Morrisons, Ahold Delhaize, Loblaws (search excerpts) | claimed |
| Walmart | all 5,000 stores onboarded in five weeks (conference recap, excerpt); about 100,000 deliveries a day (third party, no primary source) | claimed, unverified |
| Team | 25+ in 2022; now unknown; 24 open jobs, 10 outside the United States | observed jobs, unknown headcount |
| Pricing | not published | observed |
| Recognition | Gartner December 2025 Market Guide representative vendor; G2 about 4.4 to 4.5 from 15 to 19 reviews; Shopify app 17 reviews | claimed and excerpt |
| Internal AI | coding agent Carl on Claude; 1,300+ pull requests opened and 700+ merged since February 2026 | claimed, company post |

Scale numbers conflict (nv-18): 957 cities in 2 countries (2022), 1,000+ providers in 15+ countries (excerpt), 250+ providers (homepage 2026).

## 3. What they are trying to achieve

Observed from the May 3, 2026 post and homepage: move from agents that run one task to "autonomic" systems that act, learn from outcomes and improve, with skills, custom agents (trigger, instructions, autonomy level), automatic experiments against a chosen key measure, and network memory (nv-11). The posting says the go-to-market should run the same way: a signal arrives, an agent decides, the rep gets the account ready, and the outcome writes back (nv-02). Claimed ambition: logistics becomes as basic to commerce as payments (posting). Illustrative targets, not results: on time in full 91 to 97 percent, 99 percent on time on a customer's top 100 routes.

Inferred: expansion by region and segment. Regional sales and launcher roles for UK and EU, the Gulf, Australia and New Zealand, and Latin America opened September 3, 2026, and the GTM Engineer on October 30 (nv-07).

## 4. Customers and buying situations

Buyers (inferred from pages): operations and logistics leaders at grocers, retailers and restaurant groups who juggle several courier services and own fleets; product teams at platforms who embed delivery by API; merchants on Shopify who install an app (nv-08, nv-20).

Buying situations:
- A retailer adds same day or curbside delivery and needs many couriers fast (Walmart story: five weeks to all stores, excerpt).
- Failed or late deliveries drive refunds and support cost; the cost post cites 8 to 20 percent first attempt failure and 17.20 dollars per failed delivery from third parties (nv-13).
- A platform wants delivery as a feature through the API or MCP (nv-15).
- Peak season capacity (posts and conference titles).

What is not known: named results, contract size, sales cycle, buyer titles. Reviews seen only as excerpts: praise for integration and support; one note that Nash has limited control over third party drivers (nv-20).

## 5. Market and competitors

Gartner calls the last mile technology market extremely fragmented, and most vendors do not cover every capability (nv-19). Rivals from the competitors file (all from interested sources, excerpts):

| Group | Names | Note |
| --- | --- | --- |
| Small dispatch tools | Onfleet (from 500 dollars a month), Shipday (free tier), Tookan, Routific, Spoke | publish prices; serve small operators |
| Enterprise delivery management | Bringg, DispatchTrack, Locus, FarEye, nuVizz, LogiNext, Shipsy | custom pricing; Gartner mentions |
| Orchestration and networks | OneRail, Nash; courier networks Uber Direct and DoorDash Drive as suppliers and rivals | closest match |
| In house | retailers' own dispatch with several courier contracts | inferred |

The detailed set is Onfleet, Bringg, DispatchTrack, Locus, OneRail and Tookan; a longer list of fifteen is in the competitors file. No rival's stage or pricing was verified by opening its page. Inferred position: Nash competes on AI native orchestration, a broad courier network and API plus MCP access, against rivals with published pricing or deeper enterprise history; this is not proven.

## 6. The role and what the employer needs

Exact fields (observed, nv-01): GTM Engineer; Marketing & Growth; full time; Remote, US; address country United States; compensation not displayed; published October 30, 2026; listed on November 14.

What the employer needs (posting): agents for account research, qualification, messaging, routing and reply handling with evals and monitoring; paid and ABM as one system; an account context layer (entity resolution, evidence typing, freshness, provenance, segment, region, product rules); building on GTM OS; technical ownership of the CRM and integrations; sending infrastructure and deliverability; production bar (evals, observability, permissions, auditability); measured on reply and meeting rates, pipeline, revenue and cost per account worked.

What it asks: a go-to-market record, software shipped and kept running, outbound with reply rates, paid media fluency, AI for go-to-market, Python or TypeScript with Claude Code or Cursor, integration experience, Salesforce developer skill "or the track record to pick it up fast", SQL. Years of experience: none stated.

How to apply: resume, links to things built and kept running, a note; a Loom or a Replit prototype of a GTM agent for Nash accepted instead of a cover letter; a video at testimonials.nash.ai with code JOIN-NASH bypasses the platform.

Pay and country: pay unknown. No visa or sponsorship statement found; the location rule shown is "Remote, US" and benefits "for US employees". India eligibility unknown; location never rejects a role. Four other board roles show pay (support 75 to 95 thousand dollars; head of communications 155 to 230 thousand), so the company can publish pay and chose not to here.

Fit for Rahul: named tools and application format match his target direction, but tool proficiency is unassessed. Outbound results, paid budgets and production systems others depend on remain evidence gaps. Whether the posting would accept a self built prototype as the "software kept running" is unknown.

## 7. Ranked problems and gaps

Ranked by size and impact only (decision 237). Full table with reasons and disproof in problems-and-builds.yaml.

1. **Little public proof for the autonomic platform** (size 5, impact 5, inferred). Homepage names no customers or results; the May post marks targets illustrative; biggest names appear in the posting and third party pages (nv-08, nv-11, nv-17).
2. **Signals and account context across many segments and regions** (size 4, impact 5, inferred). Six verticals on the homepage, seven regions hired; the posting asks for entity resolution, freshness and segment rules (nv-02, nv-06).
3. **Company facts disagree across sources** (size 4, impact 4, observed conflict). Providers 250+ against 1,000+; countries 2, 15+, 20+ (nv-18).
4. **Sending at agent speed risks sender reputation** (size 3, impact 4, inferred). Posting makes deliverability a duty; no failure seen publicly (nv-02, nv-14).
5. **Agent reliability** (size 3, impact 4). The posting requests evaluations and monitoring for commercial agents (nv-02). Coding-agent merge counts (nv-12) measure a different workflow and cannot establish commercial-agent error rates (nv-12).
6. **Paid and ABM spend tied to accounts and pipeline** (size 3, impact 3, inferred).

Product gaps (observed absences, not failures): pricing not published, MCP authentication not described in its launch post, limited control over third party couriers noted in one review excerpt (product-gaps.yaml).

Adversarial test (adversarial-test.yaml): problem 1 survives narrowed to public proof only; problem 2 survives as conditional (likely the hire hardens, not rescues); problem 4 weakened to a design requirement.

## 8. Conditional build proposals and the evidence decision

Builds are conditional on confirming the problem is real; none claims to reflect Nash's private data (problems-and-builds.yaml).
- Proof pack tracker for Nash's named customer claims: a read-only sheet from public sources with source links and labels (answers problem 1).
- Signal to routing prototype on public data (job posts, funding, store openings), scored by segment and region with a written reason; a Replit prototype and a Loom fits the application path the posting offers (problem 2).
- Fact registry that rejects unlabelled company facts, seeded with the conflicts in section 2 (problem 3).
- Evaluation set of twenty accounts for one outbound agent, scoring invented claims (problem 5).

Evidence decision: until Nash confirms a problem, show builds as proof of skill on public data, not as findings about Nash. Nothing here is sent; drafts only.

## 9. Content and channels

Read: 54 blog posts visible, 15 titles and six posts in full (nv-16). Strengths: a coined thesis (autonomic versus agentic), buyer cost posts with cited statistics, and an engineering post with honest numbers (Carl). Weaknesses: no customer results in any post read, undated blog index, conflicting scale figures. Other channels (events at Groceryshop and others, interactive calculators, the recruiting video page, G2 and Gartner listings) are seen by title or excerpt only. X, LinkedIn and video were not reached. Detail in content-analysis.yaml.

Study suggestion: the Carl post and the plan versus reality post as models for a technical story and a buyer story.

## 10. Open questions, reclassified candidates and next actions

Open questions:
- What does the application form ask, including work authorization and any pay field? (Not read.)
- Does Nash hire contractors or employees outside the United States for this role? Unknown.
- What is the pay range and who does the role report to? Not stated.
- Is there funding after 2022? Not found in free sources (Crunchbase and CB Insights not opened).
- What does GTM OS contain? The posting is a public source claiming it exists in production; architecture and implementation are not independently documented.

Next actions (research, no outreach):
1. Open the application page in a browser and record every field.
2. Read nash.ai customers, security and documentation pages.
3. Read the G2 reviews in a browser.
4. Decide with Rahul whether a prototype for the Loom path is worth building (his call).

## 11. Source map and research record

Sources (full list with states in vertical-research/sources.yaml):
- Read: Ashby board feed (raw copy in raw/ashby-board.json), homepage, Series A post, five blog posts, blog index titles.
- Read via retained text: posting body in the job posting records.
- Excerpt only: funding trackers, customer lists, Walmart claims, Gartner listing, rival comparisons, G2, Shopify and Gartner review counts, LinkedIn G2 leader post.
- Blocked: G2 review page (HTTP 403).
- Not reached: application form, X, LinkedIn, YouTube, Reddit, driver forums, Nash documentation, Gartner report, rival pricing pages, Crunchbase and CB Insights pages, testimonials.nash.ai.

Method: free WebSearch and WebFetch only, no Tavily credits spent. Every claim has a source, a date and an evidence label in claims.yaml. No independent review claimed.

## Evidence review note

Reviewed existing records on 2026-11-14T19:42:20. This is a bounded document review, not fresh web verification or a passed company-study gate. Source dates and retrieval limits above remain controlling. Two fresh reviewers checked supplied excerpts but could not independently open files because the workspace read guard rejected their commands; no independent full-study pass is claimed.

Supporting sources: [company facts](../company-research/nash/company.yaml), [role record](../company-research/nash/opportunity.yaml), [saved posting](../company-research/nash/posting-snapshot.md), [source ledger](../company-research/nash/vertical-research/sources.yaml), [market claims](../company-research/nash/vertical-research/claims.yaml), [market findings](../company-research/nash/vertical-research/findings.yaml). Older supporting interpretations may retain the overstatements corrected here; their underlying evidence, rather than their conclusions, controls.

Remaining limits: no study manifest, completed formal gate or passed research-stage review was found for this batch. Existing problem rankings remain hypotheses, not measured losses. Proposed demonstrations are conditional designs, not evidence Rahul has built or operated them. Secfix remains the active demonstration; applications and a second company build remain deferred.
