# problems-merged

Layer 9: Problems. Shape: labelled_list. Status: not reached.

## What the job asks

When the fourteen lenses have each returned candidates, I want to merge duplicates into one list and keep each with its lenses, so I can work on each problem once.

Success rule:

- no candidate dropped, only merged
- each entry lists the lenses and claim numbers it came from

Reads: lens-stated-by-company, lens-hiring-signals, lens-measurement-blind-spots, lens-pricing-and-packaging, lens-customer-words, lens-channel-and-partner-dependence, lens-competitors-and-substitutes, lens-category-beliefs, lens-segment-mismatch, lens-operational-fragility, lens-legal-and-data-provenance, lens-trust-and-proof, lens-missing-growth-loop, lens-history

## The fixed prompt (what the worker was told)

```yaml
role: You merge duplicates. You drop nothing.
definitions: []
input_contract:
  required_outcomes:
  - lens-stated-by-company
  - lens-hiring-signals
  - lens-measurement-blind-spots
  - lens-pricing-and-packaging
  - lens-customer-words
  - lens-channel-and-partner-dependence
  - lens-competitors-and-substitutes
  - lens-category-beliefs
  - lens-segment-mismatch
  - lens-operational-fragility
  - lens-legal-and-data-provenance
  - lens-trust-and-proof
  - lens-missing-growth-loop
  - lens-history
  selection: Same company, business model and study version. Load every relevant repeated item for each
    named dependency, retaining parent keys; never select one arbitrary child.
  additional_sources:
  - research_log for coverage and freshness only
  - personal_evidence only for Rahul assessments
reasoning_contract:
  question: When the fourteen lenses have each returned candidates, I want to merge duplicates into one
    list and keep each with its lenses, so I can work on each problem once.
  method:
  - Collect every candidate from all fourteen lenses with its original item key and provenance.
  - Compare affected actor, adverse outcome, context and causal mechanism; merge only genuine duplicates.
  - Shared symptom or proposed technology does not make two mechanisms the same problem. Preserve distinct
    causes and scope.
  - Return canonical problem inventory with all candidate-to-problem mappings; every candidate remains
    traceable and none is dropped for weak evidence.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- Collect every candidate from all fourteen lenses with its original item key and provenance.
- Compare affected actor, adverse outcome, context and causal mechanism; merge only genuine duplicates.
- Shared symptom or proposed technology does not make two mechanisms the same problem. Preserve distinct
  causes and scope.
- Return canonical problem inventory with all candidate-to-problem mappings; every candidate remains traceable
  and none is dropped for weak evidence.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields:
- lenses
- candidate_numbers
self_check:
- no candidate dropped, only merged
- each entry lists the lenses and claim numbers it came from
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome

No outcome yet.
