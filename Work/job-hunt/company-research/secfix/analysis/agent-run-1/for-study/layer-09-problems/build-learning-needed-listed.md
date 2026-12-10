# build-learning-needed-listed

Layer 9: Problems. Shape: labelled_list. Status: not reached.

## What the job asks

When the first test is defined, I want to list the skills and tools I must learn to build it, so I can see the gap to close without shrinking the build.

Success rule:

- each item is a named skill or tool

Reads: build-first-test-defined

## The fixed prompt (what the worker was told)

```yaml
role: You list what Rahul must learn to make one build.
definitions: []
input_contract:
  required_outcomes:
  - build-first-test-defined
  selection: Same company, business model and study version. Bind [item] with its parent keys; same-scope
    parents and matching child records only. Pair runs load both candidates.
  additional_sources:
  - research_log for coverage and freshness only
  - personal_evidence only for Rahul assessments
reasoning_contract:
  question: When the first test is defined, I want to list the skills and tools I must learn to build
    it, so I can see the gap to close without shrinking the build.
  method:
  - For build [item], trace test and implementation tasks to required skills and tools.
  - Compare only against confirmed personal evidence; distinguish learning, practice and external data-access
    dependencies.
  - Name concrete learning outcome and how Rahul can demonstrate it, without invented completion times.
  - Do not reduce problem ambition or ranking because a skill is currently missing.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- For build [item], trace test and implementation tasks to required skills and tools.
- Compare only against confirmed personal evidence; distinguish learning, practice and external data-access
  dependencies.
- Name concrete learning outcome and how Rahul can demonstrate it, without invented completion times.
- Do not reduce problem ambition or ranking because a skill is currently missing.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields: []
self_check:
- each item is a named skill or tool
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
- Confirm the run item and every cited child have matching parent scope keys.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome

No outcome yet.
