# buyer-power-rated

Layer 6: Vertical and industry. Shape: rating. Status: not reached.

## What the job asks

When I know buyer concentration, switching ease and prices, I want to rate the bargaining power of buyers, so I can know whether buyers set the price.

Success rule:

- Rating names relative buyer strength and actual alternatives, with uncertainty in material factors.

Reads: customer-concentration-stated, segment-switching-balance-judged, price-points-recorded

## The fixed prompt (what the worker was told)

```yaml
role: You rate buyer power.
definitions:
- five_forces
input_contract:
  required_outcomes:
  - customer-concentration-stated
  - segment-switching-balance-judged
  - price-points-recorded
  selection: Same company, business model and study version. Load every relevant repeated item for each
    named dependency, retaining parent keys; never select one arbitrary child.
  additional_sources:
  - research_log for coverage and freshness only
  - personal_evidence only for Rahul assessments
reasoning_contract:
  question: When I know buyer concentration, switching ease and prices, I want to rate the bargaining
    power of buyers, so I can know whether buyers set the price.
  method:
  - Fix industry, geography and date before assessing this force.
  - Assess buyer concentration relative to sellers, differentiation, buyer cost significance and switching
    alternatives; geographic segment labels do not establish power. Record supporting and contrary evidence
    for each material factor.
  - 'Workspace qualitative rule: high requires evidenced strong pressure with a stated causal mechanism;
    low requires evidenced constraints on that pressure; medium requires evidenced offsetting factors.
    This is not a Porter numerical scale.'
  - Return not enough evidence if an unknown material factor could reverse the judgment; never default
    to medium. State dominant mechanism, strongest counterevidence and limits.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- Fix industry, geography and date before assessing this force.
- Assess buyer concentration relative to sellers, differentiation, buyer cost significance and switching
  alternatives; geographic segment labels do not establish power. Record supporting and contrary evidence
  for each material factor.
- 'Workspace qualitative rule: high requires evidenced strong pressure with a stated causal mechanism;
  low requires evidenced constraints on that pressure; medium requires evidenced offsetting factors. This
  is not a Porter numerical scale.'
- Return not enough evidence if an unknown material factor could reverse the judgment; never default to
  medium. State dominant mechanism, strongest counterevidence and limits.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields:
- factors_checked
self_check:
- Rating names relative buyer strength and actual alternatives, with uncertainty in material factors.
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome

No outcome yet.
