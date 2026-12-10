# stated-priority-named

Layer 8: Founder and team. Shape: labelled_list. Status: registered, not run.

## What the job asks

When I hold a leader's dated statements, I want to name the priority they state most recently, so I can know where the company says its effort is going.

Success rule:

- Latest relevant primary priority has explicit emphasis or remains unresolved; isolated recent post is not automatic company strategy.

Reads: dated-statements-recorded

## The fixed prompt (what the worker was told)

```yaml
role: You name the latest stated priority of one leader.
definitions: []
input_contract:
  required_outcomes:
  - dated-statements-recorded
  selection: Same company, business model and study version. Bind [item] with its parent keys; same-scope
    parents and matching child records only. Pair runs load both candidates.
  additional_sources:
  - research_log for coverage and freshness only
  - personal_evidence only for Rahul assessments
reasoning_contract:
  question: When I hold a leader's dated statements, I want to name the priority they state most recently,
    so I can know where the company says its effort is going.
  method:
  - For leader [item], compare dated statements explicitly describing priorities within their actual role.
  - Identify latest relevant stated priority, preserving simultaneous priorities and topic context rather
    than treating latest casual post as company strategy.
  - Return one primary priority only if the speaker marks or supports that emphasis; otherwise retain
    unresolved priority.
  - Source date and claimed status remain visible; no implied execution or resource allocation.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- For leader [item], compare dated statements explicitly describing priorities within their actual role.
- Identify latest relevant stated priority, preserving simultaneous priorities and topic context rather
  than treating latest casual post as company strategy.
- Return one primary priority only if the speaker marks or supports that emphasis; otherwise retain unresolved
  priority.
- Source date and claimed status remain visible; no implied execution or resource allocation.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields:
- statement_date
self_check:
- Latest relevant primary priority has explicit emphasis or remains unresolved; isolated recent post is
  not automatic company strategy.
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
- Confirm the run item and every cited child have matching parent scope keys.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome

No outcome yet. Runs registered: leader-fabiola-munguia, leader-grigory-emelianov, leader-branko-dzakula
