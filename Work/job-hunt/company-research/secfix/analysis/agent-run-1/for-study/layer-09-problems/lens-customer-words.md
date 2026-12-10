# lens-customer-words

Layer 9: Problems. Shape: labelled_list. Status: not reached.

## What the job asks

When I read what customers say first hand, I want to find their complaints and wishes, so I can ground problems in the buyers' own words.

Success rule:

- each candidate quotes a customer, not a rival
- reviews with a promotional pattern are flagged

Reads: segment-pains-ranked, claim-speaker-interests

## The fixed prompt (what the worker was told)

```yaml
role: You look for problems in customers own words. You list candidates only; you do not rank or judge
  them.
definitions: []
input_contract:
  required_outcomes:
  - segment-pains-ranked
  - claim-speaker-interests
  selection: Same company, business model and study version. Load every relevant repeated item for each
    named dependency, retaining parent keys; never select one arbitrary child.
  additional_sources:
  - research_log for coverage and freshness only
  - personal_evidence only for Rahul assessments
reasoning_contract:
  question: When I read what customers say first hand, I want to find their complaints and wishes, so
    I can ground problems in the buyers' own words.
  method:
  - Inspect every declared input for a concrete adverse customer outcome, with source selection, period
    and severity scope; isolated complaint does not prove company-wide failure.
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
- Inspect every declared input for a concrete adverse customer outcome, with source selection, period
  and severity scope; isolated complaint does not prove company-wide failure.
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
- each candidate quotes a customer, not a rival
- reviews with a promotional pattern are flagged
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome

No outcome yet.
