# key-activities-listed

Layer 2: Business model. Shape: labelled_list. Status: done.

## What the job asks

When I know the promises, channels and revenue streams, I want to list the activities the company must do every day to deliver, so I can see where the work and the risk sit.

Success rule:

- each activity ties to a value proposition, channel, relationship or revenue stream

Reads: value-propositions-listed, channels-listed, revenue-streams-listed

## The fixed prompt (what the worker was told)

```yaml
role: You list the daily work the company must do to deliver.
definitions:
- business_model_canvas.blocks
input_contract:
  required_outcomes:
  - value-propositions-listed
  - channels-listed
  - revenue-streams-listed
  selection: Same company, business model and study version. Load every relevant repeated item for each
    named dependency, retaining parent keys; never select one arbitrary child.
  additional_sources:
  - research_log for coverage and freshness only
  - personal_evidence only for Rahul assessments
reasoning_contract:
  question: When I know the promises, channels and revenue streams, I want to list the activities the
    company must do every day to deliver, so I can see where the work and the risk sit.
  method:
  - Trace promises and revenue streams to activities required to create, deliver and capture their value.
  - Name concrete work and its object; distinguish documented activity from logically required but unverified
    activity.
  - Preserve inferred status for reconstructed work; an open role indicates intended responsibility rather
    than proof of current execution.
  - Return an activity inventory with links to the model functions served; do not infer failures or missing
    owners.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- Trace promises and revenue streams to activities required to create, deliver and capture their value.
- Name concrete work and its object; distinguish documented activity from logically required but unverified
  activity.
- Preserve inferred status for reconstructed work; an open role indicates intended responsibility rather
  than proof of current execution.
- Return an activity inventory with links to the model functions served; do not infer failures or missing
  owners.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields:
- tied_to
self_check:
- each activity ties to a value proposition, channel, relationship or revenue stream
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome for: company

Status: **partial**

Reasoning:

Promises and channels were traced to the work needed to create and deliver them. Only expert guidance is stated as an activity in Secfix wording (claimed). The other three are logically required work reconstructed from the promises and channels and are marked inferred, not documented. Revenue streams are empty (no charging claim, pricing inaccessible), so no activity to capture revenue is listed and none is assumed. No role posting was readable (claim 25 is a script shell), so no intended responsibility was taken from a role. No failure or missing owner is inferred.

Result:

```yaml
coverage: 'Four activities are listed: one stated by Secfix and three reconstructed as logically required.
  Revenue streams are an empty list (pricing page inaccessible), so no revenue capture activity is listed.
  Coverage is limited to the 25 logged claims from a direct read of five pages. The Ashby posting was
  a script shell, so no open role evidence exists.'
items:
- item_key: activity-expert-guided-certification
  text: Experts guide customers through the certification path from kickoff to certificate. Stated by
    Secfix as a service it provides; whether it runs daily and how is not evidenced.
  answer_type: claimed
  claim_numbers:
  - 1
  - 10
  - 17
  outcome_references:
  - job: value-propositions-listed
    run_item_key: company
    result_item_key: promise-guidance-kickoff-to-certificate
    study_version: secfix-pilot-2026-11-30
  - job: channels-listed
    run_item_key: company
    result_item_key: channel-expert-guidance-delivery
    study_version: secfix-pilot-2026-11-30
  tied_to:
  - promise-guidance-kickoff-to-certificate
  - channel-expert-guidance-delivery
- item_key: activity-run-compliance-automation
  text: Build and operate the compliance automation platform that automates framework work for customers.
    The promise is claimed; that Secfix does this work every day is reconstructed from the promise and
    is unverified.
  answer_type: inferred
  claim_numbers:
  - 1
  - 4
  - 10
  outcome_references:
  - job: value-propositions-listed
    run_item_key: company
    result_item_key: promise-automation-with-experts
    study_version: secfix-pilot-2026-11-30
  tied_to:
  - promise-automation-with-experts
- item_key: activity-maintain-integrations
  text: Keep the listed cloud and identity provider integrations working so the platform can read customer
    systems. Reconstructed from the integration listing and the automation promise; unverified.
  answer_type: inferred
  claim_numbers:
  - 8
  - 9
  - 1
  outcome_references:
  - job: value-propositions-listed
    run_item_key: company
    result_item_key: promise-automation-with-experts
    study_version: secfix-pilot-2026-11-30
  tied_to:
  - promise-automation-with-experts
- item_key: activity-handle-demo-requests
  text: Respond to book-a-demo requests from the homepage. Reconstructed from the presence of a demo route;
    whether and how requests are handled was not tested.
  answer_type: inferred
  claim_numbers:
  - 2
  outcome_references:
  - job: channels-listed
    run_item_key: company
    result_item_key: channel-book-demo-route
    study_version: secfix-pilot-2026-11-30
  tied_to:
  - channel-book-demo-route

```

Limits:

- Three of four activities are reconstructed, not documented.
- No activity to capture revenue is listed because revenue streams are an empty incomplete list.
- No role posting content was read, so no intended responsibility is evidenced.
- Frequency, owner and scale of every activity are unknown.

Research requests (what is missing):

- {'missing_fact': 'How Secfix charges and bills, to identify revenue capture activities', 'source_sought': 'rendered pricing page or archived copy', 'affected_decision': 'whether any billing or sales activity can be listed', 'stop_condition': 'pricing text read, or documented that no pricing is public'}
- {'missing_fact': 'Responsibilities in current open roles at Secfix', 'source_sought': 'readable job posting or careers listing', 'affected_decision': 'whether inferred activities can be marked as intended responsibilities', 'stop_condition': 'posting text read, or documented failed retrieval'}

Claims cited:

- claim 1: Secfix describes compliance automation paired with expert support. (https://www.secfix.com/)
- claim 2: Homepage exposes a book-demo route. (https://www.secfix.com/)
- claim 4: The homepage lists an automated checklist as an offered feature. (https://www.secfix.com/)
- claim 8: Secfix lists cloud provider integrations. (https://www.secfix.com/)
- claim 9: Secfix lists identity provider integrations. (https://www.secfix.com/)
- claim 10: Secfix describes a combined platform and expert-team offer. (https://www.secfix.com/about-us)
- claim 17: Secfix claims expert guidance from kickoff to certificate. (https://www.secfix.com/about-us)

Earlier outcomes cited:

- value-propositions-listed / company / item promise-guidance-kickoff-to-certificate
- value-propositions-listed / company / item promise-automation-with-experts
- channels-listed / company / item channel-expert-guidance-delivery
- channels-listed / company / item channel-book-demo-route
- revenue-streams-listed / company / item None

## Rejected attempts

- company: FAIL: ('key-activities-listed', 'company'): missing claim_numbers; FAIL: ('key-activities-listed', 'company'): missing outcome_references
