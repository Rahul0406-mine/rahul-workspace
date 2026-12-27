# GTM pipeline: blind audit, Dec 19

Dec 19, 2026

A fresh Claude agent audited only the final framework (sections A and B of “GTM pipeline audit: Claude and ChatGPT”) and saw nothing from the first audit’s conversation. It was Claude, not ChatGPT, because the ChatGPT run on vicky was paused by the usage limit. Each finding below is then checked against the full first-audit doc.

## Verdict

The blind audit is mostly right and worth acting on: of 16 critical and major findings, 3 are new, 11 were raised before but left unfixed or half-fixed, and 2 are deliberate design choices it misread. The framework is not ready for the Secfix pilot as written, but the fixes are a short edit pass, not a redesign.

Three patterns explain most findings. Category mode was never reconciled with the 5 to 6 target and the exclusivity rules (Claude flagged part of this in its own notes and it was never put to ChatGPT). Segment mode’s step order got scrambled when the round 4 amendments were condensed. And many precise round 4 rules (order-invariant sort, evidence examples for impact and recurrence, cull documentation, walkthrough pass bar, gate record fields) existed in the transcript but were dropped from section A, so the blind auditor correctly found them missing.

## Findings at a glance

NEW means not raised anywhere in the first audit. PARTLY means raised but unresolved, or fixed in the transcript and then lost from the final text. ALREADY means the framework already handles it by design.

| ID | Finding | Severity | vs first audit | My view |
| --- | --- | --- | --- | --- |
| C1 | Category mode can make up to 10 groups, against the 5 to 6 target and the merge ban | Critical | PARTLY: Claude’s own note in section C, never put to ChatGPT, unfixed | Agree. Not intended: the note proposes top 5 or 6 become groups |
| C2 | Category mode clashes with the overlap rule and phase 2 “one group per record” | Critical | NEW: exclusivity was debated, this clash never checked | Agree |
| C3 | Segment mode ranks inside segments before segments are defined; skills 3 and 4 copy it | Critical | NEW: round 4 had the right order (segments, then rank); condensation scrambled it | Agree |
| C4 | Phase 1 tests need lists and channels only phase 2 builds; gate approves cards, not results | Critical | PARTLY: gate on test cards was a settled choice; the sequencing gap was never raised | Partly overstated: the gate half is intended; the sequencing half is real |
| C5 | Vendor customer stories can be graded E4 | Critical | PARTLY: vendor bias raised, grade wording never closed the loophole | Agree |
| M1 | “Category 1” undefined, absent in segment mode | Major | PARTLY: round 4 defined it, final text dropped it; segment case never raised | Agree |
| M2 | Evidence grade does not affect ranking; an E1 unit can win | Major | ALREADY: “grade is a gate, not a score” was deliberate; E0 excluded, category 1 gated | Overstated. Only worth showing grade beside rank on the gate sheet |
| M3 | Pairwise ranking: no aggregation, cycles, one-operator “independent” runs, impact undefined | Major | PARTLY: circularity raised; order-invariant sort and impact examples given, then dropped; run independence never raised | Agree |
| M4 | Selection of the 10 units before ranking is ungoverned | Major | PARTLY: criterion kept, “document each kept and deferred unit” dropped | Agree, closer to minor |
| M5 | Recurrence may turn into mention count | Major | PARTLY: round 4 defined recurrence evidence, final text dropped it | Agree, low risk once restored |
| M6 | Category 1 bar so strict it is always provisional, and provisional blocks nothing | Major | ALREADY: deadlock raised, provisional fallback chosen on purpose, listed as Rahul decision 3 | Overstated. Restore the line that provisional cannot be shown as a validated priority |
| M7 | Every fail path continues; gate self-approved; conditions untracked; one page too small | Major | PARTLY: Rahul as approver is by design; record fields (approver, date, conditions) dropped | Partly overstated: self-approval is inherent for one person; untracked conditions are real |
| M8 | Free-resource audit too strict yet gameable by narrowing | Major | PARTLY: narrow, differentiate or park was designed; “meaningful difference” test dropped; scope left open | Agree on gameable; “too strict” overstated |
| M9 | Orphans: alpha unused, no trigger or channel capture, cost deferred but value map needs it | Major | PARTLY: phase 2 trigger inputs raised in round 1; alpha use never raised; cost clash is a condensation artifact | Agree |
| M10 | AI walkthrough has no pass threshold | Major | PARTLY: round 4 pass (no blocking gaps) dropped | Agree |
| M11 | Skill fields do not match steps | Major | NEW: skills date from round 3, never updated for round 4 | Overstated as major: skills are deferred until after the pilot |
| m1 | Test thresholds: 1-action case, “qualified” undefined, n=3 label | Minor | NEW | Agree |
| m2 | “Inaccessible, untested” triggers no action | Minor | PARTLY: “revisit audience, channel or access” dropped | Agree |
| m3 | Overlap and park can discard the best buyers | Minor | NEW | Valid, but it is Rahul’s literal rule; flag it to him |
| m4 | Step 1 fail always narrows | Minor | NEW | Agree |
| m5 | Ledger has no date or recency | Minor | NEW | Agree |
| m6 | Phase 2 qualification undefined; unknowns rank evenly | Minor | PARTLY: “missing data is not a negative” deliberate; no ordering rule | Partly overstated |

