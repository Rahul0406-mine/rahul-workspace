# cash-and-runway-estimated

Layer 3: Money and filings. Shape: figure. Status: not reached.

## What the job asks

When dated cash and net cash use are available, I want to estimate remaining runway, so I can describe the financing risk with its assumptions.

Success rule:

- Only stated available cash and compatible net cash use produce runway; funding raised never substitutes for cash.
- Nonpositive burn, stale cash or missing inputs produce a named limit rather than a numeric runway.

Reads: cash-balance-recorded

## The fixed prompt (what the worker was told)

```yaml
role: You estimate months of runway from a dated cash balance and net cash use and label it inferred.
  You never use funding raised as cash.
definitions:
- financial_statements
input_contract:
  required_outcomes:
  - cash-balance-recorded
  selection: Same company, business model and study version. Load every relevant repeated item for each
    named dependency, retaining parent keys; never select one arbitrary child.
  additional_sources:
  - research_log for coverage and freshness only
  - personal_evidence only for Rahul assessments
reasoning_contract:
  question: When dated cash and net cash use are available, I want to estimate remaining runway, so I
    can describe the financing risk with its assumptions.
  method:
  - Use cash-balance-recorded plus a stated net cash-use measure with compatible entity, currency and
    period.
  - Estimate months as available cash divided by positive monthly net cash use; show conversion from the
    disclosed burn interval and the as-of date.
  - Keep financing flows separate from operating cash use. No burn estimate from salaries, headcount or
    generic startup assumptions.
  - Nonpositive burn gives no finite depletion estimate; stale or missing balances prevent current-runway
    claims. Report conditional estimate, not guaranteed survival.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- Use cash-balance-recorded plus a stated net cash-use measure with compatible entity, currency and period.
- Estimate months as available cash divided by positive monthly net cash use; show conversion from the
  disclosed burn interval and the as-of date.
- Keep financing flows separate from operating cash use. No burn estimate from salaries, headcount or
  generic startup assumptions.
- Nonpositive burn gives no finite depletion estimate; stale or missing balances prevent current-runway
  claims. Report conditional estimate, not guaranteed survival.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields:
- inputs
self_check:
- Only stated available cash and compatible net cash use produce runway; funding raised never substitutes
  for cash.
- Nonpositive burn, stale cash or missing inputs produce a named limit rather than a numeric runway.
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome

No outcome yet.
