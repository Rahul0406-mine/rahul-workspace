# segment-profitability-differs-tested

Layer 4: Audience. Shape: yes_no_unknown. Status: not reached.

## What the job asks

When I compare two segments, I want to test whether they earn the company different margins, so I can split segments that differ in profit.

Success rule:

- yes, no or unknown per pair with claim numbers

Reads: revenue-streams-listed, cost-drivers-listed

## The fixed prompt (what the worker was told)

```yaml
role: You test one pair of segments for different profitability.
definitions:
- business_model_canvas.blocks
input_contract:
  required_outcomes:
  - revenue-streams-listed
  - cost-drivers-listed
  selection: Same company, business model and study version. Bind [item] with its parent keys; same-scope
    parents and matching child records only. Pair runs load both candidates.
  additional_sources:
  - research_log for coverage and freshness only
  - personal_evidence only for Rahul assessments
reasoning_contract:
  question: When I compare two segments, I want to test whether they earn the company different margins,
    so I can split segments that differ in profit.
  method:
  - For candidate pair [item], compare attributable revenue and cost evidence under matching definitions
    and periods.
  - Distinct price, size or revenue alone does not establish distinct profitability.
  - Answer yes for a supported substantial profitability difference, no for supported comparability, otherwise
    unknown.
  - State actual disclosed difference and any missing allocation; do not invent a numerical substantiality
    threshold.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- For candidate pair [item], compare attributable revenue and cost evidence under matching definitions
  and periods.
- Distinct price, size or revenue alone does not establish distinct profitability.
- Answer yes for a supported substantial profitability difference, no for supported comparability, otherwise
  unknown.
- State actual disclosed difference and any missing allocation; do not invent a numerical substantiality
  threshold.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields:
- pair
self_check:
- yes, no or unknown per pair with claim numbers
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
- Confirm the run item and every cited child have matching parent scope keys.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome

No outcome yet.
