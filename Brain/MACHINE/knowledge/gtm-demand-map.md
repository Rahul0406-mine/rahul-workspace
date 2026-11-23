---
created: 2026-11-13
type: study note
project: job-hunt
status: second pass 2026-11-13, limits measured and corrected (section 11); counts reproduced by scripts in Building/gtm-demand-map/scripts
---
# What GTM Engineer roles demand: a map of the ocean

Purpose: show the structure behind the long lists. After reading this you should be able to look at any posting and say which territories it asks for, how deep, and what it costs you to enter each one.

## 1. The finding in five lines

1. The demand is not one list. It is **six territories** plus a layer of working habits. Each territory is a bundle of skills that appear in the same jobs.
2. A typical job asks for **three or four territories at once** (181 of 302 jobs require three or more). Nobody asks for one tool.
3. One bundle sits in the middle of almost everything: **customer relationship system and revenue operations, automation and code, outbound, and artificial intelligence agents**. About 66 jobs require all four (the exact count moves with how the territories are defined, section 11); every other territory adds to that centre.
4. Jobs do not fall into clean boxes. When I grouped the 302 jobs into families, the groups shifted from run to run (agreement score 0.17, where 1.0 is identical). The skill bundles were steadier (0.35). So read the territories as the stable shape and the "job leanings" in section 5 as tendencies, not categories.
5. The ocean is wide but shallow at the edges: 92 skills were counted, and 13 of them appear in fewer than 12 jobs each. Depth matters in the middle; the edges are optional.

## 2. Where the numbers come from

| Collection | What it is | Used for |
| --- | --- | --- |
| 302 jobs (October 25, 2026) | Distinct GTM Engineer family jobs at 245 companies, full text, scripted skill matching, archived at `archive/Job Hunt Before Nov/Work/job-hunt/skills-ranking/` | territories, combinations, seniority, years, pay |
| 82 core postings (November 1 to 11) | Reviewed postings in `Work/job-hunt/job-postings/current-postings.jsonl` with tools named and focus tags | cross-check of tools and focus |
| 11 researched companies | Master documents in `Work/job-hunt/master_docs/` | how the territories show up in real roles (section 6) |

The measured error of each step, and what was corrected after checking, is in section 11. Short version: matching is about 92% precise on the skill and 97% on the label; the one large dictionary hole (Make) is fixed; the tiers of the map survive the checks; the exact bundle counts do not and are given as rough sizes.

## 3. The six territories

Share of the 302 jobs that **require** the territory (at least one of its skills under a required label), and the share that mention it anywhere.

| Territory | Required | Mentioned | What it is |
| --- | --- | --- | --- |
| Customer relationship system, revenue operations and reporting | 67% | 93% | Owning the system of record: accounts, contacts, pipeline stages, scoring, routing, reporting, clean data |
| Automation and integration plumbing | 56% | 79% | Connecting systems: programming interfaces, webhooks, workflow tools, and the code (Python, database queries, JavaScript) that holds it together |
| Outbound and prospecting | 50% | 88% | Finding and reaching buyers: enrichment, target definition, signals, sequencing, deliverability |
| Artificial intelligence agents and software engineering | 50% | 79% | Building agents and language model steps, with engineering habits (version control, tests, cloud) |
| Data stack | 26% | 51% | Warehouse, pipelines and modelling: Snowflake, BigQuery, dbt, extract and load tools |
| Growth and web | 24% | 62% | Experiments, attribution, search content, front end, product analytics |

What each one looks like in the job text, with the most common skills (number of the 302 jobs naming them):

**Customer relationship system, revenue operations and reporting.** Revenue operations knowledge 224, reporting and dashboards 178, any customer relationship system 177, Salesforce 172, HubSpot 119, data quality and deduplication 114, pipeline and funnel metrics 109. Sentences: "Strong Salesforce experience, including data governance"; "Hands-on experience implementing and structuring a CRM, including account and opportunity data models, pipeline stages, required fields, routing, process hygiene, and reporting."

**Automation and integration plumbing.** Workflow automation 271, programming interfaces and integrations 258, Python 134, database queries (SQL) 133, JavaScript or TypeScript 110, webhooks 109, n8n 107, Zapier 87, Make 55 (corrected from 4, section 11). Sentences: "You can connect two systems with no native integration"; "Ability to write light Python or JavaScript when needed." This is the territory where code depth varies most, from no-code to daily engineering.

