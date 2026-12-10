# product-performs-more-jobs-tested

Layer 5: Product. Shape: yes_no_unknown. Status: not reached.

## What the job asks

When I hold a segment's present ways and the product, I want to test whether one product replaces several tools, so I can find value created by doing more jobs with one solution.

Success rule:

- Distinct customer jobs and actual coverage are identified; more features or tools alone do not establish more jobs served.

Reads: segment-consideration-set, products-and-services-listed, final-segments-decided

## The fixed prompt (what the worker was told)

```yaml
role: You test whether one product replaces several tools.
definitions:
- jobs_to_be_done_as_taught_in_the_video
input_contract:
  required_outcomes:
  - segment-consideration-set
  - products-and-services-listed
  - final-segments-decided
  selection: Same company, business model and study version. Bind [item] with its parent keys; same-scope
    parents and matching child records only. Pair runs load both candidates.
  additional_sources:
  - research_log for coverage and freshness only
  - personal_evidence only for Rahul assessments
reasoning_contract:
  question: When I hold a segment's present ways and the product, I want to test whether one product replaces
    several tools, so I can find value created by doing more jobs with one solution.
  method:
  - For final segment [item], name distinct customer jobs performed by the proposed combined solution
    and the alternatives that currently serve them.
  - More features or replacing two tools doing the same job does not establish more jobs performed.
  - Compare actual job coverage, integration prerequisites and residual work in matched contexts.
  - Answer only within supported coverage; preserve company claims separately from demonstrated replacement.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- For final segment [item], name distinct customer jobs performed by the proposed combined solution and
  the alternatives that currently serve them.
- More features or replacing two tools doing the same job does not establish more jobs performed.
- Compare actual job coverage, integration prerequisites and residual work in matched contexts.
- Answer only within supported coverage; preserve company claims separately from demonstrated replacement.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields: []
self_check:
- Distinct customer jobs and actual coverage are identified; more features or tools alone do not establish
  more jobs served.
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
- Confirm the run item and every cited child have matching parent scope keys.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome

No outcome yet.
