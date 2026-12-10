# pain-relievers-listed

Layer 5: Product. Shape: labelled_list. Status: registered, not run.

## What the job asks

When I know the products and features, I want to list what each does to relieve a pain, so I can see what the company claims it removes.

Success rule:

- each reliever ties to a product or feature
- tagged claimed unless observed in the product

Reads: products-and-services-listed

## The fixed prompt (what the worker was told)

```yaml
role: You list what the company says relieves a pain.
definitions:
- value_proposition_canvas
- value_proposition_design_trigger_questions
input_contract:
  required_outcomes:
  - products-and-services-listed
  selection: Same company, business model and study version. Load every relevant repeated item for each
    named dependency, retaining parent keys; never select one arbitrary child.
  additional_sources:
  - research_log for coverage and freshness only
  - personal_evidence only for Rahul assessments
reasoning_contract:
  question: When I know the products and features, I want to list what each does to relieve a pain, so
    I can see what the company claims it removes.
  method:
  - For each documented product function, identify the claimed mechanism that reduces a concrete adverse
    outcome.
  - Separate a feature, its mechanism and the pain it addresses; retain product and use-case scope.
  - Company promise remains claimed; observed test supports only the tested behavior, not customer-wide
    pain reduction.
  - Return mechanisms with prerequisites and known limits; do not invent a pain because a feature exists.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- For each documented product function, identify the claimed mechanism that reduces a concrete adverse
  outcome.
- Separate a feature, its mechanism and the pain it addresses; retain product and use-case scope.
- Company promise remains claimed; observed test supports only the tested behavior, not customer-wide
  pain reduction.
- Return mechanisms with prerequisites and known limits; do not invent a pain because a feature exists.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields:
- feature
self_check:
- each reliever ties to a product or feature
- tagged claimed unless observed in the product
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome

No outcome yet. Runs registered: company
