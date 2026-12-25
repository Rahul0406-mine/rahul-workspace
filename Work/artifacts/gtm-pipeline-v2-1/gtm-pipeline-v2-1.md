# GTM pipeline v2.1 (Dec 20)

Dec 20, 2026 · @Rahul

## FIXED: owner rules for the pipeline

Fixed: only Rahul changes this section.

Copied exactly from handoff-02 section 3. Item W1 (the pipeline framework) is the only work item; all rules apply to it. “Relayed” means recorded by an auditor, not verbatim unless in quotes.

| ID | Rule | Reason | Source | Recorded in | Date |
| --- | --- | --- | --- | --- | --- |
| OR1 | Analyse, don’t list. Every output is a judgement backed by evidence, not a collection of findings. | reason not given beyond the wording | owner-approved base pipeline, “Rules that never change” (verbatim from the doc) | pipeline doc | 2026-12-19 |
| OR2 | Keep it small. At most 5 to 6 categories or segments per run. Each holds only its top jobs, pains and gains. | reason not given beyond the wording | owner-approved base pipeline, “Rules that never change” (verbatim from the doc) | pipeline doc | 2026-12-19 |
| OR3 | One method per run. Either category-wise or segment-wise. Never both, never cross-linked. | reason not given beyond the wording | owner-approved base pipeline, “Rules that never change” (verbatim from the doc) | pipeline doc | 2026-12-19 |
| OR4 | Mutually exclusive groups. No pain, gain, job or audience appears in two groups. If something seems to belong to two, the grouping is wrong, or the audience becomes its own segment. | reason not given beyond the wording | owner-approved base pipeline, “Rules that never change” (verbatim from the doc) | pipeline doc | 2026-12-19 |
| OR5 | Tag every claim as evidence (with its source) or assumption. | reason not given beyond the wording | owner-approved base pipeline, “Rules that never change” (verbatim from the doc) | pipeline doc | 2026-12-19 |
| OR6 | Gate between steps. A step’s check must pass before the next step starts. Rahul approves each phase gate. | reason not given beyond the wording | owner-approved base pipeline, “Rules that never change” (verbatim from the doc) | pipeline doc | 2026-12-19 |
| OR7 | Important outputs live in artifacts, not loose files. | reason not given beyond the wording | owner-approved base pipeline, “Rules that never change” (verbatim from the doc) | pipeline doc | 2026-12-19 |
| OR8 | An audience that fits more than one group is removed from both and becomes its own segment; never assign it arbitrarily | reason not given | relayed: “explicitly stated rule” (auditor wording) | round 0 audit | 2026-12-19 |
| OR9 | Categorisation is about identifying the most important items, “not about relating”; category 1 is the most important | reason not given | relayed, partial quote | round 0 audit, departures table | 2026-12-19 |
| OR10 | The lead magnet gives the complete solution the buyer needs | so the buyer could do it themselves; the company sells the doing (base pipeline) | relayed; base pipeline step 8 | round 0 audit; pipeline doc | 2026-12-19 |
| OR11 | Magnets can be for different stages of information | reason not given | relayed | round 0 audit, departures table | 2026-12-19 |

## What changed from v2

v2.1 applies 13 fixes from the round 2 ChatGPT audit of handoff-01 (Dec 20); all other v2 text is unchanged. None of the 13 fixes has been independently checked yet. Source: Work/gtm/runs/pipeline/handoffs/handoff-02.md. Later on Dec 20, after the ChatGPT audit of handoff-03, Rahul’s answers to Q1 to Q11, N2 and N3 were written into the steps, step 9 got criteria for the offer type (R06) and step 6’s pass was reworded (D5); see reply-03.md and handoff-04.md in the same folder.

| Change | Bug |
| --- | --- |
| Step 9: feasibility and distinctness tests, evidence-based choice of offer type | R06 |
| Lead-segment test order; phase 2 starts after the lead Category 1 test | M1 |
| Step 7: second ranking run in a fresh AI session with changed order | M3 |
| Narrowed magnet must still solve the top job and pain | M8 |
| Recovery steps for “inaccessible, untested” | m2 |
| Step 1 failure: reassess, not only narrow | m4 |
| Ledger: observation, publication and event dates, recency assessment | m5 |
| Phase 2 step 3: written qualification rules, incomplete status | m6 |
| At most 6 groups | H1 |
| Phase 2 closing gate | H2 |
| Artifact register | H3 |
| Step 11: results can reopen earlier steps | C4 |
| Gate pack of up to two pages | M7 |

Not applied:

- Rejected: “Phase 3 remains parked until phase 2 is approved.” It would make phase 2 approval the trigger that unparks phase 3. v2’s “stays parked” is kept.
- Held for Rahul (Q11): a sentence that writes named provisional exceptions into owner rule OR6, with an owner approval in the middle of a run.

## Phase 1: research, analysis, lead magnet

