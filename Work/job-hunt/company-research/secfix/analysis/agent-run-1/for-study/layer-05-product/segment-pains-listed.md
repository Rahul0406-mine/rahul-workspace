# segment-pains-listed

Layer 5: Product. Shape: labelled_list. Status: not reached.

## What the job asks

When I know a segment's job and feelings, I want to list the pains it has while doing the job, so I can know what hurts, the first half of fit.

Success rule:

- each pain is a bad outcome, obstacle or risk
- tagged inferred unless a customer said it

Reads: segment-business-job, segment-negative-emotions, final-segments-decided

## The fixed prompt (what the worker was told)

```yaml
role: You list the pains of one segment while it does its job.
definitions:
- value_proposition_canvas
- value_proposition_design_trigger_questions
input_contract:
  required_outcomes:
  - segment-business-job
  - segment-negative-emotions
  - final-segments-decided
  selection: Same company, business model and study version. Bind [item] with its parent keys; same-scope
    parents and matching child records only. Pair runs load both candidates.
  additional_sources:
  - research_log for coverage and freshness only
  - personal_evidence only for Rahul assessments
reasoning_contract:
  question: When I know a segment's job and feelings, I want to list the pains it has while doing the
    job, so I can know what hurts, the first half of fit.
  method:
  - For final segment [item], load the candidate records mapped to it with role and context preserved.
  - Identify undesired outcomes, obstacles and risks in performing the core job; state the concrete adverse
    effect.
  - Customer statements, company descriptions and analyst hypotheses keep their different provenance.
  - Do not assume every missing feature is a pain or generalize one complaint to every buyer.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- For final segment [item], load the candidate records mapped to it with role and context preserved.
- Identify undesired outcomes, obstacles and risks in performing the core job; state the concrete adverse
  effect.
- Customer statements, company descriptions and analyst hypotheses keep their different provenance.
- Do not assume every missing feature is a pain or generalize one complaint to every buyer.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields:
- pain_kind
self_check:
- each pain is a bad outcome, obstacle or risk
- tagged inferred unless a customer said it
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
- Confirm the run item and every cited child have matching parent scope keys.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome

No outcome yet.
