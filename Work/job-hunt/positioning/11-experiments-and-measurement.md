# Experiments and measurement

STATUS: DESIGN REFERENCE WITH SYNTHETIC ARITHMETIC. Every number in the worked examples is illustrative, not a result Rahul achieved.

## Choose the evidence question first

| Question | Suitable design | What it cannot establish alone |
| --- | --- | --- |
| Does the logic behave as specified? | Deterministic fixture and failure tests | Real adoption or commercial impact |
| Can an operator use it? | Observed task walkthrough with permission | Population-wide lift |
| Is it faster on these tasks? | Timed comparison on matched tasks, with order controlled where feasible | Revenue increase or performance on all future tasks |
| Did a real metric change? | Defined before-and-after measurement | Causality when other conditions changed |
| Did the intervention cause a difference? | Appropriate controlled experiment with valid assignment and measurement | Automatic generalization to other segments or companies |

A small local experiment can be useful without being a statistically powered customer experiment. Name the evidence level and decision it supports.

## Metric contract

Before collecting a result, define:

| Field | Example for a routing demonstration |
| --- | --- |
| Decision | Keep this rule, revise it or stop automating this step |
| Population | Accounts meeting the declared input and eligibility rules |
| Unit | Account, not event delivery or individual user |
| Entry | First accepted eligible input in the observation period |
| Outcome | Confirmed correct owner assignment under the rule |
| Numerator | Eligible accounts with confirmed correct assignment inside the window |
| Denominator | All eligible entered accounts with a complete observation window |
| Window | A prespecified duration from entry, with timezone and late-event policy |
| Exclusions | Test accounts and exclusions defined before the result is known |
| Missingness | Missing confirmation stays unknown or failed by an explicit rule; never silently removed |
| Source and version | Input ledger, sink confirmation, rule version and calculation version |
| Quality check | Reconcile delivery, unique-event and account counts separately |
| Limitation | Correct assignment in a fixture is not a sales outcome |

