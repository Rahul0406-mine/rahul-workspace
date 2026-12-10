# build-first-test-defined

Layer 9: Problems. Shape: labelled_list. Status: not reached.

## What the job asks

When the data access level is chosen, I want to define the first test and what it proves and does not prove, so I can know the smallest step that gives evidence.

Success rule:

- One proposed test names procedure, observable result, decision rule and limits at its data level; no unrun test is called passed.

Reads: build-intervention-proposed, build-options-compared, build-data-access-level-chosen, build-data-needed-listed

## The fixed prompt (what the worker was told)

```yaml
role: You define the smallest first test for one proposed build and what it does and does not prove.
definitions: []
input_contract:
  required_outcomes:
  - build-intervention-proposed
  - build-options-compared
  - build-data-access-level-chosen
  - build-data-needed-listed
  selection: Same company, business model and study version. Bind [item] with its parent keys; same-scope
    parents and matching child records only. Pair runs load both candidates.
  additional_sources:
  - research_log for coverage and freshness only
  - personal_evidence only for Rahul assessments
reasoning_contract:
  question: When the data access level is chosen, I want to define the first test and what it proves and
    does not prove, so I can know the smallest step that gives evidence.
  method:
  - For build [item], select one consequential uncertainty that its actual data level can test.
  - Specify input fixture or sample, procedure, observable output, comparison and proposed pass or fail
    rule.
  - State why the rule is decision-relevant and label any unvalidated threshold as proposed. Synthetic
    tests can establish technical behavior, not customer need or company impact.
  - Return a proposed test with assumptions, what it can establish and what real validation still requires.
    No unexecuted result is called passed.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- For build [item], select one consequential uncertainty that its actual data level can test.
- Specify input fixture or sample, procedure, observable output, comparison and proposed pass or fail
  rule.
- State why the rule is decision-relevant and label any unvalidated threshold as proposed. Synthetic tests
  can establish technical behavior, not customer need or company impact.
- Return a proposed test with assumptions, what it can establish and what real validation still requires.
  No unexecuted result is called passed.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields:
- procedure
- observable_result
- comparison
- decision_rule
- proves
- does_not_prove
self_check:
- One proposed test names procedure, observable result, decision rule and limits at its data level; no
  unrun test is called passed.
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
- Confirm the run item and every cited child have matching parent scope keys.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome

No outcome yet.
