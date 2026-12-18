# GTM repos against the LinkedIn and X roadmap

Compared 2026-12-11: `Work/condensed/linkedin-x-gtm-roadmap.md` (ChatGPT advice) against the GTM repos in `.machine/archive/repos/`. The two Jev tools are not GTM repos and are left out.

**Limits.** Repo claims come from the flow files in `Brain/MACHINE/gtm-map/repos/` (2026-10-30), which opened only part of each repo. ColdIQ and gtm-flywheel have no flow file; they rest on their grade notes in `repos.yaml`. "Not found" means not found in what was read. Repo performance numbers are the authors' own and unverified. Nothing was run.

## Conclusions

1. The repos agree with how the roadmap says a system should work: connected steps, verify data, score before writing, a person approves before sending, learn from results.
2. The repos are far deeper than the roadmap on **how** to build: scoring formulas, data source order, cost caps, quality gates, failure handling. The roadmap has the task list and no method.
3. The roadmap is wider than most repos on **what** GTM covers. The code and pipeline repos sit almost entirely in finding, scoring and contacting accounts. Customer success and analytics appear mainly in the large catalogs.
4. The repos do not answer the roadmap's own goal. None of the files read tells a candidate how to get hired through proof of work. Their audience is a company or founder selling a product.
5. The headline "One person. An entire GTM engine." gets no direct support. The repos show one operator with an agent doing much of outbound, but they keep people on approvals, replies and calls.
6. Do not build the seven flagship parts from nothing. Most have a working or written method to copy (table "Flagship parts").

## Same

| Point in the roadmap | What the repos say | Where | Evidence |
|---|---|---|---|
| Human approves outreach, then send | Draft stays unapproved until a person says yes; some repos never send at all | gtm-eng-skills, gtm-signal-scoring, coldoutboundskills (person presses Start), swan, extruct, starter kit | read |
| Value is in connected workflows | Each stage hands a file or record to the next; replies feed back into targeting | coldoutboundskills, extruct, starter kit, gtm-strategist | read |
| 500 wrong contacts is a failed system | Email validation gate, quality gate, live website check, list grade A to F | coldoutboundskills, gtm-eng-skills, gtm-agents | read |
| Separate evidence from noise | At least 2 signals under 90 days old; at least 3 cited quotes per signal; confirmed kept apart from inferred | gtm-agents, gtm-eng-skills | read |
| Pick a few workflows, do not automate all | One signal per loop; change one thing per experiment; pilot a small slice before the full paid run | LeadMagic, coldoutboundskills, gtm-eng-skills | read |
| Judge outcomes, not volume | Positive reply rate, meetings per 100 contacts, tier against win rate | coldoutboundskills, gtm-strategist, starter kit | read |
| Strategy and positioning need human judgment | Agent asks the user and stops on empty inputs; person confirms hypotheses and edits | gtm-strategist, extruct, starter kit | read |
| Customer profile first | Every pipeline starts from a profile or context file | all repos with a flow file | read |
| Pretend nothing, claim only what has proof | Never fabricate facts; every proof point traces to a real win; no invented numbers | gtm-agents, extruct, starter kit | read |

## Different

