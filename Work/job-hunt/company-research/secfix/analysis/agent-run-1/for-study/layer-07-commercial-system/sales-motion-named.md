# sales-motion-named

Layer 7: Commercial system. Shape: one_choice. Status: not reached.

## What the job asks

When I know how buyers reach first value and how leads are qualified, I want to name the go to market motion for each segment, so I can know whether customers buy alone, through sales or through partners.

Success rule:

- one motion per segment backed by what a buyer can do without talking to anyone

Reads: first-value-step-described, qualification-step-described, final-segments-decided

## The fixed prompt (what the worker was told)

```yaml
role: You name the go to market motion of one segment.
definitions:
- jobs_to_be_done_as_taught_in_the_video
input_contract:
  required_outcomes:
  - first-value-step-described
  - qualification-step-described
  - final-segments-decided
  selection: Same company, business model and study version. Bind [item] with its parent keys; same-scope
    parents and matching child records only. Pair runs load both candidates.
  additional_sources:
  - research_log for coverage and freshness only
  - personal_evidence only for Rahul assessments
reasoning_contract:
  question: When I know how buyers reach first value and how leads are qualified, I want to name the go
    to market motion for each segment, so I can know whether customers buy alone, through sales or through
    partners.
  method:
  - For final segment [item], trace who drives discovery, evaluation, purchase and activation in evidenced
    paths.
  - Self serve means buyer can obtain value and purchase without required seller intervention; sales led
    means seller interaction drives a material conversion step; partner led requires evidenced intermediary
    role; community led requires evidenced community-driven demand.
  - Choose mixed only with two supported motions in the same scoped segment or context; mere channel presence
    does not establish a motion.
  - Return not enough evidence if material steps are unknown; preserve claimed versus inspected path evidence.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- For final segment [item], trace who drives discovery, evaluation, purchase and activation in evidenced
  paths.
- Self serve means buyer can obtain value and purchase without required seller intervention; sales led
  means seller interaction drives a material conversion step; partner led requires evidenced intermediary
  role; community led requires evidenced community-driven demand.
- Choose mixed only with two supported motions in the same scoped segment or context; mere channel presence
  does not establish a motion.
- Return not enough evidence if material steps are unknown; preserve claimed versus inspected path evidence.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields:
- buyer_can_do_alone
self_check:
- one motion per segment backed by what a buyer can do without talking to anyone
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
- Confirm the run item and every cited child have matching parent scope keys.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome

No outcome yet.