Count: 3 new among critical and major findings (C2, C3, M11), 4 new among minor ones (m1, m3, m4, m5).

## Full findings

### Critical

**C1. Category mode makes too many groups.** Step 8 says each ranked unit is a category, and step 7 allows up to 10 units, so category mode yields up to 10 groups, services and magnets against a 5 to 6 target and a ban on merging. With 9 well-supported Secfix units, the run either produces 9 magnets or breaks a rule to cut them. Fix: in category mode the top 5 or 6 ranked units become groups and the rest go to a backlog, with the cut point recorded on the gate sheet.

**C2. Category mode breaks the exclusivity rules.** In category mode every category shares one audience and buying context by definition, so the overlap rule (an audience in two groups leaves both) would empty every group, and phase 2 cannot assign each record to exactly one group. A Secfix SaaS company that fits categories 1 and 3 is either dropped or forced into one arbitrarily. Fix: state that audience exclusivity and the overlap rule apply to segment mode only; in category mode, exclusivity applies to units and offers, and phase 2 assigns a record to its highest-ranked matching category, or to the one its trigger points to.

**C3. Segment mode runs in the wrong order.** Step 6 picks the mode after units are built, step 7 ranks inside each segment, but segment membership rules only appear in step 8, so ranking happens inside segments that do not exist yet. Skills 3 and 4 copy this order. Round 4 had it right: choose mode, build segments, then build and rank units per segment. Fix: move the mode choice to right after step 4, define segment membership before step 5 in segment mode, and say whether the cap of 10 is per run or per segment.

**C4. The tests have no place to run.** The three-conversation test and the 15-prospect access test need a contact list and channels, which only phase 2 builds, and phase 2 cannot start before the gate. The gate approving test cards rather than results was a deliberate, settled choice, so that half is not a flaw; the gap is that nothing says who runs the tests, from which list, before or after the gate, or how results change the status labels. Fix: allow a small hand-built test list for category 1 before or alongside the gate, and add a step where test results update status and can reopen named phase 1 steps.

**C5. Vendor stories can reach E4.** E4 is “direct customer evidence of a specific situation and actual behaviour” with no rule on origin, and a vendor case study quoting a named customer reads as exactly that. Secfix’s main evidence is its own customer stories, so category 1 can pass on vendor-picked evidence, which is confident-wrong failure 1 in the framework’s own table. Fix: E4 needs a customer-originated source not selected or edited by the vendor (interview, independent review, public post); vendor-published material caps at E1 whatever it quotes.

### Major

**M1. Category 1 is undefined.** The framework uses “Category 1” in checks and tests but never defines it, and segment mode ranks only inside segments, so there is no single first unit. Fix: category mode, Category 1 is the top eligible ranked unit; segment mode, either each segment has its own first unit or a stated rule picks one segment to test first.

