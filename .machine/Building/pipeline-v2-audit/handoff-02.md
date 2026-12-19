# Handoff 02: audit of GTM pipeline "Framework v2"

## 1. Header

- Task: audit the two-phase go-to-market (GTM) pipeline framework, version "Framework v2".
- Round: 2 (written after the round 2 audit and its fixes). The next auditor writes handoff-03.
- Date: 2026-12-20.
- Written by: a Claude agent that ran the round 2 audit and applied its fixes. The audit itself was done by ChatGPT in a fresh temporary, unpersonalized chat.
- Sources used: handoff-01.md and ChatGPT's raw reply (reply-01.md). Sections 2 and 3 are carried over from handoff-01 by script, not from the reply.
- Could not see: the pipeline doc and earlier audit docs (not reopened this round), Rahul's playbook notes, any research data.
- Previous handoff: handoff-01.md.
- Version under review: "Framework v2.1 (Dec 20, round 2 fixes on v2)", full text in section 9.
- Audit type: full context.
- Numbering: round 0 is the v1 build with the first ChatGPT audit; round 1 is the blind audit and its fix pass; round 2 is the audit of handoff-01.

## 2. FIXED: audit protocol

1. First fix every bug with status open in section 13, including bugs the worker logged in round 0, and show proof for each fix. For each bug marked disputed, weigh both sides and either confirm the fix or reopen the bug, with the reason; if it turns on something only the owner can decide, mark it awaiting owner and add it to section 16.
2. Check section 14 to make sure no rule in section 3 and no decision agreed in earlier rounds was dropped.
3. Then audit the current version for new bugs.
4. Try to fix every new bug you find.
5. Write the next handoff using this template. Copy sections 2 and 3 unchanged, except for changes the owner stated during this round, recorded as section 3 describes.

Don’t report bugs already in section 13, whatever their status; add new evidence to the existing entry instead. If you think an earlier fix is wrong, mark it disputed, give the reason, and don’t quietly undo it. If you think a fixed rule causes a problem, raise it in section 16 and keep following the rule.

Approved by the owner on Dec 20.

If you cannot write or edit files: give each fix as exact before text and after text (quoted from section 9), and put the full next handoff (handoff-02, all 16 sections) in your reply. The session that ran the audit applies the fixes and saves the file.

## 3. FIXED: owner rules for this task

Item W1 is the only work item; all rules apply to it. Date is that of the source document; "relayed" means recorded by an auditor, not verbatim unless in quotes.

| ID | Rule | Reason | Source | Recorded in | Date |
|---|---|---|---|---|---|
| OR1 | Analyse, don’t list. Every output is a judgement backed by evidence, not a collection of findings. | reason not given beyond the wording | owner-approved base pipeline, "Rules that never change" (verbatim from the doc) | pipeline doc | 2026-12-19 |
| OR2 | Keep it small. At most 5 to 6 categories or segments per run. Each holds only its top jobs, pains and gains. | reason not given beyond the wording | owner-approved base pipeline, "Rules that never change" (verbatim from the doc) | pipeline doc | 2026-12-19 |
| OR3 | One method per run. Either category-wise or segment-wise. Never both, never cross-linked. | reason not given beyond the wording | owner-approved base pipeline, "Rules that never change" (verbatim from the doc) | pipeline doc | 2026-12-19 |
| OR4 | Mutually exclusive groups. No pain, gain, job or audience appears in two groups. If something seems to belong to two, the grouping is wrong, or the audience becomes its own segment. | reason not given beyond the wording | owner-approved base pipeline, "Rules that never change" (verbatim from the doc) | pipeline doc | 2026-12-19 |
| OR5 | Tag every claim as evidence (with its source) or assumption. | reason not given beyond the wording | owner-approved base pipeline, "Rules that never change" (verbatim from the doc) | pipeline doc | 2026-12-19 |
| OR6 | Gate between steps. A step’s check must pass before the next step starts. Rahul approves each phase gate. | reason not given beyond the wording | owner-approved base pipeline, "Rules that never change" (verbatim from the doc) | pipeline doc | 2026-12-19 |
| OR7 | Important outputs live in artifacts, not loose files. | reason not given beyond the wording | owner-approved base pipeline, "Rules that never change" (verbatim from the doc) | pipeline doc | 2026-12-19 |
| OR8 | An audience that fits more than one group is removed from both and becomes its own segment; never assign it arbitrarily | reason not given | relayed: "explicitly stated rule" (auditor wording) | round 0 audit | 2026-12-19 |
| OR9 | Categorisation is about identifying the most important items, "not about relating"; category 1 is the most important | reason not given | relayed, partial quote | round 0 audit, departures table | 2026-12-19 |
| OR10 | The lead magnet gives the complete solution the buyer needs | so the buyer could do it themselves; the company sells the doing (base pipeline) | relayed; base pipeline step 8 | round 0 audit; pipeline doc | 2026-12-19 |
| OR11 | Magnets can be for different stages of information | reason not given | relayed | round 0 audit, departures table | 2026-12-19 |

Where v2 departs from these rules, see sections 13, 14 and 16. Do not silently change either side.

## 4. Goal, done, and stopping rule

- Purpose: a base pipeline for running GTM for one company (the client; first run: Secfix), followed by every run. Rahul builds it as GTM Engineer proof work.
- Done: v2.1 can be run by hand on the Secfix pilot with no open critical or major defect, every owner rule in section 3 either met or explicitly changed by the owner, and the owner questions in section 16 answered or accepted as pilot choices.
- Stopping rule (assumption A1, not stated by the owner): stop auditing and start the manual pilot when a round finds no new critical or major defect and none stays open. Remaining minor items and thresholds are tested by the pilot.
- Not claimed: the framework is not proven as a reusable system.

## 5. Work items and live state

| ID | Name | Round | Version | Status | Running | Blocked by | Waiting on owner | Own handoff |
|---|---|---|---|---|---|---|---|---|
| W1 | GTM pipeline framework, phase 1 and 2 | 2 | Framework v2.1 | in progress | this audit cycle | nothing | section 16 | none |

## 6. Background and terms

Situation: one person (Rahul, "the owner") builds and will run this by hand, with AI help. Input is a single client company. Method base: value proposition design and jobs to be done, from the owner's playbook notes (pages 29 to 50, not available here). No step has yet been run end to end under v2. An earlier light test on Secfix customer stories exists (see bug R19). Phase 3 (analysis and reporting) is parked.

