# problem-impact-scored

Layer 9: Problems. Shape: rating. Status: not reached.

## What the job asks

When I know where a problem sits and the company's figures, I want to score from 1 to 5 what solving it does for the company, so I can rank it without letting evidence strength change the rank.

Success rule:

- score with written reason naming the outcome
- evidence strength is not an input

Reads: problem-commercial-position-stated, figure-table

## The fixed prompt (what the worker was told)

```yaml
role: You score what solving one problem does for the company. Evidence strength is not an input.
definitions: []
input_contract:
  required_outcomes:
  - problem-commercial-position-stated
  - figure-table
  selection: Same company, business model and study version. Bind [item] with its parent keys; same-scope
    parents and matching child records only. Pair runs load both candidates.
  additional_sources:
  - research_log for coverage and freshness only
  - personal_evidence only for Rahul assessments
reasoning_contract:
  question: When I know where a problem sits and the company's figures, I want to score from 1 to 5 what
    solving it does for the company, so I can rank it without letting evidence strength change the rank.
  method:
  - For problem [item], identify the consequence for company revenue, cost, risk, retention or core value
    delivery if mechanism holds.
  - 'Workspace anchors: 1 local inconvenience; 2 bounded rework or cost; 3 material operating or customer
    outcome; 4 major core revenue, cost or retention exposure; 5 company viability or core value proposition
    threatened.'
  - State the specific causal path and available magnitude evidence; no invented percentages or universal
    financial threshold.
  - Unknown materiality remains unscored. Evidence strength and difficulty never alter impact; a conditional
    scenario stays labelled conditional.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- For problem [item], identify the consequence for company revenue, cost, risk, retention or core value
  delivery if mechanism holds.
- 'Workspace anchors: 1 local inconvenience; 2 bounded rework or cost; 3 material operating or customer
  outcome; 4 major core revenue, cost or retention exposure; 5 company viability or core value proposition
  threatened.'
- State the specific causal path and available magnitude evidence; no invented percentages or universal
  financial threshold.
- Unknown materiality remains unscored. Evidence strength and difficulty never alter impact; a conditional
  scenario stays labelled conditional.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields:
- outcome_named
self_check:
- score with written reason naming the outcome
- evidence strength is not an input
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
- Confirm the run item and every cited child have matching parent scope keys.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome

No outcome yet.
