# problem-commercial-position-stated

Layer 9: Problems. Shape: one_choice. Status: not reached.

## What the job asks

When a problem has a supported mechanism, I want to locate its primary commercial effect, so I can connect it to the relevant part of the business.

Success rule:

- One supported primary commercial step or not located; cross-cutting scope remains visible.

Reads: problems-merged, commercial-flow

## The fixed prompt (what the worker was told)

```yaml
role: You place one problem on the nine step commercial flow.
definitions: []
input_contract:
  required_outcomes:
  - problems-merged
  - commercial-flow
  selection: Same company, business model and study version. Bind [item] with its parent keys; same-scope
    parents and matching child records only. Pair runs load both candidates.
  additional_sources:
  - research_log for coverage and freshness only
  - personal_evidence only for Rahul assessments
reasoning_contract:
  question: When a problem has a supported mechanism, I want to locate its primary commercial effect,
    so I can connect it to the relevant part of the business.
  method:
  - For problem [item], compare its documented adverse effect against all nine scoped commercial records.
  - Select one primary affected step only when the mechanism identifies it; retain other affected steps
    as supporting context.
  - Cross-cutting or unlocated problem returns not located rather than the nearest guessed step.
  - Cite exact segment and step records; this placement does not establish magnitude or causal proof.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- For problem [item], compare its documented adverse effect against all nine scoped commercial records.
- Select one primary affected step only when the mechanism identifies it; retain other affected steps
  as supporting context.
- Cross-cutting or unlocated problem returns not located rather than the nearest guessed step.
- Cite exact segment and step records; this placement does not establish magnitude or causal proof.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields: []
self_check:
- One supported primary commercial step or not located; cross-cutting scope remains visible.
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
- Confirm the run item and every cited child have matching parent scope keys.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome

No outcome yet.
