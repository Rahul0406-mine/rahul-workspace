# segment-gains-listed

Layer 5: Product. Shape: labelled_list. Status: not reached.

## What the job asks

When I know a segment's success criteria and wished feelings, I want to list the gains it wants, so I can know what delight looks like, the other half of fit.

Success rule:

- each gain is a benefit, saving or wish
- tagged inferred unless a customer said it

Reads: segment-success-criteria, segment-positive-emotions, final-segments-decided

## The fixed prompt (what the worker was told)

```yaml
role: You list the gains one segment wants.
definitions:
- value_proposition_canvas
- value_proposition_design_trigger_questions
input_contract:
  required_outcomes:
  - segment-success-criteria
  - segment-positive-emotions
  - final-segments-decided
  selection: Same company, business model and study version. Bind [item] with its parent keys; same-scope
    parents and matching child records only. Pair runs load both candidates.
  additional_sources:
  - research_log for coverage and freshness only
  - personal_evidence only for Rahul assessments
reasoning_contract:
  question: When I know a segment's success criteria and wished feelings, I want to list the gains it
    wants, so I can know what delight looks like, the other half of fit.
  method:
  - For final segment [item], identify desired outcomes beyond or within basic task completion using mapped
    criteria.
  - Classify required, expected, desired or unexpected only with evidence about the customer expectation;
    otherwise type unresolved.
  - Keep each gain concrete and tied to job, role and context.
  - Do not convert vendor benefits into established customer demand.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- For final segment [item], identify desired outcomes beyond or within basic task completion using mapped
  criteria.
- Classify required, expected, desired or unexpected only with evidence about the customer expectation;
  otherwise type unresolved.
- Keep each gain concrete and tied to job, role and context.
- Do not convert vendor benefits into established customer demand.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields:
- gain_type
self_check:
- each gain is a benefit, saving or wish
- tagged inferred unless a customer said it
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
- Confirm the run item and every cited child have matching parent scope keys.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome

No outcome yet.
