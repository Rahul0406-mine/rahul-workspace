# application-instructions-checked

Layer 10: Rahul fit. Shape: labelled_list. Status: registered, not run.

## What the job asks

When the application route lists instructions, I want to record which required materials are available, so I can distinguish a viable opportunity from permission to submit.

Success rule:

- Every submission requirement has actual readiness and current execution-limit status; nothing is sent.

Reads: application-route-recorded

## The fixed prompt (what the worker was told)

```yaml
role: You record which required application materials are available. Availability is not permission to
  submit.
definitions: []
input_contract:
  required_outcomes:
  - application-route-recorded
  selection: Same company, business model and study version. Bind [item] with its parent keys; same-scope
    parents and matching child records only. Pair runs load both candidates.
  additional_sources:
  - research_log for coverage and freshness only
  - personal_evidence only for Rahul assessments
reasoning_contract:
  question: When the application route lists instructions, I want to record which required materials are
    available, so I can distinguish a viable opportunity from permission to submit.
  method:
  - For role [item], compare required application materials and contact restrictions with actually available
    artifacts and current execution limits.
  - Record each instruction ready, missing, unclear or blocked with source and artifact evidence.
  - Read current application deferral and demonstration constraints; no permission is inferred from a
    technically complete package.
  - Return readiness record only; never submit, contact or fabricate a requested qualification.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- For role [item], compare required application materials and contact restrictions with actually available
  artifacts and current execution limits.
- Record each instruction ready, missing, unclear or blocked with source and artifact evidence.
- Read current application deferral and demonstration constraints; no permission is inferred from a technically
  complete package.
- Return readiness record only; never submit, contact or fabricate a requested qualification.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields:
- instruction
- readiness
- available_artifact
- execution_limits
self_check:
- Every submission requirement has actual readiness and current execution-limit status; nothing is sent.
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
- Confirm the run item and every cited child have matching parent scope keys.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome

No outcome yet. Runs registered: role-ashby-posting-59670476
