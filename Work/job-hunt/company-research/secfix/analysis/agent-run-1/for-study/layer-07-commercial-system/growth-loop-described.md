# growth-loop-described

Layer 7: Commercial system. Shape: labelled_list. Status: not reached.

## What the job asks

When I look at how customers arrive and expand, I want to describe any loop where one customer's use brings the next customer, so I can see whether distribution repeats without new spend.

Success rule:

- loop named with its input, action and output, or the words none found with what was searched

Reads: expansion-step-described, channels-listed

## The fixed prompt (what the worker was told)

```yaml
role: You describe any loop where one customer brings the next.
definitions: []
input_contract:
  required_outcomes:
  - expansion-step-described
  - channels-listed
  selection: Same company, business model and study version. Load every relevant repeated item for each
    named dependency, retaining parent keys; never select one arbitrary child.
  additional_sources:
  - research_log for coverage and freshness only
  - personal_evidence only for Rahul assessments
reasoning_contract:
  question: When I look at how customers arrive and expand, I want to describe any loop where one customer's
    use brings the next customer, so I can see whether distribution repeats without new spend.
  method:
  - Inspect documented customer actions that produce an output reaching prospective new buyers.
  - Name input, customer action, exposure output and evidenced route from exposure back into new participation.
  - A referral feature or public sharing surface alone is a proposed mechanism, not proof of a working
    growth loop.
  - Return documented loops or bounded hypotheses, with unknown conversion and no inferred growth impact.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- Inspect documented customer actions that produce an output reaching prospective new buyers.
- Name input, customer action, exposure output and evidenced route from exposure back into new participation.
- A referral feature or public sharing surface alone is a proposed mechanism, not proof of a working growth
  loop.
- Return documented loops or bounded hypotheses, with unknown conversion and no inferred growth impact.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields:
- input
- action
- output
self_check:
- loop named with its input, action and output, or the words none found with what was searched
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome

No outcome yet.
