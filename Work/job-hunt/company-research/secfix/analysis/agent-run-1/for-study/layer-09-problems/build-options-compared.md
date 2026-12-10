# build-options-compared

Layer 9: Problems. Shape: labelled_list. Status: not reached.

## What the job asks

When an intervention is proposed, I want to compare it with doing nothing and a manual alternative, so I can judge whether a build adds useful value.

Success rule:

- Build, manual alternative and doing nothing are compared against the same objective without invented cost or return estimates.

Reads: build-intervention-proposed, build-decision-named, problem-size-scored, problem-impact-scored

## The fixed prompt (what the worker was told)

```yaml
role: You compare a proposed intervention with doing nothing and with a manual alternative.
definitions: []
input_contract:
  required_outcomes:
  - build-intervention-proposed
  - build-decision-named
  - problem-size-scored
  - problem-impact-scored
  selection: Same company, business model and study version. Bind [item] with its parent keys; same-scope
    parents and matching child records only. Pair runs load both candidates.
  additional_sources:
  - research_log for coverage and freshness only
  - personal_evidence only for Rahul assessments
reasoning_contract:
  question: When an intervention is proposed, I want to compare it with doing nothing and a manual alternative,
    so I can judge whether a build adds useful value.
  method:
  - For build [item], compare the proposed intervention with doing nothing and a plausible manual or existing-tool
    alternative.
  - Apply the same supported company objective, data needs, operational change and principal risks to
    each option.
  - Separate evidenced constraints from proposed assumptions; do not invent return on investment or effort
    estimates.
  - Return comparison showing where build adds value or remains unjustified; do not silently choose a
    new intervention or authorize execution.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- For build [item], compare the proposed intervention with doing nothing and a plausible manual or existing-tool
  alternative.
- Apply the same supported company objective, data needs, operational change and principal risks to each
  option.
- Separate evidenced constraints from proposed assumptions; do not invent return on investment or effort
  estimates.
- Return comparison showing where build adds value or remains unjustified; do not silently choose a new
  intervention or authorize execution.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields:
- options
- comparison_criteria
- trade_offs
self_check:
- Build, manual alternative and doing nothing are compared against the same objective without invented
  cost or return estimates.
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
- Confirm the run item and every cited child have matching parent scope keys.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome

No outcome yet.
