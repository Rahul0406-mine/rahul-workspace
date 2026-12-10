# segment-habit-stated

Layer 4: Audience. Shape: labelled_list. Status: not reached.

## What the job asks

When I know a segment's present ways of doing the job, I want to state the habit that holds it in place, so I can see what the product has to out pull.

Success rule:

- Persistence or inertia has evidence or is explicitly hypothetical; a listed alternative alone does not establish habit.

Reads: segment-consideration-set

## The fixed prompt (what the worker was told)

```yaml
role: You state the habit that holds one candidate segment in place. It is an inference.
definitions:
- four_forces_of_progress
input_contract:
  required_outcomes:
  - segment-consideration-set
  selection: Same company, business model and study version. Bind [item] with its parent keys; same-scope
    parents and matching child records only. Pair runs load both candidates.
  additional_sources:
  - research_log for coverage and freshness only
  - personal_evidence only for Rahul assessments
reasoning_contract:
  question: When I know a segment's present ways of doing the job, I want to state the habit that holds
    it in place, so I can see what the product has to out pull.
  method:
  - For candidate segment [item], inspect evidence that existing ways are retained through familiarity,
    routines or switching commitments.
  - Distinguish habitual preference from rational contract, technical or process constraints.
  - A listed alternative alone does not prove inertia; name actual persistence evidence or label inference.
  - Return bounded present-solution account with unresolved strength.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- For candidate segment [item], inspect evidence that existing ways are retained through familiarity,
  routines or switching commitments.
- Distinguish habitual preference from rational contract, technical or process constraints.
- A listed alternative alone does not prove inertia; name actual persistence evidence or label inference.
- Return bounded present-solution account with unresolved strength.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields: []
self_check:
- Persistence or inertia has evidence or is explicitly hypothetical; a listed alternative alone does not
  establish habit.
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
- Confirm the run item and every cited child have matching parent scope keys.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome

No outcome yet.
