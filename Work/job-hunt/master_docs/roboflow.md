# Roboflow: master document

Written November 14, 2026 in the same eleven sections as the other company documents. Facts come from one research session: the posting feed and pricing page, homepage, customer page, blog index, licensing page and Roboflow Labs launch post were opened in full; funding, review, rival and forum sources are search excerpts or rival pages. Claim identifiers (rb- company facts, rv- market evidence, rn- findings) point into [the supporting records](../company-research/roboflow/). Evidence labels: **observed** (read on a page), **claimed** (company, rival or third party statement), **inferred** (our reasoning), **unknown**.

Ranking rule for problems: size and impact on the company only. Difficulty and Rahul's experience never lower a problem or its build (decision 237).

Limits, stated first: first pass. No independent reviewer, no checker run, no gate. G2 reviews were blocked (403) and read only as search excerpts; Reddit returned nothing; Hacker News, X, LinkedIn, the application form and the company's review blog post were not read (section 11).

## 1. Verdict and top three problems

Roboflow (roboflow.com) sells tools for building and running computer vision, meaning software that sees: annotation, training, hosted and edge deployment, a public library of datasets and models, open source libraries and open models, and cameras. It claims over 2 million developers and over half the Fortune 100 (rb-02), raised a 40 million dollar Series B led by GV in late 2024 (rb-03), announced a research division, Roboflow Labs, on September 30, 2026 (rb-07), and has 39 open roles (rb-09). The role is GTM Systems Engineer, posted October 31, 2026, in the GTM department, reporting to the Revenue Operations lead: build Salesforce, data models, forecasting inputs, data quality, integrations and AI workflows for the revenue team (rv-01, rv-02). Pay is not shown.

**Verdict: research case, needs clarification.** In scope by title and responsibilities under decision 222; remote friendly with hubs in New York and San Francisco; interesting vertical. But it is core Salesforce engineering and asks for 5 or more years of Salesforce developer work, and Rahul reports basic, mostly assisted coding. The remote label says US, and India eligibility, sponsorship and pay are unknown. Location alone does not reject it (decision 207). Applications stay deferred (decision 221).

**Largest conditional stakes** (conditional risks, not proven failures):
1. **Developer and community usage may not reach Salesforce as account level pipeline.** Size 5, impact 5; inferred (rv-02, rv-09).
2. **General vision models and coding agents may shift demand away from custom training and labeling.** Size 5, impact 5; inferred (rv-14, rv-25).
3. **Credit use may be hard to predict and costly at scale.** Size 4, impact 4; observed meters, inferred effect (rv-06, rv-18).

**Immediate scope.** Secfix remains the active demonstration. Roboflow stays a research case. Public data cannot show conversion, churn or sales results.

## 2. Company at a glance

| Item | What is known | Label and source |
| --- | --- | --- |
| What it is | Platform for computer vision: Annotate, Train, Workflows, Deploy, Analyze, Universe (public datasets and models), Agent, AI1 Camera hardware; open source supervision, inference, rf-detr | observed, rb-01 |
| Vertical | Computer vision developer tools and infrastructure (see section 5) | rb-01 |
| Who buys | Developers and machine learning engineers; manufacturers, railways, builders and robotics firms (Rivian, Pella, Chobani, BNSF, USG named) | claimed, rb-10 |
| Scale | 2M+ developers, 80,000 organizations (homepage); 1M+ developers (posting); conflict | claimed, rb-02 |
| Funding | Series B 40M dollars led by GV (reported 2024-11-19); total 61 to 63M; valuation about 300M from secondary sites only | claimed, rb-03 |
| Team | 156, 118, 100 and 50 to 100 from different sources | conflict, rb-04 |
| Location | Fully distributed; hubs in New York City, San Francisco and Brazil; headquarters Des Moines per the posting record | claimed, rb-05 |
| Pricing | Free 0 (10 credits a month); Core 39 dollars a month (10 credits included, packs from 3.90 to 2.86 per credit); Enterprise custom; running Inference on your own hardware is free | observed, rb-08, rv-06 |
| Pricing conflict | Search excerpts say Core 79 or 99 dollars; the page read directly says 39 | conflict, rv-08 |
| Licensing | Commercial license for Ultralytics origin YOLO models included on cloud; self hosting needs an Enterprise add-on; RF-DETR mostly Apache 2.0 | observed, rv-16 |
| Open roles | 39, including 14 in GTM and six in Roboflow Labs in San Francisco | observed, rv-05 |
| Reviews | G2 about 4.7 from about 155 reviews (excerpt); complaints about credit predictability and cost at scale | third party review excerpts, full reviews not inspected, rv-18 |

