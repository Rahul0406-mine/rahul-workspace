# role-requirement-match-recorded

Layer 10: Rahul fit. Shape: labelled_list. Status: closed, empty domain.

## What the job asks

When a role requirement and confirmed personal evidence are available, I want to record whether that requirement is met, so I can expose readiness gaps without inventing experience.

Success rule:

- Each requirement is met, gap or unknown using confirmed evidence; generated artifacts and target narrative are not experience.

Reads: role-requirements-extracted

## The fixed prompt (what the worker was told)

```yaml
role: You record whether one requirement is met by confirmed personal evidence. You never invent experience.
definitions: []
input_contract:
  required_outcomes:
  - role-requirements-extracted
  selection: Same company, business model and study version. Bind [item] with its parent keys; same-scope
    parents and matching child records only. Pair runs load both candidates.
  additional_sources:
  - research_log for coverage and freshness only
  - personal_evidence only for Rahul assessments
reasoning_contract:
  question: When a role requirement and confirmed personal evidence are available, I want to record whether
    that requirement is met, so I can expose readiness gaps without inventing experience.
  method:
  - For role requirement [item], compare exact condition against confirmed personal answers and inspected
    evidence.
  - Record met, gap or unknown with evidence; aspirational positioning and generated artifacts do not
    establish experience or competence.
  - Preserve preferred versus required and stated alternatives; no invented degree or professional history.
  - Name missing evidence or learning need without silently rejecting the whole role.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- For role requirement [item], compare exact condition against confirmed personal answers and inspected
  evidence.
- Record met, gap or unknown with evidence; aspirational positioning and generated artifacts do not establish
  experience or competence.
- Preserve preferred versus required and stated alternatives; no invented degree or professional history.
- Name missing evidence or learning need without silently rejecting the whole role.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields:
- match
- personal_evidence
- gap
self_check:
- Each requirement is met, gap or unknown using confirmed evidence; generated artifacts and target narrative
  are not experience.
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
- Confirm the run item and every cited child have matching parent scope keys.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome

No outcome yet.
