# product-kills-a-job-tested

Layer 5: Product. Shape: yes_no_unknown. Status: not reached.

## What the job asks

When I hold a segment's job chain and the product, I want to test whether the product removes a job from the chain, so I can find value created by making a step unnecessary.

Success rule:

- yes, no or unknown with the job named and the claim behind it

Reads: segment-job-chain-ordered, products-and-services-listed, final-segments-decided

## The fixed prompt (what the worker was told)

```yaml
role: You test whether the product removes a job from the chain. Test the mechanism; do not trust it.
definitions:
- jobs_to_be_done_as_taught_in_the_video
input_contract:
  required_outcomes:
  - segment-job-chain-ordered
  - products-and-services-listed
  - final-segments-decided
  selection: Same company, business model and study version. Bind [item] with its parent keys; same-scope
    parents and matching child records only. Pair runs load both candidates.
  additional_sources:
  - research_log for coverage and freshness only
  - personal_evidence only for Rahul assessments
reasoning_contract:
  question: When I hold a segment's job chain and the product, I want to test whether the product removes
    a job from the chain, so I can find value created by making a step unnecessary.
  method:
  - For final segment [item], select a specific supporting job that the documented mechanism might make
    unnecessary for the customer.
  - Compare required customer work before and after; doing the job faster or transferring it to another
    employee is not necessarily eliminating it.
  - Yes requires scoped evidence of the eliminated requirement; company assertion stays attributed. No
    requires evidence work remains; otherwise unknown.
  - Record the removed job, boundary conditions and remaining work; no universal superiority conclusion.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- For final segment [item], select a specific supporting job that the documented mechanism might make
  unnecessary for the customer.
- Compare required customer work before and after; doing the job faster or transferring it to another
  employee is not necessarily eliminating it.
- Yes requires scoped evidence of the eliminated requirement; company assertion stays attributed. No requires
  evidence work remains; otherwise unknown.
- Record the removed job, boundary conditions and remaining work; no universal superiority conclusion.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields:
- job_removed
self_check:
- yes, no or unknown with the job named and the claim behind it
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
- Confirm the run item and every cited child have matching parent scope keys.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome

No outcome yet.
