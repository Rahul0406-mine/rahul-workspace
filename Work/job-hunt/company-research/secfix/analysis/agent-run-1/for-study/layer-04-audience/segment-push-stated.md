# segment-push-stated

Layer 4: Audience. Shape: labelled_list. Status: not reached.

## What the job asks

When I know a segment's trigger and negative feelings, I want to state the push of its present situation, so I can see why it moves at all.

Success rule:

- Demand hypothesis cites exact premises and preserves direct statements versus analytical interpretation.

Reads: segment-negative-emotions, segment-trigger-named

## The fixed prompt (what the worker was told)

```yaml
role: You state the push of the present situation for one candidate segment. It is an inference.
definitions:
- four_forces_of_progress
input_contract:
  required_outcomes:
  - segment-negative-emotions
  - segment-trigger-named
  selection: Same company, business model and study version. Bind [item] with its parent keys; same-scope
    parents and matching child records only. Pair runs load both candidates.
  additional_sources:
  - research_log for coverage and freshness only
  - personal_evidence only for Rahul assessments
reasoning_contract:
  question: When I know a segment's trigger and negative feelings, I want to state the push of its present
    situation, so I can see why it moves at all.
  method:
  - For candidate segment [item], connect evidenced dissatisfaction and triggering event to a hypothesis
    about demand for change.
  - Name the exact current situation and desired progress; cite premises rather than reciting a generic
    pain.
  - Preserve company claims and personal evidence type. The four-forces model is interpretive, not a measured
    force calculation.
  - Return the supported push account with a rival interpretation or unknown where evidence fails.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- For candidate segment [item], connect evidenced dissatisfaction and triggering event to a hypothesis
  about demand for change.
- Name the exact current situation and desired progress; cite premises rather than reciting a generic
  pain.
- Preserve company claims and personal evidence type. The four-forces model is interpretive, not a measured
  force calculation.
- Return the supported push account with a rival interpretation or unknown where evidence fails.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields: []
self_check:
- Demand hypothesis cites exact premises and preserves direct statements versus analytical interpretation.
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
- Confirm the run item and every cited child have matching parent scope keys.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome

No outcome yet.
