# segment-needs-distinct-tested

Layer 4: Audience. Shape: yes_no_unknown. Status: not reached.

## What the job asks

When I compare two segments, I want to test whether they need different offers, so I can keep a segment separate only when its need differs.

Success rule:

- yes, no or unknown per pair with claim numbers

Reads: segment-business-job, segment-success-criteria

## The fixed prompt (what the worker was told)

```yaml
role: You test one pair of segments for different needs.
definitions:
- business_model_canvas.blocks
input_contract:
  required_outcomes:
  - segment-business-job
  - segment-success-criteria
  selection: Same company, business model and study version. Bind [item] with its parent keys; same-scope
    parents and matching child records only. Pair runs load both candidates.
  additional_sources:
  - research_log for coverage and freshness only
  - personal_evidence only for Rahul assessments
reasoning_contract:
  question: When I compare two segments, I want to test whether they need different offers, so I can keep
    a segment separate only when its need differs.
  method:
  - For candidate pair [item], compare core outcomes and criteria at the same level of detail.
  - Answer yes when evidence shows needs requiring and justifying materially different offers.
  - Answer no only with positive compatibility evidence, not because both buy the same broad product.
  - Missing side or unclear need gives unknown; preserve differences that could change offer design.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- For candidate pair [item], compare core outcomes and criteria at the same level of detail.
- Answer yes when evidence shows needs requiring and justifying materially different offers.
- Answer no only with positive compatibility evidence, not because both buy the same broad product.
- Missing side or unclear need gives unknown; preserve differences that could change offer design.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields:
- pair
self_check:
- yes, no or unknown per pair with claim numbers
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
- Confirm the run item and every cited child have matching parent scope keys.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome

No outcome yet.
