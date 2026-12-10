# build-worth-doing-judged

Layer 9: Problems. Shape: one_choice. Status: not reached.

## What the job asks

When a problem has survived or been weakened, I want to judge whether it deserves a build, so I can keep a reviewed no build conclusion as a valid result.

Success rule:

- one choice with the adversarial result cited

Reads: problem-adversarial-test-run, problem-level-labelled, problem-size-scored, problem-impact-scored

## The fixed prompt (what the worker was told)

```yaml
role: You judge whether one problem deserves a build. No build is a valid answer.
definitions: []
input_contract:
  required_outcomes:
  - problem-adversarial-test-run
  - problem-level-labelled
  - problem-size-scored
  - problem-impact-scored
  selection: Same company, business model and study version. Bind [item] with its parent keys; same-scope
    parents and matching child records only. Pair runs load both candidates.
  additional_sources:
  - research_log for coverage and freshness only
  - personal_evidence only for Rahul assessments
reasoning_contract:
  question: When a problem has survived or been weakened, I want to judge whether it deserves a build,
    so I can keep a reviewed no build conclusion as a valid result.
  method:
  - For problem [item], use adversarial verdict, size, impact and decision relevance to assess whether
    an intervention merits a proposal.
  - Build means a consequential conditional need survives and a build could change an operational action
    or reduce a named uncertainty. It does not authorize execution.
  - No build covers disproven need, no meaningful intervention or no advantage worth investigating; unresolved
    decision relevance gives not enough evidence.
  - Do not favor easy implementation, familiar tools or Rahul current skills; actual proposal and alternative
    comparison follow separately.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- For problem [item], use adversarial verdict, size, impact and decision relevance to assess whether an
  intervention merits a proposal.
- Build means a consequential conditional need survives and a build could change an operational action
  or reduce a named uncertainty. It does not authorize execution.
- No build covers disproven need, no meaningful intervention or no advantage worth investigating; unresolved
  decision relevance gives not enough evidence.
- Do not favor easy implementation, familiar tools or Rahul current skills; actual proposal and alternative
  comparison follow separately.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields: []
self_check:
- one choice with the adversarial result cited
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
- Confirm the run item and every cited child have matching parent scope keys.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome

No outcome yet.