### Rules that hold everywhere

- Analyse, do not list. Keep evidence apart from interpretation. Never invent a company fact.
- One grouping method per run: category or segment. Groups are exclusive: no unit sits in two groups. Each job, pain and gain statement names its actor and situation, so a shared broad theme is not a shared item.
- Category mode: an audience is a role plus a situation. The same role may appear in two categories only when each category is a different situation; groups stay mutually exclusive under OR4. Each category is one lead unit plus up to 2 supporting units with the same actor and situation. In phase 2 each record joins the category whose situation it shows (phase 2 step 2).
- Segment mode: groups and audiences are exclusive. An audience that fits two groups is removed from both and becomes its own segment. If that segment cannot support a unit, it gets one focused research pass only if it already shows action evidence (spend or a workaround); otherwise, or if the pass still cannot support a unit, it is parked with a review date. A segment rescued this way counts toward the group limit.
- A run may contain at most 6 groups; fewer are fine, and groups are never padded or made by merging unrelated items. The first real run (the pilot) builds at most 3 groups. In category mode, the group limit applies to categories. In segment mode, it applies to segments. If more defensible groups emerge than the limit allows, record the excess as deferred with its reason and obtain owner approval of which go into this run.
- Evidence grades: E0 unsupported (excluded); E1 one indirect or vendor source; E2 several sources with limited independence; E3 at least two independent source origins; E4 direct customer evidence of a specific situation and actual behaviour, from a customer source the vendor did not pick or edit (own interview, unsolicited review, public forum).
- Vendor cap: anything the vendor published or curated (case studies, customer stories, testimonials, quotes it chose) caps at E1, whatever its content and however many pages repeat it.
- Independence: copies, quotes or summaries of one observation count as one source. Unknown independence does not count.
- Provisional is never a validated priority. A provisional unit, group or Category 1 carries the word “provisional” on every artifact built from it: value map, service, magnet, test cards, gate sheet and phase 2 lists.
- Named exceptions: only three failed checks let the run continue, marked provisional and shown on the gate sheet: an unresolved alpha (step 2), a partly supported unit (step 6) and a Category 1 below the evidence bar (step 7). Every other failed check stops the run. There is no mid-run approval. OR6 itself is unchanged.
- Important outputs live in named, versioned artifacts, not loose files. Maintain an artifact register recording artifact name, purpose, version, location, owner, date and upstream inputs. Every gate references the exact versions reviewed. Working notes may remain temporary, but decisions, evidence, specifications, tests and approvals must be preserved in their designated artifacts.

### Steps 1 to 10

