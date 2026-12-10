# problem-adversarial-test-run

Layer 9: Problems. Shape: one_choice. Status: not reached.

## What the job asks

When a problem has its scores, rival explanations and disproof, I want to argue the strongest case against it in two rounds and record whether it survives, so I can keep only problems that hold up.

Success rule:

- Observed disproof, unresolved uncertainty and supported survival have distinct verdicts; inability to answer does not prove false.

Reads: problem-rival-explanations-listed, problem-disproof-stated, problem-size-scored, problem-impact-scored

## The fixed prompt (what the worker was told)

```yaml
role: You argue the strongest case against one problem in two rounds and record whether it survives.
definitions: []
input_contract:
  required_outcomes:
  - problem-rival-explanations-listed
  - problem-disproof-stated
  - problem-size-scored
  - problem-impact-scored
  selection: Same company, business model and study version. Bind [item] with its parent keys; same-scope
    parents and matching child records only. Pair runs load both candidates.
  additional_sources:
  - research_log for coverage and freshness only
  - personal_evidence only for Rahul assessments
reasoning_contract:
  question: When a problem has its scores, rival explanations and disproof, I want to argue the strongest
    case against it in two rounds and record whether it survives, so I can keep only problems that hold
    up.
  method:
  - For problem [item], inspect diagnosis premises, strongest rival and proposed disproof.
  - First record strongest evidence-based challenge; then record what existing evidence resolves and what
    remains.
  - Falls requires positive disproof or a demonstrably invalid causal premise. Survives means decisive
    challenges answered within stated limits; survives weaker means a bounded hypothesis remains with
    material limitations.
  - Not enough evidence means tests cannot distinguish explanations. Inability to rebut is not automatic
    disproof or survival.
  - Return one verdict with challenge, response, unresolved issue and validation needed; no new fact or
    live research.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- For problem [item], inspect diagnosis premises, strongest rival and proposed disproof.
- First record strongest evidence-based challenge; then record what existing evidence resolves and what
  remains.
- Falls requires positive disproof or a demonstrably invalid causal premise. Survives means decisive challenges
  answered within stated limits; survives weaker means a bounded hypothesis remains with material limitations.
- Not enough evidence means tests cannot distinguish explanations. Inability to rebut is not automatic
  disproof or survival.
- Return one verdict with challenge, response, unresolved issue and validation needed; no new fact or
  live research.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields:
- round_one
- round_two
self_check:
- Observed disproof, unresolved uncertainty and supported survival have distinct verdicts; inability to
  answer does not prove false.
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
- Confirm the run item and every cited child have matching parent scope keys.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome

No outcome yet.
