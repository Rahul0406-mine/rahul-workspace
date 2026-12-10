# payment-step-described

Layer 7: Commercial system. Shape: labelled_list. Status: not reached.

## What the job asks

When a buyer says yes, I want to describe how it pays, so I can see the friction between yes and money.

Success rule:

- same step record fields
- payment method, billing unit and contract form stated or unknown

Reads: approval-step-described, pricing-mechanism-named, final-segments-decided

## The fixed prompt (what the worker was told)

```yaml
role: You describe how the buyer pays.
definitions:
- jobs_to_be_done_as_taught_in_the_video
input_contract:
  required_outcomes:
  - approval-step-described
  - pricing-mechanism-named
  - final-segments-decided
  selection: Same company, business model and study version. Bind [item] with its parent keys; same-scope
    parents and matching child records only. Pair runs load both candidates.
  additional_sources:
  - research_log for coverage and freshness only
  - personal_evidence only for Rahul assessments
reasoning_contract:
  question: When a buyer says yes, I want to describe how it pays, so I can see the friction between yes
    and money.
  method:
  - For final segment [item], select only records belonging to its mapped candidate contexts and relevant
    commercial path.
  - Describe how commercial commitment and payment occur; inspect billing unit, contract terms, timing
    and payment method; listed price does not prove actual collection.
  - 'Produce one structured step record: actor, input, action, owner, rule, tool and output, with source
    and evidence type per field. Use unknown for undisclosed fields.'
  - Preserve optional paths, predecessor conditions and actual timing. The nine labels are a reading scaffold,
    not proof of a single chronology or private workflow.
  - Do not add a separate performance judgment or assume ownership from an unrelated team posting.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- For final segment [item], select only records belonging to its mapped candidate contexts and relevant
  commercial path.
- Describe how commercial commitment and payment occur; inspect billing unit, contract terms, timing and
  payment method; listed price does not prove actual collection.
- 'Produce one structured step record: actor, input, action, owner, rule, tool and output, with source
  and evidence type per field. Use unknown for undisclosed fields.'
- Preserve optional paths, predecessor conditions and actual timing. The nine labels are a reading scaffold,
  not proof of a single chronology or private workflow.
- Do not add a separate performance judgment or assume ownership from an unrelated team posting.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields:
- actor
- input
- action
- owner
- rule
- tool
- output
- field_status_per_field
self_check:
- same step record fields
- payment method, billing unit and contract form stated or unknown
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
- Confirm the run item and every cited child have matching parent scope keys.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome

No outcome yet.
