# substitutes-listed

Layer 6: Vertical and industry. Shape: labelled_list. Status: not reached.

## What the job asks

When I know the category and what segments consider instead, I want to list the other ways buyers meet the same need, such as building it themselves or doing nothing, so I can see threats from outside the category.

Success rule:

- Each alternative names underlying progress and evidence; analytical possibilities remain hypothetical.

Reads: category-named, segment-consideration-set

## The fixed prompt (what the worker was told)

```yaml
role: You list other ways to meet the same need.
definitions:
- five_forces
input_contract:
  required_outcomes:
  - category-named
  - segment-consideration-set
  selection: Same company, business model and study version. Load every relevant repeated item for each
    named dependency, retaining parent keys; never select one arbitrary child.
  additional_sources:
  - research_log for coverage and freshness only
  - personal_evidence only for Rahul assessments
reasoning_contract:
  question: When I know the category and what segments consider instead, I want to list the other ways
    buyers meet the same need, such as building it themselves or doing nothing, so I can see threats from
    outside the category.
  method:
  - Identify evidenced different ways of achieving the same underlying customer progress.
  - Distinguish substitutes from direct competitors and from analyst-generated alternative ideas.
  - Manual work, internal builds and postponement require an actual plausible job path, not mandatory
    filler.
  - State what is satisfied and sacrificed in each alternative within source limits.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- Identify evidenced different ways of achieving the same underlying customer progress.
- Distinguish substitutes from direct competitors and from analyst-generated alternative ideas.
- Manual work, internal builds and postponement require an actual plausible job path, not mandatory filler.
- State what is satisfied and sacrificed in each alternative within source limits.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields:
- need_met
self_check:
- Each alternative names underlying progress and evidence; analytical possibilities remain hypothetical.
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome

No outcome yet.