| Topic | Roadmap | Repos | Where | Evidence |
|---|---|---|---|---|
| Aim | Get hired | Win customers | all | read |
| Unit of work | 238 tasks under 10 functions, by usual owner | Skills and pipelines by job to be done; swan has 19 categories, LeadMagic 25 | swan, LeadMagic | read |
| Rating of work | Automate, AI-assisted, human-led, hybrid per task | No such rating. The split shows in the design: script, model call, or human gate | gtm-eng-skills, gtm-signal-scoring | inferred |
| Scoring accounts | "Score and prioritize" | Explicit formulas and tiers, with signal decay and exclusions that override the score | LeadMagic, starter kit, gtm-eng-skills, gtm-signal-scoring | read |
| Who scores | AI-assisted | Mostly plain scripts and rules; the model reads pages and drafts | gtm-signal-scoring, gtm-eng-skills, coldoutboundskills (small model as judge) | read |
| Copy | AI-assisted personalized outreach | Not agreed: one repo renders a fixed template with no model per row, another writes lines per lead with parallel agents, another asks for 1 draft per path | extruct, coldoutboundskills, gtm-eng-skills | read |
| Cost | Lists cost as a priority test, no method | Credit cap per row, cheapest provider first, show cost and wait for a yes | LeadMagic, gtm-agents, gtm-eng-skills, extruct | read |
| Sending setup | Not in the flagship parts | Domains, inboxes, about 2 weeks of warmup, spam checks, before any send | coldoutboundskills | read for the skill list, inferred for bodies |
| Failure handling | "What can go wrong" as a thing to show | Concrete: no automatic retry after an unclear send, never send twice, 60 second undo, approval limit per hour | gtm-eng-skills, gtm-signal-scoring | read |
| Order of work | Positioning, map, classify, company, build | Method repo goes foundations, research, validation, product, pricing, positioning, launch, then sales | gtm-strategist | read |
| Content and brand | LinkedIn first, a documentary of the build | Present as company marketing or founder brand, not as job proof | gtm-strategist, swan, LeadMagic | inferred |

## Flagship parts: what to copy

| Roadmap part | Copy from | What is there |
|---|---|---|
| Market intelligence | extruct (market research, competitor monitoring) | Thin: bodies mostly unread |
| Customer intelligence | gtm-eng-skills signal discovery; gtm-strategist customer archetype | Won against lost accounts, lift per signal; confidence level from sample size |
| Account research | extruct account research; swan research; starter kit account research | Cited brief with buyers, signals and an honest verdict; "no datable why now, do not reach out" |
| Acquisition | coldoutboundskills | Strategy, list, copy rules, draft campaign |
| Qualification | LeadMagic ICP and signal scoring; gtm-signal-scoring | Weights and tiers; running backend with rules in YAML |
| Revenue operations | gtm-signal-scoring; swan RevOps skills | Routing, approval, customer system sync (HubSpot, Attio) |
| Measurement | coldoutboundskills reply scoring; starter kit weekly update | 21 day positive reply rate; weekly refresh with confirmed edits |

## Coverage of the 10 functions

| Function | Repo coverage | Strongest source |
|---|---|---|
| 1. Strategy and planning | Method repo and catalogs; little in code | gtm-strategist |
| 2. Market and competitive intelligence | Several, mostly per account rather than whole market | extruct, swan, gtm-strategist |
| 3. Product marketing and positioning | Written skills only | gtm-strategist, swan |
| 4. Demand generation | Catalog breadth, little read | swan ads and account based skills, gtm-agents |
| 5. Prospecting and lead generation | Deepest area | coldoutboundskills, gtm-eng-skills |
| 6. Sales development and qualification | Deep | gtm-signal-scoring, LeadMagic, coldoutboundskills |
| 7. Sales and deal execution | Written skills only | swan deals, gtm-strategist sales |
| 8. Revenue operations and systems | One running backend plus written skills | gtm-signal-scoring, swan |
| 9. Customer success and expansion | Catalog names, bodies unread | gtm-agents, LeadMagic |
| 10. Analytics and performance | Narrow where read (reply and campaign results) | coldoutboundskills, starter kit |

## What this means for the next step

- The roadmap's next step (merge, connect and classify 238 tasks) is not needed before the first build. The repos already show the connected path for prospecting and qualification. This is a judgment, not a repo claim.
- Smallest first demonstration the repos support: signal discovery or account scoring on one real company with public data, ending in a draft a person approves. The Secfix account scoring demonstration already exists (synthetic data, not yet inspected by Rahul), so inspect it before building another.
- Sending anything real needs the sending setup above and money. A demonstration can stop at the draft.
