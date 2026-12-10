# segment-anxiety-stated

Layer 4: Audience. Shape: labelled_list. Status: not reached.

## What the job asks

When I know what a segment must contribute and what leaving costs, I want to state its anxiety about the new solution, so I can see what could stop it from buying.

Success rule:

- Concern is stated or a bounded inference from specific evidence; effort alone does not prove fear.

Reads: segment-cocreator-supporting-job, segment-transferrer-supporting-job

## The fixed prompt (what the worker was told)

```yaml
role: You state what could stop one candidate segment from buying. It is an inference.
definitions:
- four_forces_of_progress
input_contract:
  required_outcomes:
  - segment-cocreator-supporting-job
  - segment-transferrer-supporting-job
  selection: Same company, business model and study version. Bind [item] with its parent keys; same-scope
    parents and matching child records only. Pair runs load both candidates.
  additional_sources:
  - research_log for coverage and freshness only
  - personal_evidence only for Rahul assessments
reasoning_contract:
  question: When I know what a segment must contribute and what leaving costs, I want to state its anxiety
    about the new solution, so I can see what could stop it from buying.
  method:
  - For candidate segment [item], inspect evidence about uncertainty associated with adopting the new
    solution.
  - Separate effort or contractual facts from the buyer feelings inferred from them.
  - A required integration may create effort without proving anxiety; quote concerns where available.
  - Return supported concern or labelled hypothesis with premises; no generic privacy or price fears inserted.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- For candidate segment [item], inspect evidence about uncertainty associated with adopting the new solution.
- Separate effort or contractual facts from the buyer feelings inferred from them.
- A required integration may create effort without proving anxiety; quote concerns where available.
- Return supported concern or labelled hypothesis with premises; no generic privacy or price fears inserted.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields: []
self_check:
- Concern is stated or a bounded inference from specific evidence; effort alone does not prove fear.
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
- Confirm the run item and every cited child have matching parent scope keys.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome

No outcome yet.
