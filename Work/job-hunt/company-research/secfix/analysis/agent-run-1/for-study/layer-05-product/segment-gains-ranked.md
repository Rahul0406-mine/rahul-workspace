# segment-gains-ranked

Layer 5: Product. Shape: ordered_list. Status: not reached.

## What the job asks

When I hold a segment's gains, I want to rank them from essential to nice to have, so I can point the fit test at the gains that matter.

Success rule:

- Importance follows customer criterion evidence with explicit anchors; missing importance stays unscored.

Reads: segment-gains-listed, final-segments-decided

## The fixed prompt (what the worker was told)

```yaml
role: You rank the gains of one segment.
definitions:
- value_proposition_canvas
- value_proposition_design_trigger_questions
input_contract:
  required_outcomes:
  - segment-gains-listed
  - final-segments-decided
  selection: Same company, business model and study version. Bind [item] with its parent keys; same-scope
    parents and matching child records only. Pair runs load both candidates.
  additional_sources:
  - research_log for coverage and freshness only
  - personal_evidence only for Rahul assessments
reasoning_contract:
  question: When I hold a segment's gains, I want to rank them from essential to nice to have, so I can
    point the fit test at the gains that matter.
  method:
  - For final segment [item], assess evidenced importance of each gain to job completion.
  - 'Workspace anchors: 1 optional improvement, 2 materially improves outcome or efficiency, 3 necessary
    for the customer stated success criterion.'
  - Score only where customer evidence or an explicitly bounded inference supports the anchor; unknown
    stays unscored.
  - Rank by importance with ties visible; gain type order does not establish actual customer priority.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- For final segment [item], assess evidenced importance of each gain to job completion.
- 'Workspace anchors: 1 optional improvement, 2 materially improves outcome or efficiency, 3 necessary
  for the customer stated success criterion.'
- Score only where customer evidence or an explicitly bounded inference supports the anchor; unknown stays
  unscored.
- Rank by importance with ties visible; gain type order does not establish actual customer priority.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields:
- importance
self_check:
- Importance follows customer criterion evidence with explicit anchors; missing importance stays unscored.
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
- Confirm the run item and every cited child have matching parent scope keys.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome

No outcome yet.
