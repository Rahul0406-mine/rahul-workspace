# price-points-recorded

Layer 2: Business model. Shape: labelled_list. Status: closed, empty domain.

## What the job asks

When a revenue stream shows a public price, I want to record the amount, billing unit and date, so I can compare it over time and against rivals.

Success rule:

- Every dated price observation preserves billing and quantity conditions; contact sales is copied only when explicitly stated.

Reads: revenue-streams-listed

## The fixed prompt (what the worker was told)

```yaml
role: You copy prices exactly. You do not convert or round.
definitions: []
input_contract:
  required_outcomes:
  - revenue-streams-listed
  selection: Same company, business model and study version. Bind [item] with its parent keys; same-scope
    parents and matching child records only. Pair runs load both candidates.
  additional_sources:
  - research_log for coverage and freshness only
  - personal_evidence only for Rahul assessments
reasoning_contract:
  question: When a revenue stream shows a public price, I want to record the amount, billing unit and
    date, so I can compare it over time and against rivals.
  method:
  - For revenue stream [item], inventory distinct public plan and price observations with amount, currency,
    billing period, charging unit, included quantity, minimum and checked date.
  - Separate monthly billing from monthly equivalent on an annual contract; preserve taxes, geography,
    introductory terms and free limits when stated.
  - Record contact sales only when the source explicitly says it. Unreadable, unpublished and not checked
    have separate missing-data reasons.
  - Keep each plan or price variant as a keyed record; do not convert currencies, round copied figures
    or imply historical prices are current.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- For revenue stream [item], inventory distinct public plan and price observations with amount, currency,
  billing period, charging unit, included quantity, minimum and checked date.
- Separate monthly billing from monthly equivalent on an annual contract; preserve taxes, geography, introductory
  terms and free limits when stated.
- Record contact sales only when the source explicitly says it. Unreadable, unpublished and not checked
  have separate missing-data reasons.
- Keep each plan or price variant as a keyed record; do not convert currencies, round copied figures or
  imply historical prices are current.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields:
- plan_name
- billing_unit
- trial_or_free_limits
self_check:
- Every dated price observation preserves billing and quantity conditions; contact sales is copied only
  when explicitly stated.
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
- Confirm the run item and every cited child have matching parent scope keys.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome

No outcome yet.
