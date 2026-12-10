# problem-solution-fit-judged

Layer 5: Product. Shape: one_choice. Status: not reached.

## What the job asks

When every pain and gain of a segment is matched or left open, I want to judge problem solution fit, so I can know whether the paper promise matches what the segment cares about.

Success rule:

- On-paper fit follows supported priority needs, mechanism coverage and residual gaps, never a count-only threshold.

Reads: pain-matched-to-reliever, gain-matched-to-creator, segment-pains-ranked, segment-gains-ranked, final-segments-decided

## The fixed prompt (what the worker was told)

```yaml
role: You judge problem solution fit for one segment.
definitions:
- value_proposition_canvas
input_contract:
  required_outcomes:
  - pain-matched-to-reliever
  - gain-matched-to-creator
  - segment-pains-ranked
  - segment-gains-ranked
  - final-segments-decided
  selection: Same company, business model and study version. Bind [item] with its parent keys; same-scope
    parents and matching child records only. Pair runs load both candidates.
  additional_sources:
  - research_log for coverage and freshness only
  - personal_evidence only for Rahul assessments
reasoning_contract:
  question: When every pain and gain of a segment is matched or left open, I want to judge problem solution
    fit, so I can know whether the paper promise matches what the segment cares about.
  method:
  - For final segment [item], compare all supported important pains and gains with their scoped matches
    and residual gaps.
  - Strong means coherent on-paper coverage of supported priority needs with no known material gap; partial
    means some priority needs covered with a material gap; weak needs affirmative mismatch evidence.
  - Empty needs, unresolved priorities or only generic feature lists yield not enough evidence. No match-count
    threshold establishes fit.
  - State that result is an outsider problem-solution hypothesis; product-market fit and actual value
    realization are not proven.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- For final segment [item], compare all supported important pains and gains with their scoped matches
  and residual gaps.
- Strong means coherent on-paper coverage of supported priority needs with no known material gap; partial
  means some priority needs covered with a material gap; weak needs affirmative mismatch evidence.
- Empty needs, unresolved priorities or only generic feature lists yield not enough evidence. No match-count
  threshold establishes fit.
- State that result is an outsider problem-solution hypothesis; product-market fit and actual value realization
  are not proven.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields:
- counts
self_check:
- On-paper fit follows supported priority needs, mechanism coverage and residual gaps, never a count-only
  threshold.
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
- Confirm the run item and every cited child have matching parent scope keys.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome

No outcome yet.
