# Classifying the 238 GTM tasks

Source: `Work/condensed/linkedin-x-gtm-roadmap.md` (task numbers are function.task: 5.3 is task 3 of function 5). Draft for Rahul's review; nothing here is a decision. Written 2026-12-12 under DEC-279 to DEC-281. Corrected the same day after ChatGPT's review report (structure kept; task moves, renamed buckets, complexity, demand-map basis, build order). Rahul accepted the corrections on 2026-12-12; the classification itself stays a draft until he picks the first workflows.

## What this is

All 238 tasks sit in exactly one workflow. A workflow is a group of tasks one person would build and run as one connected piece. The shortlist ranks workflows by a stated test so you can pick what to build first. The 238 tasks are an inventory, not a study checklist.

## How each workflow was judged

| Test | Meaning | Evidence |
| --- | --- | --- |
| Hiring relevance | Is the work in what GTM Engineer jobs ask for? High: inside a territory that 50 percent or more of the 302 jobs require (customer relationship system and revenue operations 67 percent, automation 56, outbound 50, agents and engineering 50). Medium: data stack or growth territory (26 and 24 percent) or closely tied to them. Low: in no territory. | `Brain/MACHINE/knowledge/gtm-demand-map.md` section 3, with its stated limits (section 11) |
| Demand-map basis | The territory that gives the hiring relevance rating. Proposed mapping, not a counted result. Hiring relevance measures alignment with the territories; it is not a workflow-specific hiring probability and does not show the workflow alone improves hiring chances. | Demand map, with example jobs where known |
| Free-tool feasibility | Can we build, test and demonstrate it with zero spend, public or synthetic data, free tools, no unauthorized access and no real sending or external effect? A workflow that is free to build but cannot be tested meaningfully is not High. | My judgment, not tested |
| Evidence value | Can it produce convincing evidence of capability: a working build, repeatable tests, failure handling, documented architecture, clear inputs and outputs, something others can inspect? Synthetic data shows technical capability only; it does not show the company has the problem or that revenue improved. | My judgment |
| Complexity | Rated per workflow, not per task. Low: few parts, plain logic, few ways to fail. Medium: several parts, integrations or real branching. High: complex integrations, data dependencies, security concerns or heavy failure handling. Not the same as build time; a complex workflow can have a small demonstration. | My judgment |
| Validation | Untested judgment, partially tested, demonstrated, or verified under stated conditions. Every rating here is untested judgment today. | Updated as workflows are built |
| Mode | Automate, AI-assisted, hybrid or human-led (the roadmap's four ratings), per workflow. | My judgment |

## Buckets and the assignment rule

Each workflow gets one bucket: the one that best describes its current implementation and learning priority, not every possible future use.

| Bucket | Meaning |
| --- | --- |
| Essential foundation | Needed by several later workflows |
| Reusable workflow | Stable process reusable across companies with limited change |
| Company-specific application | The process may be reusable, but evidence, criteria, diagnosis or output must be adapted to the chosen company |
| Advanced | Substantial technical, data or operating complexity |
| Defer under current constraints | Low present value, or blocked by missing money, access, data or evidence; not unimportant in general |
| Human-led decisions and relationships | Needs human judgment, responsibility or live interaction; AI can still prepare research, briefs and documents |

Reusability is not a separate rating: the buckets already carry it. Add a portability field only if the two start to blur.

## Shortlist: proposed build order

Test: High hiring relevance, High free-tool feasibility, Medium or High evidence value, and a place in the flagship's data flow. Order follows that flow so each part feeds the next. Customer relationship system design, inbound intake, meeting briefs and routing pass on Medium feasibility because they connect the rest; they need a free sandbox checked first. Prerequisites are checked at workflow level now; task dependencies, tools and tests are mapped only for the workflows you pick. This is a proposal; you decide.

Gate 0 before anything: choose the test company, and confirm its public evidence, scope and test data. Account research needs accounts, so start with a small manually curated list of public companies; automated list building waits.

| Order | Workflow | Tasks | Mode | Needs first | Why here |
| --- | --- | --- | --- | --- | --- |
| 1 | Ideal customer profile and target criteria | 5 | AI-assisted, human decides | The test company | Everything after it reads it. Without it, scoring and outreach are arbitrary. |
| 2 | Customer relationship system design | 7 | Human designs, AI-assisted | Ideal customer profile | A small first schema (objects, fields, lifecycle stages) so every later record has a home. Not a full build. |
| 3 | Account research records | 5 | Automate with human review | Schema, manual company list | First thing a system does with a target list. Reuses your company study method. |
| 4 | Buying signals | 5 | AI-assisted, human reviews | Research records | Turns research into evidence of timing. Same shape as the Secfix account evidence demonstration. |
| 5 | Account scoring and prioritization | 6 | Hybrid | Ideal customer profile, research records, signals | Combines the previous steps into a ranked list with reasons. Easy to test against known cases. |
| 6 | Outreach drafting from research | 6 | AI-assisted | Scored accounts | Shows the system uses evidence, not templates. Draft only, never sent. |
| 7 | Inbound intake and reply handling | 5 | Automate with human approval | Schema | Closes the loop after outreach. Synthetic messages only. |
| 8 | Meeting briefs, handoff and customer relationship updates | 10 | Automate | Schema, scored accounts | Booking is prepared or simulated; writes go to a sandbox only. |
| 9 | Routing and workflow automation | 7 | Automate | The steps it connects | Wires the parts together with webhooks and a workflow tool. |
| 10 | Funnel dashboards and reporting | 16 | Automate | Fixed measurement definitions, collected or synthetic data | Measures the whole flow and says what to change. |

**Cross-cutting from the first workflow:** monitoring, testing, failure handling and documentation (3 tasks). Every workflow gets them as it is built; no separate monitoring system comes first or last. Build a small end-to-end version first, then deepen.

**Pass on relevance and feasibility but not placed in the first build:** company list building and filtering (lower evidence value than account research), prospect database hygiene, demos and proposals (the final proof of work, so it comes once the system exists), experiments and recommendations, educational content (runs alongside as the documentary), market and competitor research (feeds the test company brief).

**Held back on purpose:** contact finding and enrichment (paid tools, privacy limits), sending and follow-up (real mailboxes and people), everything under Defer under current constraints.

**Needs your decision first:** the test company. The roadmap picks it before building (stage 4), and the first workflow depends on it. Secfix is the existing study case and demonstration in progress; the choice is yours.

## Count by bucket

| Bucket | Workflows | Tasks |
| --- | --- | --- |
| Essential foundation | 2 | 12 |
| Reusable workflow | 12 | 81 |
| Company-specific application | 7 | 35 |
| Advanced | 9 | 44 |
| Defer under current constraints | 7 | 29 |
| Human-led decisions and relationships | 2 | 37 |
| Total | 39 | 238 |

The counts fall out of the classification; no target number was used.

## All workflows

| Workflow | Tasks | Mode | Bucket | Hiring relevance | Demand-map basis | Free-tool feasibility | Evidence value | Complexity | Validation | Note |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Ideal customer profile and target criteria | 5 | AI-assisted, human decides | Essential foundation | High | Outbound | High | High | Low | Untested judgment | Every later step reads it. Outbound and target definition are in 50 percent of jobs. |
| Company list building and filtering | 4 | Automate | Reusable workflow | High | Outbound | High | Medium | Medium | Untested judgment | Public sources only (company sites, job boards, funding news). |
| Account research records | 5 | Automate with human review | Company-specific application | High | Outbound | High | High | Medium | Untested judgment | Structured brief per company, sources cited. Your company study method already does this by hand. |
| Buying signals | 5 | AI-assisted, human reviews | Company-specific application | High | Outbound | High | High | Medium | Untested judgment | Hiring posts, funding, technology changes. Signal accuracy is the measurable part. Same shape as the Secfix account evidence demonstration. |
| Account scoring and prioritization | 6 | Hybrid | Reusable workflow | High | CRM and revenue operations, outbound | High | High | Medium | Untested judgment | Scoring with evidence before ranking. Scoring and reporting sit in the customer relationship territory, 67 percent of jobs. |
| Contact finding, enrichment and verification | 7 | Hybrid | Advanced | High | Outbound, data stack | Low | Medium | High | Untested judgment | Good data needs paid enrichment tools (zero spend rule) and raises privacy and consent limits for emails and phone numbers. Demonstrate on public, role-level data only. |
| Prospect database hygiene | 6 | Automate | Reusable workflow | High | CRM and revenue operations, data stack | High | Medium | Medium | Untested judgment | Duplicates, validation, refresh. Plain work with a strong test and failure handling story. |
| Outreach drafting from research | 6 | AI-assisted | Company-specific application | High | Outbound | High | High | Low | Untested judgment | Drafts only, never sent (your rule). Judge it by whether the draft uses evidence, not by volume. |
| Sending, follow-up and re-engagement | 4 | Hybrid | Advanced | High | Outbound | Low | Low | High | Untested judgment | Sending needs real mailboxes, deliverability and real people. Design and simulate only. |
| Inbound intake and reply handling | 5 | Automate with human approval | Reusable workflow | High | Automation, CRM and revenue operations | Medium | Medium | Medium | Untested judgment | Classify replies and inbound leads, route, draft answers. Needs synthetic messages or a sample inbox you may legitimately use. |
| Meeting booking, briefs, handoff and CRM updates | 10 | Automate | Reusable workflow | High | CRM and revenue operations, automation | Medium | High | High | Untested judgment | Meeting brief from the account record plus write-back to the customer relationship tool. Needs a free sandbox. Booking is prepared or simulated only; customer relationship writes go to a sandbox, never a real company record. Task 6.23 (sales readiness) moved to live conversations: the decision is human, this workflow receives it. |
| Customer relationship system design | 7 | Human designs, AI-assisted | Essential foundation | High | CRM and revenue operations | Medium | High | Medium | Untested judgment | Objects, fields, lifecycle stages. Free tiers have limits; check before committing. Task 8.13 means designing roles and permissions in a sandbox, not managing production access. Start with a small first schema. |
| Routing and workflow automation | 7 | Automate | Reusable workflow | High | Automation, CRM and revenue operations | Medium | High | High | Untested judgment | Where tools meet: webhooks, workflow tools, code. Automation is in 56 percent of jobs. Task 8.9 means permitted company-level enrichment and data updates only; personal contact discovery, private contact data and paid enrichment stay excluded. |
| Monitoring, testing and documentation of systems | 3 | Hybrid | Reusable workflow | High | Automation, agents and engineering | High | High | Medium | Untested judgment | Failure alerts, tests, written procedures. Shows reliability. Attach it to every workflow from the start rather than build it last. Cross-cutting: every workflow gets these as it is built. |
| Governance, vendors, permissions, compensation | 5 | Human-led | Defer under current constraints | Low | none | Low | Low | Medium | Untested judgment | Needs a real company with real users. |
| Market and industry research | 8 | AI-assisted | Reusable workflow | Medium | Growth (closely tied) | High | Medium | Low | Untested judgment | Good for a test company brief. Research alone is not a build. |
| Competitor research and monitoring | 6 | Automate collection, AI-assisted comparison | Reusable workflow | Medium | Growth (closely tied) | High | Medium | Medium | Untested judgment | Pairs with battlecards. |
| Customer problem research | 3 | AI-assisted | Company-specific application | Medium | Growth (closely tied) | High | High | Low | Untested judgment | Reviews and public forums. Separate symptom from root cause; claims need evidence. |
| Product understanding, positioning and messaging | 11 | AI-assisted, human judgment | Company-specific application | Medium | Growth (closely tied) | High | High | Low | Untested judgment | Apply the name-swap test: if only the company name changes, it is too generic. Includes 3.3 (map features to customer problems). |
| Battlecards | 1 | AI-assisted | Company-specific application | Low | none | High | Medium | Low | Untested judgment |  |
| Website, landing page and sales material | 4 | AI-assisted | Advanced | Low | none | High | Low | Low | Untested judgment | Copy is easy to produce and hard to judge without results. |
| Case studies and testimonials | 3 | Human-led | Defer under current constraints | Low | none | Low | Low | Low | Untested judgment | You have no clients. Your own build write-ups serve this role. |
| Educational and thought content | 6 | AI-assisted | Reusable workflow | Medium | Growth | High | High | Low | Untested judgment | This is the Content Creation project, the documentary, not a separate build. |
| Search content and keywords | 3 | Automate collection, AI-assisted | Advanced | Medium | Growth | Medium | Low | Medium | Untested judgment | Growth and web appear in 24 percent of jobs. |
| Campaign planning, budget, paid, events | 8 | Human-led | Defer under current constraints | Low | none | Low | Low | High | Untested judgment | Needs budget; zero spend rule. Could later split into campaign strategy and planning versus paid and event execution. Parked, not now. |
| Lead magnets, landing pages, conversion | 3 | AI-assisted | Advanced | Low | none | Medium | Low | Medium | Untested judgment |  |
| Email marketing, nurture, marketing automation | 3 | Automate | Advanced | Medium | Growth, automation | Medium | Medium | Medium | Untested judgment | Needs a free sending tool and a list you may email. |
| Launch messaging and coordination | 2 | Human-led | Defer under current constraints | Low | none | Low | Low | Low | Untested judgment |  |
| Attribution and campaign measurement | 4 | AI-assisted | Advanced | Medium | Data stack, growth | Medium | Medium | High | Untested judgment | Needs real campaign data; synthetic data only. |
| Funnel dashboards and reporting | 16 | Automate | Reusable workflow | High | CRM and revenue operations, data stack | High | High | High | Untested judgment | Definitions first, then dashboards that explain why and what to change. Reporting sits in the 67 percent territory. |
| Retention, unit economics and forecasting | 8 | AI-assisted | Advanced | Medium | Data stack | Low | Low | High | Untested judgment | Needs real revenue history. |
| Experiments and recommendations | 4 | Hybrid | Reusable workflow | Medium | Growth | Medium | High | Medium | Untested judgment | Fits the experiment framing and gives content. Includes 8.25 (find and remove operational bottlenecks). |
| Demos, business cases and proposals | 4 | AI-assisted | Company-specific application | Medium | Outbound (closely tied) | High | High | Medium | Untested judgment | This is the form of your proof of work: a tailored demonstration and proposal. These are sales job duties. Your own proof of work is the working, documented system and its reasoning; it need not look like a proposal. |
| Customer onboarding and success administration | 6 | AI-assisted | Defer under current constraints | Low | none | Medium | Low | Medium | Untested judgment | Outside the territories jobs ask for. |
| Customer health, churn and renewals | 8 | AI-assisted | Advanced | Low | none | Low | Medium | High | Untested judgment | Needs product usage data. |
| Expansion and upsell | 3 | AI-assisted | Defer under current constraints | Low | none | Low | Low | Low | Untested judgment |  |
| Customer feedback and insights | 2 | AI-assisted | Defer under current constraints | Low | none | Medium | Low | Low | Untested judgment |  |
| Live conversations and relationships | 24 | Human-led | Human-led decisions and relationships | Low | none | n/a | n/a | n/a | Untested judgment | Interviews, discovery, negotiation, escalations. A system can prepare the person; it does not replace them. |
| Strategy and planning decisions | 13 | AI-assisted research, human-led decisions | Human-led decisions and relationships | Low | none | n/a | n/a | n/a | Untested judgment | Targets, markets, motion, budget. Documentation can be AI-assisted; the decisions are not. Research and documentation can be AI-assisted; the decisions are human. |

## Every task and where it sits

| Task | Name | Workflow |
| --- | --- | --- |
| 1.1 | Define revenue objectives | Strategy and planning decisions |
| 1.2 | Establish revenue targets | Strategy and planning decisions |
| 1.3 | Research potential markets | Strategy and planning decisions |
| 1.4 | Evaluate market attractiveness | Strategy and planning decisions |
| 1.5 | Select target markets | Strategy and planning decisions |
| 1.6 | Define ideal customer profile (ideal customer profile) | Ideal customer profile and target criteria |
| 1.7 | Segment potential customers | Ideal customer profile and target criteria |
| 1.8 | Identify priority customer segments | Ideal customer profile and target criteria |
| 1.9 | Define customer acquisition strategy | Strategy and planning decisions |
| 1.10 | Select GTM motion (inbound, outbound, product-led growth, etc.) | Strategy and planning decisions |
| 1.11 | Select acquisition channels | Strategy and planning decisions |
| 1.12 | Define pricing and packaging strategy | Strategy and planning decisions |
| 1.13 | Define sales process and funnel stages | Customer relationship system design |
| 1.14 | Allocate GTM resources and budget | Strategy and planning decisions |
| 1.15 | Establish sales and marketing targets | Strategy and planning decisions |
| 1.16 | Define GTM execution priorities | Strategy and planning decisions |
| 1.17 | Develop quarterly GTM plans | Strategy and planning decisions |
| 1.18 | Review GTM performance and adjust strategy | Experiments and recommendations |
| 2.1 | Identify relevant industries | Market and industry research |
| 2.2 | Research industry trends | Market and industry research |
| 2.3 | Estimate market size | Market and industry research |
| 2.4 | Identify market segments | Market and industry research |
| 2.5 | Research industry regulations and developments | Market and industry research |
| 2.6 | Identify competitors | Competitor research and monitoring |
| 2.7 | Research competitor products | Competitor research and monitoring |
| 2.8 | Compare competitor positioning | Competitor research and monitoring |
| 2.9 | Analyze competitor pricing | Competitor research and monitoring |
| 2.10 | Analyze competitor strengths and weaknesses | Competitor research and monitoring |
| 2.11 | Monitor competitor changes | Competitor research and monitoring |
| 2.12 | Identify underserved market segments | Market and industry research |
| 2.13 | Identify customer problems | Customer problem research |
| 2.14 | Conduct customer interviews | Live conversations and relationships |
| 2.15 | Analyze customer reviews and feedback | Customer problem research |
| 2.16 | Research target companies | Account research records |
| 2.17 | Identify company-level buying signals | Buying signals |
| 2.18 | Monitor company developments | Account research records |
| 2.19 | Identify potential commercial opportunities | Market and industry research |
| 2.20 | Prepare market intelligence reports | Market and industry research |
| 3.1 | Understand product capabilities | Product understanding, positioning and messaging |
| 3.2 | Understand product limitations | Product understanding, positioning and messaging |
| 3.3 | Map features to customer problems | Product understanding, positioning and messaging |
| 3.4 | Develop value propositions | Product understanding, positioning and messaging |
| 3.5 | Define product positioning | Product understanding, positioning and messaging |
| 3.6 | Identify differentiation | Product understanding, positioning and messaging |
| 3.7 | Develop messaging frameworks | Product understanding, positioning and messaging |
| 3.8 | Develop messaging for different ideal customer profile segments | Product understanding, positioning and messaging |
| 3.9 | Develop buyer personas | Product understanding, positioning and messaging |
| 3.10 | Map buyer objections | Product understanding, positioning and messaging |
| 3.11 | Develop competitive battlecards | Battlecards |
| 3.12 | Create website messaging | Website, landing page and sales material |
| 3.13 | Create landing page messaging | Website, landing page and sales material |
| 3.14 | Develop sales collateral | Website, landing page and sales material |
| 3.15 | Create case studies | Case studies and testimonials |
| 3.16 | Create product demonstrations and narratives | Website, landing page and sales material |
| 3.17 | Create educational content | Educational and thought content |
| 3.18 | Create launch messaging | Launch messaging and coordination |
| 3.19 | Coordinate product launches | Launch messaging and coordination |
| 3.20 | Collect and incorporate messaging feedback | Product understanding, positioning and messaging |
| 4.1 | Develop demand generation strategy | Campaign planning, budget, paid, events |
| 4.2 | Define target audiences for campaigns | Campaign planning, budget, paid, events |
| 4.3 | Select acquisition channels | Campaign planning, budget, paid, events |
| 4.4 | Develop campaign objectives | Campaign planning, budget, paid, events |
| 4.5 | Plan campaign budgets | Campaign planning, budget, paid, events |
| 4.6 | Develop content strategy | Educational and thought content |
| 4.7 | Research content topics | Educational and thought content |
| 4.8 | Create educational content | Educational and thought content |
| 4.9 | Create thought leadership content | Educational and thought content |
| 4.10 | Manage social media distribution | Educational and thought content |
| 4.11 | Manage SEO strategy | Search content and keywords |
| 4.12 | Conduct keyword research | Search content and keywords |
| 4.13 | Optimize website content | Search content and keywords |
| 4.14 | Manage paid advertising | Campaign planning, budget, paid, events |
| 4.15 | Develop advertising creatives | Campaign planning, budget, paid, events |
| 4.16 | Manage email marketing campaigns | Email marketing, nurture, marketing automation |
| 4.17 | Organize webinars and events | Campaign planning, budget, paid, events |
| 4.18 | Develop lead magnets and resources | Lead magnets, landing pages, conversion |
| 4.19 | Optimize landing pages | Lead magnets, landing pages, conversion |
| 4.20 | Manage conversion rate optimization | Lead magnets, landing pages, conversion |
| 4.21 | Capture and register inbound leads | Inbound intake and reply handling |
| 4.22 | Develop lead nurturing campaigns | Email marketing, nurture, marketing automation |
| 4.23 | Manage marketing automation | Email marketing, nurture, marketing automation |
| 4.24 | Attribute leads to acquisition channels | Attribution and campaign measurement |
| 4.25 | Measure campaign performance | Attribution and campaign measurement |
| 5.1 | Translate ideal customer profile into prospecting criteria | Ideal customer profile and target criteria |
| 5.2 | Identify target industries | Ideal customer profile and target criteria |
| 5.3 | Identify target companies | Company list building and filtering |
| 5.4 | Source company lists | Company list building and filtering |
| 5.5 | Filter companies by firmographics | Company list building and filtering |
| 5.6 | Identify relevant company characteristics | Account research records |
| 5.7 | Identify decision-makers | Contact finding, enrichment and verification |
| 5.8 | Identify buying committee members | Contact finding, enrichment and verification |
| 5.9 | Find professional contact information | Contact finding, enrichment and verification |
| 5.10 | Find business email addresses | Contact finding, enrichment and verification |
| 5.11 | Find phone numbers | Contact finding, enrichment and verification |
| 5.12 | Verify contact information | Contact finding, enrichment and verification |
| 5.13 | Enrich company records | Account research records |
| 5.14 | Enrich contact records | Contact finding, enrichment and verification |
| 5.15 | Identify relevant technologies used by companies | Buying signals |
| 5.16 | Identify hiring activity | Buying signals |
| 5.17 | Identify funding and expansion activity | Buying signals |
| 5.18 | Identify relevant buying signals | Buying signals |
| 5.19 | Match prospects against ideal customer profile criteria | Account scoring and prioritization |
| 5.20 | Score and prioritize target accounts | Account scoring and prioritization |
| 5.21 | Segment accounts into prospecting lists | Company list building and filtering |
| 5.22 | Identify account relationships and connections | Account research records |
| 5.23 | Maintain prospect databases | Prospect database hygiene |
| 5.24 | Remove duplicates and invalid records | Prospect database hygiene |
| 5.25 | Refresh outdated prospect information | Prospect database hygiene |
| 6.1 | Receive and review new leads | Inbound intake and reply handling |
| 6.2 | Classify inbound and outbound leads | Inbound intake and reply handling |
| 6.3 | Review prospect and account information | Account scoring and prioritization |
| 6.4 | Evaluate ideal customer profile fit | Account scoring and prioritization |
| 6.5 | Evaluate lead qualification criteria | Account scoring and prioritization |
| 6.6 | Prioritize prospects | Account scoring and prioritization |
| 6.7 | Develop prospecting approach | Outreach drafting from research |
| 6.8 | Research prospects before outreach | Outreach drafting from research |
| 6.9 | Identify relevant personalization angles | Outreach drafting from research |
| 6.10 | Write personalized outreach messages | Outreach drafting from research |
| 6.11 | Create cold email sequences | Outreach drafting from research |
| 6.12 | Create LinkedIn outreach sequences | Outreach drafting from research |
| 6.13 | Execute outbound outreach | Sending, follow-up and re-engagement |
| 6.14 | Manage inbound lead responses | Inbound intake and reply handling |
| 6.15 | Respond to prospect inquiries | Inbound intake and reply handling |
| 6.16 | Manage follow-up sequences | Sending, follow-up and re-engagement |
| 6.17 | Monitor prospect engagement | Sending, follow-up and re-engagement |
| 6.18 | Handle initial objections | Live conversations and relationships |
| 6.19 | Conduct initial qualification conversations | Live conversations and relationships |
| 6.20 | Conduct discovery calls | Live conversations and relationships |
| 6.21 | Identify customer needs and pain points | Live conversations and relationships |
| 6.22 | Assess budget, authority, need and timing | Live conversations and relationships |
| 6.23 | Determine sales readiness | Live conversations and relationships |
| 6.24 | Book qualified meetings | Meeting booking, briefs, handoff and CRM updates |
| 6.25 | Prepare meeting briefs | Meeting booking, briefs, handoff and CRM updates |
| 6.26 | Update CRM records | Meeting booking, briefs, handoff and CRM updates |
| 6.27 | Handoff qualified opportunities to sales | Meeting booking, briefs, handoff and CRM updates |
| 6.28 | Monitor meeting attendance and outcomes | Meeting booking, briefs, handoff and CRM updates |
| 6.29 | Re-engage inactive prospects | Sending, follow-up and re-engagement |
| 6.30 | Analyze outreach and qualification performance | Funnel dashboards and reporting |
| 7.1 | Receive qualified opportunities from sales development representatives | Meeting booking, briefs, handoff and CRM updates |
| 7.2 | Review prospect and account information | Meeting booking, briefs, handoff and CRM updates |
| 7.3 | Prepare for discovery meetings | Meeting booking, briefs, handoff and CRM updates |
| 7.4 | Conduct discovery calls | Live conversations and relationships |
| 7.5 | Understand business problems and requirements | Live conversations and relationships |
| 7.6 | Quantify the impact of customer problems | Live conversations and relationships |
| 7.7 | Identify decision-makers and stakeholders | Live conversations and relationships |
| 7.8 | Map the buying committee and decision process | Live conversations and relationships |
| 7.9 | Assess solution fit | Live conversations and relationships |
| 7.10 | Develop a tailored solution approach | Live conversations and relationships |
| 7.11 | Prepare and deliver product demonstrations | Demos, business cases and proposals |
| 7.12 | Coordinate proof-of-concept trials | Demos, business cases and proposals |
| 7.13 | Develop business cases and return on investment arguments | Demos, business cases and proposals |
| 7.14 | Prepare proposals and quotations | Demos, business cases and proposals |
| 7.15 | Present pricing and commercial terms | Live conversations and relationships |
| 7.16 | Handle product and commercial objections | Live conversations and relationships |
| 7.17 | Manage stakeholder concerns | Live conversations and relationships |
| 7.18 | Negotiate pricing and contract terms | Live conversations and relationships |
| 7.19 | Coordinate procurement and legal processes | Live conversations and relationships |
| 7.20 | Secure customer commitment and close deals | Live conversations and relationships |
| 7.21 | Update opportunity and deal information in CRM | Meeting booking, briefs, handoff and CRM updates |
| 7.22 | Coordinate closed-won handover to customer success | Meeting booking, briefs, handoff and CRM updates |
| 7.23 | Maintain relationships throughout the sales cycle | Live conversations and relationships |
| 7.24 | Analyze lost deals and reasons for failure | Funnel dashboards and reporting |
| 7.25 | Manage and update sales forecasts | Retention, unit economics and forecasting |
| 8.1 | Design CRM architecture | Customer relationship system design |
| 8.2 | Configure CRM objects and fields | Customer relationship system design |
| 8.3 | Define lead, contact, account, and opportunity structures | Customer relationship system design |
| 8.4 | Establish lifecycle stages | Customer relationship system design |
| 8.5 | Define lead and opportunity status criteria | Customer relationship system design |
| 8.6 | Configure lead routing and assignment | Routing and workflow automation |
| 8.7 | Build automated workflows | Routing and workflow automation |
| 8.8 | Integrate CRM with other business tools | Routing and workflow automation |
| 8.9 | Configure data enrichment processes | Routing and workflow automation |
| 8.10 | Maintain CRM data quality | Prospect database hygiene |
| 8.11 | Identify and resolve duplicate records | Prospect database hygiene |
| 8.12 | Establish data validation rules | Prospect database hygiene |
| 8.13 | Manage user permissions and access | Customer relationship system design |
| 8.14 | Configure sales and marketing automation | Routing and workflow automation |
| 8.15 | Build internal GTM tools and workflows | Routing and workflow automation |
| 8.16 | Maintain sales and marketing technology stack | Governance, vendors, permissions, compensation |
| 8.17 | Document GTM processes and procedures | Monitoring, testing and documentation of systems |
| 8.18 | Monitor automation and integration failures | Monitoring, testing and documentation of systems |
| 8.19 | Test and maintain system changes | Monitoring, testing and documentation of systems |
| 8.20 | Manage territory and account assignment rules | Routing and workflow automation |
| 8.21 | Support sales compensation and commission processes | Governance, vendors, permissions, compensation |
| 8.22 | Improve GTM team adoption of systems | Governance, vendors, permissions, compensation |
| 8.23 | Evaluate and manage GTM software vendors | Governance, vendors, permissions, compensation |
| 8.24 | Establish data governance and compliance processes | Governance, vendors, permissions, compensation |
| 8.25 | Identify and eliminate operational bottlenecks | Experiments and recommendations |
| 9.1 | Receive closed-won customer handovers | Customer onboarding and success administration |
| 9.2 | Understand customer requirements and expectations | Customer onboarding and success administration |
| 9.3 | Coordinate customer onboarding | Customer onboarding and success administration |
| 9.4 | Develop customer success plans | Customer onboarding and success administration |
| 9.5 | Coordinate implementation activities | Customer onboarding and success administration |
| 9.6 | Provide product training | Customer onboarding and success administration |
| 9.7 | Monitor product adoption | Customer health, churn and renewals |
| 9.8 | Track customer usage and engagement | Customer health, churn and renewals |
| 9.9 | Monitor customer health | Customer health, churn and renewals |
| 9.10 | Identify adoption problems | Customer health, churn and renewals |
| 9.11 | Resolve or coordinate customer escalations | Live conversations and relationships |
| 9.12 | Conduct regular customer check-ins | Live conversations and relationships |
| 9.13 | Conduct business reviews and quarterly business reviews | Live conversations and relationships |
| 9.14 | Measure customer outcomes | Customer health, churn and renewals |
| 9.15 | Identify churn risks | Customer health, churn and renewals |
| 9.16 | Develop customer retention plans | Customer health, churn and renewals |
| 9.17 | Manage renewal processes | Customer health, churn and renewals |
| 9.18 | Identify upsell opportunities | Expansion and upsell |
| 9.19 | Identify cross-sell opportunities | Expansion and upsell |
| 9.20 | Develop expansion proposals | Expansion and upsell |
| 9.21 | Collect customer feedback | Customer feedback and insights |
| 9.22 | Identify customer advocacy opportunities | Case studies and testimonials |
| 9.23 | Coordinate testimonials and case studies | Case studies and testimonials |
| 9.24 | Identify recurring customer problems | Customer problem research |
| 9.25 | Communicate customer insights to internal teams | Customer feedback and insights |
| 10.1 | Define GTM performance indicators | Funnel dashboards and reporting |
| 10.2 | Establish performance indicator definitions and measurement rules | Funnel dashboards and reporting |
| 10.3 | Collect performance data | Funnel dashboards and reporting |
| 10.4 | Consolidate data from different systems | Funnel dashboards and reporting |
| 10.5 | Build performance dashboards | Funnel dashboards and reporting |
| 10.6 | Monitor lead generation performance | Funnel dashboards and reporting |
| 10.7 | Measure campaign performance | Attribution and campaign measurement |
| 10.8 | Measure lead-to-opportunity conversion | Funnel dashboards and reporting |
| 10.9 | Measure opportunity-to-customer conversion | Funnel dashboards and reporting |
| 10.10 | Analyze sales funnel performance | Funnel dashboards and reporting |
| 10.11 | Analyze pipeline health and coverage | Funnel dashboards and reporting |
| 10.12 | Measure sales cycle length | Funnel dashboards and reporting |
| 10.13 | Analyze win rates | Funnel dashboards and reporting |
| 10.14 | Measure customer acquisition cost | Retention, unit economics and forecasting |
| 10.15 | Analyze channel and campaign contribution | Attribution and campaign measurement |
| 10.16 | Measure customer retention and churn | Retention, unit economics and forecasting |
| 10.17 | Analyze customer lifetime value | Retention, unit economics and forecasting |
| 10.18 | Monitor revenue performance | Retention, unit economics and forecasting |
| 10.19 | Build revenue and pipeline forecasts | Retention, unit economics and forecasting |
| 10.20 | Analyze sales and marketing productivity | Retention, unit economics and forecasting |
| 10.21 | Conduct cohort analysis | Retention, unit economics and forecasting |
| 10.22 | Identify funnel bottlenecks | Funnel dashboards and reporting |
| 10.23 | Design and evaluate GTM experiments | Experiments and recommendations |
| 10.24 | Prepare performance reports | Funnel dashboards and reporting |
| 10.25 | Recommend operational improvements | Experiments and recommendations |

## Limits

- Modes, feasibility and evidence value are my judgment, not tested. The roadmap's own ratings are ChatGPT's first guesses.
- Hiring relevance uses the 302-job territory shares from the demand map, which measured its own error (its section 11). It says what jobs ask for, not what gets a newcomer hired.
- Some tasks could fit two workflows (for example 5.8, buying committee); each is placed once, where it feeds the build most directly.
- Task details (activities, inputs, outputs, tools, measures) stay in the roadmap file; they are not copied here.
- Not done: task-level dependency map, skills and tools. Both wait until you choose the first workflows; workflow-level prerequisites are in the build order.
- Complexity and the demand-map basis are my proposed ratings, not measured. Validation is untested judgment for every workflow.
- Not checked against the original roadmap file by ChatGPT; I built the task list from it.
