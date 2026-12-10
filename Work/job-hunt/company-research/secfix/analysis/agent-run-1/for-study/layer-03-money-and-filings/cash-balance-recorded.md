# cash-balance-recorded

Layer 3: Money and filings. Shape: figure. Status: registered, not run.

## What the job asks

When a dated source reports available cash, I want to record that cash balance, so I can calculate runway without mistaking funding raised for money remaining.

Success rule:

- The one named outcome is supported by scoped evidence; missing inputs remain explicit.

Reads: filings-available-listed, claim-conflicts-listed

## The fixed prompt (what the worker was told)

```yaml
role: You record dated available cash balances as reported. Funding raised is never a cash balance.
definitions: []
input_contract:
  required_outcomes:
  - filings-available-listed
  - claim-conflicts-listed
  selection: Same company, business model and study version. Load every relevant repeated item for each
    named dependency, retaining parent keys; never select one arbitrary child.
  additional_sources:
  - research_log for coverage and freshness only
  - personal_evidence only for Rahul assessments
reasoning_contract:
  question: When a dated source reports available cash, I want to record that cash balance, so I can calculate
    runway without mistaking funding raised for money remaining.
  method:
  - Identify the latest dated available cash observation for the actual legal entity and scope.
  - Separate unrestricted cash, restricted cash, cash equivalents and undrawn facilities according to
    source definitions.
  - Copy one balance with measurement date and provenance; preserve conflicts and restrictions.
  - Never substitute total funding, valuation or anticipated proceeds; an old balance is dated context,
    not current cash.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- Identify the latest dated available cash observation for the actual legal entity and scope.
- Separate unrestricted cash, restricted cash, cash equivalents and undrawn facilities according to source
  definitions.
- Copy one balance with measurement date and provenance; preserve conflicts and restrictions.
- Never substitute total funding, valuation or anticipated proceeds; an old balance is dated context,
  not current cash.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields:
- cash_definition
- restrictions
self_check:
- The one named outcome is supported by scoped evidence; missing inputs remain explicit.
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome

No outcome yet. Runs registered: company
