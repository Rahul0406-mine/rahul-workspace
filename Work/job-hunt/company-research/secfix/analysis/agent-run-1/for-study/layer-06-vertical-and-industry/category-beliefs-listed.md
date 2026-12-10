# category-beliefs-listed

Layer 6: Vertical and industry. Shape: labelled_list. Status: not reached.

## What the job asks

When competitor and buyer evidence repeat an assumption, I want to inventory recurring category beliefs, so I can test them without claiming every market participant agrees.

Success rule:

- Recurring assumption is supported within a stated independent source sample; no universal consensus claim.

Reads: competitors-listed, competitor-positioning-recorded

## The fixed prompt (what the worker was told)

```yaml
role: You list assumptions that recur across competitor and buyer evidence, without claiming that every
  player agrees.
definitions: []
input_contract:
  required_outcomes:
  - competitors-listed
  - competitor-positioning-recorded
  selection: Same company, business model and study version. Load every relevant repeated item for each
    named dependency, retaining parent keys; never select one arbitrary child.
  additional_sources:
  - research_log for coverage and freshness only
  - personal_evidence only for Rahul assessments
reasoning_contract:
  question: When competitor and buyer evidence repeat an assumption, I want to inventory recurring category
    beliefs, so I can test them without claiming every market participant agrees.
  method:
  - Inspect independent competitor and buyer statements for recurring explicit assumptions.
  - Name the bounded set of sources and actual shared proposition; two promotional pages do not establish
    every market participant belief.
  - Separate analyst-inferred premise from a stated belief.
  - Return recurring-belief hypotheses with counterexamples and coverage limits; do not assert market
    consensus.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- Inspect independent competitor and buyer statements for recurring explicit assumptions.
- Name the bounded set of sources and actual shared proposition; two promotional pages do not establish
  every market participant belief.
- Separate analyst-inferred premise from a stated belief.
- Return recurring-belief hypotheses with counterexamples and coverage limits; do not assert market consensus.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields:
- pages_seen
self_check:
- Recurring assumption is supported within a stated independent source sample; no universal consensus
  claim.
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome

No outcome yet.
