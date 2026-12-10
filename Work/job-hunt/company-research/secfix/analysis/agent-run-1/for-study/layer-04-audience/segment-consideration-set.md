# segment-consideration-set

Layer 4: Audience. Shape: labelled_list. Status: not reached.

## What the job asks

When the trigger fires for a segment, I want to list the ways it already knows to get the job done, including doing nothing and doing it by hand, so I can know the real competitors.

Success rule:

- Actual considered alternatives and analyst-proposed options are separated; no tool or non-tool category is filled without evidence.

Reads: segment-trigger-named, segment-context-described

## The fixed prompt (what the worker was told)

```yaml
role: You list every way the segment already gets the job done, including doing nothing.
definitions:
- jobs_to_be_done_as_taught_in_the_video
- ajtbd_public_canon
input_contract:
  required_outcomes:
  - segment-trigger-named
  - segment-context-described
  selection: Same company, business model and study version. Bind [item] with its parent keys; same-scope
    parents and matching child records only. Pair runs load both candidates.
  additional_sources:
  - research_log for coverage and freshness only
  - personal_evidence only for Rahul assessments
reasoning_contract:
  question: When the trigger fires for a segment, I want to list the ways it already knows to get the
    job done, including doing nothing and doing it by hand, so I can know the real competitors.
  method:
  - For candidate segment [item], inventory alternatives the buyer demonstrably knew or used at the relevant
    moment.
  - Separate actual consideration from analyst-suggested substitutes; the latter remain labelled hypotheses.
  - Check vendors, services, internal work, manual methods and postponement without requiring evidence-free
    examples in each category.
  - State job served, source and time context per alternative; doing nothing is a candidate only when
    meaningful for that situation.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- For candidate segment [item], inventory alternatives the buyer demonstrably knew or used at the relevant
  moment.
- Separate actual consideration from analyst-suggested substitutes; the latter remain labelled hypotheses.
- Check vendors, services, internal work, manual methods and postponement without requiring evidence-free
  examples in each category.
- State job served, source and time context per alternative; doing nothing is a candidate only when meaningful
  for that situation.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields:
- offered_by
self_check:
- Actual considered alternatives and analyst-proposed options are separated; no tool or non-tool category
  is filled without evidence.
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
- Confirm the run item and every cited child have matching parent scope keys.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome

No outcome yet.