**M2. Grade does not move rank.** An E1 unit can win the ranking and get a group, service and magnet. This was a deliberate choice (grade is a gate, not a score) and only category 1 is gated, so the finding is overstated. Fix: show each group’s grades beside its rank on the gate sheet so the approver sees an E1 group plainly.

**M3. Pairwise ranking is underspecified.** “Compare in pairs” gives no way to turn pair results into an order, no handling of cycles (A beats B on impact, B beats C, C beats A because of unknowns), no meaning for “independent” when one person runs both passes, and no definition of impact. Round 4 supplied an order-invariant comparison sort and evidence examples, then the final text dropped them. Fix: restore the sort and the examples, treat any cycle as a tie tier, and make the second run a fresh AI session with shuffled input order.

**M4. The cull to 10 is ungoverned.** “Distinct situation and fit with the ICP” is a criterion with no record, so the 10 can be picked to suit a preferred answer. Fix: restore the round 4 rule to write why each kept unit is distinct and why each deferred unit was deferred, and show the backlog on the gate sheet.

**M5. Recurrence can become mention count.** With no definition, recurrence slides into “how many sources say it”, which the framework bans elsewhere. Fix: restore round 4’s definition: repeated instances in a period, across independent accounts, or a known recurring process; never number of pages.

**M6. Category 1 is always provisional.** Requiring E3 or E4 on job, pain, gain and the relationship means desk research will rarely qualify, and “continue” means provisional blocks nothing. This was raised and chosen on purpose, and is decision 3 for Rahul, so it is overstated. Fix: restore the round 4 line that a provisional category 1 cannot be presented as a validated priority or support a demand claim.

**M7. The gate is soft.** Every fail path continues, Rahul approves his own work, conditions are not tracked, and one page cannot hold ten sections. Self-approval is inherent for one person and continuing is deliberate for a diagnostic pilot; untracked conditions are a real loss from round 4. Fix: record approver, date, decision, each condition with an owner and a check date, and let the sheet run to two pages with links to detail.

**M8. The free-resource audit can be gamed.** The magnet can pass by narrowing until nothing free matches, even if the narrow task no longer serves the group’s top unit; the round 3 “meaningful difference” test was dropped. The “too strict” half is overstated, since the audit already says a resource that only mentions the topic is no competitor. Fix: a narrowed magnet must still address the group’s top job and pain, and restore the meaningful-difference test.

**M9. Orphan outputs and inputs.** The alpha profile feeds nothing downstream; phase 1 never records triggers or channel evidence that phase 2 and segment mode’s “reach” test need; and the pilot defers cost quantification while step 8 needs the alternative’s cost, time or risk. The cost clash is a condensation artifact: the transcript says record concrete cost evidence when available. Fix: name where the alpha is used (alternative and value map), add trigger and channel observations as ledger types, and reword the deferral to “record cost, time or risk evidence when found; do not estimate”.

**M10. The AI walkthrough has no pass bar.** It logs guesses but never says how many guesses fail it. Fix: restore round 4’s pass: no blocking gap, no hidden instruction, and every logged guess either fixed in the magnet or recorded as a stated limitation.

**M11. Skills do not match the steps.** The skills were written in round 3 and never updated for round 4: skill 5 takes the resource audit as input and also outputs it, skill 6 lacks the ranking and value map it needs for the gate sheet, skill 2 has an obstacle field no step uses, and no skill assigns grades. Overstated as major because skills are deferred until after the pilot. Fix: rewrite the skills from the pilot’s actual steps.

### Minor

- Test thresholds leave a gap: 2 or 3 recognise and exactly 1 shows action fits no row; “qualified” is undefined; n of 3 needs a “directional only” label.
- “Inaccessible, untested” triggers nothing; restore “revisit audience, channel or access method” with a date.
- The overlap rule plus park can discard the buyers who fit best (those matching two groups). It is Rahul’s literal rule, so flag it rather than change it.
- Step 1’s only fail action is to narrow the market; widening or reframing should be allowed.
- The ledger has no observation date, so old evidence counts like new; add date and a recency note.
- Phase 2 qualification has no scoring rule; “missing data is not a negative” is deliberate, but records with many unknowns need an ordering rule (for example, enrich before ranking).

