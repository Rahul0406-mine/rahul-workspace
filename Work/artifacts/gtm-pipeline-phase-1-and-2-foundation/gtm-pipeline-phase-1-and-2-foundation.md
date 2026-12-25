# GTM pipeline: phase 1 and phase 2 foundation

Dec 19, 2026 · @Rahul

The fixed base pipeline for running GTM for one company. Every run follows it. Phase 3 (analysis and reporting) is parked. Items marked **Open** are still to be figured out.

## Rules that never change

1. **Analyse, don’t list.** Every output is a judgement backed by evidence, not a collection of findings.
2. **Keep it small.** At most 5 to 6 categories or segments per run. Each holds only its top jobs, pains and gains.
3. **One method per run.** Either category-wise or segment-wise. Never both, never cross-linked.
4. **Mutually exclusive groups.** No pain, gain, job or audience appears in two groups. If something seems to belong to two, the grouping is wrong, or the audience becomes its own segment.
5. **Tag every claim** as evidence (with its source) or assumption.
6. **Gate between steps.** A step’s check must pass before the next step starts. Rahul approves each phase gate.
7. **Important outputs live in artifacts,** not loose files.

## Phase 1: research and analysis

Input: one company (the client), for example Secfix. Method: value proposition design and jobs to be done, from Rahul’s playbook notes, pages 29 to 50.

| Step | What happens | Output | Check |
| --- | --- | --- | --- |
| 1. Market and alpha | Map the space the company sells into, and name the alpha: the most influential, most successful company in that space (as Clay is in GTM engineering tools). Study why the alpha wins. | Market map, alpha profile | Alpha named with evidence of its lead |
| 2. ICP | Who the company’s ideal customer is: company type, size, region, buyer role, situation. | ICP definition | Each attribute sourced or tagged assumption |
| 3. Customer profile | Jobs to be done, pains and gains of the ICP. Research wide, then keep only what matters. | Top jobs, pains, gains | No more than needed to rank; sources attached |
| 4. Rank | Rank jobs, pains and gains by importance. | Ranked lists | Ranking rules written before ranking (Open) |
| 5. Group | Group by importance into categories (category 1 is the most important jobs, pains and gains), or into customer segments. One method only. | 5 to 6 exclusive groups | No item or audience in two groups |
| 6. Value map | Pain relievers and gain creators for each group. | Value map per group | Each reliever beats what the customer does today |
| 7. Microservices | The service slice that solves each group. Can come from the company, the industry or a new slice. Start from the ICP, not the company’s current offer. | One microservice per group | Solves the group’s top pain and job |
| 8. Lead magnet | One lead magnet per group. It gives away the full solution so the buyer could do it themselves; the company sells the doing. Never a score or generic information. | One lead magnet per group | Usable right after reading; not already free online |

End of phase 1: a lead magnet for each group, with the microservice behind it.

**Open:**

- **Ranking rules.** Candidates: severity, frequency, urgency, willingness to pay, and strength of evidence.
- **Method choice.** When to group by category versus by segment.
- **Research sources and depth.** Which sources count (case studies, reviews, job posts, founder posts, competitor pages) and when research is enough.
- **Current alternative.** What the customer uses today, to judge pain relievers against.

## Phase 2: infrastructure and delivery

Input: the groups, microservices and lead magnets from phase 1.

| Step | What happens | Output | Check |
| --- | --- | --- | --- |
| 1. Data sources | Where and how to get the data: target company lists, contacts and signals for each group. | Source plan per group | Every list has a source |
| 2. Lists and scoring | Build and score the target lists against the group’s ICP. | Scored lists | Scoring rules written before scoring |
| 3. Infrastructure | Tools and setup to run outreach and deliver the lead magnet. | Working stack | Tested end to end |
| 4. Deliverables | The lead magnet itself and the copy around it. | Finished assets | Rahul approves |
| 5. Channels | How each group receives it: email, LinkedIn, content or other. | Channel plan per group | Each group has one primary channel |

