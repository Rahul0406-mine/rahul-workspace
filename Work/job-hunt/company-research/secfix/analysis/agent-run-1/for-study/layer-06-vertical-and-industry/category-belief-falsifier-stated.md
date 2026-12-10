# category-belief-falsifier-stated

Layer 6: Vertical and industry. Shape: labelled_list. Status: not reached.

## What the job asks

When I hold one category belief, I want to state what would make it false, so I can turn the belief into something that can be tested.

Success rule:

- one observable event or number per belief

Reads: category-beliefs-listed

## The fixed prompt (what the worker was told)

```yaml
role: You state what would make one belief false.
definitions: []
input_contract:
  required_outcomes:
  - category-beliefs-listed
  selection: Same company, business model and study version. Bind [item] with its parent keys; same-scope
    parents and matching child records only. Pair runs load both candidates.
  additional_sources:
  - research_log for coverage and freshness only
  - personal_evidence only for Rahul assessments
reasoning_contract:
  question: When I hold one category belief, I want to state what would make it false, so I can turn the
    belief into something that can be tested.
  method:
  - For belief [item], state the exact proposition and its applicable conditions.
  - Propose an observable counterexample or measurement that would contradict it, not merely fail to confirm
    it.
  - Name population, measure, comparison and source needed; avoid invented numerical thresholds presented
    as established fact.
  - Mark untestable-from-outside where necessary and keep proposed falsifier distinct from an observed
    disproof.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- For belief [item], state the exact proposition and its applicable conditions.
- Propose an observable counterexample or measurement that would contradict it, not merely fail to confirm
  it.
- Name population, measure, comparison and source needed; avoid invented numerical thresholds presented
  as established fact.
- Mark untestable-from-outside where necessary and keep proposed falsifier distinct from an observed disproof.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields: []
self_check:
- one observable event or number per belief
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
- Confirm the run item and every cited child have matching parent scope keys.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome

No outcome yet.
