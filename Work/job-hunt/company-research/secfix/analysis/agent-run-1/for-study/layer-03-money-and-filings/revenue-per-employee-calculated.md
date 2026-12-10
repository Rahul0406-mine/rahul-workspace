# revenue-per-employee-calculated

Layer 3: Money and filings. Shape: figure. Status: not reached.

## What the job asks

When I know revenue and headcount for the same period, I want to calculate revenue per employee, so I can judge how lean the company runs.

Success rule:

- revenue and headcount from the same period or the gap stated

Reads: revenue-figure-recorded, headcount-trend-recorded

## The fixed prompt (what the worker was told)

```yaml
role: You calculate revenue per employee when the periods match.
definitions: []
input_contract:
  required_outcomes:
  - revenue-figure-recorded
  - headcount-trend-recorded
  selection: Same company, business model and study version. Load every relevant repeated item for each
    named dependency, retaining parent keys; never select one arbitrary child.
  additional_sources:
  - research_log for coverage and freshness only
  - personal_evidence only for Rahul assessments
reasoning_contract:
  question: When I know revenue and headcount for the same period, I want to calculate revenue per employee,
    so I can judge how lean the company runs.
  method:
  - Select annual revenue and a supported average employee count over the same entity and interval.
  - Divide revenue by average employees with units; if only a point-in-time denominator exists, label
    the limitation and do not present it as fully comparable productivity.
  - Do not mix annual recurring revenue with accounting revenue or parent revenue with subsidiary staff.
  - Recompute; no efficiency conclusion without an appropriate comparator and definition.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- Select annual revenue and a supported average employee count over the same entity and interval.
- Divide revenue by average employees with units; if only a point-in-time denominator exists, label the
  limitation and do not present it as fully comparable productivity.
- Do not mix annual recurring revenue with accounting revenue or parent revenue with subsidiary staff.
- Recompute; no efficiency conclusion without an appropriate comparator and definition.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields:
- period_gap
self_check:
- revenue and headcount from the same period or the gap stated
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome

No outcome yet.
