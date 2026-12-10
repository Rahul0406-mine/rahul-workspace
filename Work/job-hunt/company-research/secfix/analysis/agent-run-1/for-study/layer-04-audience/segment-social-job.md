# segment-social-job

Layer 4: Audience. Shape: labelled_list. Status: registered, not run.

## What the job asks

When a segment buys and uses the product, I want to state how it wants to be seen by others, so I can see status or trust reasons beside the functional job.

Success rule:

- one statement or the words none found
- tagged inferred unless quoted

Reads: segment-business-job

## The fixed prompt (what the worker was told)

```yaml
role: You state how one segment wants to be seen.
definitions:
- jobs_to_be_done_as_taught_in_the_video
input_contract:
  required_outcomes:
  - segment-business-job
  selection: Same company, business model and study version. Bind [item] with its parent keys; same-scope
    parents and matching child records only. Pair runs load both candidates.
  additional_sources:
  - research_log for coverage and freshness only
  - personal_evidence only for Rahul assessments
reasoning_contract:
  question: When a segment buys and uses the product, I want to state how it wants to be seen by others,
    so I can see status or trust reasons beside the functional job.
  method:
  - For candidate segment [item], inspect evidence about how the relevant buyer wants others to see them.
  - A logo, industry label or company branding does not establish personal social motivation.
  - Quote an actual person where available; otherwise retain a bounded hypothesis with premises or return
    no evidence.
  - Keep social purpose distinct from business output and do not force a separate motivation when evidence
    overlaps.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- For candidate segment [item], inspect evidence about how the relevant buyer wants others to see them.
- A logo, industry label or company branding does not establish personal social motivation.
- Quote an actual person where available; otherwise retain a bounded hypothesis with premises or return
  no evidence.
- Keep social purpose distinct from business output and do not force a separate motivation when evidence
  overlaps.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields: []
self_check:
- one statement or the words none found
- tagged inferred unless quoted
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
- Confirm the run item and every cited child have matching parent scope keys.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome

No outcome yet. Runs registered: label-mid-market, usecase-mid-market-one-control-set, usecase-mid-market-group-programs, usecase-mid-market-recurring-work, usecase-fastgen-enterprise-sales, usecase-detoxi-partnerships, usecase-brand-leadership-questionnaires
