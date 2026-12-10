# customer-concentration-stated

Layer 3: Money and filings. Shape: figure. Status: not reached.

## What the job asks

When a source reports a customer concentration measure, I want to record that measure with its definition, so I can assess dependence without guessing from logos.

Success rule:

- One concentration measure has its population, denominator and period; other stated measures remain source context.

Reads: customer-count-recorded, revenue-figure-recorded

## The fixed prompt (what the worker was told)

```yaml
role: You state how much revenue comes from the largest customers.
definitions: []
input_contract:
  required_outcomes:
  - customer-count-recorded
  - revenue-figure-recorded
  selection: Same company, business model and study version. Load every relevant repeated item for each
    named dependency, retaining parent keys; never select one arbitrary child.
  additional_sources:
  - research_log for coverage and freshness only
  - personal_evidence only for Rahul assessments
reasoning_contract:
  question: When a source reports a customer concentration measure, I want to record that measure with
    its definition, so I can assess dependence without guessing from logos.
  method:
  - Identify the disclosed revenue share for the named largest-customer measure and reporting interval.
  - Choose one stated concentration scalar for this run; retain any other measures as source context rather
    than combining them.
  - Document customer population and revenue denominator. Customer logos, counts and anecdotes do not
    imply concentration.
  - Missing concentration disclosure returns insufficient evidence; no estimate from apparent brand prominence.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- Identify the disclosed revenue share for the named largest-customer measure and reporting interval.
- Choose one stated concentration scalar for this run; retain any other measures as source context rather
  than combining them.
- Document customer population and revenue denominator. Customer logos, counts and anecdotes do not imply
  concentration.
- Missing concentration disclosure returns insufficient evidence; no estimate from apparent brand prominence.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields:
- concentration_measure
- population
- denominator
self_check:
- One concentration measure has its population, denominator and period; other stated measures remain source
  context.
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome

No outcome yet.
