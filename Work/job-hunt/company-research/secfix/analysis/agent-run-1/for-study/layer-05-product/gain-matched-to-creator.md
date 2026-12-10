# gain-matched-to-creator

Layer 5: Product. Shape: one_choice. Status: not reached.

## What the job asks

When I hold one gain next to the product's creators, I want to find the creator that delivers it or see that none does, so I can spot what the product leaves out.

Success rule:

- Primary match uses a scoped creator item key, none after comparison or not enough evidence; coverage limits and ties are explicit.

Reads: segment-gains-ranked, gain-creators-listed

## The fixed prompt (what the worker was told)

```yaml
role: You match one gain to one creator, or to none.
definitions:
- value_proposition_canvas
input_contract:
  required_outcomes:
  - segment-gains-ranked
  - gain-creators-listed
  selection: Same company, business model and study version. Bind [item] with its parent keys; same-scope
    parents and matching child records only. Pair runs load both candidates.
  additional_sources:
  - research_log for coverage and freshness only
  - personal_evidence only for Rahul assessments
reasoning_contract:
  question: When I hold one gain next to the product's creators, I want to find the creator that delivers
    it or see that none does, so I can spot what the product leaves out.
  method:
  - For gain [item], compare scoped creator mechanisms against the exact desired outcome and criterion.
  - Identify whether the mechanism is a plausible mapping, a company assertion or a demonstrated result.
  - Select one best-supported primary creator only when evidence distinguishes it; otherwise preserve
    uncertainty and tied alternatives.
  - Return item-key choice, none after comparison, or not enough evidence with coverage limits.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- For gain [item], compare scoped creator mechanisms against the exact desired outcome and criterion.
- Identify whether the mechanism is a plausible mapping, a company assertion or a demonstrated result.
- Select one best-supported primary creator only when evidence distinguishes it; otherwise preserve uncertainty
  and tied alternatives.
- Return item-key choice, none after comparison, or not enough evidence with coverage limits.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields:
- evidence_tier
self_check:
- Primary match uses a scoped creator item key, none after comparison or not enough evidence; coverage
  limits and ties are explicit.
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
- Confirm the run item and every cited child have matching parent scope keys.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome

No outcome yet.
