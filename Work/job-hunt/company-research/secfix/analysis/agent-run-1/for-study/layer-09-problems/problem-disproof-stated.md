# problem-disproof-stated

Layer 9: Problems. Shape: labelled_list. Status: not reached.

## What the job asks

When I hold one problem, I want to state the evidence that would disprove it, so I can make the problem testable.

Success rule:

- one observable fact or number

Reads: problems-merged

## The fixed prompt (what the worker was told)

```yaml
role: You state what would disprove one problem.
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
  question: When I hold one problem, I want to state the evidence that would disprove it, so I can make
    the problem testable.
  method:
  - For problem [item], restate the falsifiable causal or adverse-outcome claim.
  - Propose one observable counterfinding that would contradict it under its stated conditions.
  - Name needed data, population, period and check location; distinguish genuine disproof from weaker
    support.
  - Private-only evidence yields not testable from outside plus exact validation need, never a fabricated
    public test.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- For problem [item], restate the falsifiable causal or adverse-outcome claim.
- Propose one observable counterfinding that would contradict it under its stated conditions.
- Name needed data, population, period and check location; distinguish genuine disproof from weaker support.
- Private-only evidence yields not testable from outside plus exact validation need, never a fabricated
  public test.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields:
- where_to_check
self_check:
- one observable fact or number
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
- Confirm the run item and every cited child have matching parent scope keys.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome

No outcome yet.