## 3. What they are trying to achieve

- **Make the world programmable with vision.** The mission statement in the posting and the homepage tagline "AI for the physical world" (rv-09, posting). Claimed.
- **Move beyond tools to the base layer of physical AI.** The Labs post says Roboflow is "building the visual cortex for artificial intelligence" and sells data, evaluations and model distribution to frontier labs (rv-14). Observed post, company claim.
- **Be where coding agents build vision apps.** The homepage offers "Give your agent vision" with Claude, Cursor, ChatGPT and Codex buttons, a server and skills (rv-25). Observed.
- **Grow enterprise.** New sales leadership, enterprise and strategic account executives, sales and revenue operations analysts and this systems role (rv-05). Inferred.
- **Why hire a GTM Systems Engineer now (inferred):** the posting says "As our sales team grows, the systems you ship will shape how quickly new reps ramp, how accurately we forecast, and how cleanly accounts move from a first land to enterprise-wide expansion." The developer led motion is meeting enterprise sales process.

## 4. Customers and buying situations

**Segments named:** manufacturing and industrial operators (USG, Pella, American Woodmark), logistics and rail (BNSF), robotics (Peer Robotics, Almond), construction and engineering, media and sport, healthcare, research (rv-11). Plus individual developers and small teams.

**How a purchase happens (observed and inferred):** a developer signs up free, uses open models or hosted tools and credits, upgrades to Core, and buys credit packs; larger accounts buy Enterprise with SLA, data sovereignty, labeling and edge deployment add-ons (pricing page, rv-06). Operations or technology leaders sign customer stories (BNSF assistant vice president of technology, Pella vice president and chief information officer).

**Who decides (inferred):** developer or engineer as user and first champion; an operations or technology leader for site wide rollouts; security reviewers at larger accounts. No source names the approver. Not filled from imagination.

**Review excerpts (small sample; full reviews blocked and not inspected):** praise for Universe pre trained models, templates and augmentation; complaints that credit use is not clear in advance, that cost rises with large datasets, and that weights download needed a paid plan (rv-18). The last complaint conflicts with the current pricing page.

**Funnel actions visible:** free signup without a card, free credits that reset monthly, Core upgrade, credit packs, book a demo, talk to sales. Activation, conversion and retention are unknown (rn-07).

**What keeps customers (inferred):** models, datasets and workflows live inside the platform and deployments run on devices; Ultralytics says value grows as more of the workflow moves onto the platform and tells buyers to test export paths early (rv-21).

## 5. Market and competitors

**The vertical: computer vision developer tools and infrastructure.** Computer vision software that lets teams find, label, train, deploy and monitor models that read images and video. How it differs from other verticals studied so far:
- **Versus agent integration infrastructure (Nango):** that buyer is an engineer wiring software to software and the product never leaves the cloud. Here the output often runs on cameras and edge devices at physical sites, so deals involve hardware, sites and operations leaders as well as developers.
- **Versus fleet maintenance software (Fleetio):** that buyer is a fleet manager and the product is a system of record priced per vehicle. Here the product is a toolchain priced in credits (compute), and a large part of the value is free open source and open models.
- **Distinct features of this vertical:** open models and licensing (AGPL versus Apache) shape what can be sold; foundation and vision language models may replace custom training; labeling is a separate budget line with its own vendors; a bottom up community and a top down enterprise motion run at once.

**Detailed comparison set (rival pages, interested; none confirmed as stage peers):**