## What’s solid (don’t change)

The blind auditor and the first audit agree these parts hold up.

- Evidence is kept separate from interpretation.
- Copies, quotes or summaries of one observation count as one source; unknown independence does not count.
- Unknown is not low.
- No tie-breaks by input order, source count or AI preference.
- The relationship evidence concept: job, pain and gain must be shown to belong to the same actor and situation.
- Status labels, and the rule that claims never exceed the label.
- Kill and inconclusive logic based on past behaviour, not stated interest.
- “Inaccessible, untested” is not invalid.
- The table of three ways to get a confident wrong magnet.
- Phase 2 keeps fit apart from timing, and triggers apart from fixed traits.
- No skills are built before the manual pilot.

## Fix first

These six changes matter most before the Secfix pilot, in this order.

1. Settle category mode (C1, C2): the top 5 or 6 ranked units become groups, the rest go to a backlog; audience exclusivity and the overlap rule apply to segment mode only; phase 2 assigns a record to its highest-ranked matching category.
2. Fix segment-mode order and define Category 1 (C3, M1): choose the mode right after step 4; in segment mode define membership before building units; rank per segment; state whether the cap of 10 is per run or per segment and which unit is tested first.
3. Close the vendor E4 loophole (C5): E4 needs a customer-originated source the vendor did not select or edit; vendor material caps at E1.
4. Restore the round 4 rules lost in condensation (M3, M4, M5, M10, M7, M6): an order-invariant sort with cycles treated as ties, evidence examples for impact and recurrence, a written reason for each kept and deferred unit, the walkthrough pass bar, gate record fields with tracked conditions, and the line that provisional is never a validated priority.
5. Give the tests a home (C4, M9, m2): a small hand-built test list for category 1, who runs it and when, how results update status, and trigger and channel observations captured in the ledger for phase 2.
6. Close the test-threshold gap (m1): 2 or 3 recognise with exactly 1 showing action counts as signal only; define a qualified conversation.

## Appendix: the framework text the auditor saw

This is the exact text given to the blind auditor, with heading levels lowered to fit this doc.

### GTM pipeline: phase 1 and phase 2 framework

### A. Framework

#### Rules that hold everywhere

- Analyse, do not list. Keep evidence apart from interpretation. Never invent a company fact.
- One grouping method per run: category or segment. Groups and audiences are exclusive. Each job, pain and gain statement names its actor and situation, so a shared broad theme is not a shared item.
- An audience that fits two groups is removed from both and becomes its own segment. If that segment cannot support a unit, park it.
- 5 to 6 groups is a target. Never merge unrelated items to hit it.
- Evidence grades: E0 unsupported (excluded); E1 one indirect or vendor source; E2 several sources with limited independence; E3 at least two independent source origins; E4 direct customer evidence of a specific situation and actual behaviour.
- Independence: copies, quotes or summaries of one observation count as one source. Unknown independence does not count.

#### Phase 1: research, analysis, lead magnet

