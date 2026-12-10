# category-named

Layer 6: Vertical and industry. Shape: one_sentence. Status: not reached.

## What the job asks

When I know what the company sells and its final segments, I want to name the one category it competes in, so I can fix the market every force rating is about.

Success rule:

- At most 30 words for a bounded working category; company-only label remains attributed and provisional.

Reads: company-one-sentence, final-segments-decided

## The fixed prompt (what the worker was told)

```yaml
role: You name the one category the company competes in, as buyers say it.
definitions: []
input_contract:
  required_outcomes:
  - company-one-sentence
  - final-segments-decided
  selection: Same company, business model and study version. Load every relevant repeated item for each
    named dependency, retaining parent keys; never select one arbitrary child.
  additional_sources:
  - research_log for coverage and freshness only
  - personal_evidence only for Rahul assessments
reasoning_contract:
  question: When I know what the company sells and its final segments, I want to name the one category
    it competes in, so I can fix the market every force rating is about.
  method:
  - Compare buyer terminology and evidenced alternatives for the relevant business model.
  - State one working category with scope in at most 30 words and preserve a differing company label.
  - Multiple products may require separate model scope; do not force the whole company into one convenient
    category.
  - If buyer language is unavailable, use an explicitly attributed provisional label.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- Compare buyer terminology and evidenced alternatives for the relevant business model.
- State one working category with scope in at most 30 words and preserve a differing company label.
- Multiple products may require separate model scope; do not force the whole company into one convenient
  category.
- If buyer language is unavailable, use an explicitly attributed provisional label.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields:
- company_label
self_check:
- At most 30 words for a bounded working category; company-only label remains attributed and provisional.
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome

No outcome yet.