**Open:**

- **Triggers per group.** The event that makes a company buy now, which decides what data to pull.
- **Delivery for a demo.** Whether delivery runs as a simulation or reaches real people.

## Proposed answers to the open items

Proposals for Rahul to confirm or change before Secfix reruns. Nothing here is settled yet.

| Open item | Proposal |
| --- | --- |
| Ranking rules | Score each job, pain and gain 1 to 5 on severity, frequency, urgency and willingness to pay (money or time spent on it today). Rank by the total. Only items backed by 3 or more independent sources can reach category 1; the rest stay tagged as assumptions. |
| Category or segment | Use segments when buyer groups differ in their top 3 pains, their trigger or their channel (for Secfix: SaaS selling to enterprises vs automotive suppliers needing TISAX). Use categories when one buyer group has problems of different importance. |
| Mutual exclusivity check | List every item against its group. Any item or audience in two groups fails the gate until it is reassigned or split into its own segment. |
| Research sources | In order: the company’s site and case studies; the alpha’s and competitors’ case studies and pricing; low-star reviews on G2 and Capterra (pains); job posts naming the need; founder and operator posts and forums; relevant regulations. |
| Research depth | Stop when 10 sources in a row add nothing new to the top-ranked items, or at 50 sources. |
| Current alternative | For each top pain, record what the buyer does today (do it themselves, consultant, competitor, nothing) with its cost and time. A pain reliever counts only if it beats that on cost, time or risk. |
| Triggers per group | Name 2 to 3 observable events per group (a job post with a keyword, a funding round, a new enterprise customer, a regulation deadline, a new hire title) and where each is detected. These become phase 2’s data inputs. |
| Delivery for a demo | Simulated delivery for the client demo, plus one real version Rahul posts under his own name to collect real numbers. |

## Phase 3: analysis and reporting

Parked until phases 1 and 2 work.

## Framework v2 (Dec 19, after blind audit)

This version supersedes the framework in “GTM pipeline audit: Claude and ChatGPT”, section A. It applies the fix list from the blind audit; everything else is kept word for word from v1.

**What changed from v1**

1. Category mode: the top 5 or 6 ranked units become groups, the rest go to a backlog; audience exclusivity and the overlap rule apply to segment mode only; phase 2 assigns each record to its highest-ranked matching category.
2. Mode is chosen right after synthesis (new step 5); segment mode writes membership rules before units and ranks inside each segment; cap is 10 per run (category) or 10 per segment (segment); Category 1 is the highest-ranked unit meeting the evidence bar, else rank 1 goes forward as provisional.
3. Vendor loophole closed: E4 needs a customer source the vendor did not pick or edit; anything vendor-published or curated caps at E1.
4. Restored round 4 rules: order-invariant sort with cycles and run disagreements as ties and tiers; evidence examples for impact, action and recurrence; reason codes for kept and dropped units on the gate sheet; AI walkthrough pass bar; gate record fields and tracked conditions; provisional is never a validated priority and is stamped downstream; free-resource audit needs a named meaningful difference, a query log, and narrowing that fits the membership rule.
5. Tests get a home: new step 11 between the gate and phase 2 (hand-built list of 15+ per group, category 1 first, one manual channel, run by the owner); ledger gains trigger or event and date columns that phase 2 steps 1 and 6 inherit; alpha feeds the current alternative; time or risk may stand in for cost in the pilot.
6. Test thresholds: exactly 1 of 2 or 3 showing action is signal only; “qualified” means matching the refined ICP attributes; labels carry n.
7. Skills table: a Steps column maps each skill to v2 steps; mode and boundary work sits in skill 3 before ranking; grading is sub-step 6b; the gatekeeper gets the comparison ledger, grades and drop list.

### A. Framework

#### Rules that hold everywhere