**Outbound and prospecting.** Data enrichment 187, Clay 166, outbound and development-representative motion 163, target-customer definition 143, intent signals 59, Apollo 56, deliverability and sequencing 49. Sentence: "Direct experience building workflows in Clay and LeanData."

**Artificial intelligence agents and software engineering.** Agents 143, language models and prompt writing 136, software engineering practices 101, Claude or Claude Code 91, Model Context Protocol 32, Cursor 32, Git 29. Sentences: "You build with AI agents daily, not just drafting with them"; "You have personally operated something unattended."

**Data stack.** Data modelling 82, extract and load pipelines 58, Snowflake 50, dashboards tools 30, BigQuery 22, dbt 19. Appears as a requirement mainly where the role sits near a data team.

**Growth and web.** Experiments 114, attribution and funnel analytics 91, search content 28, React 21, Vercel, Supabase or Next.js 12, product analytics 11. Heavy in roles that treat growth as a product (Nango, Vercel, Rippling).

**Working habits layer** (not a territory, everyone asks): startup ownership and ambiguity 72%, cross-functional collaboration 67%, communication 48%, documentation and enablement 47%, project management 46%. These are asked as traits and almost never tested by tool; the interview or take-home is where they show.

## 4. How the territories combine

Required together, number of the 302 jobs:

| Pair | Jobs |
| --- | --- |
| Customer relationship system + automation | 142 |
| Outbound + customer relationship system | 131 |
| Customer relationship system + artificial intelligence | 122 |
| Automation + artificial intelligence | 116 |
| Outbound + automation | 104 |
| Outbound + artificial intelligence | 92 |
| Customer relationship system + data stack | 71 |
| Data stack with growth and web | 21 (rarest pair) |

Number of territories required per job: none 51 (descriptions with few explicit requirements), one 30, two 40, three 67, four 68, five 36, six 10. Most common full bundles: customer relationship + automation + outbound + artificial intelligence (27), the same plus data stack (20), customer relationship + automation + artificial intelligence (19), customer relationship + automation + outbound (13).

Reading: the middle is a four-way bundle. Data stack and growth are add-ons, found in a quarter of jobs, and usually travel with a larger bundle.

The November set agrees. Of the 82 core postings, tools named: SQL 48, Python 45, Clay 44, HubSpot 40, Salesforce 33, n8n 27, Claude 25, JavaScript 22, Zapier 20, Make 18. Focus tags: code and pipelines 67, customer relationship operations 64, agents 49, outbound 36, enrichment 35, product growth 8, internal tooling 7. Code is more prominent in the reviewed November set than in the October ranking. Recounting territory mentions on the 79 November postings with usable text (three of the 82 were never fetched), the order matches October: customer relationship system 91%, artificial intelligence 95%, outbound 87%, automation 82%, growth and web 61%, data stack 42% (October 93, 79, 88, 79, 62, 51). Artificial intelligence is the one clear rise, and a typical November posting mentions five of the six territories.

## 5. Job leanings (tendencies, not boxes)

Grouping the 302 jobs by which skills sit together gave six leanings. They overlap, and a re-run moves the borders, so use them as a way to recognise a posting, not to count the market. Sizes are from one run.

| Leaning | Size | Skills that stand out | Example roles |
| --- | --- | --- | --- |
| Outbound machine builder | 40 | Clay 90%, outbound motion 92%, Apollo 68%, deliverability 60%, Instantly and Smartlead | Oritain, NetVendor, Perk, Forgepoint, Stuut |
| Revenue systems engineer | 71 | software engineering 62%, data modelling 55%, Snowflake 41%, quoting and billing systems 32%, Salesforce 73% | OpenAI (GTM backend), SentinelOne, Grow Therapy, SPS Commerce |
| Web and product growth builder | 34 | React 56%, Cursor 47%, search content 38%, TypeScript 56%, Vercel stack | Vercel, Rippling, ScyllaDB, Hiya |
| Customer system and data operator | 80 | customer system administration 59%, reporting 79%, SQL 62%, Python 60%, webhooks 56% | Inferact, Genspark, Popmenu, Transmit Security |
| No-code automation specialist | 38 | no-code 82%, Zapier 63%, n8n 53%, revenue operations 87% | Attio (forward deployed), Levanta, SalesCaptain |
| Growth strategist and experimenter | 39 | experimentation 54%, target-customer definition 74%, attribution 41%, outbound 69% | Pigment, Holistic AI, Suger.io, BackOps-AI |

