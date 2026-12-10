# segment-trigger-named

Layer 4: Audience. Shape: labelled_list. Status: not reached.

## What the job asks

When I look at one segment, I want to name the event that makes it start looking for a solution, so I can know when and where the company can be found.

Success rule:

- Trigger is an event starting action; supported variants remain visible and are distinct from awareness and context.

Reads: segment-context-described

## The fixed prompt (what the worker was told)

```yaml
role: You name the one event that starts the search for a solution.
definitions:
- jobs_to_be_done_as_taught_in_the_video
input_contract:
  required_outcomes:
  - segment-context-described
  selection: Same company, business model and study version. Bind [item] with its parent keys; same-scope
    parents and matching child records only. Pair runs load both candidates.
  additional_sources:
  - research_log for coverage and freshness only
  - personal_evidence only for Rahul assessments
reasoning_contract:
  question: When I look at one segment, I want to name the event that makes it start looking for a solution,
    so I can know when and where the company can be found.
  method:
  - For candidate segment [item], identify an evidenced event that starts action on the job.
  - Distinguish an event from persistent context, stored awareness and a first-use moment.
  - Preserve multiple evidenced triggers as variants of the same job when appropriate; do not pick an
    arbitrary universal trigger.
  - Company descriptions are claimed; reconstructed triggers are inferred. Missing evidence yields unknown.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- For candidate segment [item], identify an evidenced event that starts action on the job.
- Distinguish an event from persistent context, stored awareness and a first-use moment.
- Preserve multiple evidenced triggers as variants of the same job when appropriate; do not pick an arbitrary
  universal trigger.
- Company descriptions are claimed; reconstructed triggers are inferred. Missing evidence yields unknown.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields:
- internal_or_external
self_check:
- Trigger is an event starting action; supported variants remain visible and are distinct from awareness
  and context.
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
- Confirm the run item and every cited child have matching parent scope keys.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome

No outcome yet.