| Step | Input | Processing rule | Output | Pass | On fail |
| --- | --- | --- | --- | --- | --- |
| 1. Market and ICP hypothesis | Company, offer, market sources | Define the market, then a first ideal customer profile. Separate facts from assumptions. | Market boundary, ICP hypothesis, exclusions, unknowns | Scope is explicit and researchable | Reassess the market hypothesis. Depending on the evidence, narrow or broaden the market, revise the ICP, change the research sources or method, or stop the run. Record the failed assumption, evidence gap, decision and reason. Do not proceed until the market boundary is researchable and the owner approves the revised scope. |
| 2. Alpha and ICP refinement | Step 1, competitor evidence | Name the most influential, successful player and why. Then refine the ICP. | Alpha profile (feeds the current alternative in step 8), refined ICP with its attributes, buyer and user roles | Alpha defensible, or recorded as none; ICP attributes sourced or labelled | Leave alpha unresolved; do not block |
| 3. Evidence ledger | Sources | One row per observation: source, source origin, derivation, actor, situation, type, trigger or event, observation date, publication date where available, event date where different, recency assessment, contradiction. Distinguish when an observation occurred from when it was published or collected. Record unknown dates as unknown. Assess whether evidence remains relevant to the current market and situation; do not treat old evidence as current merely because it remains accessible. Record the reason for retaining or excluding potentially stale evidence. | Ledger with stable IDs | Every record traceable | Repair or remove |
| 4. Customer synthesis | Ledger, ICP | Merge equivalent statements, split symptoms from causes, extract jobs, pains, gains, workarounds | Atomic statements with evidence IDs | Specific, distinct, traceable | Back to step 3 or mark unresolved |
| 5. Choose grouping mode and boundaries | ICP, step 4 statements | Category: same role and buying context, several opportunities; an audience is a role plus a situation, and two categories may share a role only when their situations differ. Segment: audiences differ in company, situation, roles or buying context, and it changes what matters, delivery or reach. Segment mode: write exclusive membership rules now, before any unit is built, and apply the overlap rule, including the research pass for an overlap audience that shows action evidence. Apply the group limit (at most 6, at most 3 in the pilot). | Mode and reason; segment mode: segments with inclusion and exclusion rules, overlap test, parked audiences | One mode, with reasons; segment mode: every statement’s actor fits one segment, or is parked | More research; never pick at random |
| 6. Build and grade units | Step 4 statements, step 5 boundaries | 6a build: one unit = one actor, one situation, one job, its top pain, its top gain. The relationship needs its own evidence. Segment mode: build units inside each segment. 6b grade: assign E0 to E4 to each part and to the relationship, with the vendor cap applied. Where sources conflict on a part, give that part the lower grade, flag it “conflicted” and list both sides. | Candidate units with a grade per part and for the relationship | Every part and the relationship has a traceable grade (E1 or better) citing its evidence; eligibility for selection is decided in step 7 | Split or mark provisional |
| 7. Select and rank | Graded units | Deduplicate; drop out-of-scope, vague, compound and unsupported (unsupported go to an assumption register). E2 floor: a unit is selectable only if its job, pain, gain and relationship are each E2 or better; anything below E2 goes to the assumption register until a second source arrives. A selected unit with any part below E3 carries “provisional”. Cap: at most 10 units per run in category mode, at most 10 per segment in segment mode. Choose by distinct situation and fit with the ICP, never by mention count. Give each kept and each dropped or deferred unit a written reason code. Compare in pairs: action motivation, then impact, then recurrence. Run two independent comparisons using the same candidate set, evidence and written criteria. The second run must be conducted in a fresh AI session, without access to the first run’s ranking or conclusions, and with candidate presentation order changed. Preserve both comparison ledgers. Treat disagreements as ties; do not average or majority-vote the results. The owner checks evidence citations and records unresolved comparisons. Segment mode: rank inside each segment only. | Ranked units or tiers, comparison ledger, reason codes, ties, unknowns, run disagreements | Every comparison cites evidence; order does not depend on input order; the E2 floor held | Keep ties; back to step 4 or 6 |
| 8. Groups and value map | Ranked units, alpha profile | Category mode: walk the ranked units from the top, Category 1 first. A unit whose actor and situation no category has yet opens a new category as its lead unit; a unit with the same actor and situation as an existing category becomes one of its supporting units, up to 2. Stop opening categories at the group limit (at most 6, at most 3 in the pilot); the rest go to a backlog with their reason. Segment mode: each segment from step 5 is a group, led by its top-ranked unit, with up to 2 supporting units of the same actor and situation; the same group limit applies. In both modes only the lead unit sets the microservice and the lead magnet; supporting units add pains and gains to the value map only. Then current alternative (from the alpha profile and the evidence) with its cost, time or risk, pain relievers, gain creators. | Group definitions, backlog, one value map each | Exclusive; each claim beats the current alternative | Back to step 7 or research the alternative |
| 9. Microservice | Value map | Choose from the lead unit only (supporting units never set the service). Company offer: when the client’s existing offer already delivers the lead unit’s outcome to that actor and situation without material scope changes. Industry offer: when a repeatable industry-specific delivery method already meets the lead unit’s needs, with evidence. New slice: when neither does and a distinct, feasible service can be defined. For the option chosen, document the evidence of outcome fit, delivery capability, dependencies, economics, operational constraints and differentiation; reject an option that cannot meet the outcome or cannot be delivered reliably. State outcome, inputs, work, deliverable and exclusions. Test feasibility against required capabilities, dependencies, delivery effort, economics and operational constraints. Test distinctness against existing offers and alternatives: identify what is materially different and why the group needs a separate service. Record assumptions and unresolved feasibility questions. Do not present an unverified service as deliverable. | One microservice per group | Solves that group’s unit with a clear boundary | Redesign or reject |
| 10. Lead magnet and test cards | Service, group | Full what and how for one narrow outcome at one awareness stage, for the group’s lead unit; company sells the doing. One magnet per group for now; a magnet for a second awareness stage only after the first passes its step 11 test. Run the free-resource audit and the AI walkthrough. Write test cards and kill criteria. | One lead magnet per group, audit log, walkthrough log, test cards, status | All checks pass | Narrow, apply to a specific audience, or park the group |

Step 3 uses the recency text from ChatGPT’s round 2 reply (reply-01, fix 7). handoff-02 has the phase 2 qualification text pasted there by mistake; see open bug D1.

### Fixed checks inside phase 1

**Category 1.** Category 1 is the highest-ranked unit that meets the evidence bar: E3 or E4 on job, pain, gain and the relationship. In segment mode this holds per segment. If none qualifies, rank 1 goes forward labelled “Provisional Category 1: evidence insufficient”, keeps its component grades and missing evidence, and the run continues. It cannot be presented as a validated priority or used to support a confident demand claim. Never manufacture one.

**Reason codes at selection.** For the final selection, document why each retained unit represents a materially distinct situation and why each excluded unit was deferred. Each gets a short written reason code. The codes show on the gate sheet.

