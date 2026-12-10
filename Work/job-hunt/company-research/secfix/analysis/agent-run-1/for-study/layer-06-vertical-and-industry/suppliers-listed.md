# suppliers-listed

Layer 6: Vertical and industry. Shape: labelled_list. Status: not reached.

## What the job asks

When I know the category and the partners, I want to list the suppliers the whole category depends on, so I can see who holds power over its inputs.

Success rule:

- Supplier groups and company vendors are distinguished; concentration requires actual market evidence.

Reads: category-named, key-partners-listed

## The fixed prompt (what the worker was told)

```yaml
role: You list the suppliers of the whole category.
definitions:
- five_forces
input_contract:
  required_outcomes:
  - category-named
  - key-partners-listed
  selection: Same company, business model and study version. Load every relevant repeated item for each
    named dependency, retaining parent keys; never select one arbitrary child.
  additional_sources:
  - research_log for coverage and freshness only
  - personal_evidence only for Rahul assessments
reasoning_contract:
  question: When I know the category and the partners, I want to list the suppliers the whole category
    depends on, so I can see who holds power over its inputs.
  method:
  - Inventory relevant supplier groups and named suppliers supplying essential category inputs.
  - Distinguish company vendor list from industry-wide supply structure.
  - Record concentration, switching options and criticality only where supported; do not count one visible
    supplier as a monopoly.
  - Return scoped supplier evidence and unknown coverage.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- Inventory relevant supplier groups and named suppliers supplying essential category inputs.
- Distinguish company vendor list from industry-wide supply structure.
- Record concentration, switching options and criticality only where supported; do not count one visible
  supplier as a monopoly.
- Return scoped supplier evidence and unknown coverage.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields:
- supplies
- concentrated
self_check:
- Supplier groups and company vendors are distinguished; concentration requires actual market evidence.
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome

No outcome yet.
