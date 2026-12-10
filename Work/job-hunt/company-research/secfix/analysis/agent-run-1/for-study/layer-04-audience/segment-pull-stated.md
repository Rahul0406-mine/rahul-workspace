# segment-pull-stated

Layer 4: Audience. Shape: labelled_list. Status: not reached.

## What the job asks

When I know a segment's success criteria and the company's promises, I want to state the pull of the new solution, so I can see what the product offers that the habit does not.

Success rule:

- Buyer attraction, vendor promise and observed choice are kept separate.

Reads: segment-success-criteria, value-propositions-listed

## The fixed prompt (what the worker was told)

```yaml
role: You state the pull of the new solution for one candidate segment. It is an inference.
definitions:
- four_forces_of_progress
input_contract:
  required_outcomes:
  - segment-success-criteria
  - value-propositions-listed
  selection: Same company, business model and study version. Bind [item] with its parent keys; same-scope
    parents and matching child records only. Pair runs load both candidates.
  additional_sources:
  - research_log for coverage and freshness only
  - personal_evidence only for Rahul assessments
reasoning_contract:
  question: When I know a segment's success criteria and the company's promises, I want to state the pull
    of the new solution, so I can see what the product offers that the habit does not.
  method:
  - For candidate segment [item], compare desired progress and criteria with the appeal of the proposed
    new solution.
  - Distinguish company promise from buyer-expressed attraction and actual choice.
  - Explain the specific criterion the promise might satisfy; do not equate feature presence with motivation.
  - Return bounded pull hypothesis and missing customer evidence.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- For candidate segment [item], compare desired progress and criteria with the appeal of the proposed
  new solution.
- Distinguish company promise from buyer-expressed attraction and actual choice.
- Explain the specific criterion the promise might satisfy; do not equate feature presence with motivation.
- Return bounded pull hypothesis and missing customer evidence.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields: []
self_check:
- Buyer attraction, vendor promise and observed choice are kept separate.
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
- Confirm the run item and every cited child have matching parent scope keys.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome

No outcome yet.
