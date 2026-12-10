# segment-relationships-differ-tested

Layer 4: Audience. Shape: yes_no_unknown. Status: registered, not run.

## What the job asks

When I compare two segments, I want to test whether they need different relationships, so I can split segments that expect different contact.

Success rule:

- yes, no or unknown per pair with claim numbers

Reads: customer-relationships-described

## The fixed prompt (what the worker was told)

```yaml
role: You test one pair of segments for different relationships.
definitions:
- business_model_canvas.blocks
input_contract:
  required_outcomes:
  - customer-relationships-described
  selection: Same company, business model and study version. Bind [item] with its parent keys; same-scope
    parents and matching child records only. Pair runs load both candidates.
  additional_sources:
  - research_log for coverage and freshness only
  - personal_evidence only for Rahul assessments
reasoning_contract:
  question: When I compare two segments, I want to test whether they need different relationships, so
    I can split segments that expect different contact.
  method:
  - For candidate pair [item], compare supported relationship inventories by stage.
  - Identify whether the groups require materially different relationship types or service intensity.
  - Presence of both types across the business does not show which group requires which; use unknown without
    attribution.
  - Return comparison with scope and evidence; do not choose a dominant type by claim count.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- For candidate pair [item], compare supported relationship inventories by stage.
- Identify whether the groups require materially different relationship types or service intensity.
- Presence of both types across the business does not show which group requires which; use unknown without
  attribution.
- Return comparison with scope and evidence; do not choose a dominant type by claim count.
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

No outcome yet. Runs registered: label-mid-market | usecase-mid-market-one-control-set, label-mid-market | usecase-mid-market-group-programs, label-mid-market | usecase-mid-market-recurring-work, label-mid-market | usecase-fastgen-enterprise-sales, label-mid-market | usecase-detoxi-partnerships, label-mid-market | usecase-brand-leadership-questionnaires, usecase-mid-market-group-programs | usecase-mid-market-one-control-set, usecase-mid-market-one-control-set | usecase-mid-market-recurring-work, usecase-fastgen-enterprise-sales | usecase-mid-market-one-control-set, usecase-detoxi-partnerships | usecase-mid-market-one-control-set, usecase-brand-leadership-questionnaires | usecase-mid-market-one-control-set, usecase-mid-market-group-programs | usecase-mid-market-recurring-work, usecase-fastgen-enterprise-sales | usecase-mid-market-group-programs, usecase-detoxi-partnerships | usecase-mid-market-group-programs, usecase-brand-leadership-questionnaires | usecase-mid-market-group-programs, usecase-fastgen-enterprise-sales | usecase-mid-market-recurring-work, usecase-detoxi-partnerships | usecase-mid-market-recurring-work, usecase-brand-leadership-questionnaires | usecase-mid-market-recurring-work, usecase-detoxi-partnerships | usecase-fastgen-enterprise-sales, usecase-brand-leadership-questionnaires | usecase-fastgen-enterprise-sales, usecase-brand-leadership-questionnaires | usecase-detoxi-partnerships