For activation, replace owner assignment with the justified value event. For retention, define entry and return events, cohort maturity and the return interval. Event order, conversion windows and segment timing affect funnel interpretation; [Amplitude's funnel guide](https://amplitude.com/docs/analytics/charts/funnel-analysis/funnel-analysis-build) documents these configuration choices. Incomplete retention periods require explicit treatment; see [Amplitude retention interpretation](https://amplitude.com/docs/analytics/charts/retention-analysis/retention-analysis-interpret).

## Experiment record template

Use one record per decision. Fill planned fields before running; fill results afterward.

```yaml
name:
status: planned
business_problem:
operator:
source_evidence: []
hypothesis:
alternative_explanation:
decision_to_make:
intervention:
comparison:
population:
unit_of_assignment:
unit_of_analysis:
assignment_method:
primary_metric:
metric_definition:
quality_metrics: []
guardrail_metrics: []
minimum_effect_worth_acting_on:
sample_size_method:
planned_sample:
observation_window:
fixed_stop_or_valid_sequential_method:
exclusions:
missing_data_policy:
cost_and_time_ceiling:
permissions_and_data_boundary:
stop_for_harm_or_data_failure:
pass_revise_stop_rule:
actual_sample:
actual_result:
uncertainty:
data_quality_findings:
confounders:
supported_claim:
unsupported_claims: []
next_decision:
evidence_links: []
```

Blank fields mean unresolved design. Do not fill actual results with expected values. Thresholds must reflect the decision's cost and risk; there is no universal conversion-rate target.

## Filled first experiment plan: local routing conformance

This planned experiment is ready to implement against [the six-account fixture](10-reliable-engineering.md). It is a deterministic conformance comparison, not a customer conversion experiment. All design values below are proposed and fixed for this example. Actual results remain empty until a build is run.

```yaml
name: Six-account routing conformance
status: planned
business_problem: Test whether explicit qualification and routing rules can be implemented without lost accounts or duplicate assignment effects.
operator: Illustrative revenue operator, not a real company contact.
source_evidence:
  - Synthetic fixture in 10-reliable-engineering.md; no observed customer need claimed.
hypothesis: The candidate local workflow will reproduce the declared manual policy for all six accounts and recover an uncertain write without creating a second effect.
alternative_explanation: A manual review may be simpler and adequate at this volume; passing conformance does not justify automation commercially.
decision_to_make: Accept a bounded technical demonstration, revise its logic, or stop because its chosen scope cannot be implemented safely.
intervention: Candidate local workflow with validation, explicit routing, event ledger, action ledger and local sink.
comparison: A frozen manual-policy answer key consisting of the six expected account outcomes below, prepared before implementation.
population: Exactly the six synthetic accounts acme, birch, cedar, delta, elm and fir.
input_deliveries: 7
unique_events: 6
fit_eligible_accounts: 4
fit_eligibility_unknown_accounts: 1
excluded_accounts: 1
routeable_eligible_accounts: 3
eligible_accounts_held_for_region: 1
unit_of_assignment: None; deterministic fixture comparison, no random assignment.
unit_of_analysis: Account; deliveries are reconciled separately.
assignment_method: Not applicable to this technical test.
primary_metric: Correct final account dispositions divided by all six fixture accounts.
metric_definition: A disposition is correct only if eligibility, review reason, ownership and side-effect count all match the frozen answer key by the end of the simulated observation window.
expected_primary_metric: 6 / 6, or 100 percent, as a proposed conformance requirement.
secondary_metrics:
  - Confirmed correct owner coverage among all fit-eligible accounts is expected to be 3 / 4, or 75 percent; elm is intentionally held for missing region.
  - Confirmed correct ownership among routeable eligible accounts is expected to be 3 / 3, or 100 percent, including preserved ownership for fir.
  - New effective assignment count is expected to be 2, for acme and delta.
quality_metrics:
  - Seven source deliveries reconcile to six unique events and one source duplicate.
  - Six account outcomes reconcile to three ownership decisions, two review cases and one exclusion.
  - Replay attempts are recorded separately and do not increase source-delivery counts.
guardrail_metrics:
  - Zero silently missing accounts.
  - Zero duplicate assignment effects.
  - Zero assignments for birch, cedar or elm.
  - Zero reassignment of fir.
  - Zero writes outside the local sink.
minimum_effect_worth_acting_on: Not a lift test; exact policy conformance is required.
sample_size_method: Exhaustive test of this declared fixture; no statistical generalization.
planned_sample: All six accounts in each required scenario.
observation_window: Simulated time from zero to 120 seconds for each scenario; no real customer response window is implied.
scenario_schedule:
  - Nominal run processes seven deliveries at simulated time zero and checks final state at 120 seconds.
  - Replay run repeats the same input after its first completion and checks that final effective assignments remain two.
  - Partial-failure run accepts delta at the sink at second 8, simulates lost confirmation at second 10, reconciles at second 60 and checks final state at second 120.
fixed_stop_or_valid_sequential_method: Stop each scenario at simulated second 120; inspect all required scenarios before accepting. No significance testing or optional winner selection.
exclusions: None; missing attributes remain in the fixture and denominator.
missing_data_policy: Birch remains eligibility review; elm remains region review; any missing expected result fails conformance.
cost_and_time_ceiling: No paid services and no external writes; use the bounded local build and test blocks in 12-execution-and-hiring.md.
permissions_and_data_boundary: Synthetic local records only; illustrative owner names identify fixture values, not researched people.
stop_for_harm_or_data_failure: Stop immediately if an external write is attempted or a record is silently lost; preserve diagnostic state.
pass_revise_stop_rule:
  - Pass only when every required scenario has six correct dispositions, reconciled counts and every guardrail satisfied by second 120.
  - Revise when a specific implementation defect is found; record the failing output and rerun the affected scenario plus relevant regression cases.
  - Stop the current design if safe recovery requires unavailable sink capabilities; narrow the demonstration or require manual reconciliation and revise the plan before running again.
actual_sample: null
actual_result: null
uncertainty: Fixture coverage cannot establish performance on real populations, operator usefulness, production scale or revenue impact.
data_quality_findings: null
confounders: null
supported_claim: null
unsupported_claims:
  - Real company adoption.
  - Faster sales response.
  - Increased conversion or revenue.
next_decision: null
evidence_links: []
```

Frozen expected account outputs:

| Account | Eligibility | Final disposition by simulated second 120 | New effective assignments |
| --- | --- | --- | --- |
| acme | Eligible | Mira confirmed | 1 |
| birch | Unknown | Review for missing employee count | 0 |
| cedar | Excluded | Excluded by industry rule | 0 |
| delta | Eligible | Sam confirmed, including after uncertain-write recovery | 1 |
| elm | Eligible | Review for missing region | 0 |
| fir | Eligible | Priya preserved | 0 |

The 75 percent owner-coverage figure is an expected consequence of missing region data, not a target to optimize by dropping elm from the denominator. The separate routeable denominator explains what the workflow can resolve. Improving coverage requires new valid information or a changed policy, followed by a new recorded test plan. It does not permit guessing region.

## Assignment, power and stopping

Assign at a unit that avoids contamination. If users within one account share a workflow, assigning accounts may be more appropriate than assigning each event or user. Analyze with the chosen design; do not pretend correlated events are independent accounts. Keep assignment stable and record exposure, not only successful outcomes.

Plan sample size using a representative baseline, the smallest effect worth detecting, variability, allocation and desired error/power settings. State those assumptions and the calculation method. Do not invent a sample size from a convenient calendar duration. [Statsig's power-analysis documentation](https://docs.statsig.com/experiments/power-analysis) describes these planning inputs.

Before interpreting lift, inspect data quality and allocation. Unexpected treatment/control sample ratios can signal assignment or measurement defects. Do not repair the appearance by deleting inconvenient records. See [Microsoft's sample-ratio mismatch research](https://www.microsoft.com/en-us/research/publication/diagnosing-sample-ratio-mismatch-in-online-controlled-experiments-a-taxonomy-and-rules-of-thumb-for-practitioners/).

Choose one primary outcome and distinguish diagnostic and guardrail metrics. With a fixed-horizon design, do not stop because repeated significance checks first produce a favorable result. A sequential design requires a valid prespecified method. Safety or severe data failure can stop a run, but the resulting analysis must reflect that interruption. These principles follow [Microsoft's trustworthy-experimentation guidance](https://www.microsoft.com/en-us/research/articles/patterns-of-trustworthy-experimentation-during-experiment-stage/).

## Worked arithmetic: conversion

Synthetic example: 200 eligible accounts in control, 20 convert. Another 200 in treatment, 30 convert, with complete windows and valid assignment assumed for illustration.

- Control conversion: 20 / 200 = 10 percent.
- Treatment conversion: 30 / 200 = 15 percent.
- Absolute difference: 15 minus 10 = 5 percentage points.
- Relative difference: (15 minus 10) / 10 = 50 percent.

The relative figure sounds large but hides uncertainty. A rough independent-binomial normal approximation gives standard error of the difference as the square root of `(0.10 × 0.90 / 200) + (0.15 × 0.85 / 200)`, about 0.033. An illustrative 95 percent interval is 0.05 plus or minus 1.96 × 0.033, roughly minus 1.5 to plus 11.5 percentage points. This approximation is not a substitute for selecting the analysis method before a real experiment, checking assumptions and handling clustering or sequential testing correctly.

Conclusion for this example: observed difference is positive; the approximate interval includes no improvement. Do not declare a proven winner or multiply the apparent lift by annual revenue. The decision may be to gather a justified larger sample, revise the test or retain the simpler option. "No conclusive improvement" does not mean the effects are identical.

## Worked arithmetic: time and cost

Synthetic comparison: the same twenty cases take 100 total operator minutes manually and 40 minutes with a reviewed workflow. Observed saving is 60 minutes for that set, or 3 minutes per case. Setup, maintenance and review are additional costs. If setup took 180 minutes, a naive task-time break-even is 180 / 3 = 60 cases, assuming the saving persists and ignoring other costs. State those assumptions instead of reporting an unconditional return.

If a proposed enrichment run costs 4 units of currency and yields 16 accepted usable records, cost per accepted record is 4 / 16 = 0.25. Cost per returned record would answer a different question. Zero accepted records makes the useful-output denominator zero; report no usable output rather than a flattering cost ratio.

For a real timed comparison, record task order, task difficulty, reviewer time and operator familiarity. Counterbalance order where feasible so practicing the manual task does not unfairly favor the later method. Small convenience samples support a local usability decision, not universal productivity claims.

## Low traffic and missing access

If a real company has too few eligible accounts to detect a meaningful outcome difference within the available time, do not force a winner. Options:

- Test technical correctness and measurement first using synthetic fixtures.
- Run observed operator tasks to find friction and mistakes.
- Use a small pilot to estimate baseline and variability, labeling estimates uncertain.
- Choose a stronger near-term decision metric only if its relationship to the business question is defensible.
- Extend observation only under a justified plan, or stop if the cost exceeds the decision value.

Without real customer access, use local tests and case-based review. Synthetic events cannot establish market demand, real activation or revenue lift.

## Interpretation traps and decision rules

Selection bias: self-selected users may differ from the target population. State who was excluded and who never entered the data. Survivorship: reviewing only successful records hides failed inputs. Missing events: a drop may mean tracking broke. Time effects: seasonality, campaigns or staffing can change before-and-after results. Attribution rules assign credit; they do not prove causation. A dashboard trend is not an experiment. Microsoft's [metric-interpretation research](https://www.microsoft.com/en-us/research/publication/a-dirty-dozen-twelve-common-metric-interpretation-pitfalls-in-online-controlled-experiments/) provides primary examples of interpretation failures.

Proposed local decision rule for the first engineering demonstration: any silent loss, duplicated side effect or irreproducible metric blocks acceptance. If correctness passes but operator usefulness remains unknown, package it as a tested demonstration and seek feedback. If the premise is disproved, stop the business hypothesis and retain only the transferable capability evidence.