| Term | Meaning |
|---|---|
| GTM | go to market: how a company finds, reaches and wins customers |
| ICP | ideal customer profile: company type, size, region, buyer role, situation |
| Alpha | the most influential, successful company in the client's space |
| Job, pain, gain | what the customer is trying to do, what hurts, what they want to get |
| Ledger | table with one row per observed piece of evidence |
| Unit | one actor, one situation, one job, its top pain and top gain |
| Group | a category (mode 1, ranked units, shared audience) or a customer segment (mode 2, separate audiences) |
| Category 1 | highest-ranked unit that meets the evidence bar |
| Value map | pain relievers and gain creators against the current alternative |
| Microservice | the narrow service that solves a group's unit |
| Lead magnet | free resource giving the full do-it-yourself solution for one narrow outcome |
| E0 to E4 | evidence grades, defined in section 9 |
| Gate | the owner's approval point with a gate pack of up to two pages (phase 1); phase 2 has its own closing gate |
| Secfix | the pilot client company; TISAX is an automotive security assessment its buyers may need |

## 7. How the work was done

1. Base pipeline written (7 rules, phase 1 and 2 tables, proposed answers to open items).
2. Round 0: ChatGPT audited it over 5 exchanges. Claude and ChatGPT agreed a v1 framework (ledger, synthesis, units, evidence grades, pairwise ranking, checks, skills). The 1 to 5 score was withdrawn.
3. Round 1: a fresh Claude agent audited only the v1 framework and skills, blind to the first audit. It was Claude because the ChatGPT run was paused by a usage limit. Findings C1 to C5, M1 to M11, m1 to m6 were checked against the first audit's record: of 16 critical and major, 3 new, 11 raised before but left unfixed or half fixed, 2 deliberate choices misread. Many round 0 rules had been lost when text was condensed.
4. The fix list was applied; everything else was kept word for word from v1. Result: Framework v2.
5. Handoff-01: earlier findings merged into one log and compared with the v2 text.
6. Round 2: handoff-01 sent to ChatGPT as one message ("Read this handoff and do what it says."). It returned 13 text fixes, 3 new bugs, 1 new owner question and a partial handoff-02.
7. This handoff: built by script from handoff-01 plus those changes.

## 8. Where the work lives

- Work under review: Framework v2.1, whose full text exists only in section 9 of this file. Its base is section "Framework v2" of the Claude Docs document "GTM pipeline: phase 1 and phase 2 foundation", which has not been updated. You cannot reach it.
- Related docs (not reachable, not needed): "GTM pipeline audit: Claude and ChatGPT"; "GTM pipeline: blind audit, Dec 19".
- Local copy of this handoff: the task folder of the owner's workspace. No repo content, branch or commit is part of this audit.
- May be sent to an outside auditor: this file only.
- Attachments: none. Nothing else is needed; what is not pasted here is out of reach.
- Side effects outside scope: none.
- Parallel work: none known.

## 9. The work under review

Full text of Framework v2.1 (framework section A and skills section B): v2 with the round 2 fixes applied by script. Table rows are lines that start and end with a bar. Quote from this block for before and after fixes. Audit everything here except what restates section 3.

<<<BEGIN V2 TEXT>>>

Framework v2.1 (Dec 20, round 2 fixes on v2)

Changed from v2: fixes for R06, M1, M3, M8, m2, m4, m5, m6, H1, H2 (phase 2 gate only), H3, C4 and M7; see section 10. All other text is unchanged.

Version v2 superseded the framework in “GTM pipeline audit: Claude and ChatGPT”, section A. It applies the fix list from the blind audit; everything else is kept word for word from v1.

What changed from v1

1. Category mode: the top 5 or 6 ranked units become groups, the rest go to a backlog; audience exclusivity and the overlap rule apply to segment mode only; phase 2 assigns each record to its highest-ranked matching category.
2. Mode is chosen right after synthesis (new step 5); segment mode writes membership rules before units and ranks inside each segment; cap is 10 per run (category) or 10 per segment (segment); Category 1 is the highest-ranked unit meeting the evidence bar, else rank 1 goes forward as provisional.
3. Vendor loophole closed: E4 needs a customer source the vendor did not pick or edit; anything vendor-published or curated caps at E1.
4. Restored round 4 rules: order-invariant sort with cycles and run disagreements as ties and tiers; evidence examples for impact, action and recurrence; reason codes for kept and dropped units on the gate sheet; AI walkthrough pass bar; gate record fields and tracked conditions; provisional is never a validated priority and is stamped downstream; free-resource audit needs a named meaningful difference, a query log, and narrowing that fits the membership rule.
5. Tests get a home: new step 11 between the gate and phase 2 (hand-built list of 15+ per group, category 1 first, one manual channel, run by the owner); ledger gains trigger or event and date columns that phase 2 steps 1 and 6 inherit; alpha feeds the current alternative; time or risk may stand in for cost in the pilot.
6. Test thresholds: exactly 1 of 2 or 3 showing action is signal only; “qualified” means matching the refined ICP attributes; labels carry n.
7. Skills table: a Steps column maps each skill to v2 steps; mode and boundary work sits in skill 3 before ranking; grading is sub-step 6b; the gatekeeper gets the comparison ledger, grades and drop list.

A. Framework

Rules that hold everywhere

- Analyse, do not list. Keep evidence apart from interpretation. Never invent a company fact.
- One grouping method per run: category or segment. Groups are exclusive: no unit sits in two groups. Each job, pain and gain statement names its actor and situation, so a shared broad theme is not a shared item.
- Category mode: categories may share one audience; each category is a different ranked unit. Audience exclusivity and the overlap rule do not apply. In phase 2 each record is assigned to its highest-ranked matching category.
- Segment mode: groups and audiences are exclusive. An audience that fits two groups is removed from both and becomes its own segment. If that segment cannot support a unit, park it.
  - Open for owner: parking the overlap audience can drop the best buyers; one option is a research pass on it before parking.
- A run may contain at most 6 groups. Aim for 5 to 6 where evidence supports them; fewer are acceptable. Never merge unrelated items to hit the target. In category mode, the group limit applies to categories. In segment mode, it applies to segments. If more than 6 defensible segments emerge, record the excess as deferred and obtain owner approval of the pilot scope before proceeding.
- Evidence grades: E0 unsupported (excluded); E1 one indirect or vendor source; E2 several sources with limited independence; E3 at least two independent source origins; E4 direct customer evidence of a specific situation and actual behaviour, from a customer source the vendor did not pick or edit (own interview, unsolicited review, public forum).
- Vendor cap: anything the vendor published or curated (case studies, customer stories, testimonials, quotes it chose) caps at E1, whatever its content and however many pages repeat it.
- Independence: copies, quotes or summaries of one observation count as one source. Unknown independence does not count.
- Provisional is never a validated priority. A provisional unit, group or Category 1 carries the word “provisional” on every artifact built from it: value map, service, magnet, test cards, gate sheet and phase 2 lists.
- Important outputs live in named, versioned artifacts, not loose files. Maintain an artifact register recording artifact name, purpose, version, location, owner, date and upstream inputs. Every gate references the exact versions reviewed. Working notes may remain temporary, but decisions, evidence, specifications, tests and approvals must be preserved in their designated artifacts.

