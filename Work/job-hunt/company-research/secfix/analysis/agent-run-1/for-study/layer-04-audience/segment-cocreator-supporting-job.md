# segment-cocreator-supporting-job

Layer 4: Audience. Shape: labelled_list. Status: registered, not run.

## What the job asks

When a segment starts using the product, I want to state what the customer must contribute, such as data, setup and training, so I can see the work the customer does to get value.

Success rule:

- each contribution named or the words none found

Reads: segment-business-job, value-propositions-listed

## The fixed prompt (what the worker was told)

```yaml
role: You list what the customer must contribute to get value.
definitions:
- jobs_to_be_done_as_taught_in_the_video
input_contract:
  required_outcomes:
  - segment-business-job
  - value-propositions-listed
  selection: Same company, business model and study version. Bind [item] with its parent keys; same-scope
    parents and matching child records only. Pair runs load both candidates.
  additional_sources:
  - research_log for coverage and freshness only
  - personal_evidence only for Rahul assessments
reasoning_contract:
  question: When a segment starts using the product, I want to state what the customer must contribute,
    such as data, setup and training, so I can see the work the customer does to get value.
  method:
  - For candidate segment [item], inspect supported customer contributions to create or receive value.
  - Identify data preparation, setup, integration, training or other required work only when evidence
    names it.
  - Distinguish mandatory contribution, optional enhancement and vendor-provided service.
  - Return customer jobs with actor, desired outcome and source; integration existence alone does not
    prove customer effort.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- For candidate segment [item], inspect supported customer contributions to create or receive value.
- Identify data preparation, setup, integration, training or other required work only when evidence names
  it.
- Distinguish mandatory contribution, optional enhancement and vendor-provided service.
- Return customer jobs with actor, desired outcome and source; integration existence alone does not prove
  customer effort.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields: []
self_check:
- each contribution named or the words none found
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
- Confirm the run item and every cited child have matching parent scope keys.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome

No outcome yet. Runs registered: label-mid-market, usecase-mid-market-one-control-set, usecase-mid-market-group-programs, usecase-mid-market-recurring-work, usecase-fastgen-enterprise-sales, usecase-detoxi-partnerships, usecase-brand-leadership-questionnaires
