# segment-switching-balance-judged

Layer 4: Audience. Shape: one_choice. Status: not reached.

## What the job asks

When I hold the four forces of a segment, I want to judge whether push plus pull outweighs anxiety plus habit, so I can know whether the segment will switch.

Success rule:

- one choice with the four forces named

Reads: segment-push-stated, segment-pull-stated, segment-anxiety-stated, segment-habit-stated

## The fixed prompt (what the worker was told)

```yaml
role: You judge the balance of the four forces for one candidate segment. It is an inference, not a measured
  switching rate.
definitions:
- four_forces_of_progress
input_contract:
  required_outcomes:
  - segment-push-stated
  - segment-pull-stated
  - segment-anxiety-stated
  - segment-habit-stated
  selection: Same company, business model and study version. Bind [item] with its parent keys; same-scope
    parents and matching child records only. Pair runs load both candidates.
  additional_sources:
  - research_log for coverage and freshness only
  - personal_evidence only for Rahul assessments
reasoning_contract:
  question: When I hold the four forces of a segment, I want to judge whether push plus pull outweighs
    anxiety plus habit, so I can know whether the segment will switch.
  method:
  - For candidate segment [item], compare the evidenced push, pull, anxiety and habit accounts in the
    same situation.
  - Do not add qualitative labels as numbers or claim the model predicts a purchase.
  - Use switches easily only with observed low-friction switching evidence, switches with effort with
    documented required effort, and unlikely to switch with specific supported obstacles; otherwise not
    enough evidence.
  - State strongest conflicting signal and distinguish an outsider hypothesis from a measured conversion
    likelihood.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- For candidate segment [item], compare the evidenced push, pull, anxiety and habit accounts in the same
  situation.
- Do not add qualitative labels as numbers or claim the model predicts a purchase.
- Use switches easily only with observed low-friction switching evidence, switches with effort with documented
  required effort, and unlikely to switch with specific supported obstacles; otherwise not enough evidence.
- State strongest conflicting signal and distinguish an outsider hypothesis from a measured conversion
  likelihood.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields: []
self_check:
- one choice with the four forces named
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
- Confirm the run item and every cited child have matching parent scope keys.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome

No outcome yet.
