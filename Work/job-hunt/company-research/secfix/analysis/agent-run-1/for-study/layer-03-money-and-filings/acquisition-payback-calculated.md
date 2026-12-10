# acquisition-payback-calculated

Layer 3: Money and filings. Shape: figure. Status: not reached.

## What the job asks

When I know gross margin and what winning a customer costs, I want to calculate the payback time, so I can see how long a new customer takes to repay its cost.

Success rule:

- version of the formula named
- or not public

Reads: gross-margin-calculated

## The fixed prompt (what the worker was told)

```yaml
role: You calculate payback time with the formula version named.
definitions:
- software_metrics
input_contract:
  required_outcomes:
  - gross-margin-calculated
  selection: Same company, business model and study version. Load every relevant repeated item for each
    named dependency, retaining parent keys; never select one arbitrary child.
  additional_sources:
  - research_log for coverage and freshness only
  - personal_evidence only for Rahul assessments
reasoning_contract:
  question: When I know gross margin and what winning a customer costs, I want to calculate the payback
    time, so I can see how long a new customer takes to repay its cost.
  method:
  - Choose the documented payback formula version and supported inputs for the same cohort, segment and
    period.
  - For acquisition cost divided by monthly gross profit per customer, identify cost inclusions and a
    positive monthly profit denominator.
  - Convert annual to monthly only where the source basis permits it; do not mix annual contract value,
    revenue and gross profit.
  - Recompute months and state formula version and limits. Missing matched inputs prevent calculation.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- Choose the documented payback formula version and supported inputs for the same cohort, segment and
  period.
- For acquisition cost divided by monthly gross profit per customer, identify cost inclusions and a positive
  monthly profit denominator.
- Convert annual to monthly only where the source basis permits it; do not mix annual contract value,
  revenue and gross profit.
- Recompute months and state formula version and limits. Missing matched inputs prevent calculation.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields:
- formula_version
self_check:
- version of the formula named
- or not public
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome

No outcome yet.
