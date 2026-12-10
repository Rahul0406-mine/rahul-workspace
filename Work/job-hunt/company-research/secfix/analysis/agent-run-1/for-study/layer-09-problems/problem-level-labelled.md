# problem-level-labelled

Layer 9: Problems. Shape: one_choice. Status: not reached.

## What the job asks

When I hold one problem, I want to label it industry level, vertical level or company level, so I can know how specific its evidence is.

Success rule:

- one label per problem with the evidence that sets it

Reads: problems-merged

## The fixed prompt (what the worker was told)

```yaml
role: You label how specific the evidence for one problem is.
definitions:
- five_forces
input_contract:
  required_outcomes:
  - problems-merged
  selection: Same company, business model and study version. Bind [item] with its parent keys; same-scope
    parents and matching child records only. Pair runs load both candidates.
  additional_sources:
  - research_log for coverage and freshness only
  - personal_evidence only for Rahul assessments
reasoning_contract:
  question: When I hold one problem, I want to label it industry level, vertical level or company level,
    so I can know how specific its evidence is.
  method:
  - For problem [item], separate industry-wide mechanism, segment or vertical context and company-specific
    manifestation.
  - Select the narrowest level actually supported, retaining broader context as attributes.
  - A generic industry risk does not become a proven company event by attaching its name.
  - Return not enough evidence if level cannot be supported; do not default to company or industry.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- For problem [item], separate industry-wide mechanism, segment or vertical context and company-specific
  manifestation.
- Select the narrowest level actually supported, retaining broader context as attributes.
- A generic industry risk does not become a proven company event by attaching its name.
- Return not enough evidence if level cannot be supported; do not default to company or industry.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields: []
self_check:
- one label per problem with the evidence that sets it
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
- Confirm the run item and every cited child have matching parent scope keys.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome

No outcome yet.
