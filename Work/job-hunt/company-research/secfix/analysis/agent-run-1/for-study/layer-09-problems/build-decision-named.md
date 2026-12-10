# build-decision-named

Layer 9: Problems. Shape: labelled_list. Status: not reached.

## What the job asks

When a problem is chosen for a build, I want to name the decision, its owner and the intervention the build would inform, so I can make sure the build changes an outcome and is not only a dashboard.

Success rule:

- One decision or operational action has an owner role, affected outcome and evidence boundary; owner may be unknown.

Reads: build-worth-doing-judged, problems-merged, buyer-roles-listed

## The fixed prompt (what the worker was told)

```yaml
role: You name the decision a build would inform.
definitions: []
input_contract:
  required_outcomes:
  - build-worth-doing-judged
  - problems-merged
  - buyer-roles-listed
  selection: Same company, business model and study version. Bind [item] with its parent keys; same-scope
    parents and matching child records only. Pair runs load both candidates.
  additional_sources:
  - research_log for coverage and freshness only
  - personal_evidence only for Rahul assessments
reasoning_contract:
  question: When a problem is chosen for a build, I want to name the decision, its owner and the intervention
    the build would inform, so I can make sure the build changes an outcome and is not only a dashboard.
  method:
  - For problem [item] judged worth investigating, name the concrete company decision or operational action
    that better information or capability would change.
  - Identify decision owner by actual company function or buyer role as appropriate, not necessarily a
    customer approver.
  - State the alternative actions and desired business outcome; unknown owner remains unknown.
  - A reporting interface is useful if it supports this decision; do not dismiss all dashboards by label.
    No build is created by naming the decision.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- For problem [item] judged worth investigating, name the concrete company decision or operational action
  that better information or capability would change.
- Identify decision owner by actual company function or buyer role as appropriate, not necessarily a customer
  approver.
- State the alternative actions and desired business outcome; unknown owner remains unknown.
- A reporting interface is useful if it supports this decision; do not dismiss all dashboards by label.
  No build is created by naming the decision.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields:
- decision
- owner_role
- intervention
self_check:
- One decision or operational action has an owner role, affected outcome and evidence boundary; owner
  may be unknown.
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
- Confirm the run item and every cited child have matching parent scope keys.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome

No outcome yet.
