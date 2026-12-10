# segment-transferrer-supporting-job

Layer 4: Audience. Shape: labelled_list. Status: registered, not run.

## What the job asks

When a segment stops using the product or moves on, I want to state what happens to it, so I can see the cost of leaving, which sets lock in.

Success rule:

- export, cancel and migrate steps named or the words not public

Reads: segment-business-job

## The fixed prompt (what the worker was told)

```yaml
role: You describe what happens when a segment leaves.
definitions:
- jobs_to_be_done_as_taught_in_the_video
input_contract:
  required_outcomes:
  - segment-business-job
  selection: Same company, business model and study version. Bind [item] with its parent keys; same-scope
    parents and matching child records only. Pair runs load both candidates.
  additional_sources:
  - research_log for coverage and freshness only
  - personal_evidence only for Rahul assessments
reasoning_contract:
  question: When a segment stops using the product or moves on, I want to state what happens to it, so
    I can see the cost of leaving, which sets lock in.
  method:
  - For candidate segment [item], extract work required to stop use, export, migrate or dispose of the
    solution.
  - Distinguish documented procedures, contractual conditions and measured switching burden.
  - A cancellation button does not prove easy data migration; an export feature does not prove portability.
  - Preserve unknown steps and costs; do not infer lock-in from lack of public instructions.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- For candidate segment [item], extract work required to stop use, export, migrate or dispose of the solution.
- Distinguish documented procedures, contractual conditions and measured switching burden.
- A cancellation button does not prove easy data migration; an export feature does not prove portability.
- Preserve unknown steps and costs; do not infer lock-in from lack of public instructions.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields: []
self_check:
- export, cancel and migrate steps named or the words not public
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
- Confirm the run item and every cited child have matching parent scope keys.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome

No outcome yet. Runs registered: label-mid-market, usecase-mid-market-one-control-set, usecase-mid-market-group-programs, usecase-mid-market-recurring-work, usecase-fastgen-enterprise-sales, usecase-detoxi-partnerships, usecase-brand-leadership-questionnaires