**Comparison reason.** Criterion, evidence IDs, what A shows against B, actor and situation, confidence. “This seems more severe” fails. Missing evidence is “unknown”, not low. Never break a tie by input order, source count or AI preference.

**Comparison evidence.** Move to the next criterion only when the evidence does not distinguish the two units on the one before.

| Criterion | Counts as evidence |
| --- | --- |
| Action motivation | Existing spending, a workaround, hiring, a tool purchase, an external consultant or a documented attempt to solve the problem |
| Impact | Cost, time or risk to the named actor: documented lost opportunity, operational interruption, material risk, cost or substantial effort |
| Recurrence | How often the situation occurs for the actor: repeated instances within a defined period, repeated occurrences across independent customer accounts, or a recurring operational process. Never the number of mentions in the corpus |

**Sort and ties.** Use a deterministic comparison sort. Its output must be invariant to the order in which candidates were supplied. Cycles (A over B, B over C, C over A) and disagreements between the two runs are treated as ties. Never average the two runs or resolve them by majority vote. Unresolved ties remain in the same rank tier; if ties remain, report the result as tiers. If a tier crosses the group-limit cut, the gate decides which units go forward.

**Free-resource audit.** Write “A \[audience\] can \[task\] in \[situation\] using this”. Search: task + step-by-step guide or playbook; task + free template or checklist; outcome + implementation guide. Two search engines, first 10 non-ad results each, up to 15 resources in detail, plus official, professional and vendor libraries. Log every query, engine, date and resource reviewed. Pass only if nothing free gives substantially the same complete method to the same audience and situation, and the magnet has a named, meaningful difference, not merely a different title, format or branding. If narrowed or applied to a specific audience, the revised magnet must still fit the group’s membership rule or category boundary, solve the group’s top-ranked job and address its top pain. Narrowing must not evade the free-resource comparison by changing the audience, situation or promised outcome without recording the resulting change in the group definition and obtaining gate approval.

**AI walkthrough.** A fresh AI session gets only the magnet and its assets, attempts the task and logs every point where it must guess, infer or use knowledge the magnet did not supply. Pass: it executes the promised task with no blocking gaps or hidden instructions; every non-blocking guess is fixed or listed as a limitation. Label: “AI walkthrough passed, not user-tested”.

**Awareness stage.** Unaware, problem-aware, solution-aware, product-aware or most-aware. No evidence: “problem-aware, assumed, unverified”.

## Gate and step 11 (first tests)

| Step | Input | Processing rule | Output | Pass | On fail |
| --- | --- | --- | --- | --- | --- |
| Gate | Gate pack of up to two pages, with links to the supporting artifacts. The summary must show the decision, evidence grades, source counts, kept and dropped units, reasons, rankings, groups, value maps, services, magnets, audit results, tests, conditions and unresolved decisions. The underlying artifacts remain the authoritative detailed records. | The approver sees: market and ICP, evidence grades and source count, kept and dropped units with reason codes, ranking and reasons, groups, value maps, services, magnets and audit results, test cards, open decisions | Approve, approve with conditions, or reject named steps; gate record | Approval recorded | No phase 2 |
| 11. First tests | Approved groups, test cards, refined ICP | The owner hand-builds a locked test list: 15 qualified prospects per group being tested, category 1 first, confirmed records only (phase 2 step 2 definition), set in a fixed order before outreach. Every contact, reply, follow-up and swap is logged; only people on the list count toward the three conversations. One manual channel; a second only for the no-reply rule. The owner runs the conversations after gate approval, before phase 2 step 2. Record each result, and every trigger or event, date and channel seen, in the ledger. Map each result to its affected hypothesis and upstream framework step. Where a result contradicts an earlier assumption or invalidates a decision, reopen the relevant named step, revise its output and repeat the affected checks. Record the revision and obtain approval at the relevant gate before relying on the revised output downstream. | Test list, conversation notes, new ledger rows, updated status labels with n | Each tested group has a status label with n | Apply the test thresholds: kill, redefine, signal only or inaccessible |

In category mode, test Category 1 first. In segment mode, test the lead segment’s Category 1 first. Select the lead segment before testing: the segment where Rahul can line up 15 qualified people fastest (own network, open communities); ties go to stronger action evidence in its Category 1. Category 1 rankings are never compared across segments. Each segment retains its own Category 1. Record the selection and reason on the gate sheet. Phase 2 starts only after step 11 records the lead Category 1 test result, whatever the result. Tests of other groups may run alongside phase 2. A provisional Category 1 remains provisional and cannot be described as validated.

**Gate record.** Approver, date, decision, conditions, rejected steps, reason. Each condition is tracked with an owner, a check and the step it is due by. One line per group: grade, status label, open conditions.

