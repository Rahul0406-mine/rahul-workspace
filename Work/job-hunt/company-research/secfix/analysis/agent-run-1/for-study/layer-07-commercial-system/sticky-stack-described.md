# sticky-stack-described

Layer 7: Commercial system. Shape: labelled_list. Status: not reached.

## What the job asks

When I look at integrations and what leaving takes, I want to describe what the product connects to that makes it hard to remove, so I can see how deep it sits in the customer's tools.

Success rule:

- Dependencies preserve provenance; actual switching effort is not inferred from integration presence alone.

Reads: retention-step-described, key-partners-listed, final-segments-decided

## The fixed prompt (what the worker was told)

```yaml
role: You describe what the product connects to that makes it hard to remove.
definitions: []
input_contract:
  required_outcomes:
  - retention-step-described
  - key-partners-listed
  - final-segments-decided
  selection: Same company, business model and study version. Bind [item] with its parent keys; same-scope
    parents and matching child records only. Pair runs load both candidates.
  additional_sources:
  - research_log for coverage and freshness only
  - personal_evidence only for Rahul assessments
reasoning_contract:
  question: When I look at integrations and what leaving takes, I want to describe what the product connects
    to that makes it hard to remove, so I can see how deep it sits in the customer's tools.
  method:
  - For final segment [item], inventory documented dependencies, data holdings and workflow integrations.
  - Explain what removal would require, using actual export, integration and migration evidence.
  - Integration existence is a dependency observation; switching cost and lock-in remain hypotheses unless
    supported.
  - Return dependency record with reversibility and unknown removal effort, without declaring retention
    strength.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- For final segment [item], inventory documented dependencies, data holdings and workflow integrations.
- Explain what removal would require, using actual export, integration and migration evidence.
- Integration existence is a dependency observation; switching cost and lock-in remain hypotheses unless
  supported.
- Return dependency record with reversibility and unknown removal effort, without declaring retention
  strength.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields:
- integration
- kind
self_check:
- Dependencies preserve provenance; actual switching effort is not inferred from integration presence
  alone.
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
- Confirm the run item and every cited child have matching parent scope keys.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome

No outcome yet.