| Alternative | Offer and price | Edge or limit | Label and source |
| --- | --- | --- | --- |
| Encord | Managed annotation for complex data (video, medical, sensor); on request | Strong for large teams; narrower on training and deployment | excerpt, rv-24 |
| Labelbox | Enterprise annotation and data curation with services | Label quality and review; training needs other tools | excerpt, rv-19 |
| V7 Darwin | Annotation with automation; medical and scientific | Ultralytics says focus moved to document AI | excerpt, rv-21 |
| Ultralytics Platform | Open YOLO models plus platform launched March 2026 (self described) | Also supplies models Roboflow licenses; shorter record | read, rv-21 |
| CVAT and Label Studio | Free open source annotation | No per image fees; the team owns running it | excerpt, rv-24 |
| Picsellia | Full lifecycle, on premise or hybrid, ISO 27001 (self described) | Claims Roboflow is cloud only, which the pricing page partly contradicts | read, rv-19, rv-20 |

Wider list of 16 in `vertical-research/competitors-long-list.yaml`; Scale AI also overlaps Roboflow Labs. Pricing units differ (credits, per seat, per image, quotes), so no cost comparison is made.

**Frame readings (condensed):** *Strategy:* own the developer starting point, monetize hosted compute, licensing and enterprise, and extend into data and evaluations. *Strengths:* community reach (supervision 51.6K stars), open models, named industrial customers, very high content cadence. *Weaknesses to test:* credit predictability, thin quantified proof. *Opportunities:* agent builders, edge and hardware, frontier lab data. *Threats:* general models, open source free substitutes, Ultralytics as both supplier and rival. *Growth loop:* open source and public Universe projects feed signups; whether customers' use brings more developers is not evidenced. *Assumption map, weakest evidence:* that free reach converts to paid; that labeling demand holds; that credit pricing suits enterprise.

**Beliefs the category takes for granted and what would break them:** more labeled data means better models (foundation models may reduce need); one model per task (agents may call general models); open source is a funnel (needs conversion data). **Blind spots:** free to paid conversion, credit overage, churn, which free users become enterprise accounts (rn-07). **Product gaps:** four recorded with competing explanations in `vertical-research/product-gaps.yaml`; none treated as open without checking the product (two are contradicted by the current pricing page).

**Not reachable:** G2 pages, Reddit, full Hacker News threads, X, LinkedIn, rival pricing and changelogs.

## 6. The role and what the employer needs

**The role:** GTM Systems Engineer, GTM department, NY, SF or Remote (US), full time, published 2026-10-31, pay not shown, reports to the Revenue Operations lead. Duties: build Salesforce (Apex, Lightning Web Components, Flows, custom objects) from revenue operations designs; data models for account hierarchies, product catalog, territories and handoffs; forecast stage gates and pipeline snapshots; programmatic reporting with SQL and BigQuery; data quality and deduplication; integrations and migrations as tools are retired; partner and marketplace attribution; variable compensation data; control point for AI agents in the stack; lead routing support (posting-snapshot.md, observed).

**What the employer needs (inferred):** a builder who can turn revenue operations designs into tested, source controlled Salesforce systems, not a growth strategist. The role starts "under the direction of the Revenue Operations team" and grows into owning the architecture.

**Application rules:** a technical assessment, a role relevant project and references; the posting says to stand out by writing about something built with Roboflow or contributing to its open source. No contact rule, deadline or work authorization statement. Rahul sends anything; nothing is drafted.

**Rahul fit map (requirement, evidence, status). Not applicant readiness:**

| Requirement | What exists | Status |
| --- | --- | --- |
| 5+ years on Salesforce as admin or developer; Apex and Lightning Web Components | None; basic assisted coding | gap |
| 5+ years supporting revenue or sales operations | None | gap |
| SQL and a warehouse (BigQuery, Snowflake) | Not recorded | unknown |
| LLM workflows and AI coding agents | Assisted coding with agents; Secfix demonstration | partial |
| Territories, forecasting, compensation concepts | Not recorded | unknown |
| Developer first or PLG experience (preferred) | None | gap |
| Project showing something built with Roboflow or contributing to open source | Available to do; free tier exists | open opportunity |
| Remote (US) label; India | Rahul is in India; exception and sponsorship unknown | unknown (not a rejection) |

## 7. Ranked problems and gaps

Ranks use size plus impact only, then higher impact, then higher size. Scores describe stakes **if the problem is material**. Full records in `problems-and-builds.yaml`.

