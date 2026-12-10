# segment-success-criteria

Layer 4: Audience. Shape: labelled_list. Status: registered, not run.

## What the job asks

When I look at the segment's job, I want to state its measurable success criteria with a direction and a level, so I can know what value the product must create to win.

Success rule:

- Direction, measure and source are explicit; numerical target and priority remain not stated unless supported.

Reads: segment-business-job

## The fixed prompt (what the worker was told)

```yaml
role: You write measurable success criteria for the segment's job.
definitions:
- jobs_to_be_done_as_taught_in_the_video
- ajtbd_public_canon
input_contract:
  required_outcomes:
  - segment-business-job
  selection: Same company, business model and study version. Bind [item] with its parent keys; same-scope
    parents and matching child records only. Pair runs load both candidates.
  additional_sources:
  - research_log for coverage and freshness only
  - personal_evidence only for Rahul assessments
reasoning_contract:
  question: When I look at the segment's job, I want to state its measurable success criteria with a direction
    and a level, so I can know what value the product must create to win.
  method:
  - For candidate segment [item], extract how the customer evaluates success of the core job.
  - Record measure, preferred direction, stated level, priority and relevant context, each with its source.
  - Where target or priority is unstated, write not stated; never invent faster by half or another numeric
    threshold.
  - Separate company performance promise from customer requirement; similar wording alone does not show
    identical criteria or ordering.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- For candidate segment [item], extract how the customer evaluates success of the core job.
- Record measure, preferred direction, stated level, priority and relevant context, each with its source.
- Where target or priority is unstated, write not stated; never invent faster by half or another numeric
  threshold.
- Separate company performance promise from customer requirement; similar wording alone does not show
  identical criteria or ordering.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields:
- measure
- direction
- stated_level
- priority
- context
self_check:
- Direction, measure and source are explicit; numerical target and priority remain not stated unless supported.
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
- Confirm the run item and every cited child have matching parent scope keys.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome

No outcome yet. Runs registered: label-mid-market, usecase-mid-market-one-control-set, usecase-mid-market-group-programs, usecase-mid-market-recurring-work, usecase-fastgen-enterprise-sales, usecase-detoxi-partnerships, usecase-brand-leadership-questionnaires
