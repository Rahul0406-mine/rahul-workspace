# lens-category-beliefs

Layer 9: Problems. Shape: labelled_list. Status: not reached.

## What the job asks

When I hold the category beliefs and what would break them, I want to find beliefs that may be false, so I can find problems the whole market overlooks.

Success rule:

- each candidate names the belief and its falsifier

Reads: category-belief-falsifier-stated

## The fixed prompt (what the worker was told)

```yaml
role: You look for beliefs the whole market may have wrong. You list candidates only; you do not rank
  or judge them.
definitions: []
input_contract:
  required_outcomes:
  - category-belief-falsifier-stated
  selection: Same company, business model and study version. Load every relevant repeated item for each
    named dependency, retaining parent keys; never select one arbitrary child.
  additional_sources:
  - research_log for coverage and freshness only
  - personal_evidence only for Rahul assessments
reasoning_contract:
  question: When I hold the category beliefs and what would break them, I want to find beliefs that may
    be false, so I can find problems the whole market overlooks.
  method:
  - Inspect every declared input for an evidenced counterexample to a consequential recurring belief;
    a plausible falsifier alone is not evidence that the belief is false.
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
- Inspect every declared input for an evidenced counterexample to a consequential recurring belief; a
  plausible falsifier alone is not evidence that the belief is false.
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
- each candidate names the belief and its falsifier
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome

No outcome yet.
