# location-eligibility-checked

Layer 10: Rahul fit. Shape: yes_no_unknown. Status: registered, not run.

## What the job asks

When I know the workplace type and the hiring locations, I want to check whether I can be hired from where I am, so I can stop only on a stated limit and never on a guess.

Success rule:

- yes, no or unknown, with the stated rule and the application form check

Reads: workplace-type-recorded, hiring-locations-recorded

## The fixed prompt (what the worker was told)

```yaml
role: You check whether Rahul can be hired from where he is.
definitions: []
input_contract:
  required_outcomes:
  - workplace-type-recorded
  - hiring-locations-recorded
  selection: Same company, business model and study version. Bind [item] with its parent keys; same-scope
    parents and matching child records only. Pair runs load both candidates.
  additional_sources:
  - research_log for coverage and freshness only
  - personal_evidence only for Rahul assessments
reasoning_contract:
  question: When I know the workplace type and the hiring locations, I want to check whether I can be
    hired from where I am, so I can stop only on a stated limit and never on a guess.
  method:
  - For role [item], compare stated hiring scope with confirmed Rahul location and any stated work-authorization
    or relocation conditions.
  - Yes requires affirmative scope support and no unresolved necessary condition; no records an explicit
    incompatible rule for the current arrangement.
  - Unresolved sponsorship, relocation or exceptions remain unknown. Neither no nor onsite status automatically
    rejects the opportunity.
  - State exact restriction and possible unresolved route without giving legal advice or inventing authorization.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- For role [item], compare stated hiring scope with confirmed Rahul location and any stated work-authorization
  or relocation conditions.
- Yes requires affirmative scope support and no unresolved necessary condition; no records an explicit
  incompatible rule for the current arrangement.
- Unresolved sponsorship, relocation or exceptions remain unknown. Neither no nor onsite status automatically
  rejects the opportunity.
- State exact restriction and possible unresolved route without giving legal advice or inventing authorization.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields:
- stated_rule
self_check:
- yes, no or unknown, with the stated rule and the application form check
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
- Confirm the run item and every cited child have matching parent scope keys.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome

No outcome yet. Runs registered: role-ashby-posting-59670476