- Analyse, do not list. Keep evidence apart from interpretation. Never invent a company fact.
- One grouping method per run: category or segment. Groups are exclusive: no unit sits in two groups. Each job, pain and gain statement names its actor and situation, so a shared broad theme is not a shared item.
- Category mode: categories may share one audience; each category is a different ranked unit. Audience exclusivity and the overlap rule do not apply. In phase 2 each record is assigned to its highest-ranked matching category.
- Segment mode: groups and audiences are exclusive. An audience that fits two groups is removed from both and becomes its own segment. If that segment cannot support a unit, park it.
  - Open for owner: parking the overlap audience can drop the best buyers; one option is a research pass on it before parking.
- 5 to 6 groups is a target. Never merge unrelated items to hit it.
- Evidence grades: E0 unsupported (excluded); E1 one indirect or vendor source; E2 several sources with limited independence; E3 at least two independent source origins; E4 direct customer evidence of a specific situation and actual behaviour, from a customer source the vendor did not pick or edit (own interview, unsolicited review, public forum).
- Vendor cap: anything the vendor published or curated (case studies, customer stories, testimonials, quotes it chose) caps at E1, whatever its content and however many pages repeat it.
- Independence: copies, quotes or summaries of one observation count as one source. Unknown independence does not count.
- Provisional is never a validated priority. A provisional unit, group or Category 1 carries the word “provisional” on every artifact built from it: value map, service, magnet, test cards, gate sheet and phase 2 lists.

#### Phase 1: research, analysis, lead magnet

| **Step** | **Input** | **Processing rule** | **Output** | **Pass** | **On fail** |
| --- | --- | --- | --- | --- | --- |
| 1. Market and ICP hypothesis | Company, offer, market sources | Define the market, then a first ideal customer profile. Separate facts from assumptions. | Market boundary, ICP hypothesis, exclusions, unknowns | Scope is explicit and researchable | Narrow the market |
| 2. Alpha and ICP refinement | Step 1, competitor evidence | Name the most influential, successful player and why. Then refine the ICP. | Alpha profile (feeds the current alternative in step 8), refined ICP with its attributes, buyer and user roles | Alpha defensible, or recorded as none; ICP attributes sourced or labelled | Leave alpha unresolved; do not block |
| 3. Evidence ledger | Sources | One row per observation: source, source origin, derivation, actor, situation, type, trigger or event, date, contradiction | Ledger with stable IDs | Every record traceable | Repair or remove |
| 4. Customer synthesis | Ledger, ICP | Merge equivalent statements, split symptoms from causes, extract jobs, pains, gains, workarounds | Atomic statements with evidence IDs | Specific, distinct, traceable | Back to step 3 or mark unresolved |
| 5. Choose grouping mode and boundaries | ICP, step 4 statements | Category: same audience and buying context, several opportunities. Segment: audiences differ in company, situation, roles or buying context, and it changes what matters, delivery or reach. Segment mode: write exclusive membership rules now, before any unit is built, and apply the overlap rule. | Mode and reason; segment mode: segments with inclusion and exclusion rules, overlap test, parked audiences | One mode, with reasons; segment mode: every statement’s actor fits one segment, or is parked | More research; never pick at random |
| 6. Build and grade units | Step 4 statements, step 5 boundaries | 6a build: one unit = one actor, one situation, one job, its top pain, its top gain. The relationship needs its own evidence. Segment mode: build units inside each segment. 6b grade: assign E0 to E4 to each part and to the relationship, with the vendor cap applied. | Candidate units with a grade per part and for the relationship | All parts and the relationship supported | Split or mark provisional |
| 7. Select and rank | Graded units | Deduplicate; drop out-of-scope, vague, compound and unsupported (unsupported go to an assumption register). Cap: at most 10 units per run in category mode, at most 10 per segment in segment mode. Choose by distinct situation and fit with the ICP, never by mention count. Give each kept and each dropped or deferred unit a written reason code. Compare in pairs: impact, then action motivation, then recurrence. Run twice independently. Segment mode: rank inside each segment only. | Ranked units or tiers, comparison ledger, reason codes, ties, unknowns, run disagreements | Every comparison cites evidence; order does not depend on input order | Keep ties; back to step 4 or 6 |
| 8. Groups and value map | Ranked units, alpha profile | Category mode: the top 5 or 6 ranked units become categories, in rank order; the rest go to a backlog with their reason. Segment mode: each segment from step 5 is a group, led by its top-ranked unit. Then current alternative (from the alpha profile and the evidence) with its cost, time or risk, pain relievers, gain creators. | Group definitions, backlog, one value map each | Exclusive; each claim beats the current alternative | Back to step 7 or research the alternative |
| 9. Microservice | Value map | Company offer, industry offer or new slice. State outcome, inputs, work, deliverable, exclusions. | One microservice per group | Solves that group’s unit with a clear boundary | Redesign or reject |
| 10. Lead magnet and test cards | Service, group | Full what and how for one narrow outcome at one awareness stage; company sells the doing. Run the free-resource audit and the AI walkthrough. Write test cards and kill criteria. | One lead magnet per group, audit log, walkthrough log, test cards, status | All checks pass | Narrow, apply to a specific audience, or park the group |
| Gate | One-page sheet | The approver sees: market and ICP, evidence grades and source count, kept and dropped units with reason codes, ranking and reasons, groups, value maps, services, magnets and audit results, test cards, open decisions | Approve, approve with conditions, or reject named steps; gate record | Approval recorded | No phase 2 |
| 11. First tests | Approved groups, test cards, refined ICP | The owner hand-builds a test list: at least 15 qualified prospects per group being tested, category 1 first. One manual channel; a second only for the no-reply rule. The owner runs the conversations after gate approval, before phase 2 step 2. Record each result, and every trigger or event, date and channel seen, in the ledger. | Test list, conversation notes, new ledger rows, updated status labels with n | Each tested group has a status label with n | Apply the test thresholds: kill, redefine, signal only or inaccessible |

