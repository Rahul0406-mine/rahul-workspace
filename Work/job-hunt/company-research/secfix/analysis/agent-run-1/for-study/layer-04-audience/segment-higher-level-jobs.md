# segment-higher-level-jobs

Layer 4: Audience. Shape: labelled_list. Status: not reached.

## What the job asks

When I know the segment's business and personal jobs, I want to state the higher jobs they serve, so I can see what the segment is really trying to achieve.

Success rule:

- Supported purpose links preserve parallel branches and stop where evidence stops.

Reads: segment-business-job, segment-personal-job

## The fixed prompt (what the worker was told)

```yaml
role: You climb the job chain one level at a time.
definitions:
- jobs_to_be_done_as_taught_in_the_video
- ajtbd_public_canon
input_contract:
  required_outcomes:
  - segment-business-job
  - segment-personal-job
  selection: Same company, business model and study version. Bind [item] with its parent keys; same-scope
    parents and matching child records only. Pair runs load both candidates.
  additional_sources:
  - research_log for coverage and freshness only
  - personal_evidence only for Rahul assessments
reasoning_contract:
  question: When I know the segment's business and personal jobs, I want to state the higher jobs they
    serve, so I can see what the segment is really trying to achieve.
  method:
  - For candidate segment [item], ask what purpose the evidenced core job serves and attach each proposed
    parent link to evidence.
  - Preserve separate business and personal branches; do not assume the product serves every higher purpose.
  - Stop when no supported parent remains, not at an imagined universal aspiration.
  - Return a bounded purpose graph with unsupported links explicitly unresolved.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- For candidate segment [item], ask what purpose the evidenced core job serves and attach each proposed
  parent link to evidence.
- Preserve separate business and personal branches; do not assume the product serves every higher purpose.
- Stop when no supported parent remains, not at an imagined universal aspiration.
- Return a bounded purpose graph with unsupported links explicitly unresolved.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields: []
self_check:
- Supported purpose links preserve parallel branches and stop where evidence stops.
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
- Confirm the run item and every cited child have matching parent scope keys.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome

No outcome yet.