Phase 1: research, analysis, lead magnet

| Step | Input | Processing rule | Output | Pass | On fail |
| 1. Market and ICP hypothesis | Company, offer, market sources | Define the market, then a first ideal customer profile. Separate facts from assumptions. | Market boundary, ICP hypothesis, exclusions, unknowns | Scope is explicit and researchable | Reassess the market hypothesis. Depending on the evidence, narrow or broaden the market, revise the ICP, change the research sources or method, or stop the run. Record the failed assumption, evidence gap, decision and reason. Do not proceed until the market boundary is researchable and the owner approves the revised scope. |
| 2. Alpha and ICP refinement | Step 1, competitor evidence | Name the most influential, successful player and why. Then refine the ICP. | Alpha profile (feeds the current alternative in step 8), refined ICP with its attributes, buyer and user roles | Alpha defensible, or recorded as none; ICP attributes sourced or labelled | Leave alpha unresolved; do not block |
| 3. Evidence ledger | Sources | One row per observation: source, source origin, derivation, actor, situation, type, trigger or event, observation date, publication date where available, event date where different, recency assessment, contradiction. Define fit and timing criteria, evidence requirements, scoring bands and missing-data treatment before scoring any record. Score fit and timing separately. Each score must cite its supporting evidence. Unknown information remains unknown, not a zero or negative. Records with insufficient information receive an explicit incomplete status and are not silently ranked equal to fully qualified records. Record the qualification rules and version used so another operator can reproduce the result. | Ledger with stable IDs | Every record traceable | Repair or remove |
| 4. Customer synthesis | Ledger, ICP | Merge equivalent statements, split symptoms from causes, extract jobs, pains, gains, workarounds | Atomic statements with evidence IDs | Specific, distinct, traceable | Back to step 3 or mark unresolved |
| 5. Choose grouping mode and boundaries | ICP, step 4 statements | Category: same audience and buying context, several opportunities. Segment: audiences differ in company, situation, roles or buying context, and it changes what matters, delivery or reach. Segment mode: write exclusive membership rules now, before any unit is built, and apply the overlap rule. | Mode and reason; segment mode: segments with inclusion and exclusion rules, overlap test, parked audiences | One mode, with reasons; segment mode: every statement’s actor fits one segment, or is parked | More research; never pick at random |
| 6. Build and grade units | Step 4 statements, step 5 boundaries | 6a build: one unit = one actor, one situation, one job, its top pain, its top gain. The relationship needs its own evidence. Segment mode: build units inside each segment. 6b grade: assign E0 to E4 to each part and to the relationship, with the vendor cap applied. | Candidate units with a grade per part and for the relationship | All parts and the relationship supported | Split or mark provisional |
| 7. Select and rank | Graded units | Deduplicate; drop out-of-scope, vague, compound and unsupported (unsupported go to an assumption register). Cap: at most 10 units per run in category mode, at most 10 per segment in segment mode. Choose by distinct situation and fit with the ICP, never by mention count. Give each kept and each dropped or deferred unit a written reason code. Compare in pairs: impact, then action motivation, then recurrence. Run two independent comparisons using the same candidate set, evidence and written criteria. The second run must be conducted in a fresh AI session, without access to the first run's ranking or conclusions, and with candidate presentation order changed. Preserve both comparison ledgers. Treat disagreements as ties; do not average or majority-vote the results. The owner checks evidence citations and records unresolved comparisons. Segment mode: rank inside each segment only. | Ranked units or tiers, comparison ledger, reason codes, ties, unknowns, run disagreements | Every comparison cites evidence; order does not depend on input order | Keep ties; back to step 4 or 6 |
| 8. Groups and value map | Ranked units, alpha profile | Category mode: the top 5 or 6 ranked units become categories, in rank order; the rest go to a backlog with their reason. Segment mode: each segment from step 5 is a group, led by its top-ranked unit. Then current alternative (from the alpha profile and the evidence) with its cost, time or risk, pain relievers, gain creators. | Group definitions, backlog, one value map each | Exclusive; each claim beats the current alternative | Back to step 7 or research the alternative |
| 9. Microservice | Value map | Select company offer, industry offer or new slice using documented evidence of fit. State outcome, inputs, work, deliverable and exclusions. Test feasibility against required capabilities, dependencies, delivery effort, economics and operational constraints. Test distinctness against existing offers and alternatives: identify what is materially different and why the group needs a separate service. Record assumptions and unresolved feasibility questions. Do not present an unverified service as deliverable. | One microservice per group | Solves that group’s unit with a clear boundary | Redesign or reject |
| 10. Lead magnet and test cards | Service, group | Full what and how for one narrow outcome at one awareness stage; company sells the doing. Run the free-resource audit and the AI walkthrough. Write test cards and kill criteria. | One lead magnet per group, audit log, walkthrough log, test cards, status | All checks pass | Narrow, apply to a specific audience, or park the group |
| Gate | Gate pack of up to two pages, with links to the supporting artifacts. The summary must show the decision, evidence grades, source counts, kept and dropped units, reasons, rankings, groups, value maps, services, magnets, audit results, tests, conditions and unresolved decisions. The underlying artifacts remain the authoritative detailed records. | The approver sees: market and ICP, evidence grades and source count, kept and dropped units with reason codes, ranking and reasons, groups, value maps, services, magnets and audit results, test cards, open decisions | Approve, approve with conditions, or reject named steps; gate record | Approval recorded | No phase 2 |
| 11. First tests | Approved groups, test cards, refined ICP | The owner hand-builds a test list: at least 15 qualified prospects per group being tested, category 1 first. One manual channel; a second only for the no-reply rule. The owner runs the conversations after gate approval, before phase 2 step 2. Record each result, and every trigger or event, date and channel seen, in the ledger. Map each result to its affected hypothesis and upstream framework step. Where a result contradicts an earlier assumption or invalidates a decision, reopen the relevant named step, revise its output and repeat the affected checks. Record the revision and obtain approval at the relevant gate before relying on the revised output downstream. | Test list, conversation notes, new ledger rows, updated status labels with n | Each tested group has a status label with n | Apply the test thresholds: kill, redefine, signal only or inaccessible |

In category mode, test Category 1 first. In segment mode, test the lead segment's Category 1 first. Select the lead segment before testing, using a documented operational priority rather than implying that Category 1 rankings are comparable across segments. Each segment retains its own Category 1. Record the selection and reason on the gate sheet. Phase 2 starts only after step 11 records the lead Category 1 test result, whatever the result. Tests of other groups may run alongside phase 2. A provisional Category 1 remains provisional and cannot be described as validated.

