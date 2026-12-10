# build-fit-to-rahul-checked

Layer 10: Rahul fit. Shape: yes_no_unknown. Status: not reached.

## What the job asks

When I know what a build needs and what I would have to learn, I want to check whether I can build it at its data access level, so I can pick a build I can finish and show.

Success rule:

- Feasibility uses confirmed skills, resources and availability; unknown learning duration is not fabricated or a reason to reduce problem rank.

Reads: build-learning-needed-listed, build-data-access-level-chosen, build-first-test-defined

## The fixed prompt (what the worker was told)

```yaml
role: You check whether Rahul can finish one build at its data level.
definitions: []
input_contract:
  required_outcomes:
  - build-learning-needed-listed
  - build-data-access-level-chosen
  - build-first-test-defined
  selection: Same company, business model and study version. Bind [item] with its parent keys; same-scope
    parents and matching child records only. Pair runs load both candidates.
  additional_sources:
  - research_log for coverage and freshness only
  - personal_evidence only for Rahul assessments
reasoning_contract:
  question: When I know what a build needs and what I would have to learn, I want to check whether I can
    build it at its data access level, so I can pick a build I can finish and show.
  method:
  - For build [item], compare proposed test, data access and learning requirements with confirmed resources
    and availability.
  - Yes needs a defensible path to execute and demonstrate the test; no needs a specific current blocking
    constraint.
  - Unknown duration or untested ability remains unknown; do not estimate learning speed from enthusiasm
    or artifact existence.
  - Preserve ambitious proposal and problem rank. Feasibility finding informs sequencing rather than shrinking
    business need.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- For build [item], compare proposed test, data access and learning requirements with confirmed resources
  and availability.
- Yes needs a defensible path to execute and demonstrate the test; no needs a specific current blocking
  constraint.
- Unknown duration or untested ability remains unknown; do not estimate learning speed from enthusiasm
  or artifact existence.
- Preserve ambitious proposal and problem rank. Feasibility finding informs sequencing rather than shrinking
  business need.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields:
- gap_size
self_check:
- Feasibility uses confirmed skills, resources and availability; unknown learning duration is not fabricated
  or a reason to reduce problem rank.
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
- Confirm the run item and every cited child have matching parent scope keys.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome

No outcome yet.
