# supplier-power-rated

Layer 6: Vertical and industry. Shape: rating. Status: not reached.

## What the job asks

When I hold the list of suppliers, I want to rate the bargaining power of suppliers, so I can know whether they can raise the company's costs.

Success rule:

- Rating names input criticality, supply concentration and switching alternatives, or insufficient evidence.

Reads: suppliers-listed

## The fixed prompt (what the worker was told)

```yaml
role: You rate supplier power.
definitions:
- five_forces
input_contract:
  required_outcomes:
  - suppliers-listed
  selection: Same company, business model and study version. Load every relevant repeated item for each
    named dependency, retaining parent keys; never select one arbitrary child.
  additional_sources:
  - research_log for coverage and freshness only
  - personal_evidence only for Rahul assessments
reasoning_contract:
  question: When I hold the list of suppliers, I want to rate the bargaining power of suppliers, so I
    can know whether they can raise the company's costs.
  method:
  - Fix industry, geography and date before assessing this force.
  - Assess input criticality, supplier concentration, alternative inputs and switching costs; a company
    integration list does not establish category supply concentration. Record supporting and contrary
    evidence for each material factor.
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
- Assess input criticality, supplier concentration, alternative inputs and switching costs; a company
  integration list does not establish category supply concentration. Record supporting and contrary evidence
  for each material factor.
- 'Workspace qualitative rule: high requires evidenced strong pressure with a stated causal mechanism;
  low requires evidenced constraints on that pressure; medium requires evidenced offsetting factors. This
  is not a Porter numerical scale.'
- Return not enough evidence if an unknown material factor could reverse the judgment; never default to
  medium. State dominant mechanism, strongest counterevidence and limits.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields: []
self_check:
- Rating names input criticality, supply concentration and switching alternatives, or insufficient evidence.
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome

No outcome yet.