Phase 2 starts once step 11 has a recorded result for category 1, whatever the result. Tests of other groups may run alongside phase 2.

#### Fixed checks inside phase 1

**Category 1.** Category 1 is the highest-ranked unit that meets the evidence bar: E3 or E4 on job, pain, gain and the relationship. In segment mode this holds per segment. If none qualifies, rank 1 goes forward labelled “Provisional Category 1: evidence insufficient”, keeps its component grades and missing evidence, and the run continues. It cannot be presented as a validated priority or used to support a confident demand claim. Never manufacture one.

**Reason codes at selection.** For the final selection, document why each retained unit represents a materially distinct situation and why each excluded unit was deferred. Each gets a short written reason code. The codes show on the gate sheet.

**Comparison reason.** Criterion, evidence IDs, what A shows against B, actor and situation, confidence. “This seems more severe” fails. Missing evidence is “unknown”, not low. Never break a tie by input order, source count or AI preference.

**Comparison evidence.** Move to the next criterion only when the evidence does not distinguish the two units on the one before.

| **Criterion** | **Counts as evidence** |
| --- | --- |
| Impact | Cost, time or risk to the named actor: documented lost opportunity, operational interruption, material risk, cost or substantial effort |
| Action motivation | Existing spending, a workaround, hiring, a tool purchase, an external consultant or a documented attempt to solve the problem |
| Recurrence | How often the situation occurs for the actor: repeated instances within a defined period, repeated occurrences across independent customer accounts, or a recurring operational process. Never the number of mentions in the corpus |

**Sort and ties.** Use a deterministic comparison sort. Its output must be invariant to the order in which candidates were supplied. Cycles (A over B, B over C, C over A) and disagreements between the two runs are treated as ties. Never average the two runs or resolve them by majority vote. Unresolved ties remain in the same rank tier; if ties remain, report the result as tiers. If a tier crosses the category-mode cut at 5 or 6, the gate decides which units go forward.