**Tests after phase 1 (category 1 first, run in step 11).** Three qualified conversations about past behaviour. Qualified means the person matches the refined ICP attributes from step 2 (role, company profile, situation), checked before the conversation. 0 recognise the problem: kill or redefine. 1: inconclusive. 2 to 3 with no real action taken: signal only. 2 to 3 recognise it and exactly 1 shows action (workaround or spend): signal only, not problem-tested. 2 to 3 recognise it and at least 2 show workarounds or spend: problem-tested; go to a solution test. Nobody replies after 15 prospects, two channels, two follow-ups, 10 business days: “inaccessible, untested”, not invalid. Record the attempted channels, follow-ups, dates and number of prospects. Revisit the audience definition, prospect source and access channel. The owner must choose and record whether to retry with a revised access method, revise the audience hypothesis or defer the test. Assign a review date. Do not silently treat inaccessibility as evidence that the problem does not exist.

**Status labels.** Research-backed, problem-tested, solution-tested, lead-magnet-tested. Every tested label carries its n, for example “problem-tested (n=3)”. Test results update the labels. Claims never exceed the label.

## Phase 2: infrastructure and delivery

| Step | Processing rule | Output | Pass | On fail |
| --- | --- | --- | --- | --- |
| 1. Triggers and data sources | Observable events that signal timing, kept apart from fixed ICP traits. Start from the trigger or event and date columns of the ledger, including step 11 observations | Trigger and source spec per group | Each signal has definition, source, purpose | Drop or find a source |
| 2. Lists | Companies and people matching each group, with provenance. Each record goes to one group only. Category mode: a record joins the category whose situation it shows. It is “confirmed” with a dated, sourced, still-current signal of that situation, and “inferred” (labelled) when it matches the role and company profile only. If it shows two situations, confirmed beats inferred, then the higher-ranked category wins; record the reason. Segment mode: by the membership rules, with the same confirmed or inferred label. Only confirmed records go on step 11 test lists | Company and contact lists | Every record sourced and assigned to one group | Repair or exclude |
| 3. Qualification | Define fit and timing criteria, evidence requirements, scoring bands and missing-data treatment before scoring any record. Score fit and timing separately. Each score must cite its supporting evidence. Unknown information remains unknown, not a zero or negative. Records with insufficient information receive an explicit incomplete status and are not silently ranked equal to fully qualified records. Record the qualification rules and version used so another operator can reproduce the result. | Prioritised lists | Reproducible | Revise rules or enrich |
| 4. Infrastructure | Collect, store, process, deliver | Working stack | End-to-end test | Fix and retest |
| 5. Deliverables | Lead magnet, service assets, copy | Finished assets | Deliver the promise; owner approves | Revise |
| 6. Channels | One primary channel per group, starting from the step 11 channel observations; simulated and real delivery kept apart | Channel and delivery plan | Test delivery reaches the audience | Rethink channel |

Phase 2 has a closing gate after step 6. The owner reviews the outputs and pass conditions for steps 1 to 6 and records approve, approve with conditions or reject. Conditions have an owner, check and due step.

Phase 3, reporting, stays parked.

### First Secfix pilot: minimum and deferred

| Keep in the pilot | Can wait |
| --- | --- |
| Market and ICP hypothesis; evidence ledger with source origin, trigger or event and date; jobs, pains, gains; grouping mode and boundaries before units; units and grades with the vendor cap; reason codes at selection; comparison record; one service and magnet per group; free-resource audit with log; AI walkthrough; test cards, kill criteria, gate and gate record; step 11 test list and first tests | Full stakeholder taxonomy; wide alpha comparison; deep root-cause work; cost quantification; automation mapping; infrastructure and list design (phase 2); dashboards |

For the pilot, time or risk evidence may stand in for cost, in the current alternative and in impact comparisons.

### Three ways this can still give a confident wrong magnet

| Failure | Check |
| --- | --- |
| Vendor stories repeat one narrow problem and look corroborated | Source-origin audit; vendor-published or curated evidence caps at E1; keep vendor-picked evidence apart from independent |
| Job, pain and gain are each plausible but not the same actor’s | Relationship evidence names the same actor and situation, else split or provisional |
| Magnet is complete but nobody cares, or wrong awareness stage | Compare the promise with observed behaviour; category 1 problem test in step 11 |

## Skills

Rahul approved building the gtm-pipeline skill on Dec 20 (see the skill section at the end); it is the written procedure for the manual pilot, not an automation. No skill overwrites its input; each writes a new version.

