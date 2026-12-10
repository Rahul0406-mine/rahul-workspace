# final-segments-decided

Layer 4: Audience. Shape: labelled_list. Status: not reached.

## What the job asks

When the similarity judgments and the five tests are done, I want to decide the final segment list, so I can give every later layer one agreed set of segments.

Success rule:

- Every candidate maps to a final segment or a provisional unresolved group.
- Merge only with supported job and criteria compatibility; all pairs within a merged group are checked; five tests qualify boundaries without a numerical vote.

Reads: segment-job-similarity-judged, segment-needs-distinct-tested, segment-channels-differ-tested, segment-relationships-differ-tested, segment-profitability-differs-tested, segment-willingness-to-pay-differs-tested

## The fixed prompt (what the worker was told)

```yaml
role: You decide the final segment list from the pair results. You merge only where every pair inside
  a group is supported.
definitions:
- business_model_canvas.blocks
- jobs_to_be_done_as_taught_in_the_video
input_contract:
  required_outcomes:
  - segment-job-similarity-judged
  - segment-needs-distinct-tested
  - segment-channels-differ-tested
  - segment-relationships-differ-tested
  - segment-profitability-differs-tested
  - segment-willingness-to-pay-differs-tested
  selection: Same company, business model and study version. Load every relevant repeated item for each
    named dependency, retaining parent keys; never select one arbitrary child.
  additional_sources:
  - research_log for coverage and freshness only
  - personal_evidence only for Rahul assessments
reasoning_contract:
  question: When the similarity judgments and the five tests are done, I want to decide the final segment
    list, so I can give every later layer one agreed set of segments.
  method:
  - Inventory candidate groups and the full pairwise job-similarity and five segment-test results within
    each business model and platform side.
  - Form provisional compatible groups from core-job and material-criteria evidence; do not merge unresolved
    pairs or apply a two-test voting threshold.
  - Keep a material evidenced commercial difference as an explicit subdivision or boundary even if jobs
    are similar; explain which decision it changes.
  - Check every pair inside a merged group. If similarity is nontransitive, retain unresolved candidates
    or a qualified subdivision rather than chaining merges.
  - Map every candidate to one final or provisional group, retaining source labels and unresolved evidence.
    Do not rank segments by test counts or number of claims.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- Inventory candidate groups and the full pairwise job-similarity and five segment-test results within
  each business model and platform side.
- Form provisional compatible groups from core-job and material-criteria evidence; do not merge unresolved
  pairs or apply a two-test voting threshold.
- Keep a material evidenced commercial difference as an explicit subdivision or boundary even if jobs
  are similar; explain which decision it changes.
- Check every pair inside a merged group. If similarity is nontransitive, retain unresolved candidates
  or a qualified subdivision rather than chaining merges.
- Map every candidate to one final or provisional group, retaining source labels and unresolved evidence.
  Do not rank segments by test counts or number of claims.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields:
- candidate_members
- core_job
- criteria
- pair_decisions
- boundary_reason
- provisional
self_check:
- Every candidate maps to a final segment or a provisional unresolved group.
- Merge only with supported job and criteria compatibility; all pairs within a merged group are checked;
  five tests qualify boundaries without a numerical vote.
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome

No outcome yet.
