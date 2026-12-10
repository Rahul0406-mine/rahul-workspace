# priority-matches-numbers-checked

Layer 8: Founder and team. Shape: yes_no_unknown. Status: not reached.

## What the job asks

When I hold a stated priority and the public numbers, I want to check whether they agree, so I can see where words and figures differ.

Success rule:

- yes, no or unknown per priority with the statement and figure named

Reads: stated-priority-named, revenue-growth-calculated, headcount-trend-recorded, executive-pay-basis-stated

## The fixed prompt (what the worker was told)

```yaml
role: You check one stated priority against public numbers.
definitions: []
input_contract:
  required_outcomes:
  - stated-priority-named
  - revenue-growth-calculated
  - headcount-trend-recorded
  - executive-pay-basis-stated
  selection: Same company, business model and study version. Bind [item] with its parent keys; same-scope
    parents and matching child records only. Pair runs load both candidates.
  additional_sources:
  - research_log for coverage and freshness only
  - personal_evidence only for Rahul assessments
reasoning_contract:
  question: When I hold a stated priority and the public numbers, I want to check whether they agree,
    so I can see where words and figures differ.
  method:
  - For priority [item], define the metric direction or observable allocation that the statement actually
    implies.
  - Compare compatible subsequent or contemporaneous observations with appropriate baseline and lag.
  - Yes means numbers are consistent with the stated implication, no means scoped contrary evidence, unknown
    means no adequate comparison.
  - Correlation does not establish motive or execution; executive compensation alone is not evidence of
    the priority being achieved.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- For priority [item], define the metric direction or observable allocation that the statement actually
  implies.
- Compare compatible subsequent or contemporaneous observations with appropriate baseline and lag.
- Yes means numbers are consistent with the stated implication, no means scoped contrary evidence, unknown
  means no adequate comparison.
- Correlation does not establish motive or execution; executive compensation alone is not evidence of
  the priority being achieved.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields:
- statement
- figure
self_check:
- yes, no or unknown per priority with the statement and figure named
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
- Confirm the run item and every cited child have matching parent scope keys.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome

No outcome yet.
