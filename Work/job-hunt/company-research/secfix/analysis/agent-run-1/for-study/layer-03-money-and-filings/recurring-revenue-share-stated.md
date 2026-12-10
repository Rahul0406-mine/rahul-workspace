# recurring-revenue-share-stated

Layer 3: Money and filings. Shape: figure. Status: not reached.

## What the job asks

When I know the revenue streams and the revenue figure, I want to state the share of revenue that recurs, so I can judge the quality of the revenue.

Success rule:

- share with definition of recurring used
- or not public

Reads: revenue-streams-listed, revenue-figure-recorded

## The fixed prompt (what the worker was told)

```yaml
role: You state how much revenue recurs, with the definition used.
definitions:
- software_metrics
input_contract:
  required_outcomes:
  - revenue-streams-listed
  - revenue-figure-recorded
  selection: Same company, business model and study version. Load every relevant repeated item for each
    named dependency, retaining parent keys; never select one arbitrary child.
  additional_sources:
  - research_log for coverage and freshness only
  - personal_evidence only for Rahul assessments
reasoning_contract:
  question: When I know the revenue streams and the revenue figure, I want to state the share of revenue
    that recurs, so I can judge the quality of the revenue.
  method:
  - Identify a stated recurring share or supported recurring and total revenue for one entity and period.
  - Define what the source counts as recurring; subscription plans alone do not establish realized recurring
    revenue share.
  - If only a stated share is available, preserve its provenance and definition. Calculate only when both
    compatible components are disclosed.
  - Do not divide annual recurring revenue by accounting revenue or classify all services as necessarily
    nonrecurring.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- Identify a stated recurring share or supported recurring and total revenue for one entity and period.
- Define what the source counts as recurring; subscription plans alone do not establish realized recurring
  revenue share.
- If only a stated share is available, preserve its provenance and definition. Calculate only when both
  compatible components are disclosed.
- Do not divide annual recurring revenue by accounting revenue or classify all services as necessarily
  nonrecurring.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields: []
self_check:
- share with definition of recurring used
- or not public
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome

No outcome yet.
