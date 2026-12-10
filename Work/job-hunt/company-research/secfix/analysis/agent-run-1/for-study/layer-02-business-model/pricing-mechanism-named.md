# pricing-mechanism-named

Layer 2: Business model. Shape: labelled_list. Status: closed, empty domain.

## What the job asks

When a revenue stream has pricing evidence, I want to inventory its pricing mechanisms, so I can understand which variables determine what buyers pay.

Success rule:

- Every evidenced mechanism is retained for the stream; contact sales alone is not negotiation.

Reads: revenue-streams-listed, price-points-recorded

## The fixed prompt (what the worker was told)

```yaml
role: You inventory every pricing mechanism supported for one revenue stream, using the eight mechanisms
  in the definitions sheet.
definitions:
- pricing_mechanisms
input_contract:
  required_outcomes:
  - revenue-streams-listed
  - price-points-recorded
  selection: Same company, business model and study version. Bind [item] with its parent keys; same-scope
    parents and matching child records only. Pair runs load both candidates.
  additional_sources:
  - research_log for coverage and freshness only
  - personal_evidence only for Rahul assessments
reasoning_contract:
  question: When a revenue stream has pricing evidence, I want to inventory its pricing mechanisms, so
    I can understand which variables determine what buyers pay.
  method:
  - For revenue stream [item], compare its price observations with every mechanism in pricing_mechanisms.
  - Return all supported mechanisms, each tied to its controlling variable and plan or transaction scope;
    tiers and volume discounts may coexist.
  - Distinguish a charge per unit from a volume-dependent unit-price schedule; identify what changes the
    price rather than only the billing unit.
  - Dynamic pricing requires affirmative evidence. Contact sales alone does not establish negotiation.
    Unknown mechanism remains not public from sources checked.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- For revenue stream [item], compare its price observations with every mechanism in pricing_mechanisms.
- Return all supported mechanisms, each tied to its controlling variable and plan or transaction scope;
  tiers and volume discounts may coexist.
- Distinguish a charge per unit from a volume-dependent unit-price schedule; identify what changes the
  price rather than only the billing unit.
- Dynamic pricing requires affirmative evidence. Contact sales alone does not establish negotiation. Unknown
  mechanism remains not public from sources checked.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields:
- mechanism
- controlling_variable
- plan_scope
self_check:
- Every evidenced mechanism is retained for the stream; contact sales alone is not negotiation.
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
- Confirm the run item and every cited child have matching parent scope keys.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome

No outcome yet.
