# entry-barriers-listed

Layer 6: Vertical and industry. Shape: labelled_list. Status: not reached.

## What the job asks

When I know the category and the key resources, I want to list what stops a new company from entering, so I can rate how easily rivals can appear.

Success rule:

- each barrier names its kind (scale, brand, distribution, switching cost, data, rules)
- tagged inferred unless a source states it

Reads: category-named, key-resources-listed

## The fixed prompt (what the worker was told)

```yaml
role: You list what stops a new company from entering.
definitions:
- five_forces
input_contract:
  required_outcomes:
  - category-named
  - key-resources-listed
  selection: Same company, business model and study version. Load every relevant repeated item for each
    named dependency, retaining parent keys; never select one arbitrary child.
  additional_sources:
  - research_log for coverage and freshness only
  - personal_evidence only for Rahul assessments
reasoning_contract:
  question: When I know the category and the key resources, I want to list what stops a new company from
    entering, so I can rate how easily rivals can appear.
  method:
  - Use the scoped industry and documented inputs to identify specific barriers facing a plausible entrant.
  - Compare scale, differentiation, distribution, capital, regulation and incumbent response only where
    relevant.
  - State the mechanism by which each barrier raises time, cost or risk; popularity alone is not a barrier.
  - Separate actual barrier evidence from industry hypothesis; do not infer a moat from company claims.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- Use the scoped industry and documented inputs to identify specific barriers facing a plausible entrant.
- Compare scale, differentiation, distribution, capital, regulation and incumbent response only where
  relevant.
- State the mechanism by which each barrier raises time, cost or risk; popularity alone is not a barrier.
- Separate actual barrier evidence from industry hypothesis; do not infer a moat from company claims.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields:
- kind
self_check:
- each barrier names its kind (scale, brand, distribution, switching cost, data, rules)
- tagged inferred unless a source states it
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome

No outcome yet.
