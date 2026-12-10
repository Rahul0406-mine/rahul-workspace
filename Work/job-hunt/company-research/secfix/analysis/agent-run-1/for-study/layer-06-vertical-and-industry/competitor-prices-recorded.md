# competitor-prices-recorded

Layer 6: Vertical and industry. Shape: labelled_list. Status: not reached.

## What the job asks

When one competitor shows public prices, I want to record them like the company's own, so I can place the company's price against the market.

Success rule:

- Price records preserve conditions; contact sales requires those actual words, not missing content.

Reads: competitors-listed

## The fixed prompt (what the worker was told)

```yaml
role: You copy a competitor's prices exactly.
definitions: []
input_contract:
  required_outcomes:
  - competitors-listed
  selection: Same company, business model and study version. Bind [item] with its parent keys; same-scope
    parents and matching child records only. Pair runs load both candidates.
  additional_sources:
  - research_log for coverage and freshness only
  - personal_evidence only for Rahul assessments
reasoning_contract:
  question: When one competitor shows public prices, I want to record them like the company's own, so
    I can place the company's price against the market.
  method:
  - For competitor [item], inventory logged price observations with the same fields used for company prices.
  - Preserve billing terms, included units, currencies, geography, free limits and source date.
  - Contact sales requires that wording; an inaccessible page means inaccessible.
  - Different unit or bundle prevents direct price comparison without a separately justified normalization.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- For competitor [item], inventory logged price observations with the same fields used for company prices.
- Preserve billing terms, included units, currencies, geography, free limits and source date.
- Contact sales requires that wording; an inaccessible page means inaccessible.
- Different unit or bundle prevents direct price comparison without a separately justified normalization.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields:
- plan_name
- billing_unit
self_check:
- Price records preserve conditions; contact sales requires those actual words, not missing content.
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
- Confirm the run item and every cited child have matching parent scope keys.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome

No outcome yet.
