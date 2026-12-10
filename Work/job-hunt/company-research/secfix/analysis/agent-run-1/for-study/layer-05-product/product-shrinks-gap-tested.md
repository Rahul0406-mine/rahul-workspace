# product-shrinks-gap-tested

Layer 5: Product. Shape: yes_no_unknown. Status: not reached.

## What the job asks

When I hold a segment's success criteria and the product, I want to test whether the product makes the job cheaper, faster or easier against them, so I can find value created by closing the gap.

Success rule:

- Direction and compared performance have evidence; unstated target is not invented and progress is distinct from reaching target.

Reads: segment-success-criteria, products-and-services-listed, final-segments-decided

## The fixed prompt (what the worker was told)

```yaml
role: You test whether the product closes the gap to the success criteria.
definitions:
- jobs_to_be_done_as_taught_in_the_video
input_contract:
  required_outcomes:
  - segment-success-criteria
  - products-and-services-listed
  - final-segments-decided
  selection: Same company, business model and study version. Bind [item] with its parent keys; same-scope
    parents and matching child records only. Pair runs load both candidates.
  additional_sources:
  - research_log for coverage and freshness only
  - personal_evidence only for Rahul assessments
reasoning_contract:
  question: When I hold a segment's success criteria and the product, I want to test whether the product
    makes the job cheaper, faster or easier against them, so I can find value created by closing the gap.
  method:
  - For final segment [item], compare documented before and after performance against a supported success
    measure.
  - Name direction, baseline, observed result and stated target, preserving unknown target rather than
    inventing it.
  - Yes means supported progress in the desired direction within the tested scope; reaching a target is
    a separate stronger claim.
  - Feature availability alone yields unknown; a contrary measured result may support no.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- For final segment [item], compare documented before and after performance against a supported success
  measure.
- Name direction, baseline, observed result and stated target, preserving unknown target rather than inventing
  it.
- Yes means supported progress in the desired direction within the tested scope; reaching a target is
  a separate stronger claim.
- Feature availability alone yields unknown; a contrary measured result may support no.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields:
- criterion
self_check:
- Direction and compared performance have evidence; unstated target is not invented and progress is distinct
  from reaching target.
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
- Confirm the run item and every cited child have matching parent scope keys.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome

No outcome yet.
