# build-data-needed-listed

Layer 9: Problems. Shape: labelled_list. Status: not reached.

## What the job asks

When I know the decision a build informs, I want to list the data it needs and where each item comes from, so I can see what must exist before it can run.

Success rule:

- each data item names its source and whether it is public

Reads: build-intervention-proposed, build-decision-named

## The fixed prompt (what the worker was told)

```yaml
role: You list the data one build needs.
definitions: []
input_contract:
  required_outcomes:
  - build-intervention-proposed
  - build-decision-named
  selection: Same company, business model and study version. Bind [item] with its parent keys; same-scope
    parents and matching child records only. Pair runs load both candidates.
  additional_sources:
  - research_log for coverage and freshness only
  - personal_evidence only for Rahul assessments
reasoning_contract:
  question: When I know the decision a build informs, I want to list the data it needs and where each
    item comes from, so I can see what must exist before it can run.
  method:
  - For build [item], derive each input field and event from its proposed transformation and decision.
  - Name source owner, required granularity, update interval, entity keys and whether an authorized source
    actually exists.
  - Distinguish public observation, permitted company data, proxy and synthetic design input.
  - Unknown access stays unknown; minimal technical data requirements do not prove company willingness
    to share.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- For build [item], derive each input field and event from its proposed transformation and decision.
- Name source owner, required granularity, update interval, entity keys and whether an authorized source
  actually exists.
- Distinguish public observation, permitted company data, proxy and synthetic design input.
- Unknown access stays unknown; minimal technical data requirements do not prove company willingness to
  share.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields:
- source
- public
self_check:
- each data item names its source and whether it is public
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
- Confirm the run item and every cited child have matching parent scope keys.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome

No outcome yet.
