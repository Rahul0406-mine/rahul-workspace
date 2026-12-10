# pain-matched-to-reliever

Layer 5: Product. Shape: one_choice. Status: not reached.

## What the job asks

When I hold one pain next to the product's relievers, I want to find the reliever that answers it or see that none does, so I can spot what the product leaves open.

Success rule:

- Primary match uses a scoped reliever item key, none after comparison or not enough evidence; coverage limits and ties are explicit.

Reads: segment-pains-ranked, pain-relievers-listed

## The fixed prompt (what the worker was told)

```yaml
role: You match one pain to one reliever, or to none.
definitions:
- value_proposition_canvas
input_contract:
  required_outcomes:
  - segment-pains-ranked
  - pain-relievers-listed
  selection: Same company, business model and study version. Bind [item] with its parent keys; same-scope
    parents and matching child records only. Pair runs load both candidates.
  additional_sources:
  - research_log for coverage and freshness only
  - personal_evidence only for Rahul assessments
reasoning_contract:
  question: When I hold one pain next to the product's relievers, I want to find the reliever that answers
    it or see that none does, so I can spot what the product leaves open.
  method:
  - For pain [item], restrict reliever candidates to the same segment, product and relevant context.
  - Compare how each mechanism addresses the stated adverse outcome and what remains unresolved.
  - Select one best-supported primary reliever only if coverage evidence distinguishes it; retain tied
    alternatives in rationale rather than choosing arbitrarily.
  - Resolve choice to a reliever item key, none only after comparison, or not enough evidence. Preserve
    claimed, inferred or observed match scope.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- For pain [item], restrict reliever candidates to the same segment, product and relevant context.
- Compare how each mechanism addresses the stated adverse outcome and what remains unresolved.
- Select one best-supported primary reliever only if coverage evidence distinguishes it; retain tied alternatives
  in rationale rather than choosing arbitrarily.
- Resolve choice to a reliever item key, none only after comparison, or not enough evidence. Preserve
  claimed, inferred or observed match scope.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields:
- evidence_tier
self_check:
- Primary match uses a scoped reliever item key, none after comparison or not enough evidence; coverage
  limits and ties are explicit.
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
- Confirm the run item and every cited child have matching parent scope keys.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome

No outcome yet.