Fixed checks inside phase 1

Category 1. Category 1 is the highest-ranked unit that meets the evidence bar: E3 or E4 on job, pain, gain and the relationship. In segment mode this holds per segment. If none qualifies, rank 1 goes forward labelled “Provisional Category 1: evidence insufficient”, keeps its component grades and missing evidence, and the run continues. It cannot be presented as a validated priority or used to support a confident demand claim. Never manufacture one.

Reason codes at selection. For the final selection, document why each retained unit represents a materially distinct situation and why each excluded unit was deferred. Each gets a short written reason code. The codes show on the gate sheet.

Comparison reason. Criterion, evidence IDs, what A shows against B, actor and situation, confidence. “This seems more severe” fails. Missing evidence is “unknown”, not low. Never break a tie by input order, source count or AI preference.

Comparison evidence. Move to the next criterion only when the evidence does not distinguish the two units on the one before.

| Criterion | Counts as evidence |
| Impact | Cost, time or risk to the named actor: documented lost opportunity, operational interruption, material risk, cost or substantial effort |
| Action motivation | Existing spending, a workaround, hiring, a tool purchase, an external consultant or a documented attempt to solve the problem |
| Recurrence | How often the situation occurs for the actor: repeated instances within a defined period, repeated occurrences across independent customer accounts, or a recurring operational process. Never the number of mentions in the corpus |

Sort and ties. Use a deterministic comparison sort. Its output must be invariant to the order in which candidates were supplied. Cycles (A over B, B over C, C over A) and disagreements between the two runs are treated as ties. Never average the two runs or resolve them by majority vote. Unresolved ties remain in the same rank tier; if ties remain, report the result as tiers. If a tier crosses the category-mode cut at 5 or 6, the gate decides which units go forward.

Free-resource audit. Write “A [audience] can [task] in [situation] using this”. Search: task + step-by-step guide or playbook; task + free template or checklist; outcome + implementation guide. Two search engines, first 10 non-ad results each, up to 15 resources in detail, plus official, professional and vendor libraries. Log every query, engine, date and resource reviewed. Pass only if nothing free gives substantially the same complete method to the same audience and situation, and the magnet has a named, meaningful difference, not merely a different title, format or branding. If narrowed or applied to a specific audience, the revised magnet must still fit the group's membership rule or category boundary, solve the group's top-ranked job and address its top pain. Narrowing must not evade the free-resource comparison by changing the audience, situation or promised outcome without recording the resulting change in the group definition and obtaining gate approval.

AI walkthrough. A fresh AI session gets only the magnet and its assets, attempts the task and logs every point where it must guess, infer or use knowledge the magnet did not supply. Pass: it executes the promised task with no blocking gaps or hidden instructions; every non-blocking guess is fixed or listed as a limitation. Label: “AI walkthrough passed, not user-tested”.

Awareness stage. Unaware, problem-aware, solution-aware, product-aware or most-aware. No evidence: “problem-aware, assumed, unverified”.

Gate record. Approver, date, decision, conditions, rejected steps, reason. Each condition is tracked with an owner, a check and the step it is due by. One line per group: grade, status label, open conditions.

Tests after phase 1 (category 1 first, run in step 11). Three qualified conversations about past behaviour. Qualified means the person matches the refined ICP attributes from step 2 (role, company profile, situation), checked before the conversation. 0 recognise the problem: kill or redefine. 1: inconclusive. 2 to 3 with no real action taken: signal only. 2 to 3 recognise it and exactly 1 shows action (workaround or spend): signal only, not problem-tested. 2 to 3 recognise it and at least 2 show workarounds or spend: problem-tested; go to a solution test. Nobody replies after 15 prospects, two channels, two follow-ups, 10 business days: “inaccessible, untested”, not invalid. Record the attempted channels, follow-ups, dates and number of prospects. Revisit the audience definition, prospect source and access channel. The owner must choose and record whether to retry with a revised access method, revise the audience hypothesis or defer the test. Assign a review date. Do not silently treat inaccessibility as evidence that the problem does not exist.

Status labels. Research-backed, problem-tested, solution-tested, lead-magnet-tested. Every tested label carries its n, for example “problem-tested (n=3)”. Test results update the labels. Claims never exceed the label.

Phase 2: infrastructure and delivery

| Step | Processing rule | Output | Pass | On fail |
| 1. Triggers and data sources | Observable events that signal timing, kept apart from fixed ICP traits. Start from the trigger or event and date columns of the ledger, including step 11 observations | Trigger and source spec per group | Each signal has definition, source, purpose | Drop or find a source |
| 2. Lists | Companies and people matching each group, with provenance. Category mode: each record goes to its highest-ranked matching category. Segment mode: by the membership rules | Company and contact lists | Every record sourced and assigned to one group | Repair or exclude |
| 3. Qualification | Define fit and timing criteria, evidence requirements, scoring bands and missing-data treatment before scoring any record. Score fit and timing separately. Each score must cite its supporting evidence. Unknown information remains unknown, not a zero or negative. Records with insufficient information receive an explicit incomplete status and are not silently ranked equal to fully qualified records. Record the qualification rules and version used so another operator can reproduce the result. | Prioritised lists | Reproducible | Revise rules or enrich |
| 4. Infrastructure | Collect, store, process, deliver | Working stack | End-to-end test | Fix and retest |
| 5. Deliverables | Lead magnet, service assets, copy | Finished assets | Deliver the promise; owner approves | Revise |
| 6. Channels | One primary channel per group, starting from the step 11 channel observations; simulated and real delivery kept apart | Channel and delivery plan | Test delivery reaches the audience | Rethink channel |

Phase 2 has a closing gate after step 6. The owner reviews the outputs and pass conditions for steps 1 to 6 and records approve, approve with conditions or reject. Conditions have an owner, check and due step.

Phase 3, reporting, stays parked.

First Secfix pilot: minimum and deferred

| Keep in the pilot | Can wait |
| Market and ICP hypothesis; evidence ledger with source origin, trigger or event and date; jobs, pains, gains; grouping mode and boundaries before units; units and grades with the vendor cap; reason codes at selection; comparison record; one service and magnet per group; free-resource audit with log; AI walkthrough; test cards, kill criteria, gate and gate record; step 11 test list and first tests | Full stakeholder taxonomy; wide alpha comparison; deep root-cause work; cost quantification; automation mapping; infrastructure and list design (phase 2); dashboards |

For the pilot, time or risk evidence may stand in for cost, in the current alternative and in impact comparisons.

Three ways this can still give a confident wrong magnet

