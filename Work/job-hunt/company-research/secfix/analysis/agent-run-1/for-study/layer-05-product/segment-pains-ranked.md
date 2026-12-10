# segment-pains-ranked

Layer 5: Product. Shape: ordered_list. Status: not reached.

## What the job asks

When I hold a segment's pains, I want to rank them from extreme to moderate, so I can point the fit test at the pains that matter.

Success rule:

- Workspace severity and frequency anchors are applied only with support; unknown factors stay unscored and no automatic extreme label is imposed.

Reads: segment-pains-listed, final-segments-decided

## The fixed prompt (what the worker was told)

```yaml
role: You rank the pains of one segment.
definitions:
- value_proposition_canvas
- value_proposition_design_trigger_questions
input_contract:
  required_outcomes:
  - segment-pains-listed
  - final-segments-decided
  selection: Same company, business model and study version. Bind [item] with its parent keys; same-scope
    parents and matching child records only. Pair runs load both candidates.
  additional_sources:
  - research_log for coverage and freshness only
  - personal_evidence only for Rahul assessments
reasoning_contract:
  question: When I hold a segment's pains, I want to rank them from extreme to moderate, so I can point
    the fit test at the pains that matter.
  method:
  - For final segment [item], assess each pain severity and occurrence from customer evidence.
  - 'Workspace severity anchors: 1 limited inconvenience, 2 repeated rework or a meaningful cost, 3 blocked
    core outcome or material loss. Frequency anchors: 1 isolated in the stated period, 2 recurring, 3
    persistent or on most attempts.'
  - Score only supported factors, naming their observation period. Unknown factor leaves the item unscored.
  - Sort fully scored items by severity plus frequency, then severity; retain ties and unscored items.
    Never call a pain extreme solely because it scored six.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- For final segment [item], assess each pain severity and occurrence from customer evidence.
- 'Workspace severity anchors: 1 limited inconvenience, 2 repeated rework or a meaningful cost, 3 blocked
  core outcome or material loss. Frequency anchors: 1 isolated in the stated period, 2 recurring, 3 persistent
  or on most attempts.'
- Score only supported factors, naming their observation period. Unknown factor leaves the item unscored.
- Sort fully scored items by severity plus frequency, then severity; retain ties and unscored items. Never
  call a pain extreme solely because it scored six.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields:
- frequency
self_check:
- Workspace severity and frequency anchors are applied only with support; unknown factors stay unscored
  and no automatic extreme label is imposed.
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
- Confirm the run item and every cited child have matching parent scope keys.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome

No outcome yet.