| Skill | Steps | Input | Output | Style | Format | Pass or fail |
| --- | --- | --- | --- | --- | --- | --- |
| 1. Market, ICP and evidence ledger | 1 to 3 | Company identity, market sources, stories, reviews, job posts, interviews | Market boundary, ICP hypothesis, refined ICP attributes, alpha and reason, roles, source register, evidence records with trigger or event and date, gaps | Evidence-first, sceptical | Markdown and tables with stable IDs | Every factual claim traces to a source |
| 2. Customer synthesis | 4 | ICP, ledger | Actor, situation, job, pain, gain, obstacle, desired outcome, workaround, evidence IDs, interpretation, confidence, contradictions, open questions | Precise; observation apart from interpretation | One row per insight | No duplicates, generic claims or unsupported causes |
| 3. Mode, unit builder and prioritiser | 5 to 7 | ICP, statements, ledger | Mode and reason; segment mode: membership rules, overlap test, parked audiences; units; grade per part and relationship with vendor cap (grade sub-step 6b); eligibility; reason code per kept and dropped unit; comparison records; rank or tiers; ties; run disagreements; assumption register; Category 1 status | Comparative, explicit on doubt | Mode record, unit table, comparison ledger, ranked list | Mode chosen before units; cull applied; at most 10 per run (category) or per segment (segment); order-invariant; category 1 rule held |
| 4. Group and value architect | 8 | Ranked units, reason codes, alpha profile, segment rules | Group boundary (categories or segments, at most 6 and at most 3 in the pilot, each a lead unit with up to 2 supporting units), backlog, top job, pain, gain, current alternative with cost, time or risk, relievers, creators, assumptions, provisional stamps | Strategic, never forced | Group spec and value map per group | Groups exclusive, claims evidenced, provisional carried |
| 5. Service and lead magnet architect | 9 to 10 | Group, value map, membership rule | Service outcome, scope, exclusions, inputs, work, outputs; magnet promise, awareness stage, steps, decision rules, assets, execution boundary; free-resource audit log and named difference; walkthrough log and result | Practical, no generic content | Service spec and standalone magnet | Audit and walkthrough pass bars met; buyer can do it alone; execution still worth buying |
| 6. Validation and gatekeeper | Gate and 11 | Specs, magnet, ledger, comparison ledger, grades, drop list with reason codes, audit and walkthrough results, test results | Hypothesis, test type, participants, procedure, success, failure and kill criteria, gate sheet, gate record with tracked conditions, test list, observations, ledger rows, status labels with n, claim limits | Adversarial, conservative | One test card per hypothesis, gate report, test log | Compliments never count; no claim beyond evidence |
| 7. Phase 2 builder | Phase 2, 1 to 6 | Approved groups and specs, ledger trigger, date and channel observations, status labels | Triggers, sources, lists, fit and timing rules, stack, workflow, assets, channel, test result | Operational, reproducible | Source plans, lists, checklists | Traceable records, each assigned to one group; test delivery works |

## Bug status

Status after the ChatGPT audit of handoff-03 (Dec 20): N1, N2 and N3 are closed by Rahul’s answers, now written into the steps; D1 is fixed in this doc; R19 stays outside the framework text. The full log is in handoff-04.md (Work/gtm/runs/pipeline/handoffs/).

| ID | What is wrong | Severity | Note |
| --- | --- | --- | --- |
| N1 | No rule for how conflicting or incomplete component grades affect eligibility of units other than Category 1 | major | Closed: Rahul’s Q9 answer (E2 floor), now in steps 6 and 7. |
| N3 | No evidence or tie rule for deciding whether a phase 2 record matches a category | major | Closed: Rahul’s Q4 and N3 answers, now in phase 2 step 2. |
| R19 | Secfix gate 1 desk test passed too generously (27 of 37 vendor-picked stories) | major | Outside the framework text: relabel as preliminary signal. The vendor cap now limits such evidence to E1. |
| N2 | Nothing links the three test conversations to the list of 15 qualified prospects or records substitutions | minor | Closed: Rahul’s N2 answer (locked list), now in step 11. |
| D1 | handoff-02 step 3 (evidence ledger) carries the phase 2 qualification text instead of ChatGPT’s recency text | minor | Build script paste error. This doc uses the reply-01 fix 7 text; handoff-02 still has the error. |

Both fixes that needed a check are done: step 9 now has criteria for the offer type (R06), and step 8 applies the group limit to segments (H1).

## Owner questions (all answered Dec 20)

Rahul answered all eleven questions from handoff-02 section 16 on Dec 20. His answers are in the two decision sections below and in the steps. OR2 and OR4 keep their wording; the proposed OR6 rewording is his to accept.

