# problem-size-scored

Layer 9: Problems. Shape: rating. Status: not reached.

## What the job asks

When I know where a problem sits, I want to score from 1 to 5 how much of the business it touches, so I can rank it without letting difficulty change the rank.

Success rule:

- score with written reason naming the business scope
- difficulty is not an input

Reads: problem-commercial-position-stated, final-segments-decided

## The fixed prompt (what the worker was told)

```yaml
role: You score how much of the business one problem touches. Difficulty is not an input.
definitions: []
input_contract:
  required_outcomes:
  - problem-commercial-position-stated
  - final-segments-decided
  selection: Same company, business model and study version. Bind [item] with its parent keys; same-scope
    parents and matching child records only. Pair runs load both candidates.
  additional_sources:
  - research_log for coverage and freshness only
  - personal_evidence only for Rahul assessments
reasoning_contract:
  question: When I know where a problem sits, I want to score from 1 to 5 how much of the business it
    touches, so I can rank it without letting difficulty change the rank.
  method:
  - For problem [item], assess breadth of affected business scope assuming the stated mechanism holds.
  - 'Workspace anchors: 1 isolated case or task; 2 repeated cases in one bounded workflow; 3 substantial
    scope in one core segment or workflow; 4 several core segments or workflows; 5 business-wide core
    value creation or delivery.'
  - Select anchor with cited scope evidence or explicit conditional assumption. Unknown breadth remains
    not enough evidence.
  - Evidence confidence, implementation difficulty and Rahul skill never lower score. Record observed
    breadth separately from hypothetical reach.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- For problem [item], assess breadth of affected business scope assuming the stated mechanism holds.
- 'Workspace anchors: 1 isolated case or task; 2 repeated cases in one bounded workflow; 3 substantial
  scope in one core segment or workflow; 4 several core segments or workflows; 5 business-wide core value
  creation or delivery.'
- Select anchor with cited scope evidence or explicit conditional assumption. Unknown breadth remains
  not enough evidence.
- Evidence confidence, implementation difficulty and Rahul skill never lower score. Record observed breadth
  separately from hypothetical reach.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields:
- business_scope
self_check:
- score with written reason naming the business scope
- difficulty is not an input
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
- Confirm the run item and every cited child have matching parent scope keys.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome

No outcome yet.
