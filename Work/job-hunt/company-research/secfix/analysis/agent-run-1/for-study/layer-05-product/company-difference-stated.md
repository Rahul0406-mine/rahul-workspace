# company-difference-stated

Layer 5: Product. Shape: one_sentence. Status: not reached.

## What the job asks

When I know what segments consider instead and what the product does better, I want to state in one sentence the one thing the company does that its alternatives do not, so I can give the story a single reason this company is worth writing about.

Success rule:

- At most 30 words about an actual scoped alternative; no unsupported exclusivity or upgrade of assertions.

Reads: segment-consideration-set, product-performs-more-jobs-tested, product-shrinks-gap-tested, competitors-listed, competitor-positioning-recorded

## The fixed prompt (what the worker was told)

```yaml
role: You state in one sentence what this company does that its alternatives do not.
definitions: []
input_contract:
  required_outcomes:
  - segment-consideration-set
  - product-performs-more-jobs-tested
  - product-shrinks-gap-tested
  - competitors-listed
  - competitor-positioning-recorded
  selection: Same company, business model and study version. Load every relevant repeated item for each
    named dependency, retaining parent keys; never select one arbitrary child.
  additional_sources:
  - research_log for coverage and freshness only
  - personal_evidence only for Rahul assessments
reasoning_contract:
  question: When I know what segments consider instead and what the product does better, I want to state
    in one sentence the one thing the company does that its alternatives do not, so I can give the story
    a single reason this company is worth writing about.
  method:
  - Compare scoped product mechanisms and customer outcomes with named competitor or substitute evidence.
  - Select one supported difference relevant to the same customer job and conditions.
  - Write at most 30 words, qualifying company assertions and avoiding unsupported exclusivity.
  - Absence on competitor website is not proof it lacks capability; unresolved comparison returns insufficient
    evidence.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- Compare scoped product mechanisms and customer outcomes with named competitor or substitute evidence.
- Select one supported difference relevant to the same customer job and conditions.
- Write at most 30 words, qualifying company assertions and avoiding unsupported exclusivity.
- Absence on competitor website is not proof it lacks capability; unresolved comparison returns insufficient
  evidence.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields:
- alternative_compared
self_check:
- At most 30 words about an actual scoped alternative; no unsupported exclusivity or upgrade of assertions.
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome

No outcome yet.
