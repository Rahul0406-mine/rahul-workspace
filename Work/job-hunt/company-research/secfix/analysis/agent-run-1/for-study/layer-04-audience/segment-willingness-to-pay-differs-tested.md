# segment-willingness-to-pay-differs-tested

Layer 4: Audience. Shape: yes_no_unknown. Status: not reached.

## What the job asks

When I compare two segments, I want to test whether they will pay for different parts of the offer, so I can split segments that value different parts.

Success rule:

- yes, no or unknown per pair with claim numbers

Reads: price-points-recorded, segment-success-criteria, revenue-streams-listed

## The fixed prompt (what the worker was told)

```yaml
role: You test one pair of segments for paying for different parts of the offer.
definitions:
- business_model_canvas.blocks
input_contract:
  required_outcomes:
  - price-points-recorded
  - segment-success-criteria
  - revenue-streams-listed
  selection: Same company, business model and study version. Bind [item] with its parent keys; same-scope
    parents and matching child records only. Pair runs load both candidates.
  additional_sources:
  - research_log for coverage and freshness only
  - personal_evidence only for Rahul assessments
reasoning_contract:
  question: When I compare two segments, I want to test whether they will pay for different parts of the
    offer, so I can split segments that value different parts.
  method:
  - For candidate pair [item], identify which aspects of the offer each group values enough to pay for.
  - A vendor tier menu shows packaging, not buyer willingness or actual purchases. Require customer choices,
    transaction evidence or explicit stated willingness.
  - Compare value-bearing aspects, not only absolute price; preserve assertion provenance.
  - Return unknown when only price menus or unstated segment assignments exist.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- For candidate pair [item], identify which aspects of the offer each group values enough to pay for.
- A vendor tier menu shows packaging, not buyer willingness or actual purchases. Require customer choices,
  transaction evidence or explicit stated willingness.
- Compare value-bearing aspects, not only absolute price; preserve assertion provenance.
- Return unknown when only price menus or unstated segment assignments exist.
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
