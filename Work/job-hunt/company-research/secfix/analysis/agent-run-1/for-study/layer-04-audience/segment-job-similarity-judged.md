# segment-job-similarity-judged

Layer 4: Audience. Shape: one_choice. Status: not reached.

## What the job asks

When I compare the job maps and success criteria of two candidate segments, I want to judge how similar their jobs are, so I can merge segments that do the same job and keep the others apart.

Success rule:

- one choice per pair naming both candidates' core jobs and criteria

Reads: segment-job-chain-ordered, segment-success-criteria

## The fixed prompt (what the worker was told)

```yaml
role: You judge how similar two segments' jobs are.
definitions:
- jobs_to_be_done_as_taught_in_the_video
- ajtbd_public_canon
input_contract:
  required_outcomes:
  - segment-job-chain-ordered
  - segment-success-criteria
  selection: Same company, business model and study version. Bind [item] with its parent keys; same-scope
    parents and matching child records only. Pair runs load both candidates.
  additional_sources:
  - research_log for coverage and freshness only
  - personal_evidence only for Rahul assessments
reasoning_contract:
  question: When I compare the job chains and success criteria of two segments, I want to judge how similar
    their jobs are, so I can merge segments that do the same job and keep the others apart.
  method:
  - For candidate pair [item], align core jobs by customer actor, desired outcome, context, criteria and
    criteria priorities.
  - Same job requires positive compatibility of outcome and material criteria; same wording alone is insufficient.
  - Different job means a different core outcome or materially different criteria that change a decision.
    Similar job marks shared outcome with unresolved or contextual differences.
  - Ignore demographic labels as decisive criteria and return not enough evidence when either job is unresolved.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- For candidate pair [item], align core jobs by customer actor, desired outcome, context, criteria and
  criteria priorities.
- Same job requires positive compatibility of outcome and material criteria; same wording alone is insufficient.
- Different job means a different core outcome or materially different criteria that change a decision.
  Similar job marks shared outcome with unresolved or contextual differences.
- Ignore demographic labels as decisive criteria and return not enough evidence when either job is unresolved.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields:
- pair
self_check:
- one choice per pair naming both candidates' core jobs and criteria
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
- Confirm the run item and every cited child have matching parent scope keys.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome

No outcome yet.
