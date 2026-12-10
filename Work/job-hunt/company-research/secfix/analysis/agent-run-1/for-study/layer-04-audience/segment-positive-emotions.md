# segment-positive-emotions

Layer 4: Audience. Shape: labelled_list. Status: not reached.

## What the job asks

When the segment's job is done well, I want to list how it wants to feel, so I can see the feeling the buyer is buying.

Success rule:

- each feeling quoted or tagged inferred

Reads: segment-success-criteria

## The fixed prompt (what the worker was told)

```yaml
role: You list the feelings the segment wants when the job is done well.
definitions:
- jobs_to_be_done_as_taught_in_the_video
- value_proposition_design_trigger_questions
input_contract:
  required_outcomes:
  - segment-success-criteria
  selection: Same company, business model and study version. Bind [item] with its parent keys; same-scope
    parents and matching child records only. Pair runs load both candidates.
  additional_sources:
  - research_log for coverage and freshness only
  - personal_evidence only for Rahul assessments
reasoning_contract:
  question: When the segment's job is done well, I want to list how it wants to feel, so I can see the
    feeling the buyer is buying.
  method:
  - For candidate segment [item], extract desired feelings explicitly associated with successful progress.
  - Distinguish customer words from company advertising and analytical inference.
  - Do not infer relief, pride or confidence merely because a success criterion improves.
  - Return supported desired feelings or no evidence, with human evidence type and role scope.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- For candidate segment [item], extract desired feelings explicitly associated with successful progress.
- Distinguish customer words from company advertising and analytical inference.
- Do not infer relief, pride or confidence merely because a success criterion improves.
- Return supported desired feelings or no evidence, with human evidence type and role scope.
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