| Failure | Check |
| Vendor stories repeat one narrow problem and look corroborated | Source-origin audit; vendor-published or curated evidence caps at E1; keep vendor-picked evidence apart from independent |
| Job, pain and gain are each plausible but not the same actor’s | Relationship evidence names the same actor and situation, else split or provisional |
| Magnet is complete but nobody cares, or wrong awareness stage | Compare the promise with observed behaviour; category 1 problem test in step 11 |

B. Skills

Build none until the manual pilot shows which rules hold. No skill overwrites its input; each writes a new version.

| Skill | Steps | Input | Output | Style | Format | Pass or fail |
| 1. Market, ICP and evidence ledger | 1 to 3 | Company identity, market sources, stories, reviews, job posts, interviews | Market boundary, ICP hypothesis, refined ICP attributes, alpha and reason, roles, source register, evidence records with trigger or event and date, gaps | Evidence-first, sceptical | Markdown and tables with stable IDs | Every factual claim traces to a source |
| 2. Customer synthesis | 4 | ICP, ledger | Actor, situation, job, pain, gain, obstacle, desired outcome, workaround, evidence IDs, interpretation, confidence, contradictions, open questions | Precise; observation apart from interpretation | One row per insight | No duplicates, generic claims or unsupported causes |
| 3. Mode, unit builder and prioritiser | 5 to 7 | ICP, statements, ledger | Mode and reason; segment mode: membership rules, overlap test, parked audiences; units; grade per part and relationship with vendor cap (grade sub-step 6b); eligibility; reason code per kept and dropped unit; comparison records; rank or tiers; ties; run disagreements; assumption register; Category 1 status | Comparative, explicit on doubt | Mode record, unit table, comparison ledger, ranked list | Mode chosen before units; cull applied; at most 10 per run (category) or per segment (segment); order-invariant; category 1 rule held |
| 4. Group and value architect | 8 | Ranked units, reason codes, alpha profile, segment rules | Group boundary (top 5 or 6 categories, or segments), backlog, top job, pain, gain, current alternative with cost, time or risk, relievers, creators, assumptions, provisional stamps | Strategic, never forced | Group spec and value map per group | Groups exclusive, claims evidenced, provisional carried |
| 5. Service and lead magnet architect | 9 to 10 | Group, value map, membership rule | Service outcome, scope, exclusions, inputs, work, outputs; magnet promise, awareness stage, steps, decision rules, assets, execution boundary; free-resource audit log and named difference; walkthrough log and result | Practical, no generic content | Service spec and standalone magnet | Audit and walkthrough pass bars met; buyer can do it alone; execution still worth buying |
| 6. Validation and gatekeeper | Gate and 11 | Specs, magnet, ledger, comparison ledger, grades, drop list with reason codes, audit and walkthrough results, test results | Hypothesis, test type, participants, procedure, success, failure and kill criteria, gate sheet, gate record with tracked conditions, test list, observations, ledger rows, status labels with n, claim limits | Adversarial, conservative | One test card per hypothesis, gate report, test log | Compliments never count; no claim beyond evidence |
| 7. Phase 2 builder | Phase 2, 1 to 6 | Approved groups and specs, ledger trigger, date and channel observations, status labels | Triggers, sources, lists, fit and timing rules, stack, workflow, assets, channel, test result | Operational, reproducible | Source plans, lists, checklists | Traceable records, each assigned to one group; test delivery works |

<<<END V2 TEXT>>>

## 10. Changes this round

v2 to v2.1. Wording is ChatGPT's except where noted.

| Change in section 9 | Bug |
|---|---|
| Step 9: feasibility and distinctness tests, evidence-based choice of offer type | R06 |
| Lead-segment test order; phase 2 starts after the lead Category 1 test | M1 |
| Step 7: second ranking run in a fresh AI session with changed order | M3 |
| Narrowed magnet must still solve the top job and pain | M8 |
| Recovery steps for "inaccessible, untested" (label kept lower case) | m2 |
| Step 1 failure: reassess, not only narrow | m4 |
| Ledger: observation, publication and event dates, recency assessment | m5 |
| Phase 2 step 3: written qualification rules, incomplete status | m6 |
| At most 6 groups | H1 |
| Phase 2 closing gate (one sentence about phase 3 left out) | H2 |
| Artifact register | H3 |
| Step 11: results can reopen earlier steps | C4 |
| Gate pack of up to two pages | M7 |

Not applied:

- Rejected: "Phase 3 remains parked until phase 2 is approved." It would turn approval into the trigger that unparks phase 3; phase 3 parking is a separate choice. v2's "stays parked" is kept.
- Held for the owner (Q11): "No step begins until its preceding gate or pass condition is met. Where a provisional result is explicitly allowed to continue, it must be identified as an exception, carry its provisional status downstream and have an owner-approved condition. A failed check cannot be treated as passed merely because the framework permits the run to continue." It writes an exception into owner rule OR6 and adds an owner approval in the middle of a run.

Earlier rounds, v1 to v2 (from handoff-01):

| Change | Closes (see section 13 for remainders) |
|---|---|
| Category mode: top 5 or 6 become groups, backlog; exclusivity and overlap for segment mode only; phase 2 assignment rule | C1, C2 |
| Mode chosen after synthesis; membership rules before units; cap per run or per segment; Category 1 defined | C3, M1 |
| Vendor cap on evidence grades | C5 |
| Sort, ties, comparison evidence, reason codes, walkthrough pass bar, gate record, provisional stamp, audit log | M3, M4, M5, M6, M7, M8, M10 |
| New step 11 for tests; ledger trigger and date; alpha use; time or risk for cost | C4, M9, m5 |
| Test thresholds and n on labels | m1 |
| Skills table mapped to steps | M11 |

## 11. Decisions and assumptions

| Choice | Reason | Rejected option | Who, confirmed by owner? |
|---|---|---|---|
| Evidence grade gates, never scores | avoid false precision | 1 to 5 weighted sum | agreed Claude and ChatGPT; not confirmed |
| Unit as the ranked thing | one group needs one microservice | separate top jobs, pains, gains | both AIs' reading; not confirmed (Q1) |
| Impact, then action, then recurrence | importance by behaviour | no formula | proposed; not confirmed (Q2) |
| E3/E4 for Category 1, provisional fallback | avoid manufactured priority without deadlock | just the most important | agreed AIs; not confirmed (Q3) |
| Cap of 10 units | one person's workload | compare everything | operational; not confirmed |
| Phase 1 ends at "research-backed"; interviews in step 11 | 25 to 30 recruits could stall phase 1 | validate before phase 1 ends | settled between AIs |
| One magnet per group at one awareness stage, narrow outcome | complete and not already free | magnets per stage; complete broad solution | framework choice; departs from OR10, OR11 (Q6) |
| Test cards, kill criteria, gate added | catch confident wrong output | end at the magnet | framework addition; not confirmed |
| Gate approves test cards, not results | tests run after approval | gate on results | settled choice |
| Owner approves own gate | one-person project | outside approver | inherent |
| Skills not built until after the pilot | rules unproven | build now | agreed |
| Missing data is not a negative | avoid false disqualification | penalise unknowns | agreed |
| At most 6 groups | OR2 says at most | 5 to 6 as a soft target | round 2 auditor; not confirmed (Q7) |
| Lead segment picked by a documented operational priority | Category 1 ranks do not compare across segments | none stated | round 2 auditor; not confirmed (Q10) |
| Keep phase 3 parked, not tied to phase 2 approval | parking is its own choice | unpark on approval | session applying fixes; not confirmed |