## 6. How the 11 researched companies sit on the map

Reading from the role sections of the master documents (checked against each saved posting text by counting dictionary hits per territory; BetterContact and Secfix have no usable saved snapshot, so those two rest on my reading of the master document):

| Company | Pull | Main territories | Notable demand beyond the list |
| --- | --- | --- | --- |
| Secfix | Code first, fresh graduate | Automation and code, data layer, artificial intelligence | Logging, rate limits, scheduled jobs; a live coding interview |
| Freed | Internal systems | Customer relationship, automation, data | Alerts, error handling, logging for every automation |
| Fleetio | Operate a large stack | Outbound, automation, customer relationship | Five or more years; training outbound teams |
| Blackwall | Outbound as a measured system | Outbound, customer relationship, artificial intelligence, data science | Propensity models, evaluation and guardrails |
| CaptivateIQ | Agents inside a sales team | Outbound, artificial intelligence, experiments | Writing the prompts and frameworks agents use |
| Chainalysis | Trustworthy seller context | Outbound, artificial intelligence, evidence | Source references and quality controls |
| Magic | Programmatic outbound in an in-person market | Outbound, deliverability, data enrichment | Domain context (restaurants); distributed systems |
| BetterContact | Signals and lifecycle | Outbound, automation, customer relationship | Production proof; a live two paragraph argument |
| Runware | Product usage feeding sales | Outbound (enrichment, deliverability), automation, customer relationship, usage data | Usage signals, evaluation of output quality, monitoring |
| Nango | Growth inside the product | Growth and web, artificial intelligence and engineering, customer relationship | TypeScript and shipping product features |
| Mudita Studios | Marketing generalist | Growth and web, customer relationship system, AI coding tools | Channels beyond systems (ads, social, content) |

Demands that the territories and the October counts do not capture, but the company work shows: reliability and monitoring, evaluating artificial intelligence output, product usage signals, evidence and source quality, industry context, and deliverability beyond tool names. See `gtm-roles-company-vs-job-analysis.md`.

## 7. Seniority, experience and pay

Rough, from text patterns; the pattern for years is crude (smallest "N years" mention in the text).

- Titles: 228 of 302 have no level word; 37 senior, 22 lead or head, 10 founding, 3 junior, 2 intern. Entry titles are about 2%.
- Years: re-extracted with a context-aware method (section 11). 203 of 302 October jobs (67%) name years; taking the first stated minimum, 23% ask two or fewer, 30% ask three or four, 47% ask five or more. In the 79 usable November postings, 48 name years: 27% two or fewer, 40% three or four, 33% five or more. About a quarter of jobs that name years accept two or fewer.
- Pay stated in 123 of the 302 (US-heavy, disclosure-biased, currencies and bonus mixed): the lowest figure named has a median of about 132 thousand, quartiles 114 and 160 thousand. In the November set 24 of 82 state pay.
- Founding and lead titles list fewer required territories (about 1.5) than senior titles (about 3.2); small companies ask for breadth by attitude, larger ones by list.

## 8. Where Rahul stands (assessment, not applicant readiness)

Facts used: no employment or internship experience; basic, mostly assisted coding; daily Claude Code use; Secfix demonstration pending his review; zero tool spend (DEC-212); a local customer relationship tool (Twenty) installed.

| Territory | Cost to enter with free tools | Standing today |
| --- | --- | --- |
| Customer relationship system, revenue operations | Low: HubSpot free tier, Twenty, free Salesforce developer org; the thinking (data models, routing, scoring) is free | Not shown; Secfix touches scoring on synthetic data |
| Automation and plumbing | Low: self-hosted n8n, Python and SQLite or Postgres on this machine | Basic coding; no inspected project yet |
| Artificial intelligence agents and engineering | Lowest: already used daily | Partial; has not shown he can explain and change what the assistant writes |
| Outbound and prospecting | Medium: Clay, Apollo, Instantly are paid; free plans and hand-built enrichment limit what can be shown | Not recorded |
| Data stack | Medium: local database and open source dbt possible; warehouses are paid | Not recorded; asked in a quarter of jobs |
| Growth and web | Medium: TypeScript and a small web app are free; analytics tools have free tiers | Not recorded |