| **Step** | **Input** | **Processing rule** | **Output** | **Pass** | **On fail** |
| --- | --- | --- | --- | --- | --- |
| 1. Market and ICP hypothesis | Company, offer, market sources | Define the market, then a first ideal customer profile. Separate facts from assumptions. | Market boundary, ICP hypothesis, exclusions, unknowns | Scope is explicit and researchable | Narrow the market |
| 2. Alpha and ICP refinement | Step 1, competitor evidence | Name the most influential, successful player and why. Then refine the ICP. | Alpha profile, refined ICP, buyer and user roles | Alpha defensible, or recorded as none; ICP attributes sourced or labelled | Leave alpha unresolved; do not block |
| 3. Evidence ledger | Sources | One row per observation: source, source origin, derivation, actor, situation, type, contradiction | Ledger with stable IDs | Every record traceable | Repair or remove |
| 4. Customer synthesis | Ledger, ICP | Merge equivalent statements, split symptoms from causes, extract jobs, pains, gains, workarounds | Atomic statements with evidence IDs | Specific, distinct, traceable | Back to step 3 or mark unresolved |
| 5. Build units | Step 4 | One unit = one actor, one situation, one job, its top pain, its top gain. The relationship needs its own evidence. | Candidate units with a grade per part and for the relationship | All parts and the relationship supported | Split or mark provisional |
| 6. Choose grouping mode | ICP, units | Category: same audience and buying context, several opportunities. Segment: audiences differ in company, situation, roles or buying context, and it changes what matters, delivery or reach. | Mode and reason, overlap test | One mode, with reasons | More research; never pick at random |
| 7. Cull and rank | Units | Deduplicate; drop out-of-scope, vague, compound and unsupported. At most 10 units, chosen by distinct situation and fit with the ICP, never by mention count. Compare in pairs: impact, then action motivation, then recurrence. Run twice independently. In segment mode, rank inside each segment only. | Ranked units, comparison ledger, ties, unknowns, run disagreements | Every comparison cites evidence; order does not depend on input order | Keep ties; back to step 4 or 5 |
| 8. Groups and value map | Ranked units | Category mode: each ranked unit is a category, in rank order. Segment mode: exclusive membership rules. Then current alternative with its cost, time or risk, pain relievers, gain creators. | Group definitions and one value map each | Exclusive; each claim beats the current alternative | Back to step 7 or research the alternative |
| 9. Microservice | Value map | Company offer, industry offer or new slice. State outcome, inputs, work, deliverable, exclusions. | One microservice per group | Solves that group’s unit with a clear boundary | Redesign or reject |
| 10. Lead magnet and tests | Service, group | Full what and how for one narrow outcome at one awareness stage; company sells the doing. Run the free-resource audit and the AI walkthrough. Write test cards and kill criteria. | One lead magnet per group, test cards, status | All checks pass | Narrow, apply to a specific audience, or park the group |
| Gate | One-page sheet | The approver sees: market and ICP, evidence grades and source count, ranking and reasons, groups, value maps, services, magnets and audit results, test cards, open decisions | Approve, approve with conditions, or reject named steps | Approval recorded | No phase 2 |

#### Fixed checks inside phase 1

**Category 1.** Needs E3 or E4 on job, pain, gain and the relationship. If none qualifies, report “Provisional Category 1: evidence insufficient” and continue. Never manufacture one.

**Comparison reason.** Criterion, evidence IDs, what A shows against B, actor and situation, confidence. “This seems more severe” fails. Missing evidence is “unknown”, not low. Never break a tie by input order, source count or AI preference.

**Free-resource audit.** Write “A \[audience\] can \[task\] in \[situation\] using this”. Search: task + step-by-step guide or playbook; task + free template or checklist; outcome + implementation guide. Two search engines, first 10 non-ad results each, up to 15 resources in detail, plus official, professional and vendor libraries. Pass only if nothing free gives substantially the same complete method to the same audience and situation.

**AI walkthrough.** A fresh AI session gets only the magnet and its assets, attempts the task and logs every guess. Label: “AI walkthrough passed, not user-tested”.

**Awareness stage.** Unaware, problem-aware, solution-aware, product-aware or most-aware. No evidence: “problem-aware, assumed, unverified”.

**Tests after phase 1 (category 1 first).** Three qualified conversations about past behaviour. 0 recognise the problem: kill or redefine. 1: inconclusive. 2 to 3 with no real action taken: signal only. 2 to 3 recognise it and at least 2 show workarounds or spend: go to a solution test. Nobody replies after 15 prospects, two channels, two follow-ups, 10 business days: “inaccessible, untested”, not invalid.

**Status labels.** Research-backed, problem-tested, solution-tested, lead-magnet-tested. Claims never exceed the label.

#### Phase 2: infrastructure and delivery

