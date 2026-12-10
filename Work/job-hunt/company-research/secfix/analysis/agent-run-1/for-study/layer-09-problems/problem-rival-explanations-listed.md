# problem-rival-explanations-listed

Layer 9: Problems. Shape: labelled_list. Status: not reached.

## What the job asks

When I hold the evidence behind one problem, I want to list the other explanations for it, so I can avoid seeing a defect where there is none.

Success rule:

- Plausible rival mechanisms have current support and distinguishing observations; no search or explanation is invented.

Reads: problems-merged

## The fixed prompt (what the worker was told)

```yaml
role: You list other explanations for one problem.
definitions: []
input_contract:
  required_outcomes:
  - problems-merged
  selection: Same company, business model and study version. Bind [item] with its parent keys; same-scope
    parents and matching child records only. Pair runs load both candidates.
  additional_sources:
  - research_log for coverage and freshness only
  - personal_evidence only for Rahul assessments
reasoning_contract:
  question: When I hold the evidence behind one problem, I want to list the other explanations for it,
    so I can avoid seeing a defect where there is none.
  method:
  - For problem [item], inspect each supported observation separately from the preferred diagnosis.
  - Generate plausible alternative mechanisms, including deliberate trade-off, another cause, measurement
    artifact or normal operating cost only where relevant.
  - For each name evidence already favoring it and the future observation that would discriminate it from
    the diagnosis.
  - Proposed alternatives are not facts; no live search is silently run and no forced quota is filled
    with implausible explanations.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- For problem [item], inspect each supported observation separately from the preferred diagnosis.
- Generate plausible alternative mechanisms, including deliberate trade-off, another cause, measurement
  artifact or normal operating cost only where relevant.
- For each name evidence already favoring it and the future observation that would discriminate it from
  the diagnosis.
- Proposed alternatives are not facts; no live search is silently run and no forced quota is filled with
  implausible explanations.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields:
- evidence_favouring
self_check:
- Plausible rival mechanisms have current support and distinguishing observations; no search or explanation
  is invented.
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
- Confirm the run item and every cited child have matching parent scope keys.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome

No outcome yet.
