# revenue-figure-recorded

Layer 3: Money and filings. Shape: labelled_list. Status: registered, not run.

## What the job asks

When filings or statements give revenue, I want to inventory comparable dated revenue observations, so I can state current scale and supply valid inputs for growth.

Success rule:

- Every observation has value, unit, currency, period, entity scope, metric definition and source; latest and earlier comparable periods retained.

Reads: filings-available-listed, claim-conflicts-listed

## The fixed prompt (what the worker was told)

```yaml
role: You inventory dated revenue observations with definition, scope and period, so growth uses comparable
  inputs.
definitions:
- financial_statements
- software_metrics
input_contract:
  required_outcomes:
  - filings-available-listed
  - claim-conflicts-listed
  selection: Same company, business model and study version. Load every relevant repeated item for each
    named dependency, retaining parent keys; never select one arbitrary child.
  additional_sources:
  - research_log for coverage and freshness only
  - personal_evidence only for Rahul assessments
reasoning_contract:
  question: When filings or statements give revenue, I want to inventory comparable dated revenue observations,
    so I can state current scale and supply valid inputs for growth.
  method:
  - Inventory relevant current and prior revenue observations with entity, definition, measurement period,
    currency and source date.
  - Distinguish accounting revenue, annual recurring revenue, run rate, bookings and transaction volume;
    retain exact source definitions.
  - Keep comparable earlier periods for growth and current observations for scale without mixing measures.
  - Preserve source assertions and unresolved conflicts; do not choose a number merely because it is latest
    or larger.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- Inventory relevant current and prior revenue observations with entity, definition, measurement period,
  currency and source date.
- Distinguish accounting revenue, annual recurring revenue, run rate, bookings and transaction volume;
  retain exact source definitions.
- Keep comparable earlier periods for growth and current observations for scale without mixing measures.
- Preserve source assertions and unresolved conflicts; do not choose a number merely because it is latest
  or larger.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields:
- who_stated
self_check:
- Every observation has value, unit, currency, period, entity scope, metric definition and source; latest
  and earlier comparable periods retained.
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome

No outcome yet. Runs registered: company