| Q | Question | Options and what changes |
| --- | --- | --- |
| Q1 | Is a category one evidence-backed unit, or a wider set of top jobs, pains and gains? | Unit: v2.1 stands. Wider set: steps 6 to 9 change, one microservice per group gets harder |
| Q2 | Compare by impact, then action, then how often? | Yes: stands. Other order or none: step 7 and the comparison table change |
| Q3 | Must Category 1 meet E3/E4, with a provisional fallback? | Yes: stands. No: simply rank 1, grade shown beside it |
| Q4 | May categories share one audience (OR4 says no audience in two groups)? | Yes: reword OR4 as applying to segments. No: category mode cannot work as written |
| Q5 | An overlap audience that cannot support a unit is parked; this could lose the best buyers | Keep parking, or add a research pass before parking |
| Q6 | One magnet per group, one stage, narrow outcome (OR10, OR11 are broader) | Accept for the pilot, or allow per-stage magnets and a broader solution |
| Q7 | Is “5 to 6” a ceiling (OR2) or a target? | Ceiling: add a segment limit. Target: reword OR2 |
| Q8 | Is the stopping rule right (stop auditing and start the manual pilot when a round finds no new critical or major defect and none stays open)? | Accept, or give another |
| Q9 | Can a unit with incomplete or conflicting component evidence still be selected? (overlaps Q3, M2) | Yes with a provisional label: close to v2.1. No: step 7 drops it |
| Q10 | How is the lead segment chosen for the first test? | Name the principle (for example easiest to reach, or closest to the offer), or accept any written reason |
| Q11 | OR6 says a check must pass before the next step, but v2.1 lets some failed checks continue. Which holds? | Allow named provisional exceptions, with or without your approval each time, or make every failed check stop the run |

## Segment decisions (Dec 20)

Rahul answered the seven questions that held the segment part (steps 5 to 7) on 2026-12-20. They apply from the next run. These decisions are now written into the step text above. The owner rules and their FIXED section are unchanged.

| Q | Decision | What changes |
| --- | --- | --- |
| Q1 | Lead unit plus support | A category is one lead unit (one actor, one situation, one job, its top pain, its top gain) plus up to 2 supporting units with the same actor and situation. Only the lead unit sets the microservice (step 9) and the lead magnet (step 10). Supporting units add pains and gains to the value map only (step 8). |
| Q2 | Action first | Step 7 compares pairs by action motivation, then impact, then recurrence. What counts as evidence for each criterion is unchanged. |
| Q3 | Bar plus fallback | Unchanged from v2.1: Category 1 is the highest-ranked unit with E3 or E4 on job, pain, gain and the relationship; if none qualifies, rank 1 goes forward as “Provisional Category 1: evidence insufficient”. Per segment in segment mode. |
| Q4 | Split by situation | An audience is a role plus a situation. In category mode the same role may appear in two categories only when each category is a different situation. OR4 stays as written. In phase 2 a record joins the category whose situation it shows, or the higher-ranked one if it shows two. |
| Q5 | Research if buying signs | An overlap audience that cannot support a unit gets one focused research pass only if it already shows action evidence (spend or a workaround). Otherwise it is parked with a review date. A segment rescued this way counts toward the group limit. |
| Q7 | Ceiling of 6, at most 3 in the pilot | OR2 reads as a ceiling: at most 6 groups, fewer are fine, never padded. The first real run builds at most 3 groups; the rest are deferred with their reason. Step 8 applies the same limit to segments. |
| Q9 | E2 floor | A unit is selectable only if its job, pain, gain and relationship are each E2 or better. A part with conflicting sources takes the lower grade and is flagged “conflicted”. Anything below E2 goes to the assumption register until a second source arrives. Selected units below E3 carry “provisional”. |

Effect on open items: bug N1 is closed by Q9, the H1 check by Q7, and bug N3 by Q4 together with the N3 answer below. None of these decisions has been tried in a run yet.