Assumptions: A1, the stopping rule in section 4. A2, the base pipeline's rules are the owner's standing rules (the doc calls them never changing). A3, severities for R01 to R20 were assigned by this writer from the round 0 text.

## 12. Verification and known limits

- Check: compare each rule in section 3 and each bug in section 13 with the text in section 9. Walk one imagined unit through steps 1 to 11 in both modes and note where an input is missing. Label imagined examples as hypothetical.
- Done so far: document review only. Nothing was executed. "fixed unverified" means the text is present, not that it works in use.
- Roll back: v2 is the text in handoff-01 section 9; v1 is kept in the earlier audit doc.
- Limits: thresholds (10 units, 3 conversations, 15 prospects, 15 resources) are pilot choices, not benchmarks. Awareness labels are the common five-stage copywriting scale, not client findings. v2.1 has no stopping rule for research depth (the base pipeline only proposed one). Round 0 raw replies were sampled by section.
- Round 2: the fixes were applied by exact replacement in this file. No independent reader has checked them, and nothing was executed.
- Template test, re-found or overlapping: ChatGPT added no second entry for a logged ID. N1 overlaps M2 (won't fix) and M6. N3 partly repeats the M8 remainder (category mode has no membership rule). Q9 overlaps Q3 and M2. C4 and M7 remainders were already logged under status "fixed unverified", which protocol step 1 does not cover; ChatGPT fixed them anyway.
- Template test, failures: the reply's handoff-02 shortened sections 2 and 3 instead of copying them, and gave sections 9 and 13 only as summaries; it used its own status words; it proposed no fix for N1 to N3 (protocol step 4).

## 13. Bug log

Totals: 48 bugs. awaiting owner: 5; fixed unverified: 37; open: 4; won't fix: 2.

- Open: R19, N1, N2, N3.
- Awaiting owner: R11, R14, R15, m3, H2.
- Won't fix (rejected by design): R05, M2.

R = round 0 (ChatGPT audit), C/M/m = round 1 (blind audit), H = round 1 (handoff writer), N = round 2 (ChatGPT audit of handoff-01). Do not report these again; add evidence to the entry.

| ID | Item | What is wrong | Kind | Severity | Round, found by | Status | Proof or remainder; checker |
|---|---|---|---|---|---|---|---|
| R01 | W1 | No method for turning research into judgements | work defect | critical | 0, round 0 auditor | fixed unverified | v2 steps 3, 4, 6: ledger, synthesis, units. Checked against v2 text by handoff writer (not the fixer). |
| R02 | W1 | Ranking method undefined; proposed 1 to 5 sum was false precision | work defect | critical | 0, round 0 auditor | fixed unverified | v2 step 7 and fixed checks: pairwise, impact then action then recurrence; sum withdrawn. Remainder under M3. Order itself is an owner decision (R14). Checked against v2 text by handoff writer (not the fixer). |
| R03 | W1 | No rule for choosing category or segment | work defect | critical | 0, round 0 auditor | fixed unverified | v2 step 5. Checked against v2 text by handoff writer (not the fixer). |
| R04 | W1 | No real customer-profile analysis method | work defect | major | 0, round 0 auditor | fixed unverified | v2 steps 4 and 6. Checked against v2 text by handoff writer (not the fixer). |
| R05 | W1 | Mutual exclusivity too rigid for real evidence | work defect | major | 0, round 0 auditor | won't fix | Rejected by design: owner rule is strict groups; v2 allows a shared broad theme when actor and situation differ. |
| R06 | W1 | Microservice design has no decision framework: nothing tests feasibility, what makes it a distinct service, or how to choose company, industry or new | work defect | major | 0, round 0 auditor | fixed unverified | Partly fixed: v2 step 9 requires outcome, inputs, work, deliverable, exclusions. No feasibility or distinctness test, no choice rule. Round 2: fix applied in v2.1; not independently checked. Remainder to check: the offer-type choice rests on "documented evidence of fit" with no criteria. |
| R07 | W1 | Lead magnet design underspecified | work defect | major | 0, round 0 auditor | fixed unverified | v2 step 10: audit, named difference, walkthrough, test cards; skill 5 has execution boundary. Checked against v2 text by handoff writer (not the fixer). |
| R08 | W1 | Value map and current-alternative analysis missing | work defect | major | 0, round 0 auditor | fixed unverified | v2 step 8. Checked against v2 text by handoff writer (not the fixer). |
| R09 | W1 | Alpha research can bias strategy; no handling when no alpha; alpha, ICP, customer profile and buyer mixed up | work defect | major | 0, round 0 auditor | fixed unverified | v2 step 2: alpha may be "none", ICP and buyer and user roles separate; alpha feeds only the current alternative. Checked against v2 text by handoff writer (not the fixer). |
| R10 | W1 | No validation of the final output | work defect | major | 0, round 0 auditor | fixed unverified | v2 step 11, test thresholds, status labels. Checked against v2 text by handoff writer (not the fixer). |
| R11 | W1 | A category made of separately ranked top items cannot get one microservice | work defect | critical | 0, round 0 auditor | awaiting owner | v2 uses one unit (actor, situation, job, pain, gain). This interprets the owner; see section 16 Q1. |
| R12 | W1 | Output named "lead magnet per segment" in one place and "per category or segment" in another; no single term | work defect | minor | 0, round 0 auditor | fixed unverified | v2 uses "group" for both. Checked against v2 text by handoff writer (not the fixer). |
| R13 | W1 | Order of ranking and grouping unclear (items ranked separately or as joined problems) | work defect | major | 0, round 0 auditor | fixed unverified | v2 steps 5 to 8; see C3. Checked against v2 text by handoff writer (not the fixer). |
| R14 | W1 | Comparison order (impact, action, recurrence) is not the owner's; may undervalue frequent small problems | work defect | minor | 0, round 0 auditor | awaiting owner | v2 step 7 keeps the proposed order; section 16 Q2. |
| R15 | W1 | Category 1 evidence bar is stricter than the owner asked; desk research may never reach it | work defect | major | 0, round 0 auditor | awaiting owner | v2 keeps E3/E4 with provisional fallback; section 16 Q3. See M6. |
| R16 | W1 | Phase 2 inputs incomplete: qualification, exclusions, triggers, fit and timing data, delivery outcome | work defect | major | 0, round 0 auditor | fixed unverified | v2 phase 2 steps 1 to 3, step 5 membership rules, ledger trigger column. Checked against v2 text by handoff writer (not the fixer). |
| R17 | W1 | Evidence or assumption tag is too coarse; sources differ in reliability | work defect | major | 0, round 0 auditor | fixed unverified | v2 grades E0 to E4, vendor cap, independence rule. Checked against v2 text by handoff writer (not the fixer). |
| R18 | W1 | Projects and lead magnet proposals were designed before the method and misread the lead magnet | process defect | minor | 0, round 0 auditor | fixed unverified | Superseded by the v2 framework; no v1 proposal is part of v2. Checked against v2 text by handoff writer (not the fixer). |
| R19 | W1 | Secfix gate 1 test passed too generously (27 of 37 stories that give a reason; vendor-picked, unfiltered) | out of scope | major | 0, round 0 auditor | open | Outside the framework text: relabel as preliminary signal. Not for the framework auditor to fix. v2 vendor cap now limits such evidence to E1. |
| R20 | W1 | Numbers such as the 1 to 5 score, 50-source stop, 3-source bar and 5 to 6 groups presented as method without testing | work defect | minor | 0, round 0 auditor | fixed unverified | 1 to 5 sum and source stop removed; remaining thresholds are pilot choices (section 12). Checked against v2 text by handoff writer (not the fixer). |
| C1 | W1 | Category mode could make up to 10 groups against the 5 to 6 target | work defect | critical | 1, blind auditor | fixed unverified | v2 step 8: top 5 or 6 become categories, rest to backlog. Checked against v2 text by handoff writer (not the fixer). |
| C2 | W1 | Category mode clashed with the overlap rule and one-group-per-record | work defect | critical | 1, blind auditor | fixed unverified | v2 rules and phase 2 step 2. But "categories may share one audience" departs from owner rule OR4: section 16 Q4. Checked against v2 text by handoff writer (not the fixer). |
| C3 | W1 | Segment mode ranked inside segments not yet defined | work defect | critical | 1, blind auditor | fixed unverified | v2 step 5 writes membership rules before units. Checked against v2 text by handoff writer (not the fixer). |
| C4 | W1 | Phase 1 tests had no list, channel or runner; results updated nothing | work defect | critical | 1, blind auditor | fixed unverified | v2 step 11. Remainder: asked fix also let results reopen named phase 1 steps; v2 only updates labels and applies thresholds. Checked against v2 text by handoff writer (not the fixer). Round 2: fix applied in v2.1; not independently checked. Results now reopen named steps. |
| C5 | W1 | Vendor customer stories could be graded E4 | work defect | critical | 1, blind auditor | fixed unverified | v2 E4 wording and vendor cap. Checked against v2 text by handoff writer (not the fixer). |
| M1 | W1 | Category 1 undefined, absent in segment mode | work defect | major | 1, blind auditor | fixed unverified | Definition added. Remainder: asked fix also needed a rule for which segment is tested first; v2 has one Category 1 per segment, yet step 11 and the phase 2 start condition say "category 1". Round 2: fix applied in v2.1; not independently checked. Lead-segment principle is Q10. |
| M2 | W1 | Evidence grade does not move rank; an E1 unit can win | work defect | major | 1, blind auditor | won't fix | Rejected by design: grade is a gate, not a score. Display fix applied: gate shows grades and one line per group. |
| M3 | W1 | Pairwise ranking: no aggregation, cycle handling, independent runs or impact definition | work defect | major | 1, blind auditor | fixed unverified | Sort, cycles, tiers, impact examples restored. Remainder: "Run twice independently" still undefined for one operator (asked: fresh AI session, shuffled order). Round 2: fix applied in v2.1; not independently checked. |
| M4 | W1 | Cut to 10 units ungoverned | work defect | major | 1, blind auditor | fixed unverified | v2 reason codes, shown on gate sheet. Checked against v2 text by handoff writer (not the fixer). |
| M5 | W1 | Recurrence could become mention count | work defect | major | 1, blind auditor | fixed unverified | v2 comparison evidence table. Checked against v2 text by handoff writer (not the fixer). |
| M6 | W1 | Category 1 nearly always provisional and provisional blocks nothing | work defect | major | 1, blind auditor | fixed unverified | Strict bar and continuing are by design; "provisional is never a validated priority" and downstream stamp added. Checked against v2 text by handoff writer (not the fixer). |
| M7 | W1 | Soft gate: self-approval, untracked conditions, one page too small | work defect | major | 1, blind auditor | fixed unverified | Record fields and tracked conditions added. Self-approval by design. Sheet is still "one-page" (asked: up to two pages with links). Checked against v2 text by handoff writer (not the fixer). Round 2: fix applied in v2.1; not independently checked. Gate pack now up to two pages with links. |
| M8 | W1 | Free-resource audit can be passed by narrowing | work defect | major | 1, blind auditor | fixed unverified | Named meaningful difference and query log restored. Remainder: narrowed magnet need only "fit the group's membership rule"; category mode has no membership rule, and nothing requires it to still solve the top job and pain. Round 2: fix applied in v2.1; not independently checked. |
| M9 | W1 | Alpha unused; no trigger or channel capture; cost deferred but value map needs it | work defect | major | 1, blind auditor | fixed unverified | v2 step 2 and 8, ledger columns, step 11, "time or risk may stand in for cost". Checked against v2 text by handoff writer (not the fixer). |
| M10 | W1 | AI walkthrough had no pass bar | work defect | major | 1, blind auditor | fixed unverified | v2 AI walkthrough check. Checked against v2 text by handoff writer (not the fixer). |
| M11 | W1 | Skills did not match steps | work defect | major | 1, blind auditor | fixed unverified | v2 skills table with Steps column. Checked against v2 text by handoff writer (not the fixer). |
| m1 | W1 | Test thresholds gap (1 action), "qualified" undefined, no n on labels | work defect | minor | 1, blind auditor | fixed unverified | v2 tests and status labels. Checked against v2 text by handoff writer (not the fixer). |
| m2 | W1 | "Inaccessible, untested" triggers no action | work defect | minor | 1, blind auditor | fixed unverified | v2 gives the label only; asked: revisit audience, channel or access, with a date. Round 2: fix applied in v2.1; not independently checked. |
| m3 | W1 | Overlap plus park can discard the best buyers | work defect | minor | 1, blind auditor | awaiting owner | v2 notes "Open for owner" under segment mode: section 16 Q5. |
| m4 | W1 | Step 1 fail can only narrow the market | work defect | minor | 1, blind auditor | fixed unverified | v2 step 1 On fail still "Narrow the market". Round 2: fix applied in v2.1; not independently checked. |
| m5 | W1 | Ledger has no date or recency | work defect | minor | 1, blind auditor | fixed unverified | Partly fixed: date column added. No recency note or rule. Round 2: fix applied in v2.1; not independently checked. |
| m6 | W1 | Phase 2 qualification has no scoring rule; records with many unknowns rank evenly | work defect | minor | 1, blind auditor | fixed unverified | v2 phase 2 step 3 unchanged. More evidence: base pipeline check "scoring rules written before scoring" is also absent. "Missing data is not a negative" is by design. Round 2: fix applied in v2.1; not independently checked. |
| H1 | W1 | Owner rule OR2 says at most 5 to 6 groups; v2 calls it "a target" and puts no ceiling on segment count | work defect | major | 1, handoff writer | fixed unverified | v2 rules and step 8 ("each segment from step 5 is a group"). Round 2: fix applied in v2.1; not independently checked. Ceiling still depends on Q7. Remainder to check: step 8 still says each segment from step 5 is a group, without repeating the limit. |
| H2 | W1 | Owner rule OR6 needs Rahul to approve each phase gate; v2 has a gate after phase 1 only, none closing phase 2 | work defect | major | 1, handoff writer | awaiting owner | v2 phase 2 table: owner approves deliverables (step 5) only. Also check OR6 "check must pass before next step" against v2 fallbacks that continue (step 2, Category 1). Round 2: fix applied in v2.1; not independently checked. Phase 2 gate added. The clash between OR6 and fallbacks that continue is Q11. |
| H3 | W1 | Owner rule OR7 (important outputs live in artifacts) appears nowhere in v2 | work defect | minor | 1, handoff writer | fixed unverified | No statement of where outputs are kept. Round 2: fix applied in v2.1; not independently checked. |
| N1 | W1 | No rule for how conflicting or incomplete component grades affect eligibility of units other than Category 1 | work defect | major | 2, round 2 auditor | open | No fix proposed. Overlaps M2 and M6; incomplete parts are partly covered by steps 6 and 7, conflicting evidence is not. Owner side: Q9. |
| N2 | W1 | Nothing links the three test conversations to the list of 15 qualified prospects or records substitutions | work defect | minor | 2, round 2 auditor | open | No fix proposed. |
| N3 | W1 | No evidence or tie rule for deciding whether a phase 2 record matches a category | work defect | major | 2, round 2 auditor | open | No fix proposed. Related to the M8 note that category mode has no membership rule. |

## 14. Dropped-rules check

| Rule or agreed decision | Where in v2 | Result |
|---|---|---|
| OR1 analyse, evidence-backed judgement | rules that hold everywhere | present |
| OR2 at most 5 to 6 groups, top jobs, pains, gains | rules; steps 6 to 8 | restored as at most 6 (H1); Q7 still open |
| OR3 one method per run | rules; step 5 | present |
| OR4 mutually exclusive | rules | present for units and segments; categories may share an audience: C2, Q4 |
| OR5 claims tagged evidence or assumption | steps 1, 2; grades; assumption register | present |
| OR6 gates, owner approves each phase gate | pass and on-fail columns; phase 1 gate | phase 2 gate added; continuing past a failed check is Q11 (H2) |
| OR7 outputs in artifacts | rules that hold everywhere (artifact register) | present (H3) |
| OR8 overlap audience becomes own segment | segment mode rules | present |
| OR9 category 1 is the most important | fixed checks | interpreted as ranked unit: R11 |
| OR10 complete solution | step 10 | narrowed to one outcome: Q6. Base pipeline wording "never a score or generic information" is not in v2 |
| OR11 magnets for different stages | step 10 | one stage per magnet: Q6 |
| Grade is a gate; unknown is not low; no tie-break by order, count or AI preference | fixed checks | present |
| Independence rule; vendor cap | rules | present |
| Phase 1 ends research-backed; claims never exceed label | tests, status labels | present |
| Fit and timing apart; no skills before pilot | phase 2 step 3; skills | present |

## 15. Round result and next step

W1: round 2 produced v2.1. 11 open framework bugs were addressed (10 fixed unverified, H2 now awaiting owner), plus the C4 and M7 remainders. New: N1 and N3 (major), N2 (minor). Another round is worth running: 2 new major defects are open.

Next step for the auditor: follow section 2. Fix N1, N2 and N3 (R19 is out of scope), check the round 2 fixes in section 9, check section 14, look for new defects, then write handoff-03.

Next step if continuing without an audit: get the owner's answers in section 16, fix N1 to N3, then run the manual Secfix pilot with the "keep" list in section 9.

## 16. For the owner

| Q | Question | Options and what changes | Answer |
|---|---|---|---|
| Q1 | Is a category one evidence-backed unit, or a wider set of top jobs, pains and gains? | Unit: v2 stands. Wider set: steps 6 to 9 change, one microservice per group gets harder | pending |
| Q2 | Compare by impact, then action, then how often? | Yes: stands. Other order or none: step 7 and comparison table change | pending |
| Q3 | Must Category 1 meet E3/E4, with a provisional fallback? | Yes: stands. No: simply rank 1, grade shown beside it | pending |
| Q4 | May categories share one audience (OR4 says no audience in two groups)? | Yes: reword OR4 as applying to segments. No: category mode cannot work as written | pending |
| Q5 | Overlap audience that cannot support a unit is parked; could lose the best buyers | Keep parking, or add a research pass before parking | pending |
| Q6 | One magnet per group, one stage, narrow outcome (OR10, OR11 are broader) | Accept for the pilot, or allow per-stage magnets and a broader solution | pending |
| Q7 | Is "5 to 6" a ceiling (OR2) or a target (v2)? | Ceiling: add a segment limit. Target: reword OR2 | pending |
| Q8 | Is the stopping rule in section 4 right? | Accept, or give another | pending |
| Q9 | Can a unit with incomplete or conflicting component evidence still be selected? (overlaps Q3, M2) | Yes with a provisional label: close to v2.1. No: step 7 drops it | pending |
| Q10 | How is the lead segment chosen for the first test? | Name the principle (for example easiest to reach, or closest to the offer), or accept any written reason | pending |
| Q11 | OR6 says a check must pass before the next step, but v2.1 lets some failed checks continue. Which holds? | Allow named provisional exceptions, with or without your approval each time (auditor's text in section 10), or make every failed check stop the run | pending |