The pattern that follows: the three cheapest territories (customer relationship system, automation, agents) are also the middle of the bundle and appear in 116 to 142 jobs in pairs. Outbound is half the market and the costliest to show without paid tools, so it needs a deliberate plan (public data, synthetic data, free tiers). Data stack and growth are add-ons to leave for later. Choosing which bundle to prove first is Rahul's decision; this section only lays out cost and coverage.

The experience gate is real: only about a quarter of jobs naming years accept two or fewer, and entry titles are rare. That favours the small founding and fresh graduate roles (Secfix type) and proof of work over resumes.

## 9. How to navigate a new posting

1. Mark which of the six territories it requires, using the lists in section 3.
2. Find its bundle in section 4; a four-way centre bundle is the common case.
3. Find the closest leaning in section 5 or the closest company in section 6.
4. Look for the demands outside the counts (end of section 6): reliability, evaluation, usage signals, evidence, industry.
5. Check years, level word and pay (section 7) before spending time.

## 10. What I would check next

- Add the territory members the dictionary still lacks: reliability and monitoring, evaluation of language model output, product usage signals.
- Test whether territories predict pay or years once more text is clean.
- Measure recall properly: hand-read a sample of whole job texts and count the skills the dictionary missed (this pass only measured precision and a vocabulary scan).

## 11. Measured limits and corrections (second pass)

| Limit | What was done | Result |
| --- | --- | --- |
| Scripted matching is noisy | Hand-read 96 randomly drawn matches, 16 per territory | Skill correct in 86 of 93 judged (92%); 3 unclear because the sentence was cut. By territory: customer relationship 80%, others 93 to 100%. Label (required, preferred, duty) wrong in 3 of 86 (3%). Margin of error about five points |
| Recurring false matches | Read the 7 wrong ones | "Customer success" matched lists of partner teams; "Snowflake" matched a customer name; one "experimenting with AI" matched A/B testing. Customer success removed from the territory definition |
| Make undercounted | Found the pattern only matched "make.com" | Rewritten; 4 jobs became 55 (18%); 10 of 10 sampled matches correct. Also added LeanData (11), Segment or customer data platform (9), Codex or Gemini CLI (17) |
| Effect of those fixes | Recounted all territories | No territory share moved more than 2 points; pair counts moved by at most 2 |
| Other missed vocabulary | Scanned frequent capitalised terms not in the dictionary | Nothing else large; spelled-out "artificial intelligence" missed 1 or 2 real jobs. Full recall not measured (section 10) |
| November descriptions short | Measured length | Wrong earlier: the "short" figure came from a different file. In the reviewed postings the median is 5,708 characters and 79 of 82 are usable; three (Techdome, Grepsr, Kubermatic) were never fetched |
| Crude years of experience | Replaced by sentence-level extraction that skips company history and takes the first stated minimum; checked 24 October samples and compared with the November reviewed field | 23 of 24 samples correct. The November field was blank for 63 of 82 postings although text names years in 48, so the earlier statement "only 19 of 82 name years" was wrong and is withdrawn |
| Territory grouping is my reading | Compared skill co-occurrence with the territories; removed random quarters of skills 300 times | A skill's five nearest co-occurring skills sit in its own territory 65% of the time against 18% for shuffled labels. Four skills sit poorly (revenue operations knowledge, Gong, Marketo, dashboard tools). The tiers (four large territories above two add-ons) hold in 296 of 300 runs. The count of jobs requiring all four falls to 29 to 62 under thinning, so treat 66 as a rough size, and territory shares as upper bounds that depend on the skill list |
| Company placements by reading | Counted dictionary hits per territory in each saved posting | Four placements changed (Fleetio, Mudita, Nango, Runware); BetterContact and Secfix could not be checked by script |
| Pay | Read 12 random matches | 11 clean; one is Canadian dollars, one total compensation including bonus. Median is approximate |

Still not fixable from this data: the jobs lean towards startups that post on GTM boards; labels depend on section headings and cue words; the territory list is a judgement that the checks above support but do not prove; 11 companies is a small sample. Sample and scripts: `Building/gtm-demand-map/scripts/` (matching fixes `v2.py`, territories `terr2.py`, years `yrs.py`, November `nov.py`, sensitivity `sens.py`, company check `comp.py`).
