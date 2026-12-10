# gross-margin-calculated

Layer 3: Money and filings. Shape: figure. Status: not reached.

## What the job asks

When a source gives revenue and cost of revenue, I want to calculate gross margin, so I can see how much each sale leaves after delivery costs.

Success rule:

- formula (revenue minus cost of revenue) divided by revenue shown with both inputs
- or not public

Reads: revenue-figure-recorded

## The fixed prompt (what the worker was told)

```yaml
role: You calculate gross margin from stated numbers.
definitions:
- software_metrics
input_contract:
  required_outcomes:
  - revenue-figure-recorded
  selection: Same company, business model and study version. Load every relevant repeated item for each
    named dependency, retaining parent keys; never select one arbitrary child.
  additional_sources:
  - research_log for coverage and freshness only
  - personal_evidence only for Rahul assessments
reasoning_contract:
  question: When a source gives revenue and cost of revenue, I want to calculate gross margin, so I can
    see how much each sale leaves after delivery costs.
  method:
  - Select revenue and cost of revenue for the same entity, accounting basis and reporting period.
  - Compute 100 times revenue minus cost of revenue divided by revenue, only with a valid positive denominator.
  - Keep reported margin and calculated margin distinguished; do not substitute operating expenses for
    cost of revenue.
  - Recompute and preserve accounting-definition and scope limits; no benchmark rating is produced here.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- Select revenue and cost of revenue for the same entity, accounting basis and reporting period.
- Compute 100 times revenue minus cost of revenue divided by revenue, only with a valid positive denominator.
- Keep reported margin and calculated margin distinguished; do not substitute operating expenses for cost
  of revenue.
- Recompute and preserve accounting-definition and scope limits; no benchmark rating is produced here.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields: []
self_check:
- formula (revenue minus cost of revenue) divided by revenue shown with both inputs
- or not public
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome

No outcome yet.
