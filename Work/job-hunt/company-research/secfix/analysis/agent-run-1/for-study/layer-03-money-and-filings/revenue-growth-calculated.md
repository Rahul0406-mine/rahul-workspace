# revenue-growth-calculated

Layer 3: Money and filings. Shape: figure. Status: not reached.

## What the job asks

When I hold two dated revenue figures with the same definition, I want to calculate the growth between them, so I can know whether the company is growing and how fast.

Success rule:

- both figures and periods named
- same definition on both sides, or not calculated

Reads: revenue-figure-recorded

## The fixed prompt (what the worker was told)

```yaml
role: You calculate growth between two like figures.
definitions:
- software_metrics
input_contract:
  required_outcomes:
  - revenue-figure-recorded
  selection: Same company, business model and study version. Load every relevant repeated item for each
    named dependency, retaining parent keys; never select one arbitrary child.
  additional_sources:
  - research_log for coverage and freshness only
  - personal_evidence only for Rahul assessments
reasoning_contract:
  question: When I hold two dated revenue figures with the same definition, I want to calculate the growth
    between them, so I can know whether the company is growing and how fast.
  method:
  - Select two supported revenue observations for the same entity, metric and currency with comparable
    durations and endpoints.
  - Compute percentage growth as 100 times later minus earlier divided by earlier; show both dated inputs
    and reject zero or negative baseline for this simple interpretation.
  - State elapsed interval; year-over-year requires comparable annual endpoints. Do not call arbitrary-period
    change annual growth.
  - Recompute and report formula, precision, provenance and limits; incompatible inputs give not calculated.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- Select two supported revenue observations for the same entity, metric and currency with comparable durations
  and endpoints.
- Compute percentage growth as 100 times later minus earlier divided by earlier; show both dated inputs
  and reject zero or negative baseline for this simple interpretation.
- State elapsed interval; year-over-year requires comparable annual endpoints. Do not call arbitrary-period
  change annual growth.
- Recompute and report formula, precision, provenance and limits; incompatible inputs give not calculated.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields: []
self_check:
- both figures and periods named
- same definition on both sides, or not calculated
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome

No outcome yet.
