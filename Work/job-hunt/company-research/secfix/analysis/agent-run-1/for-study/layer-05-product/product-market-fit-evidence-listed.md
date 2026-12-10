# product-market-fit-evidence-listed

Layer 5: Product. Shape: labelled_list. Status: not reached.

## What the job asks

When I look for proof that a segment uses and keeps the product, I want to list the public evidence, so I can see whether the promise holds in the market.

Success rule:

- each item is a customer count, review, case study or usage figure with source and date
- company chosen case studies tagged claimed

Reads: final-segments-decided, customer-count-recorded

## The fixed prompt (what the worker was told)

```yaml
role: You list public evidence that a segment uses and keeps the product.
definitions:
- value_proposition_canvas
input_contract:
  required_outcomes:
  - final-segments-decided
  - customer-count-recorded
  selection: Same company, business model and study version. Bind [item] with its parent keys; same-scope
    parents and matching child records only. Pair runs load both candidates.
  additional_sources:
  - research_log for coverage and freshness only
  - personal_evidence only for Rahul assessments
reasoning_contract:
  question: When I look for proof that a segment uses and keeps the product, I want to list the public
    evidence, so I can see whether the promise holds in the market.
  method:
  - For final segment [item], inventory evidence of repeated use, retention, willingness to pay and customer-reported
    value.
  - Keep cohort, date and source selection limits; selected case studies and logos do not establish representative
    retention.
  - Distinguish customers from users and adoption claims from inspected behavior.
  - Return evidence inventory and missing adoption questions, not a product-market-fit certification.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- For final segment [item], inventory evidence of repeated use, retention, willingness to pay and customer-reported
  value.
- Keep cohort, date and source selection limits; selected case studies and logos do not establish representative
  retention.
- Distinguish customers from users and adoption claims from inspected behavior.
- Return evidence inventory and missing adoption questions, not a product-market-fit certification.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields:
- source_type
self_check:
- each item is a customer count, review, case study or usage figure with source and date
- company chosen case studies tagged claimed
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
- Confirm the run item and every cited child have matching parent scope keys.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome

No outcome yet.
