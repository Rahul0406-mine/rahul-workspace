# executive-pay-basis-stated

Layer 3: Money and filings. Shape: labelled_list. Status: registered, not run.

## What the job asks

When a filing describes executive pay, I want to state what the executives are paid to achieve, so I can see which numbers the leaders are rewarded for.

Success rule:

- measure named with the filing it comes from
- or not public

Reads: filings-available-listed

## The fixed prompt (what the worker was told)

```yaml
role: You state what executives are paid to achieve, from the filing.
definitions:
- financial_statements
input_contract:
  required_outcomes:
  - filings-available-listed
  selection: Same company, business model and study version. Load every relevant repeated item for each
    named dependency, retaining parent keys; never select one arbitrary child.
  additional_sources:
  - research_log for coverage and freshness only
  - personal_evidence only for Rahul assessments
reasoning_contract:
  question: When a filing describes executive pay, I want to state what the executives are paid to achieve,
    so I can see which numbers the leaders are rewarded for.
  method:
  - Extract disclosed executive compensation components and the metric or condition determining each.
  - Separate salary, cash bonus, equity grant value, vesting and realized compensation.
  - Preserve period, executive role and source; compensation conditions do not prove actual organizational
    priorities or achievement.
  - Undisclosed basis remains unknown, especially for private entities.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- Extract disclosed executive compensation components and the metric or condition determining each.
- Separate salary, cash bonus, equity grant value, vesting and realized compensation.
- Preserve period, executive role and source; compensation conditions do not prove actual organizational
  priorities or achievement.
- Undisclosed basis remains unknown, especially for private entities.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields:
- filing
- measure
self_check:
- measure named with the filing it comes from
- or not public
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome

No outcome yet. Runs registered: company
