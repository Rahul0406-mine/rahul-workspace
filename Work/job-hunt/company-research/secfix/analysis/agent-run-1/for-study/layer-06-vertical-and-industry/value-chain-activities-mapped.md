# value-chain-activities-mapped

Layer 6: Vertical and industry. Shape: labelled_list. Status: registered, not run.

## What the job asks

When I know the key activities and partners, I want to map which value chain activities the company does itself and which it buys, so I can see where it sits in the chain and who captures the rest of the margin.

Success rule:

- All nine activities have own, bought, mixed or not visible status; software adaptation is labelled workspace interpretation.

Reads: key-activities-listed, key-partners-listed

## The fixed prompt (what the worker was told)

```yaml
role: You map the nine value chain activities to own, bought or not visible.
definitions:
- value_chain
input_contract:
  required_outcomes:
  - key-activities-listed
  - key-partners-listed
  selection: Same company, business model and study version. Load every relevant repeated item for each
    named dependency, retaining parent keys; never select one arbitrary child.
  additional_sources:
  - research_log for coverage and freshness only
  - personal_evidence only for Rahul assessments
reasoning_contract:
  question: When I know the key activities and partners, I want to map which value chain activities the
    company does itself and which it buys, so I can see where it sits in the chain and who captures the
    rest of the margin.
  method:
  - Take the five primary and four support activity names from the definitions sheet.
  - For each, map the actual relevant software or service activity, explicitly identifying this adaptation
    as a workspace interpretation.
  - Record own, bought, mixed or not visible only from activity and supplier evidence; retain source provenance.
  - Return all nine activity rows and documented linkages, without assuming an undisclosed activity is
    missing or inefficient.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- Take the five primary and four support activity names from the definitions sheet.
- For each, map the actual relevant software or service activity, explicitly identifying this adaptation
  as a workspace interpretation.
- Record own, bought, mixed or not visible only from activity and supplier evidence; retain source provenance.
- Return all nine activity rows and documented linkages, without assuming an undisclosed activity is missing
  or inefficient.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields:
- activity
self_check:
- All nine activities have own, bought, mixed or not visible status; software adaptation is labelled workspace
  interpretation.
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome

No outcome yet. Runs registered: company