| Rank | Problem or risk | Size | Impact | Evidence label |
| --- | --- | --- | --- | --- |
| 1 | Developer and community usage may not reach Salesforce as account level pipeline signals | 5 | 5 | inferred |
| 2 | General vision models and coding agents may shift demand away from custom training and labeling | 5 | 5 | inferred |
| 3 | Credit use may be hard to predict before training, and costly at scale | 4 | 4 | observed meters, inferred effect |
| 4 | Account structure, territories, handoffs and forecast gates may lag a scaling sales organisation | 4 | 4 | inferred from posting |
| 5 | The widening business (platform, models, hardware, Labs) needs separate revenue models in the systems | 3 | 4 | observed widening, inferred effect |
| 6 | Data licensing on by default for Free and Core may weigh on enterprise trust | 3 | 4 | observed default, unknown extent |
| 7 | AGPL coverage sold alongside Apache promotion may confuse buyers; one comment disputes the open source framing | 4 | 3 | observed split, one anonymous comment |
| 8 | Customer proof is logos with few quantified outcomes | 3 | 3 | observed |
| 9 | Partner and marketplace revenue may lack trusted attribution | 3 | 3 | inferred from posting |
| 10 | Public price and scale figures conflict across pages | 2 | 3 | observed conflicts |

**1. Usage to account signal.** Supports: homepage reach (80,000 organizations, supervision 51.6K stars), free signup, hosted credits, and a posting that asks the hire to own data quality, handoffs and attribution (rv-02, rv-09). Requested work is not proof of failure. Mechanism: accounts that hit limits or go to production are seen late. Strongest alternative: tools already join this. Evidence that would settle it: the current stack and how enterprise deals were found.

**2. Demand shift.** Supports: Roboflow itself hosts general models (SAM 3, Qwen3-VL), sells an agent interface and launched Labs for frontier lab data (rv-07, rv-14, rv-25). Strongest alternative: Roboflow adapts and says its core business is exploding. Settles it: revenue by product line, unknown.

**3. Credit predictability.** Supports: meters per image and stream hour, credits that do not roll over, two reviewer excerpts, a count of 24 mentions of expensive (rv-06, rv-07, rv-18). Pricing figures also conflict (rv-08). Strongest alternative: published rates, a free tier, volume discounts. Settles it: support and sales notes.

**4 to 10** are recorded in `problems-and-builds.yaml` with claim references.

### Adversarial test result
Problems 1 and 2 survived narrowed to conditional mechanisms; problem 3 survived weakened (`vertical-research/adversarial-test.yaml`). The specificity test: swapping in Nango or Fleetio breaks problem 1 (no physical sites, no open source credits) and problem 2 (labeling and training demand is specific to vision), so these depend on Roboflow facts.

## 8. Conditional build proposals and the evidence decision

No build starts from these. A high impact risk does not prove an unmet need. Existing tools and manual decisions are the baseline.

**Concrete workflow to diagnose.** A developer opens a free workspace, trains a model, deploys a camera stream and reaches a credit limit. Current monitoring is unknown; someone or an existing system may already notice. First test: does Roboflow already have this view?

### Problem 1: Developer signal to account pipeline system
- **Decision:** which accounts deserve a human conversation, a nudge or nothing.
- **System:** public signals (organizations behind supervision, rf-detr and inference stargazers and contributors, issues, Universe public projects, forum posts) resolved to companies, scored for fit and intent, written as ranked review queues in Salesforce with evidence links, a log of what was shown and a holdout.
- **Existing alternative:** product analytics and sales judgement (unknown).
- **Access:** level one real usage and Salesforce data (needs company access); level two public proxies; level three synthetic events, labelled.
- **What is hard:** identity resolution from a handle to a company; separating curiosity from production use; no labelled wins; causal measurement.
- **Baseline:** unknown. **Failure:** hobbyists scored as intent; double counted organizations. **Stop:** a join already exists or volume is too low.
- **Learning needed:** Salesforce data model and Apex, identity matching, experiment design, BigQuery (a gap, not a reason to reduce scope).
- **Link to the posting:** the portfolio proof matches the posting's advice to write about something built with Roboflow.

### Problem 3: Credit cost forecast and replay engine
- **Decision:** whether published rates are predictable and which buyers pay more than expected.
- **System:** replay labelled workloads (training, augmentation, hosted inference per image and per stream hour) through the credit rates and flag where free self hosting or rivals cost less.
- **Access:** level two published rates and level three synthetic workloads. **Hard:** realistic workloads, unlike units, the price conflict across sources. **Stop:** an in product estimate already exists.

