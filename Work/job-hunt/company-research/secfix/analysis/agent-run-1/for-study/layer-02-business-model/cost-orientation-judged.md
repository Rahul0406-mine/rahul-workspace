# cost-orientation-judged

Layer 2: Business model. Shape: one_choice. Status: not reached.

## What the job asks

When I know the cost drivers and the promises, I want to judge whether cost or value drives the model, so I can understand what shapes the company's choices.

Success rule:

- one choice with the cost and proposition claims behind it

Reads: cost-drivers-listed, value-propositions-listed

## The fixed prompt (what the worker was told)

```yaml
role: You judge cost driven or value driven from the cost drivers and promises only.
definitions:
- business_model_canvas.blocks
input_contract:
  required_outcomes:
  - cost-drivers-listed
  - value-propositions-listed
  selection: Same company, business model and study version. Load every relevant repeated item for each
    named dependency, retaining parent keys; never select one arbitrary child.
  additional_sources:
  - research_log for coverage and freshness only
  - personal_evidence only for Rahul assessments
reasoning_contract:
  question: When I know the cost drivers and the promises, I want to judge whether cost or value drives
    the model, so I can understand what shapes the company's choices.
  method:
  - Compare documented operating choices with the cost-driven and value-driven definitions.
  - Look for deliberate cost minimization or willingness to incur costs for differentiated value; cheap
    price and premium branding alone do not establish orientation.
  - Choose mixed only with evidence for both; preserve alternative interpretation and missing operating
    evidence.
  - Return not enough evidence when promises are the only input.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- Compare documented operating choices with the cost-driven and value-driven definitions.
- Look for deliberate cost minimization or willingness to incur costs for differentiated value; cheap
  price and premium branding alone do not establish orientation.
- Choose mixed only with evidence for both; preserve alternative interpretation and missing operating
  evidence.
- Return not enough evidence when promises are the only input.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields: []
self_check:
- one choice with the cost and proposition claims behind it
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome

No outcome yet.
