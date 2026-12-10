# lens-missing-growth-loop

Layer 9: Problems. Shape: labelled_list. Status: not reached.

## What the job asks

When I look at how growth happens, I want to find distribution that does not repeat, so I can find growth that needs new spend every time.

Success rule:

- each candidate cites growth-loop-described

Reads: growth-loop-described, sales-motion-named

## The fixed prompt (what the worker was told)

```yaml
role: You look for growth that needs new spend every time. You list candidates only; you do not rank or
  judge them.
definitions: []
input_contract:
  required_outcomes:
  - growth-loop-described
  - sales-motion-named
  selection: Same company, business model and study version. Load every relevant repeated item for each
    named dependency, retaining parent keys; never select one arbitrary child.
  additional_sources:
  - research_log for coverage and freshness only
  - personal_evidence only for Rahul assessments
reasoning_contract:
  question: When I look at how growth happens, I want to find distribution that does not repeat, so I
    can find growth that needs new spend every time.
  method:
  - Inspect every declared input for an evidenced acquisition constraint that a repeatable mechanism might
    address; absent public loop is a research gap, not a company problem.
  - Form candidates only where there is a company-relevant adverse outcome, affected actor and supported
    causal hypothesis. Keep historical, conditional-risk and observed-event cases distinct.
  - Write each candidate as current situation, mechanism and consequence in plain language, citing exact
    scoped claims or outcome items. A company admission stays claimed; analytical diagnosis stays inferred.
  - Preserve the strongest benign explanation and missing observation as support fields, without deciding
    the later adversarial verdict or ranking.
  - If only publicity is absent, emit a research gap instead of manufacturing a problem. Return no candidates
    when no consequential case is supported.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- Inspect every declared input for an evidenced acquisition constraint that a repeatable mechanism might
  address; absent public loop is a research gap, not a company problem.
- Form candidates only where there is a company-relevant adverse outcome, affected actor and supported
  causal hypothesis. Keep historical, conditional-risk and observed-event cases distinct.
- Write each candidate as current situation, mechanism and consequence in plain language, citing exact
  scoped claims or outcome items. A company admission stays claimed; analytical diagnosis stays inferred.
- Preserve the strongest benign explanation and missing observation as support fields, without deciding
  the later adversarial verdict or ranking.
- If only publicity is absent, emit a research gap instead of manufacturing a problem. Return no candidates
  when no consequential case is supported.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields:
- candidate_sentence
self_check:
- each candidate cites growth-loop-described
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome

No outcome yet.