### Problem 2: no build justified yet
A market mix shift; only company revenue by product line can size it.

**Three tests, kept separate:** commercial (needs company data), policy (compare with a simple rule), technical (fixture replay and recovery). None was executed. Departures from rank: build 3 is concrete from public pages; ranks 2 and 4 need private data.

## 9. Content and channels

Sample read: blog index (12 titles, November 9 to 13, 2026), Labs launch post, homepage, customers page, licensing page. Nothing watched; no social feed reached; grades apply to the sample only (`content-analysis.yaml`).
- **Blog:** strong for the sample; two to three buyer specific how to posts a day (defect detection, camera setup, regression tests, video to dataset); substance not read; confidence low to medium (rv-15).
- **Customer stories:** mixed; 15 stories, three with described results, none with numbers (rv-11).
- **Open source:** strong for reach (supervision 51.6K stars); conversion unknown.
- **Labs launch post:** mixed; direction without numbers (rv-14).
- **Not assessed:** events (Visual Intelligence Summit October 22), X, LinkedIn, YouTube.
- **Not established:** traffic, leads, which channel yields paying accounts.

## 10. Open questions, reclassified candidates and next actions

**Unknown, with how to find out:**
- Pay, India eligibility, sponsorship, applicant count, hiring manager: not on the posting; do not ask cold (decision 223).
- Free to paid conversion, enterprise pipeline, churn, credit overage: company data only.
- Current sales tools beyond Salesforce, Outreach, BigQuery named in the posting: not found.
- Whether Salesforce already holds usage data: unknown; matters for problem 1.
- G2 full reviews, Reddit, X, LinkedIn: retry with a browser.
- Rahul's Salesforce, SQL and degree facts: his answers.

**Next action.** Rahul reads sections 1, 6 and 8. If Roboflow stays interesting, decide whether a free account and a small public project built with Roboflow is worth doing as proof of work, since the posting says it is the best way to stand out. No company is contacted, no account is created and no paid source is used by this study.

## 11. Source map and research record

**Status:** first pass, November 14, 2026. No independent review, no checker run, no gate. Opened in full: posting feed, pricing, homepage, customers page, blog index, licensing page, Labs launch post, Picsellia and Ultralytics comparison pages. Everything else is a search excerpt. G2 returned 403.

**Where each kind of fact lives** (under [company-research/roboflow](../company-research/roboflow/)): `company.yaml`, `opportunity.yaml`, `posting-snapshot.md`, `raw/` (job board feed), `vertical-research/` (sources 18, claims 25, findings 9, competitors 16, product gaps 4, adversarial test), `content-analysis.yaml`, `problems-and-builds.yaml` (10 problems, 2 builds, 1 no-build).

**Known conflicts kept:** Core price (39 versus 79 or 99 dollars); developers (1M versus 2M); headcount (50 to 156); Series B date (2024 versus 2025); rival claim of cloud only versus the pricing page; weights download complaint versus current free plan.

## Evidence review note

Reviewed existing records on 2026-11-14T19:42:20. This is a bounded document review, not fresh web verification or a passed company-study gate. Source dates and retrieval limits above remain controlling. Two fresh reviewers checked supplied excerpts but could not independently open files because the workspace read guard rejected their commands; no independent full-study pass is claimed.

Supporting sources: [company facts](../company-research/roboflow/company.yaml), [role record](../company-research/roboflow/opportunity.yaml), [saved posting](../company-research/roboflow/posting-snapshot.md), [source ledger](../company-research/roboflow/vertical-research/sources.yaml), [market claims](../company-research/roboflow/vertical-research/claims.yaml), [market findings](../company-research/roboflow/vertical-research/findings.yaml). Older supporting interpretations may retain the overstatements corrected here; their underlying evidence, rather than their conclusions, controls.

Remaining limits: no study manifest, completed formal gate or passed research-stage review was found for this batch. Existing problem rankings remain hypotheses, not measured losses. Proposed demonstrations are conditional designs, not evidence Rahul has built or operated them. Secfix remains the active demonstration; applications and a second company build remain deferred.
