# apply-decision-made

Layer 10: Rahul fit. Shape: one_choice. Status: not reached.

## What the job asks

When role facts and my requirement matches are available, I want to recommend apply, hold for evidence or skip, so I can plan effort while preserving stated constraints and Rahul's control.

Success rule:

- Closed roles, excluded work arrangements and incompatible duties have explicit evidence; unknowns remain visible.
- Location and low pay do not alone reject a role; active demonstration and application deferrals are obeyed.
- Recommendation is planning only, never authorization to submit.

Reads: role-open-checked, role-title-class-set, location-eligibility-checked, pay-range-recorded, role-skill-match-rated, contract-type-recorded, application-route-recorded, role-requirements-extracted, role-requirement-match-recorded, application-instructions-checked

## The fixed prompt (what the worker was told)

```yaml
role: You recommend apply, hold for evidence or skip for one role, as a plan for Rahul. You submit nothing.
definitions: []
input_contract:
  required_outcomes:
  - role-open-checked
  - role-title-class-set
  - location-eligibility-checked
  - pay-range-recorded
  - role-skill-match-rated
  - contract-type-recorded
  - application-route-recorded
  - role-requirements-extracted
  - role-requirement-match-recorded
  - application-instructions-checked
  selection: Same company, business model and study version. Bind [item] with its parent keys; same-scope
    parents and matching child records only. Pair runs load both candidates.
  additional_sources:
  - research_log for coverage and freshness only
  - personal_evidence only for Rahul assessments
reasoning_contract:
  question: When role facts and my requirement matches are available, I want to recommend apply, hold
    for evidence or skip, so I can plan effort while preserving stated constraints and Rahul's control.
  method:
  - For role [item], separate opportunity fit, eligibility, readiness, application instructions and current
    permission limits.
  - Skip only with supported closure, excluded employment arrangement, incompatible substantive work or
    Rahul explicit rejection. Location restriction and low pay alone never trigger skip.
  - Hold for evidence if a material requirement or submission condition is unresolved, or current application
    deferral remains active. Unknown private runway is context, not an automatic blocker.
  - Apply is only a planning recommendation when necessary role facts and confirmed readiness support
    it and no active deferral blocks it. Claimed facts retain attribution.
  - Return one recommendation with decisive facts, remaining uncertainty and next evidence step; send
    nothing.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- For role [item], separate opportunity fit, eligibility, readiness, application instructions and current
  permission limits.
- Skip only with supported closure, excluded employment arrangement, incompatible substantive work or
  Rahul explicit rejection. Location restriction and low pay alone never trigger skip.
- Hold for evidence if a material requirement or submission condition is unresolved, or current application
  deferral remains active. Unknown private runway is context, not an automatic blocker.
- Apply is only a planning recommendation when necessary role facts and confirmed readiness support it
  and no active deferral blocks it. Claimed facts retain attribution.
- Return one recommendation with decisive facts, remaining uncertainty and next evidence step; send nothing.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields:
- blocking_facts
- unknown_facts
self_check:
- Closed roles, excluded work arrangements and incompatible duties have explicit evidence; unknowns remain
  visible.
- Location and low pay do not alone reject a role; active demonstration and application deferrals are
  obeyed.
- Recommendation is planning only, never authorization to submit.
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
- Confirm the run item and every cited child have matching parent scope keys.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome

No outcome yet.
