# cost-drivers-listed

Layer 2: Business model. Shape: labelled_list. Status: registered, not run.

## What the job asks

When I know the resources, activities and partners, I want to list the biggest costs of running the model, so I can know where the money goes before any figure exists.

Success rule:

- each cost ties to a key resource, activity or partner
- an unseen cost is tagged not public, not guessed

Reads: key-resources-listed, key-activities-listed, key-partners-listed

## The fixed prompt (what the worker was told)

```yaml
role: You list the biggest costs by following resources, activities and partners.
definitions:
- business_model_canvas.blocks
input_contract:
  required_outcomes:
  - key-resources-listed
  - key-activities-listed
  - key-partners-listed
  selection: Same company, business model and study version. Load every relevant repeated item for each
    named dependency, retaining parent keys; never select one arbitrary child.
  additional_sources:
  - research_log for coverage and freshness only
  - personal_evidence only for Rahul assessments
reasoning_contract:
  question: When I know the resources, activities and partners, I want to list the biggest costs of running
    the model, so I can know where the money goes before any figure exists.
  method:
  - Trace each supported resource, activity and external dependency to a concrete cost driver.
  - Mark disclosed cost facts separately from inferred categories; an inferred cost type is not a disclosed
    amount or biggest expense.
  - Classify fixed, variable or mixed relative to a named volume measure only when supported; otherwise
    unknown.
  - Return the inventory without inventing cost shares, unit economics or a magnitude ranking.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- Trace each supported resource, activity and external dependency to a concrete cost driver.
- Mark disclosed cost facts separately from inferred categories; an inferred cost type is not a disclosed
  amount or biggest expense.
- Classify fixed, variable or mixed relative to a named volume measure only when supported; otherwise
  unknown.
- Return the inventory without inventing cost shares, unit economics or a magnitude ranking.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields:
- tied_to
- fixed_or_variable
self_check:
- each cost ties to a key resource, activity or partner
- an unseen cost is tagged not public, not guessed
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome

No outcome yet. Runs registered: company
