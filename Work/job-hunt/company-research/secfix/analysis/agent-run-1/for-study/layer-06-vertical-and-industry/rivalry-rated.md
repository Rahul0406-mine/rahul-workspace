# rivalry-rated

Layer 6: Vertical and industry. Shape: rating. Status: not reached.

## What the job asks

When I know the competitors and the market growth, I want to rate the rivalry among them, so I can know how hard the market fights over price and customers.

Success rule:

- Rating uses industry-scoped factors and explicit workspace anchors; company growth never substitutes for industry growth.

Reads: competitors-listed, revenue-growth-calculated

## The fixed prompt (what the worker was told)

```yaml
role: You rate rivalry from the sheet's factors.
definitions:
- five_forces
input_contract:
  required_outcomes:
  - competitors-listed
  - revenue-growth-calculated
  selection: Same company, business model and study version. Load every relevant repeated item for each
    named dependency, retaining parent keys; never select one arbitrary child.
  additional_sources:
  - research_log for coverage and freshness only
  - personal_evidence only for Rahul assessments
reasoning_contract:
  question: When I know the competitors and the market growth, I want to rate the rivalry among them,
    so I can know how hard the market fights over price and customers.
  method:
  - Fix industry, geography and date before assessing this force.
  - Assess competitor number and relative scale, industry growth, fixed costs, exit barriers and strategic
    commitment; this company growth is not industry growth. Record supporting and contrary evidence for
    each material factor.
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
- Assess competitor number and relative scale, industry growth, fixed costs, exit barriers and strategic
  commitment; this company growth is not industry growth. Record supporting and contrary evidence for
  each material factor.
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
- Rating uses industry-scoped factors and explicit workspace anchors; company growth never substitutes
  for industry growth.
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome

No outcome yet.
