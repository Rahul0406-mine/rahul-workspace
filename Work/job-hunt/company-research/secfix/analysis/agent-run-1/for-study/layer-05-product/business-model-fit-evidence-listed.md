# business-model-fit-evidence-listed

Layer 5: Product. Shape: labelled_list. Status: not reached.

## What the job asks

When I look at margin, payback and growth figures, I want to list the evidence that the product earns more than it costs to deliver, so I can see whether the model works in the bank.

Success rule:

- each item is a margin, profit, payback or growth figure with source
- or not public

Reads: gross-margin-calculated, acquisition-payback-calculated, revenue-growth-calculated

## The fixed prompt (what the worker was told)

```yaml
role: You list evidence that the product earns more than it costs to deliver.
definitions:
- value_proposition_canvas
- software_metrics
input_contract:
  required_outcomes:
  - gross-margin-calculated
  - acquisition-payback-calculated
  - revenue-growth-calculated
  selection: Same company, business model and study version. Load every relevant repeated item for each
    named dependency, retaining parent keys; never select one arbitrary child.
  additional_sources:
  - research_log for coverage and freshness only
  - personal_evidence only for Rahul assessments
reasoning_contract:
  question: When I look at margin, payback and growth figures, I want to list the evidence that the product
    earns more than it costs to deliver, so I can see whether the model works in the bank.
  method:
  - Inspect comparable margin, acquisition payback and growth observations with their scope and definitions.
  - List what each observation supports about value capture and cost to deliver or acquire it.
  - Contribution margin is not operating profit; growth alone is not viable economics.
  - Return bounded evidence inventory and absent cost or retention inputs without certifying business
    model fit.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- Inspect comparable margin, acquisition payback and growth observations with their scope and definitions.
- List what each observation supports about value capture and cost to deliver or acquire it.
- Contribution margin is not operating profit; growth alone is not viable economics.
- Return bounded evidence inventory and absent cost or retention inputs without certifying business model
  fit.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields: []
self_check:
- each item is a margin, profit, payback or growth figure with source
- or not public
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome

No outcome yet.
