# role-hiring-reason-stated

Layer 8: Founder and team. Shape: labelled_list. Status: not reached.

## What the job asks

When I read one open role next to the leaders' priorities, I want to state why the company is hiring it, so I can understand the need behind the posting.

Success rule:

- Stated reason is quoted; any analytical explanation is separately inferred with alternatives; absent reason remains unknown.

Reads: open-roles-listed, stated-priority-named

## The fixed prompt (what the worker was told)

```yaml
role: You state why one role is open.
definitions: []
input_contract:
  required_outcomes:
  - open-roles-listed
  - stated-priority-named
  selection: Same company, business model and study version. Bind [item] with its parent keys; same-scope
    parents and matching child records only. Pair runs load both candidates.
  additional_sources:
  - research_log for coverage and freshness only
  - personal_evidence only for Rahul assessments
reasoning_contract:
  question: When I read one open role next to the leaders' priorities, I want to state why the company
    is hiring it, so I can understand the need behind the posting.
  method:
  - For role [item], extract the posting stated purpose or reason for hiring if present.
  - Separate direct stated reason from inference using dated priorities and described responsibilities.
  - Keep alternatives such as replacement, growth or redistribution unresolved unless supported.
  - A posting does not prove the activity was previously unowned or broken.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- For role [item], extract the posting stated purpose or reason for hiring if present.
- Separate direct stated reason from inference using dated priorities and described responsibilities.
- Keep alternatives such as replacement, growth or redistribution unresolved unless supported.
- A posting does not prove the activity was previously unowned or broken.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields:
- tied_priority
self_check:
- Stated reason is quoted; any analytical explanation is separately inferred with alternatives; absent
  reason remains unknown.
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
- Confirm the run item and every cited child have matching parent scope keys.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome

No outcome yet.