| **Step** | **Processing rule** | **Output** | **Pass** | **On fail** |
| --- | --- | --- | --- | --- |
| 1. Triggers and data sources | Observable events that signal timing, kept apart from fixed ICP traits | Trigger and source spec per group | Each signal has definition, source, purpose | Drop or find a source |
| 2. Lists | Companies and people matching each group, with provenance | Company and contact lists | Every record sourced and assigned to one group | Repair or exclude |
| 3. Qualification | Fit and timing scored apart; missing data is not a negative | Prioritised lists | Reproducible | Revise rules or enrich |
| 4. Infrastructure | Collect, store, process, deliver | Working stack | End-to-end test | Fix and retest |
| 5. Deliverables | Lead magnet, service assets, copy | Finished assets | Deliver the promise; owner approves | Revise |
| 6. Channels | One primary channel per group; simulated and real delivery kept apart | Channel and delivery plan | Test delivery reaches the audience | Rethink channel |

Phase 3, reporting, stays parked.

#### First Secfix pilot: minimum and deferred

| **Keep in the pilot** | **Can wait** |
| --- | --- |
| Market and ICP hypothesis; evidence ledger with source origin; jobs, pains, gains; units and grades; comparison record; grouping mode and overlap check; one service and magnet per group; free-resource audit; AI walkthrough; test cards, kill criteria, gate | Full stakeholder taxonomy; wide alpha comparison; deep root-cause work; cost quantification; automation mapping; infrastructure and list design (phase 2); dashboards |

#### Three ways this can still give a confident wrong magnet

| **Failure** | **Check** |
| --- | --- |
| Vendor stories repeat one narrow problem and look corroborated | Source-origin audit; keep vendor-picked evidence apart from independent |
| Job, pain and gain are each plausible but not the same actor’s | Relationship evidence names the same actor and situation, else split or provisional |
| Magnet is complete but nobody cares, or wrong awareness stage | Compare the promise with observed behaviour; category 1 problem test |

### B. Skills

Build none until the manual pilot shows which rules hold. No skill overwrites its input; each writes a new version.

| **Skill** | **Input** | **Output** | **Style** | **Format** | **Pass or fail** |
| --- | --- | --- | --- | --- | --- |
| 1. Market, ICP and evidence ledger | Company identity, market sources, stories, reviews, job posts, interviews | Market boundary, ICP hypothesis, alpha and reason, roles, source register, evidence records, gaps | Evidence-first, sceptical | Markdown and tables with stable IDs | Every factual claim traces to a source |
| 2. Customer synthesis | ICP, ledger | Actor, situation, job, pain, gain, obstacle, desired outcome, workaround, evidence IDs, interpretation, confidence, contradictions, open questions | Precise; observation apart from interpretation | One row per insight | No duplicates, generic claims or unsupported causes |
| 3. Unit builder and prioritiser | Statements, graded evidence | Units, grades per part and relationship, eligibility, comparison records, rank, ties, run disagreements, backlog | Comparative, explicit on doubt | Unit table, comparison ledger, ranked list | Cull applied, 10 units at most, category 1 rule held |
| 4. Group and value architect | Ranked units, ICP, alternatives | Mode and reason, group boundary, inclusion and exclusion, overlap check, top job, pain, gain, alternative, relievers, creators, assumptions | Strategic, never forced | Group spec and value map per group | One mode, exclusive, claims evidenced |
| 5. Service and lead magnet architect | Group, value map, resource audit | Service outcome, scope, exclusions, inputs, work, outputs; magnet promise, awareness stage, steps, decision rules, assets, execution boundary, audit result | Practical, no generic content | Service spec and standalone magnet | Buyer can do it alone; execution still worth buying |
| 6. Validation and gatekeeper | Specs, magnet, ledger | Hypothesis, test type, participants, procedure, success, failure and kill criteria, observations, decision, claim limits, gate sheet | Adversarial, conservative | One test card per hypothesis, gate report | Compliments never count; no claim beyond evidence |
| 7. Phase 2 builder | Approved groups and specs | Triggers, sources, lists, fit and timing rules, stack, workflow, assets, channel, test result | Operational, reproducible | Source plans, lists, checklists | Traceable records, test delivery works |
