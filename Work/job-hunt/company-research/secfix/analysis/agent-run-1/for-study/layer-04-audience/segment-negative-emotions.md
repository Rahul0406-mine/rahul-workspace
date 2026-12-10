# segment-negative-emotions

Layer 4: Audience. Shape: labelled_list. Status: not reached.

## What the job asks

When the segment's job is not yet done, I want to list the negative feelings it has, so I can see the pain the product is bought to remove.

Success rule:

- each feeling quoted or tagged inferred

Reads: segment-context-described

## The fixed prompt (what the worker was told)

```yaml
role: You list the feelings of a segment whose job is not done.
definitions:
- jobs_to_be_done_as_taught_in_the_video
- value_proposition_design_trigger_questions
input_contract:
  required_outcomes:
  - segment-context-described
  selection: Same company, business model and study version. Bind [item] with its parent keys; same-scope
    parents and matching child records only. Pair runs load both candidates.
  additional_sources:
  - research_log for coverage and freshness only
  - personal_evidence only for Rahul assessments
reasoning_contract:
  question: When the segment's job is not yet done, I want to list the negative feelings it has, so I
    can see the pain the product is bought to remove.
  method:
  - For candidate segment [item], extract actual words about feelings while progress is blocked.
  - Keep business pain such as rework separate from emotional response such as frustration.
  - Tag personal statements by human evidence type; promotional pain language is company claimed, not
    customer testimony.
  - Do not infer anxiety or shame from the fact that the task takes time; return no evidence where needed.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- For candidate segment [item], extract actual words about feelings while progress is blocked.
- Keep business pain such as rework separate from emotional response such as frustration.
- Tag personal statements by human evidence type; promotional pain language is company claimed, not customer
  testimony.
- Do not infer anxiety or shame from the fact that the task takes time; return no evidence where needed.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields: []
self_check:
- each feeling quoted or tagged inferred
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
- Confirm the run item and every cited child have matching parent scope keys.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome

No outcome yet.
