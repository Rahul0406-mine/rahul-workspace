# segment-buyer-supporting-job

Layer 4: Audience. Shape: labelled_list. Status: not reached.

## What the job asks

When a segment decides to buy, I want to state the steps of comparing, deciding and buying, so I can see the effort the buyer spends before value arrives.

Success rule:

- Only supported buying jobs are included; optional paths and missing stages remain visible.

Reads: segment-consideration-set, buyer-roles-listed

## The fixed prompt (what the worker was told)

```yaml
role: You list the steps a buyer takes from first search to signed order.
definitions:
- jobs_to_be_done_as_taught_in_the_video
input_contract:
  required_outcomes:
  - segment-consideration-set
  - buyer-roles-listed
  selection: Same company, business model and study version. Bind [item] with its parent keys; same-scope
    parents and matching child records only. Pair runs load both candidates.
  additional_sources:
  - research_log for coverage and freshness only
  - personal_evidence only for Rahul assessments
reasoning_contract:
  question: When a segment decides to buy, I want to state the steps of comparing, deciding and buying,
    so I can see the effort the buyer spends before value arrives.
  method:
  - For candidate segment [item], extract actual work required to discover, evaluate and obtain a solution.
  - Name actor and desired result for each supported buying job.
  - Search, comparison, approval, trial and order are prompts for evidence, not a mandatory universal
    journey.
  - Preserve optional and alternative paths and unknown steps; do not impose company-internal process.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- For candidate segment [item], extract actual work required to discover, evaluate and obtain a solution.
- Name actor and desired result for each supported buying job.
- Search, comparison, approval, trial and order are prompts for evidence, not a mandatory universal journey.
- Preserve optional and alternative paths and unknown steps; do not impose company-internal process.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields: []
self_check:
- Only supported buying jobs are included; optional paths and missing stages remain visible.
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
- Confirm the run item and every cited child have matching parent scope keys.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome

No outcome yet.