**Free-resource audit.** Write “A \[audience\] can \[task\] in \[situation\] using this”. Search: task + step-by-step guide or playbook; task + free template or checklist; outcome + implementation guide. Two search engines, first 10 non-ad results each, up to 15 resources in detail, plus official, professional and vendor libraries. Log every query, engine, date and resource reviewed. Pass only if nothing free gives substantially the same complete method to the same audience and situation, and the magnet has a named, meaningful difference, not merely a different title, format or branding. If the magnet is narrowed or applied to a specific audience, the narrowed version must still fit the group’s membership rule.

**AI walkthrough.** A fresh AI session gets only the magnet and its assets, attempts the task and logs every point where it must guess, infer or use knowledge the magnet did not supply. Pass: it executes the promised task with no blocking gaps or hidden instructions; every non-blocking guess is fixed or listed as a limitation. Label: “AI walkthrough passed, not user-tested”.

**Awareness stage.** Unaware, problem-aware, solution-aware, product-aware or most-aware. No evidence: “problem-aware, assumed, unverified”.

**Gate record.** Approver, date, decision, conditions, rejected steps, reason. Each condition is tracked with an owner, a check and the step it is due by. One line per group: grade, status label, open conditions.

**Tests after phase 1 (category 1 first, run in step 11).** Three qualified conversations about past behaviour. Qualified means the person matches the refined ICP attributes from step 2 (role, company profile, situation), checked before the conversation. 0 recognise the problem: kill or redefine. 1: inconclusive. 2 to 3 with no real action taken: signal only. 2 to 3 recognise it and exactly 1 shows action (workaround or spend): signal only, not problem-tested. 2 to 3 recognise it and at least 2 show workarounds or spend: problem-tested; go to a solution test. Nobody replies after 15 prospects, two channels, two follow-ups, 10 business days: “inaccessible, untested”, not invalid.

**Status labels.** Research-backed, problem-tested, solution-tested, lead-magnet-tested. Every tested label carries its n, for example “problem-tested (n=3)”. Test results update the labels. Claims never exceed the label.

#### Phase 2: infrastructure and delivery

| **Step** | **Processing rule** | **Output** | **Pass** | **On fail** |
| --- | --- | --- | --- | --- |
| 1. Triggers and data sources | Observable events that signal timing, kept apart from fixed ICP traits. Start from the trigger or event and date columns of the ledger, including step 11 observations | Trigger and source spec per group | Each signal has definition, source, purpose | Drop or find a source |
| 2. Lists | Companies and people matching each group, with provenance. Category mode: each record goes to its highest-ranked matching category. Segment mode: by the membership rules | Company and contact lists | Every record sourced and assigned to one group | Repair or exclude |
| 3. Qualification | Fit and timing scored apart; missing data is not a negative | Prioritised lists | Reproducible | Revise rules or enrich |
| 4. Infrastructure | Collect, store, process, deliver | Working stack | End-to-end test | Fix and retest |
| 5. Deliverables | Lead magnet, service assets, copy | Finished assets | Deliver the promise; owner approves | Revise |
| 6. Channels | One primary channel per group, starting from the step 11 channel observations; simulated and real delivery kept apart | Channel and delivery plan | Test delivery reaches the audience | Rethink channel |

Phase 3, reporting, stays parked.

#### First Secfix pilot: minimum and deferred

| **Keep in the pilot** | **Can wait** |
| --- | --- |
| Market and ICP hypothesis; evidence ledger with source origin, trigger or event and date; jobs, pains, gains; grouping mode and boundaries before units; units and grades with the vendor cap; reason codes at selection; comparison record; one service and magnet per group; free-resource audit with log; AI walkthrough; test cards, kill criteria, gate and gate record; step 11 test list and first tests | Full stakeholder taxonomy; wide alpha comparison; deep root-cause work; cost quantification; automation mapping; infrastructure and list design (phase 2); dashboards |

