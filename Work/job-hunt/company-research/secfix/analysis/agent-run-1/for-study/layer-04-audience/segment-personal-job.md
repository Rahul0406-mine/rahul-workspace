# segment-personal-job

Layer 4: Audience. Shape: labelled_list. Status: registered, not run.

## What the job asks

When I look at a buyer inside a segment, I want to state their personal job, such as job security, recognition or avoiding blame, so I can see what the person gains or avoids by buying.

Success rule:

- Personal job is supported or explicitly unknown; inferred motives require premises and human evidence type.

Reads: buyer-roles-listed, segment-business-job

## The fixed prompt (what the worker was told)

```yaml
role: You state the personal job of one buyer role inside one segment.
definitions:
- jobs_to_be_done_as_taught_in_the_video
input_contract:
  required_outcomes:
  - buyer-roles-listed
  - segment-business-job
  selection: Same company, business model and study version. Bind [item] with its parent keys; same-scope
    parents and matching child records only. Pair runs load both candidates.
  additional_sources:
  - research_log for coverage and freshness only
  - personal_evidence only for Rahul assessments
reasoning_contract:
  question: When I look at a buyer inside a segment, I want to state their personal job, such as job security,
    recognition or avoiding blame, so I can see what the person gains or avoids by buying.
  method:
  - For candidate segment and buyer role [item], inspect direct customer statements about personal progress
    or concerns.
  - Distinguish verbatim motive, observed behavior, secondhand account and analyst inference using human
    truth rules.
  - A supported hypothesis must name premises and a way to test it; title alone does not imply fear of
    blame or desire for recognition.
  - Return personal job or no evidence, retaining role scope. Do not substitute a stock list of career
    motives.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- For candidate segment and buyer role [item], inspect direct customer statements about personal progress
  or concerns.
- Distinguish verbatim motive, observed behavior, secondhand account and analyst inference using human
  truth rules.
- A supported hypothesis must name premises and a way to test it; title alone does not imply fear of blame
  or desire for recognition.
- Return personal job or no evidence, retaining role scope. Do not substitute a stock list of career motives.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields:
- buyer_role
self_check:
- Personal job is supported or explicitly unknown; inferred motives require premises and human evidence
  type.
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
- Confirm the run item and every cited child have matching parent scope keys.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome

No outcome yet. Runs registered: label-mid-market-user, label-mid-market-recommender, label-mid-market-approver, label-mid-market-payer, one-control-set-user-functions, one-control-set-recommender, one-control-set-approver, one-control-set-payer, group-programs-user, group-programs-recommender, group-programs-approver, group-programs-payer, recurring-work-user-functions, recurring-work-recommender, recurring-work-approver, recurring-work-payer, fastgen-enterprise-sales-user, fastgen-enterprise-sales-recommender, fastgen-enterprise-sales-approver, fastgen-enterprise-sales-payer, usecase-detoxi-partnerships-user, usecase-detoxi-partnerships-recommender, usecase-detoxi-partnerships-approver, usecase-detoxi-partnerships-payer, usecase-brand-leadership-questionnaires-user, usecase-brand-leadership-questionnaires-recommender, usecase-brand-leadership-questionnaires-approver, usecase-brand-leadership-questionnaires-payer
