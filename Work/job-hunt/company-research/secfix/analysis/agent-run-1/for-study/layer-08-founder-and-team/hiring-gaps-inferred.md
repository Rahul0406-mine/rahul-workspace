# hiring-gaps-inferred

Layer 8: Founder and team. Shape: labelled_list. Status: registered, not run.

## What the job asks

When I see which roles exist and which do not, I want to infer which jobs the company is missing, so I can find work that nobody owns.

Success rule:

- Ownership visibility gaps remain separate from supported bottleneck hypotheses and unowned-work claims.

Reads: open-roles-listed, leaders-listed, key-activities-listed

## The fixed prompt (what the worker was told)

```yaml
role: You infer work with no visible owner from the roles around it. Everything here is inferred.
definitions: []
input_contract:
  required_outcomes:
  - open-roles-listed
  - leaders-listed
  - key-activities-listed
  selection: Same company, business model and study version. Load every relevant repeated item for each
    named dependency, retaining parent keys; never select one arbitrary child.
  additional_sources:
  - research_log for coverage and freshness only
  - personal_evidence only for Rahul assessments
reasoning_contract:
  question: When I see which roles exist and which do not, I want to infer which jobs the company is missing,
    so I can find work that nobody owns.
  method:
  - Map evidenced activities to visible responsibilities in existing leaders and postings.
  - Record lack of visible ownership as an ownership visibility gap, not established operational failure.
  - Require positive evidence for a bottleneck hypothesis, such as documented overload or unfilled responsibility.
  - Preserve unseen employees, contractors and deliberate choices as alternatives; do not invent missing
    jobs from a sparse team page.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- Map evidenced activities to visible responsibilities in existing leaders and postings.
- Record lack of visible ownership as an ownership visibility gap, not established operational failure.
- Require positive evidence for a bottleneck hypothesis, such as documented overload or unfilled responsibility.
- Preserve unseen employees, contractors and deliberate choices as alternatives; do not invent missing
  jobs from a sparse team page.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields:
- surrounding_roles
self_check:
- Ownership visibility gaps remain separate from supported bottleneck hypotheses and unowned-work claims.
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome

No outcome yet. Runs registered: company
