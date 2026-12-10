# market-size-claims-listed

Layer 6: Vertical and industry. Shape: labelled_list. Status: not reached.

## What the job asks

When people state how large the category is, I want to list each figure with who said it and why, so I can see how big the market is claimed to be and by whom.

Success rule:

- each figure has who said it, their interest, definition and year
- conflicting figures are all kept

Reads: category-named

## The fixed prompt (what the worker was told)

```yaml
role: You list market size figures with their speakers.
definitions: []
input_contract:
  required_outcomes:
  - category-named
  selection: Same company, business model and study version. Load every relevant repeated item for each
    named dependency, retaining parent keys; never select one arbitrary child.
  additional_sources:
  - research_log for coverage and freshness only
  - personal_evidence only for Rahul assessments
reasoning_contract:
  question: When people state how large the category is, I want to list each figure with who said it and
    why, so I can see how big the market is claimed to be and by whom.
  method:
  - Inventory market size assertions with original publisher, definition, geography, year, unit and estimation
    method if disclosed.
  - Distinguish total market, served market, obtainable opportunity and broad industry spending.
  - Keep estimates and forecasts attributed; multiple republishers do not make independent support.
  - Retain conflicting or noncomparable definitions rather than selecting an attractive largest figure.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- Inventory market size assertions with original publisher, definition, geography, year, unit and estimation
  method if disclosed.
- Distinguish total market, served market, obtainable opportunity and broad industry spending.
- Keep estimates and forecasts attributed; multiple republishers do not make independent support.
- Retain conflicting or noncomparable definitions rather than selecting an attractive largest figure.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields:
- speaker
- speaker_interest
- definition
- year
self_check:
- each figure has who said it, their interest, definition and year
- conflicting figures are all kept
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome

No outcome yet.
