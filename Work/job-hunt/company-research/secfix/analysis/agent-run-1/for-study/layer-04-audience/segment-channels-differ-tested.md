# segment-channels-differ-tested

Layer 4: Audience. Shape: yes_no_unknown. Status: not reached.

## What the job asks

When I compare two segments, I want to test whether they are reached through different channels, so I can split segments that need different ways in.

Success rule:

- yes, no or unknown per pair with claim numbers

Reads: channels-listed, segment-trigger-named, channel-phases-covered

## The fixed prompt (what the worker was told)

```yaml
role: You test one pair of segments for different channels.
definitions:
- business_model_canvas.blocks
input_contract:
  required_outcomes:
  - channels-listed
  - segment-trigger-named
  - channel-phases-covered
  selection: Same company, business model and study version. Bind [item] with its parent keys; same-scope
    parents and matching child records only. Pair runs load both candidates.
  additional_sources:
  - research_log for coverage and freshness only
  - personal_evidence only for Rahul assessments
reasoning_contract:
  question: When I compare two segments, I want to test whether they are reached through different channels,
    so I can split segments that need different ways in.
  method:
  - For candidate pair [item], compare evidenced routes used or needed to reach and serve each group.
  - Different channels need not be mutually exclusive; identify a material required channel difference
    with source support.
  - Merely observing different social pages does not establish a segment boundary.
  - Return yes, no or unknown with evidence for both groups and channel phase scope.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- For candidate pair [item], compare evidenced routes used or needed to reach and serve each group.
- Different channels need not be mutually exclusive; identify a material required channel difference with
  source support.
- Merely observing different social pages does not establish a segment boundary.
- Return yes, no or unknown with evidence for both groups and channel phase scope.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields:
- pair
self_check:
- yes, no or unknown per pair with claim numbers
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
- Confirm the run item and every cited child have matching parent scope keys.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome

No outcome yet.
