# risk-factors-listed

Layer 3: Money and filings. Shape: labelled_list. Status: registered, not run.

## What the job asks

When a filing exists, I want to list the risks the company itself writes down, so I can see what it admits could hurt it.

Success rule:

- Every risk preserves conditional versus occurred status; empty results name actual coverage even when filings exist.

Reads: filings-available-listed

## The fixed prompt (what the worker was told)

```yaml
role: You quote the risks the company writes about itself.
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
  question: When a filing exists, I want to list the risks the company itself writes down, so I can see
    what it admits could hurt it.
  method:
  - Extract disclosed risk statements with entity, date and source passage.
  - Separate generic boilerplate, conditional risk and an event the source says occurred.
  - Preserve the issuer claim and legal context; a risk disclosure does not prove the risk materialized.
  - Return relevant risk inventory without turning source wording into a finding of misconduct.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- Extract disclosed risk statements with entity, date and source passage.
- Separate generic boilerplate, conditional risk and an event the source says occurred.
- Preserve the issuer claim and legal context; a risk disclosure does not prove the risk materialized.
- Return relevant risk inventory without turning source wording into a finding of misconduct.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields:
- filing
- section
self_check:
- Every risk preserves conditional versus occurred status; empty results name actual coverage even when
  filings exist.
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome

No outcome yet. Runs registered: company
