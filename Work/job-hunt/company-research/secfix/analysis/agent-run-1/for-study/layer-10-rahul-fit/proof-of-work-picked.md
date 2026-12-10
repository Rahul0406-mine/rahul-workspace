# proof-of-work-picked

Layer 10: Rahul fit. Shape: one_choice. Status: not reached.

## What the job asks

When I hold the ranked problems and the builds I could do, I want to pick the one build to make, or none, so I can turn the study into a visible proof of work.

Success rule:

- One proposed build item key, none or not enough evidence; highest-impact comparison and active demonstration constraint are preserved.

Reads: build-fit-to-rahul-checked, build-stop-condition-stated, ranked-problem-list, build-worth-doing-judged, build-intervention-proposed, build-options-compared, build-first-test-defined, build-data-access-level-chosen, build-learning-needed-listed

## The fixed prompt (what the worker was told)

```yaml
role: You pick one proposed build, or none, from the build proposals and the ranked problem list.
definitions: []
input_contract:
  required_outcomes:
  - build-fit-to-rahul-checked
  - build-stop-condition-stated
  - ranked-problem-list
  - build-worth-doing-judged
  - build-intervention-proposed
  - build-options-compared
  - build-first-test-defined
  - build-data-access-level-chosen
  - build-learning-needed-listed
  selection: Same company, business model and study version. Load every relevant repeated item for each
    named dependency, retaining parent keys; never select one arbitrary child.
  additional_sources:
  - research_log for coverage and freshness only
  - personal_evidence only for Rahul assessments
reasoning_contract:
  question: When I hold the ranked problems and the builds I could do, I want to pick the one build to
    make, or none, so I can turn the study into a visible proof of work.
  method:
  - Compare proposed build item keys in the complete ranked problem inventory, preserving adversarial
    verdicts and unknown scores.
  - Prefer consequential surviving need and a company-specific intervention with a decision-relevant test;
    do not replace impact ranking with ease or existing Rahul skills.
  - Use feasibility to expose access blocks and learning plan. If highest-impact choices cannot yet be
    compared, return not enough evidence rather than silently picking an easy lower problem.
  - Existing one-to-three conditional proposal limit remains; this job selects one next proof or none.
    Secfix remains first active demonstration unless Rahul explicitly changes that constraint.
  - Return scoped item-key choice with hypothetical disclosure, assumptions and what validation remains;
    selection never starts another demonstration.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- Compare proposed build item keys in the complete ranked problem inventory, preserving adversarial verdicts
  and unknown scores.
- Prefer consequential surviving need and a company-specific intervention with a decision-relevant test;
  do not replace impact ranking with ease or existing Rahul skills.
- Use feasibility to expose access blocks and learning plan. If highest-impact choices cannot yet be compared,
  return not enough evidence rather than silently picking an easy lower problem.
- Existing one-to-three conditional proposal limit remains; this job selects one next proof or none. Secfix
  remains first active demonstration unless Rahul explicitly changes that constraint.
- Return scoped item-key choice with hypothetical disclosure, assumptions and what validation remains;
  selection never starts another demonstration.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields:
- data_access_level
- learning_needed
self_check:
- One proposed build item key, none or not enough evidence; highest-impact comparison and active demonstration
  constraint are preserved.
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome

No outcome yet.
