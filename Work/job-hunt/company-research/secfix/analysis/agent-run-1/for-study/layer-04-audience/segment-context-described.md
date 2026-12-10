# segment-context-described

Layer 4: Audience. Shape: labelled_list. Status: registered, not run.

## What the job asks

When the segment's job arises, I want to describe the situation in plain facts such as team size, tools in use and constraints, so I can separate customers who share a situation from customers who only share a label.

Success rule:

- situation in plain facts: team size, tools in use, stage, constraint
- each fact traces to a claim or is tagged inferred

Reads: segment-business-job

## The fixed prompt (what the worker was told)

```yaml
role: You describe the situation of one segment in plain facts.
definitions:
- jobs_to_be_done_as_taught_in_the_video
- ajtbd_public_canon
input_contract:
  required_outcomes:
  - segment-business-job
  selection: Same company, business model and study version. Bind [item] with its parent keys; same-scope
    parents and matching child records only. Pair runs load both candidates.
  additional_sources:
  - research_log for coverage and freshness only
  - personal_evidence only for Rahul assessments
reasoning_contract:
  question: When the segment's job arises, I want to describe the situation in plain facts such as team
    size, tools in use and constraints, so I can separate customers who share a situation from customers
    who only share a label.
  method:
  - For candidate segment [item], extract situational facts that change how the core job is performed
    or judged.
  - Include tools, constraints, scale, regulation and team setting only when tied to that use case.
  - Explain how each retained context factor could affect outcome or criteria; discard decorative demographics.
  - Preserve scope and inference labels; do not infer budget or maturity from headcount alone.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- For candidate segment [item], extract situational facts that change how the core job is performed or
  judged.
- Include tools, constraints, scale, regulation and team setting only when tied to that use case.
- Explain how each retained context factor could affect outcome or criteria; discard decorative demographics.
- Preserve scope and inference labels; do not infer budget or maturity from headcount alone.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields:
- fact_kind
self_check:
- 'situation in plain facts: team size, tools in use, stage, constraint'
- each fact traces to a claim or is tagged inferred
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
- Confirm the run item and every cited child have matching parent scope keys.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome

No outcome yet. Runs registered: label-mid-market, usecase-mid-market-one-control-set, usecase-mid-market-group-programs, usecase-mid-market-recurring-work, usecase-fastgen-enterprise-sales, usecase-detoxi-partnerships, usecase-brand-leadership-questionnaires