For the pilot, time or risk evidence may stand in for cost, in the current alternative and in impact comparisons.

#### Three ways this can still give a confident wrong magnet

| **Failure** | **Check** |
| --- | --- |
| Vendor stories repeat one narrow problem and look corroborated | Source-origin audit; vendor-published or curated evidence caps at E1; keep vendor-picked evidence apart from independent |
| Job, pain and gain are each plausible but not the same actor’s | Relationship evidence names the same actor and situation, else split or provisional |
| Magnet is complete but nobody cares, or wrong awareness stage | Compare the promise with observed behaviour; category 1 problem test in step 11 |

### B. Skills

Build none until the manual pilot shows which rules hold. No skill overwrites its input; each writes a new version.

| **Skill** | **Steps** | **Input** | **Output** | **Style** | **Format** | **Pass or fail** |
| --- | --- | --- | --- | --- | --- | --- |
| 1. Market, ICP and evidence ledger | 1 to 3 | Company identity, market sources, stories, reviews, job posts, interviews | Market boundary, ICP hypothesis, refined ICP attributes, alpha and reason, roles, source register, evidence records with trigger or event and date, gaps | Evidence-first, sceptical | Markdown and tables with stable IDs | Every factual claim traces to a source |
| 2. Customer synthesis | 4 | ICP, ledger | Actor, situation, job, pain, gain, obstacle, desired outcome, workaround, evidence IDs, interpretation, confidence, contradictions, open questions | Precise; observation apart from interpretation | One row per insight | No duplicates, generic claims or unsupported causes |
| 3. Mode, unit builder and prioritiser | 5 to 7 | ICP, statements, ledger | Mode and reason; segment mode: membership rules, overlap test, parked audiences; units; grade per part and relationship with vendor cap (grade sub-step 6b); eligibility; reason code per kept and dropped unit; comparison records; rank or tiers; ties; run disagreements; assumption register; Category 1 status | Comparative, explicit on doubt | Mode record, unit table, comparison ledger, ranked list | Mode chosen before units; cull applied; at most 10 per run (category) or per segment (segment); order-invariant; category 1 rule held |
| 4. Group and value architect | 8 | Ranked units, reason codes, alpha profile, segment rules | Group boundary (top 5 or 6 categories, or segments), backlog, top job, pain, gain, current alternative with cost, time or risk, relievers, creators, assumptions, provisional stamps | Strategic, never forced | Group spec and value map per group | Groups exclusive, claims evidenced, provisional carried |
| 5. Service and lead magnet architect | 9 to 10 | Group, value map, membership rule | Service outcome, scope, exclusions, inputs, work, outputs; magnet promise, awareness stage, steps, decision rules, assets, execution boundary; free-resource audit log and named difference; walkthrough log and result | Practical, no generic content | Service spec and standalone magnet | Audit and walkthrough pass bars met; buyer can do it alone; execution still worth buying |
| 6. Validation and gatekeeper | Gate and 11 | Specs, magnet, ledger, comparison ledger, grades, drop list with reason codes, audit and walkthrough results, test results | Hypothesis, test type, participants, procedure, success, failure and kill criteria, gate sheet, gate record with tracked conditions, test list, observations, ledger rows, status labels with n, claim limits | Adversarial, conservative | One test card per hypothesis, gate report, test log | Compliments never count; no claim beyond evidence |
| 7. Phase 2 builder | Phase 2, 1 to 6 | Approved groups and specs, ledger trigger, date and channel observations, status labels | Triggers, sources, lists, fit and timing rules, stack, workflow, assets, channel, test result | Operational, reproducible | Source plans, lists, checklists | Traceable records, each assigned to one group; test delivery works |
