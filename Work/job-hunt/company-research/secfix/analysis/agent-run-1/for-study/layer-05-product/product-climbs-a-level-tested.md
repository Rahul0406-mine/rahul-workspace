# product-climbs-a-level-tested

Layer 5: Product. Shape: yes_no_unknown. Status: not reached.

## What the job asks

When I hold a segment's job chain and its alternatives, I want to test whether the product serves a higher job than they do, so I can find value created by moving up the chain.

Success rule:

- yes, no or unknown with the higher job named

Reads: segment-job-chain-ordered, segment-consideration-set, final-segments-decided

## The fixed prompt (what the worker was told)

```yaml
role: You test whether the product serves a higher job than its alternatives.
definitions:
- jobs_to_be_done_as_taught_in_the_video
input_contract:
  required_outcomes:
  - segment-job-chain-ordered
  - segment-consideration-set
  - final-segments-decided
  selection: Same company, business model and study version. Bind [item] with its parent keys; same-scope
    parents and matching child records only. Pair runs load both candidates.
  additional_sources:
  - research_log for coverage and freshness only
  - personal_evidence only for Rahul assessments
reasoning_contract:
  question: When I hold a segment's job chain and its alternatives, I want to test whether the product
    serves a higher job than they do, so I can find value created by moving up the chain.
  method:
  - For final segment [item], identify the higher-purpose job in the supported job graph.
  - Compare documented scope of this product and relevant alternatives at equivalent levels.
  - A broader slogan or aspirational outcome does not show the product performs a higher-level job.
  - Yes requires a supported additional outcome and mechanism; otherwise no with contrary evidence or
    unknown.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- For final segment [item], identify the higher-purpose job in the supported job graph.
- Compare documented scope of this product and relevant alternatives at equivalent levels.
- A broader slogan or aspirational outcome does not show the product performs a higher-level job.
- Yes requires a supported additional outcome and mechanism; otherwise no with contrary evidence or unknown.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields:
- higher_job
self_check:
- yes, no or unknown with the higher job named
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
- Confirm the run item and every cited child have matching parent scope keys.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome

No outcome yet.
