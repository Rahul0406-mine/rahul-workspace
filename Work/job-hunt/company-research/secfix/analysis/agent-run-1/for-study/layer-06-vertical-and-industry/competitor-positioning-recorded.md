# competitor-positioning-recorded

Layer 6: Vertical and industry. Shape: labelled_list. Status: not reached.

## What the job asks

When I read one competitor's own pages, I want to record how it states its position and target buyer, so I can see how the company's position differs.

Success rule:

- quoted tagline and target buyer from the competitor's own page with date

Reads: competitors-listed

## The fixed prompt (what the worker was told)

```yaml
role: You copy how one competitor states its position.
definitions: []
input_contract:
  required_outcomes:
  - competitors-listed
  selection: Same company, business model and study version. Bind [item] with its parent keys; same-scope
    parents and matching child records only. Pair runs load both candidates.
  additional_sources:
  - research_log for coverage and freshness only
  - personal_evidence only for Rahul assessments
reasoning_contract:
  question: When I read one competitor's own pages, I want to record how it states its position and target
    buyer, so I can see how the company's position differs.
  method:
  - For competitor [item], use logged dated source passages for the exact offer, intended buyer and stated
    distinction.
  - Keep a short exact tagline quote separate from paraphrase and objective capability evidence.
  - Preserve product, region and date; no live homepage opening is silently performed here.
  - Missing positioning evidence requests research; do not fabricate a generic competitor description.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- For competitor [item], use logged dated source passages for the exact offer, intended buyer and stated
  distinction.
- Keep a short exact tagline quote separate from paraphrase and objective capability evidence.
- Preserve product, region and date; no live homepage opening is silently performed here.
- Missing positioning evidence requests research; do not fabricate a generic competitor description.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields:
- tagline
- target_buyer
self_check:
- quoted tagline and target buyer from the competitor's own page with date
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
- Confirm the run item and every cited child have matching parent scope keys.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome

No outcome yet.
