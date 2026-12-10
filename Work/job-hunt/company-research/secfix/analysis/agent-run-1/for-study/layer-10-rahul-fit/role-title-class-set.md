# role-title-class-set

Layer 10: Rahul fit. Shape: one_choice. Status: registered, not run.

## What the job asks

When I read a role's responsibilities, tools and title, I want to place it in one title class, so I can apply the title rules of my job hunt.

Success rule:

- one class judged by responsibilities, tools and stack, not title alone

Reads: open-roles-listed, role-responsibilities-extracted, role-stack-and-tools-listed

## The fixed prompt (what the worker was told)

```yaml
role: You place one role in one title class by what it does.
definitions: []
input_contract:
  required_outcomes:
  - open-roles-listed
  - role-responsibilities-extracted
  - role-stack-and-tools-listed
  selection: Same company, business model and study version. Bind [item] with its parent keys; same-scope
    parents and matching child records only. Pair runs load both candidates.
  additional_sources:
  - research_log for coverage and freshness only
  - personal_evidence only for Rahul assessments
reasoning_contract:
  question: When I read a role's responsibilities, tools and title, I want to place it in one title class,
    so I can apply the title rules of my job hunt.
  method:
  - For role [item], compare exact responsibilities and tools with current role scope in job-hunt rules.
  - Classify substantive work, preserving original title separately; intern and systems titles may be
    in scope.
  - Other role that fits requires a stated responsibility-based reason. Ambiguous duties yield not enough
    evidence.
  - Neither company attractiveness nor incidental tool mentions can establish role fit.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- For role [item], compare exact responsibilities and tools with current role scope in job-hunt rules.
- Classify substantive work, preserving original title separately; intern and systems titles may be in
  scope.
- Other role that fits requires a stated responsibility-based reason. Ambiguous duties yield not enough
  evidence.
- Neither company attractiveness nor incidental tool mentions can establish role fit.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields:
- setting_evidence
self_check:
- one class judged by responsibilities, tools and stack, not title alone
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
- Confirm the run item and every cited child have matching parent scope keys.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome

No outcome yet. Runs registered: role-ashby-posting-59670476
