# build-stop-condition-stated

Layer 9: Problems. Shape: labelled_list. Status: not reached.

## What the job asks

When the first test is defined, I want to state the observation that would end the work, so I can stop without sunk cost.

Success rule:

- one observable condition

Reads: build-first-test-defined

## The fixed prompt (what the worker was told)

```yaml
role: You state the observation that would end the work on one build.
definitions: []
input_contract:
  required_outcomes:
  - build-first-test-defined
  selection: Same company, business model and study version. Bind [item] with its parent keys; same-scope
    parents and matching child records only. Pair runs load both candidates.
  additional_sources:
  - research_log for coverage and freshness only
  - personal_evidence only for Rahul assessments
reasoning_contract:
  question: When the first test is defined, I want to state the observation that would end the work, so
    I can stop without sunk cost.
  method:
  - For build [item], use the proposed test and intervention assumptions to define one observable stopping
    condition.
  - Distinguish stop, revise and continue; absence of immediate commercial impact in a synthetic test
    is not a valid company-value test.
  - Name the observation, data source and decision that follows.
  - If no defensible condition exists, report that gap rather than inventing a deadline.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- For build [item], use the proposed test and intervention assumptions to define one observable stopping
  condition.
- Distinguish stop, revise and continue; absence of immediate commercial impact in a synthetic test is
  not a valid company-value test.
- Name the observation, data source and decision that follows.
- If no defensible condition exists, report that gap rather than inventing a deadline.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields: []
self_check:
- one observable condition
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
- Confirm the run item and every cited child have matching parent scope keys.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome

No outcome yet.
