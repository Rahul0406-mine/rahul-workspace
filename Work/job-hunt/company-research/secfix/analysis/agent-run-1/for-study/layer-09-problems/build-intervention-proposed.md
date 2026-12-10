# build-intervention-proposed

Layer 9: Problems. Shape: labelled_list. Status: not reached.

## What the job asks

When a problem merits investigation and its decision is named, I want to propose one company-specific intervention, so I can define what a hypothetical build would change.

Success rule:

- One hypothetical intervention has stable build key and problem parent, input, transformation, output, user and changed action.
- Company specificity and assumptions are explicit; execution remains unauthorized.

Reads: build-worth-doing-judged, build-decision-named, problems-merged

## The fixed prompt (what the worker was told)

```yaml
role: You propose one company-specific intervention for a problem that merits investigation.
definitions: []
input_contract:
  required_outcomes:
  - build-worth-doing-judged
  - build-decision-named
  - problems-merged
  selection: Same company, business model and study version. Bind [item] with its parent keys; same-scope
    parents and matching child records only. Pair runs load both candidates.
  additional_sources:
  - research_log for coverage and freshness only
  - personal_evidence only for Rahul assessments
reasoning_contract:
  question: When a problem merits investigation and its decision is named, I want to propose one company-specific
    intervention, so I can define what a hypothetical build would change.
  method:
  - For problem [item], use the named decision or action and supported mechanism to propose one intervention.
  - Describe trigger or input, transformation, output, responsible user and changed action; tie each design
    choice to this company evidence or an explicit assumption.
  - Assign one stable build item key linked to its problem. Scope may be ambitious; difficulty never shrinks
    the business need.
  - Label hypothetical proposal and explain why substituting another company name would break meaningful
    design details. No internal access or impact is claimed.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- For problem [item], use the named decision or action and supported mechanism to propose one intervention.
- Describe trigger or input, transformation, output, responsible user and changed action; tie each design
  choice to this company evidence or an explicit assumption.
- Assign one stable build item key linked to its problem. Scope may be ambitious; difficulty never shrinks
  the business need.
- Label hypothetical proposal and explain why substituting another company name would break meaningful
  design details. No internal access or impact is claimed.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields:
- build_item_key
- problem_item_key
- trigger
- transformation
- user
- changed_action
- company_specificity
- assumptions
self_check:
- One hypothetical intervention has stable build key and problem parent, input, transformation, output,
  user and changed action.
- Company specificity and assumptions are explicit; execution remains unauthorized.
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
- Confirm the run item and every cited child have matching parent scope keys.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome

No outcome yet.