The gtm-pipeline skill’s segment.md now carries these decisions ([pull request 3](https://github.com/Rahul0406-mine/rahul-workspace/pull/3), merged into main Dec 20 as commit 135a7fb1).

## Gate, test and list decisions (Dec 20)

Rahul answered the last four owner questions and the two remaining framework bugs on 2026-12-20. With these, every question in “Owner questions” and bugs N1, N2 and N3 have an answer. These decisions are now written into the step text above. The owner rules and their FIXED section are unchanged.

| ID | Decision | What changes |
| --- | --- | --- |
| Q6 | One magnet now, more after a test | Step 10: one magnet per group, at one awareness stage, with the complete method for one narrow outcome. A group gets a magnet for a second stage only after its first magnet passes its step 11 test. |
| Q8 | Pilot now | Desk audits of the framework stop. The manual pilot starts on one company now. Audit only what the pilot breaks, with the handoff-audit skill. |
| Q10 | Easiest to reach | Segment mode: the lead segment for the first test is the one where Rahul can line up 15 qualified people fastest (own network, open communities). Ties go to stronger action evidence in its Category 1. Recorded on the gate sheet. |
| Q11 | Named exceptions go on | Only three failed checks continue, marked provisional and shown on the gate sheet: an unresolved alpha (step 2), a partly supported unit (step 6) and a Category 1 below the evidence bar (step 7). Every other failed check stops the run. No mid-run approval. |
| N3 | Confirmed or inferred | Phase 2 step 2: a record is “confirmed” for a category with a dated, sourced, still-current signal of its situation, and “inferred” when it matches the role and company profile only (labelled). If a record shows two situations, confirmed beats inferred, then the higher-ranked category wins. Step 11 test lists use confirmed records only. |
| N2 | Locked list | Step 11: the 15 prospects per tested group are set in a fixed order before outreach. Every contact, reply, follow-up and swap is logged. Only people on the list count toward the three conversations. |

Proposed OR6 wording, for Rahul to accept, change or reject (OR6 itself is unchanged): “Gate between steps. A step’s check must pass before the next step starts. Named exceptions (alpha unresolved, a partly supported unit, a Category 1 below the evidence bar) go on marked provisional and show on the gate sheet. Rahul approves each phase gate.”

Still open after these: bug R19 (relabel the Secfix desk test as a preliminary signal), which is outside the framework text. D1 is fixed in this doc and R06 now has criteria in step 9. None of these decisions has been tried in a run yet.

The gtm-pipeline skill now has lists-and-scoring.md built and the other parts updated to match, in the same pull request ([pull request 3](https://github.com/Rahul0406-mine/rahul-workspace/pull/3), merged into main Dec 20 as commit 135a7fb1).

## The gtm-pipeline skill and other tools in the repo (Dec 20)

### FIXED: owner rules for this section

Fixed: only Rahul changes this section.

- Every doc gets a fixed section only Rahul changes. (Rahul, Dec 19)

### The gtm-pipeline skill

The gtm-pipeline skill writes this doc’s phase 1 as a step-by-step procedure for Claude sessions: the research, segment, offer and lists-and-scoring parts are built. It lives in the repo Rahul0406-mine/rahul-workspace at `.claude/skills/gtm-pipeline/`, on branch `main` ([pull request 1](https://github.com/Rahul0406-mine/rahul-workspace/pull/1), merged Dec 20; the segment and lists-and-scoring parts came in pull request 3, merged Dec 20 as commit 135a7fb1; the fixes from the ChatGPT audit of handoff-03 came in pull request 4, merged Dec 20 as commit 2948f80). Its FIXED section copies OR1 to OR11 from this doc word for word. Where the skill and this doc differ, this doc wins.

| File | Covers | Status | What holds it |
| --- | --- | --- | --- |
| `SKILL.md` | Fixed rules OR1 to OR11, how to run a part, rules that hold everywhere, status of each part | Built | Nothing |
| `research.md` | Phase 1 steps 1 to 4: market and ICP, alpha and ICP refinement, evidence ledger, customer synthesis | Built | Nothing (which research sources to use is still open; the skill’s list is marked as a suggestion) |
| `segment.md` | Phase 1 steps 5 to 7: grouping mode, units and grades, select and rank | Built (merged into main Dec 20, commit 135a7fb1) | Nothing (Q1, Q2, Q3, Q4, Q5, Q7, Q9 answered; see “Segment decisions (Dec 20)”) |
| `offer.md` | Phase 1 steps 8 to 10: groups and value map, microservice, lead magnet, test cards, gate pack | Built | Its groups come from the segment part; Q6 answered; fix R06 still to check |
| `lists-and-scoring.md` | Phase 2 steps 2 and 3: lists and qualification | Built (merged into main Dec 20, commit 135a7fb1) | Nothing (Q4, N3 and N2 answered; see “Gate, test and list decisions (Dec 20)”) |

Not in the skill yet, run by hand from this doc: the phase 1 gate and step 11 first tests (Q8, Q10, Q11 and bug N2 answered Dec 20; see “Gate, test and list decisions (Dec 20)”), phase 2 steps 1 and 4 to 6, and the phase 2 closing gate. Runs write to `Work/gtm/runs/<company>/01-understand/`, each output a named, versioned file listed in the run’s `register.md`.

Two points for Rahul:

- The Skills section above records that this skill was built on his Dec 20 yes to building the research and offer parts now. It is the written procedure for running the manual pilot, not an automation; each part still stops at its check.
- OR7 says important outputs live in artifacts. His later rule (Dec 19) says artifacts are not a knowledge base. The skill reads “artifact” here as a named, versioned file in the run folder, listed in the register. He can confirm or change that reading.

### Other tools the GTM work uses

| Tool | What it does | Path in the repo |
| --- | --- | --- |
| handoff-audit skill | Writes a handoff from the 16-section template, gives it to ChatGPT or a fresh agent with one prompt, applies the before and after fixes, writes the next handoff; includes the blind audit | `.claude/skills/handoff-audit/` |
| simulation-judge skill | Runs 3 agents on opposite strategies, then a judge who sees only the rules, goal and outputs, picks the best and checks how alike they are | `.claude/skills/simulation-judge/` |
| push script | Curates, zips, splits into 45 MB parts and pushes any folder, then confirms the push; plain bash, works when plan usage is out | `scripts/push-to-git.sh` |
| restore script | Checks, rejoins and unzips a backup made by the push script | `scripts/restore-from-git.sh` |
