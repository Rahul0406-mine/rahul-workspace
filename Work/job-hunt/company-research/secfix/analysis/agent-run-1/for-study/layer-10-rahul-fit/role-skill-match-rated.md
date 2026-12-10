# role-skill-match-rated

Layer 10: Rahul fit. Shape: rating. Status: closed, empty domain.

## What the job asks

When I hold one responsibility next to my proof of work and skills, I want to rate how ready I am for it, so I can see where I am ready and where I must learn.

Success rule:

- Rating cites confirmed personal evidence with explicit ability anchors; no evidence is unknown rather than automatic low.

Reads: role-responsibilities-extracted, role-stack-and-tools-listed

## The fixed prompt (what the worker was told)

```yaml
role: You rate Rahul's readiness for one responsibility. You use the stated proof of work and skills only.
definitions: []
input_contract:
  required_outcomes:
  - role-responsibilities-extracted
  - role-stack-and-tools-listed
  selection: Same company, business model and study version. Bind [item] with its parent keys; same-scope
    parents and matching child records only. Pair runs load both candidates.
  additional_sources:
  - research_log for coverage and freshness only
  - personal_evidence only for Rahul assessments
reasoning_contract:
  question: When I hold one responsibility next to my proof of work and skills, I want to rate how ready
    I am for it, so I can see where I am ready and where I must learn.
  method:
  - For responsibility [item], assess confirmed ability to perform its actual task and tools.
  - 'Workspace anchors: high means independently demonstrated comparable work Rahul can explain and modify;
    medium means partial comparable evidence with a named gap; low means an evidenced substantial skill
    gap.'
  - Missing evidence is not enough evidence, not automatically low. Assistant-written artifact alone proves
    neither ability nor inability.
  - Cite actual personal evidence, role parent and remaining test; rating does not lower company problem
    priority.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- For responsibility [item], assess confirmed ability to perform its actual task and tools.
- 'Workspace anchors: high means independently demonstrated comparable work Rahul can explain and modify;
  medium means partial comparable evidence with a named gap; low means an evidenced substantial skill
  gap.'
- Missing evidence is not enough evidence, not automatically low. Assistant-written artifact alone proves
  neither ability nor inability.
- Cite actual personal evidence, role parent and remaining test; rating does not lower company problem
  priority.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields:
- proof_cited
self_check:
- Rating cites confirmed personal evidence with explicit ability anchors; no evidence is unknown rather
  than automatic low.
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
- Confirm the run item and every cited child have matching parent scope keys.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome

No outcome yet.
