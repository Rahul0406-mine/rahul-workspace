# buyer-roles-listed

Layer 4: Audience. Shape: labelled_list. Status: done.

## What the job asks

When I look at how a purchase happens in this company's segments, I want to list who uses, recommends, approves and pays, so I can know whose job the product must serve in a deal.

Success rule:

- each role names a job title or the words not stated
- roles tied to a source

Reads: customer-segments-named

## The fixed prompt (what the worker was told)

```yaml
role: You list who takes part in a purchase. You name roles, never invented people.
definitions:
- business_model_canvas.blocks
- jobs_to_be_done_as_taught_in_the_video
input_contract:
  required_outcomes:
  - customer-segments-named
  selection: Same company, business model and study version. Bind [item] with its parent keys; same-scope
    parents and matching child records only. Pair runs load both candidates.
  additional_sources:
  - research_log for coverage and freshness only
  - personal_evidence only for Rahul assessments
reasoning_contract:
  question: When I look at how a purchase happens in this company's segments, I want to list who uses,
    recommends, approves and pays, so I can know whose job the product must serve in a deal.
  method:
  - For candidate segment [item], identify the evidenced user, recommender, approver and payer roles.
  - Separate role function from job title and named person; one role may perform several functions.
  - Preserve source and situation for each assignment; a typical industry buying committee is not evidence.
  - Unknown roles remain unknown; do not infer budget authority from seniority alone.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- For candidate segment [item], identify the evidenced user, recommender, approver and payer roles.
- Separate role function from job title and named person; one role may perform several functions.
- Preserve source and situation for each assignment; a typical industry buying committee is not evidence.
- Unknown roles remain unknown; do not infer budget authority from seniority alone.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields:
- role_kind
- job_title
self_check:
- each role names a job title or the words not stated
- roles tied to a source
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
- Confirm the run item and every cited child have matching parent scope keys.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome for: label-mid-market

Status: **not enough evidence**

Reasoning:

The label-mid-market item comes from the solutions page address. The parent outcome says the page text does not define the group and marks customer role unresolved. Claim 21 is a use case line, not a buyer statement. The method forbids inferring roles from seniority or from a typical buying committee, so all four roles stay not stated.

Result:

```yaml
coverage: Checked all 25 claims and the finished customer-segments-named outcome for the label-mid-market
  item. The only claim tied to this item is claim 21, a marketing line, and it names no user, recommender,
  approver or payer. None found after checking, not unsearched.
items:
- item_key: label-mid-market-user
  text: Who uses the product for the mid-market label is not stated. The customer-segments-named outcome
    records the label as a page address only and customer role as unresolved.
  answer_type: not public from the sources checked
  role_kind: user
  job_title: not stated
  claim_numbers:
  - 21
  outcome_references:
  - job: customer-segments-named
    run_item_key: company
    result_item_key: label-mid-market
    study_version: secfix-pilot-2026-11-30
- item_key: label-mid-market-recommender
  text: Who recommends the product for the mid-market label is not stated in any claim.
  answer_type: not public from the sources checked
  role_kind: recommender
  job_title: not stated
  claim_numbers:
  - 21
  outcome_references:
  - job: customer-segments-named
    run_item_key: company
    result_item_key: label-mid-market
    study_version: secfix-pilot-2026-11-30
- item_key: label-mid-market-approver
  text: Who approves the purchase for the mid-market label is not stated in any claim.
  answer_type: not public from the sources checked
  role_kind: approver
  job_title: not stated
  claim_numbers:
  - 21
  outcome_references:
  - job: customer-segments-named
    run_item_key: company
    result_item_key: label-mid-market
    study_version: secfix-pilot-2026-11-30
- item_key: label-mid-market-payer
  text: Who pays for the product for the mid-market label is not stated in any claim.
  answer_type: not public from the sources checked
  role_kind: payer
  job_title: not stated
  claim_numbers:
  - 21
  outcome_references:
  - job: customer-segments-named
    run_item_key: company
    result_item_key: label-mid-market
    study_version: secfix-pilot-2026-11-30

```

Limits:

- The label is a page address, not a defined customer group.
- A company marketing page is a company assertion, and no claim names any buyer role.
- Unknown roles do not prove that no such roles exist.

Research requests (what is missing):

- {'missing_fact': 'Who Secfix names as the user, recommender, approver and payer for its mid-market offer', 'source_sought': 'Secfix mid-market page text beyond the saved passages, other solutions pages, and customer-side statements', 'affected_decision': 'whose job the product must serve in a mid-market deal', 'stop_condition': 'buyer roles read, or documented absence on the pages checked'}

Claims cited:

- claim 21: Secfix markets reuse of a control set across frameworks. (https://www.secfix.com/solutions/mid-market)

Earlier outcomes cited:

- customer-segments-named / company / item label-mid-market

## Outcome for: usecase-mid-market-one-control-set

Status: **partial**

Reasoning:

Claim 21 is the use case line. Claim 24 comes from the same page and names the collaborating functions, and the parent outcome links them to this item. Premise: collaborators in the marketed workflow are likely to work in the product. Rule: inference from marketing wording, so the user entry is labelled inferred. The method forbids inferring budget authority from seniority, so approver and payer stay not stated, and recommender has no evidence.

Result:

```yaml
coverage: Checked all 25 claims and the finished customer-segments-named outcome for this use case. Claim
  21 states the use case and claim 24 names functions in the marketed collaboration on the same page.
  One user role is partly evidenced as functions; recommender, approver and payer are not stated.
items:
- item_key: one-control-set-user-functions
  text: The same mid-market page names compliance, IT, quality management, legal, HR and management as
    functions that collaborate in the marketed workflow. That these functions use the product for the
    one control set use case is an inference, not a stated fact. Only function names are given, no job
    titles.
  answer_type: inferred
  role_kind: user
  job_title: not stated
  claim_numbers:
  - 21
  - 24
  outcome_references:
  - job: customer-segments-named
    run_item_key: company
    result_item_key: usecase-mid-market-one-control-set
    study_version: secfix-pilot-2026-11-30
- item_key: one-control-set-recommender
  text: Who recommends the product for the one control set use case is not stated. Claim 24 names collaborating
    functions but does not say who recommends.
  answer_type: not public from the sources checked
  role_kind: recommender
  job_title: not stated
  claim_numbers:
  - 21
  - 24
  outcome_references:
  - job: customer-segments-named
    run_item_key: company
    result_item_key: usecase-mid-market-one-control-set
    study_version: secfix-pilot-2026-11-30
- item_key: one-control-set-approver
  text: Who approves the purchase for the one control set use case is not stated. Management appears in
    claim 24 as a collaborating function, and approval authority is not inferred from that.
  answer_type: not public from the sources checked
  role_kind: approver
  job_title: not stated
  claim_numbers:
  - 21
  - 24
  outcome_references:
  - job: customer-segments-named
    run_item_key: company
    result_item_key: usecase-mid-market-one-control-set
    study_version: secfix-pilot-2026-11-30
- item_key: one-control-set-payer
  text: Who pays for the product for the one control set use case is not stated. The parent outcome records
    who buys as not stated.
  answer_type: not public from the sources checked
  role_kind: payer
  job_title: not stated
  claim_numbers:
  - 21
  - 24
  outcome_references:
  - job: customer-segments-named
    run_item_key: company
    result_item_key: usecase-mid-market-one-control-set
    study_version: secfix-pilot-2026-11-30

```

Limits:

- Claim 24 is not explicitly tied to the one control set line on the page; the link comes from the parent outcome.
- Function names are not job titles, and no named persons are given.
- All evidence is Secfix marketing wording.
- Unknown roles do not prove that no such roles exist.

Research requests (what is missing):

- {'missing_fact': 'Who recommends, approves and pays when a company buys Secfix to run several frameworks from one control set', 'source_sought': 'Secfix mid-market page text beyond the saved passages, the demo flow, and customer-side statements', 'affected_decision': 'whose job the product must serve in this deal', 'stop_condition': 'buyer roles read, or documented absence on the pages checked'}

Claims cited:

- claim 21: Secfix markets reuse of a control set across frameworks. (https://www.secfix.com/solutions/mid-market)
- claim 24: The marketed collaboration spans several internal functions. (https://www.secfix.com/solutions/mid-market)

Earlier outcomes cited:

- customer-segments-named / company / item usecase-mid-market-one-control-set

## Outcome for: usecase-mid-market-group-programs

Status: **not enough evidence**

Reasoning:

Claim 22 is a use case line with no role. The parent outcome marks customer role unresolved for this item. Claim 24 names functions for the page, but the parent outcome links it to the one control set and recurring work items, not to this one, so it is not used. The method forbids using a typical buying committee as evidence, so all four roles stay not stated.

Result:

```yaml
coverage: Checked all 25 claims and the finished customer-segments-named outcome for this use case. Claim
  22 states the use case and names no buyer role. The parent outcome says organisations with several units
  are implied and buyer role is not stated. None found after checking, not unsearched.
items:
- item_key: group-programs-user
  text: Who uses the product to run separate compliance programs per subsidiary, product or business unit
    is not stated.
  answer_type: not public from the sources checked
  role_kind: user
  job_title: not stated
  claim_numbers:
  - 22
  outcome_references:
  - job: customer-segments-named
    run_item_key: company
    result_item_key: usecase-mid-market-group-programs
    study_version: secfix-pilot-2026-11-30
- item_key: group-programs-recommender
  text: Who recommends the product for the group programs use case is not stated.
  answer_type: not public from the sources checked
  role_kind: recommender
  job_title: not stated
  claim_numbers:
  - 22
  outcome_references:
  - job: customer-segments-named
    run_item_key: company
    result_item_key: usecase-mid-market-group-programs
    study_version: secfix-pilot-2026-11-30
- item_key: group-programs-approver
  text: Who approves the purchase for the group programs use case is not stated.
  answer_type: not public from the sources checked
  role_kind: approver
  job_title: not stated
  claim_numbers:
  - 22
  outcome_references:
  - job: customer-segments-named
    run_item_key: company
    result_item_key: usecase-mid-market-group-programs
    study_version: secfix-pilot-2026-11-30
- item_key: group-programs-payer
  text: Who pays for the product for the group programs use case is not stated.
  answer_type: not public from the sources checked
  role_kind: payer
  job_title: not stated
  claim_numbers:
  - 22
  outcome_references:
  - job: customer-segments-named
    run_item_key: company
    result_item_key: usecase-mid-market-group-programs
    study_version: secfix-pilot-2026-11-30

```

Limits:

- All evidence is Secfix marketing wording.
- No claim names any job title or person for this use case.
- Unknown roles do not prove that no such roles exist.

Research requests (what is missing):

- {'missing_fact': 'Who uses, recommends, approves and pays when a company buys Secfix to run separate compliance programs per subsidiary, product or business unit', 'source_sought': 'Secfix mid-market page text beyond the saved passages, the demo flow, and customer-side statements', 'affected_decision': 'whose job the product must serve in a multi-unit deal', 'stop_condition': 'buyer roles read, or documented absence on the pages checked'}

Claims cited:

- claim 22: Secfix markets separate compliance programs within a group. (https://www.secfix.com/solutions/mid-market)

Earlier outcomes cited:

- customer-segments-named / company / item usecase-mid-market-group-programs

## Outcome for: usecase-mid-market-recurring-work

Status: **partial**

Reasoning:

Claim 23 is the use case line and the parent outcome points to claim 24 for the internal functions. Premise: work that is assigned goes to people in the named functions. Rule: inference from marketing wording, so the user entry is labelled inferred. The method forbids inferring budget authority from seniority, so approver and payer stay not stated, and recommender has no evidence.

Result:

```yaml
coverage: Checked all 25 claims and the finished customer-segments-named outcome for this use case. Claim
  23 states the use case, which includes assigning work, and claim 24 names the internal functions in
  the marketed collaboration. One user role is partly evidenced as functions; recommender, approver and
  payer are not stated.
items:
- item_key: recurring-work-user-functions
  text: The same mid-market page names compliance, IT, quality management, legal, HR and management as
    collaborating functions, and claim 23 says recurring work is scheduled, assigned and tracked. That
    these functions receive or carry out the assigned recurring work in the product is an inference, not
    a stated fact. Only function names are given, no job titles.
  answer_type: inferred
  role_kind: user
  job_title: not stated
  claim_numbers:
  - 23
  - 24
  outcome_references:
  - job: customer-segments-named
    run_item_key: company
    result_item_key: usecase-mid-market-recurring-work
    study_version: secfix-pilot-2026-11-30
- item_key: recurring-work-recommender
  text: Who recommends the product for the recurring work use case is not stated.
  answer_type: not public from the sources checked
  role_kind: recommender
  job_title: not stated
  claim_numbers:
  - 23
  - 24
  outcome_references:
  - job: customer-segments-named
    run_item_key: company
    result_item_key: usecase-mid-market-recurring-work
    study_version: secfix-pilot-2026-11-30
- item_key: recurring-work-approver
  text: Who approves the purchase for the recurring work use case is not stated. Management appears in
    claim 24 as a collaborating function, and approval authority is not inferred from that.
  answer_type: not public from the sources checked
  role_kind: approver
  job_title: not stated
  claim_numbers:
  - 23
  - 24
  outcome_references:
  - job: customer-segments-named
    run_item_key: company
    result_item_key: usecase-mid-market-recurring-work
    study_version: secfix-pilot-2026-11-30
- item_key: recurring-work-payer
  text: Who pays for the product for the recurring work use case is not stated.
  answer_type: not public from the sources checked
  role_kind: payer
  job_title: not stated
  claim_numbers:
  - 23
  - 24
  outcome_references:
  - job: customer-segments-named
    run_item_key: company
    result_item_key: usecase-mid-market-recurring-work
    study_version: secfix-pilot-2026-11-30

```

Limits:

- All evidence is Secfix marketing wording.
- Function names are not job titles, and no named persons are given.
- Claim 24 is not explicitly tied to the recurring work line on the page; the link comes from the parent outcome.
- Unknown roles do not prove that no such roles exist.

Research requests (what is missing):

- {'missing_fact': 'Who recommends, approves and pays when a company buys Secfix to schedule, assign and track recurring compliance work', 'source_sought': 'Secfix mid-market page text beyond the saved passages, the demo flow, and customer-side statements', 'affected_decision': 'whose job the product must serve in this deal', 'stop_condition': 'buyer roles read, or documented absence on the pages checked'}

Claims cited:

- claim 23: Secfix markets recurring work coordination for ongoing audit readiness. (https://www.secfix.com/solutions/mid-market)
- claim 24: The marketed collaboration spans several internal functions. (https://www.secfix.com/solutions/mid-market)

Earlier outcomes cited:

- customer-segments-named / company / item usecase-mid-market-recurring-work

## Outcome for: usecase-fastgen-enterprise-sales

Status: **not enough evidence**

Reasoning:

Claim 18 is a headline that names a customer, a certification goal and a two month claim, with no role. The parent outcome records customer role as unresolved because the story text was not read. The method forbids inferring roles from a typical buying committee or from seniority, so all four roles stay not stated.

Result:

```yaml
coverage: Checked all 25 claims and the finished customer-segments-named outcome for this use case. Claim
  18 is a story headline only; the story text was not read. No claim names a user, recommender, approver
  or payer at Fastgen. None found after checking, not unsearched.
items:
- item_key: fastgen-enterprise-sales-user
  text: Who at Fastgen used the product is not stated. Only a company-published headline was read.
  answer_type: not public from the sources checked
  role_kind: user
  job_title: not stated
  claim_numbers:
  - 18
  outcome_references:
  - job: customer-segments-named
    run_item_key: company
    result_item_key: usecase-fastgen-enterprise-sales
    study_version: secfix-pilot-2026-11-30
- item_key: fastgen-enterprise-sales-recommender
  text: Who at Fastgen recommended the product is not stated.
  answer_type: not public from the sources checked
  role_kind: recommender
  job_title: not stated
  claim_numbers:
  - 18
  outcome_references:
  - job: customer-segments-named
    run_item_key: company
    result_item_key: usecase-fastgen-enterprise-sales
    study_version: secfix-pilot-2026-11-30
- item_key: fastgen-enterprise-sales-approver
  text: Who at Fastgen approved the purchase is not stated.
  answer_type: not public from the sources checked
  role_kind: approver
  job_title: not stated
  claim_numbers:
  - 18
  outcome_references:
  - job: customer-segments-named
    run_item_key: company
    result_item_key: usecase-fastgen-enterprise-sales
    study_version: secfix-pilot-2026-11-30
- item_key: fastgen-enterprise-sales-payer
  text: Who at Fastgen paid for the product is not stated.
  answer_type: not public from the sources checked
  role_kind: payer
  job_title: not stated
  claim_numbers:
  - 18
  outcome_references:
  - job: customer-segments-named
    run_item_key: company
    result_item_key: usecase-fastgen-enterprise-sales
    study_version: secfix-pilot-2026-11-30

```

Limits:

- Headline only; the story text and Fastgen were not checked.
- The two month figure is a Secfix claim and is not used for roles.
- Unknown roles do not prove that no such roles exist.

Research requests (what is missing):

- {'missing_fact': 'Full Fastgen story text, and who at Fastgen used, recommended, approved and paid', 'source_sought': 'the Fastgen story page on the Secfix customers page and Fastgen-side statements', 'affected_decision': 'whose job the product must serve in an enterprise-sales-driven certification deal', 'stop_condition': 'story text read, or documented absence'}

Claims cited:

- claim 18: A selected company-published Fastgen story links certification to enterprise sales and claims two months. (https://www.secfix.com/customers)

Earlier outcomes cited:

- customer-segments-named / company / item usecase-fastgen-enterprise-sales

## Outcome for: usecase-detoxi-partnerships

Status: **not enough evidence**

Reasoning:

Bound to candidate segment usecase-detoxi-partnerships. The customer-segments-named outcome records this candidate from claim 19, a company-published headline, with customer role unresolved because the story text was not read. The headline contains no person, function or title. Each of the four functions is therefore listed as not stated, with the answer type not public from the sources checked. Roles from the mid-market page (claim 24) belong to a different candidate and are not carried over. No typical industry buying committee is used.

Result:

```yaml
coverage: 'Four purchase functions checked for the detoxi partnerships use case: user, recommender, approver,
  payer. No role is evidenced for any of them. The only source is a company headline naming detoxi and
  its health insurance partnerships goal.'
items:
- item_key: usecase-detoxi-partnerships-user
  text: 'User role: not stated. The headline names the customer detoxi but no person, function or job
    title who uses the product.'
  answer_type: not public from the sources checked
  claim_numbers:
  - 19
  outcome_references:
  - job: customer-segments-named
    run_item_key: company
    result_item_key: usecase-detoxi-partnerships
    study_version: secfix-pilot-2026-11-30
  role_kind: user
  job_title: not stated
- item_key: usecase-detoxi-partnerships-recommender
  text: 'Recommender role: not stated. No source says who proposed or evaluated the product at detoxi.'
  answer_type: not public from the sources checked
  claim_numbers:
  - 19
  outcome_references:
  - job: customer-segments-named
    run_item_key: company
    result_item_key: usecase-detoxi-partnerships
    study_version: secfix-pilot-2026-11-30
  role_kind: recommender
  job_title: not stated
- item_key: usecase-detoxi-partnerships-approver
  text: 'Approver role: not stated. No source says who approved the purchase; no authority is inferred
    from seniority or from a typical buying committee.'
  answer_type: not public from the sources checked
  claim_numbers:
  - 19
  outcome_references:
  - job: customer-segments-named
    run_item_key: company
    result_item_key: usecase-detoxi-partnerships
    study_version: secfix-pilot-2026-11-30
  role_kind: approver
  job_title: not stated
- item_key: usecase-detoxi-partnerships-payer
  text: 'Payer role: not stated. No source says who pays or holds the budget.'
  answer_type: not public from the sources checked
  claim_numbers:
  - 19
  outcome_references:
  - job: customer-segments-named
    run_item_key: company
    result_item_key: usecase-detoxi-partnerships
    study_version: secfix-pilot-2026-11-30
  role_kind: payer
  job_title: not stated

```

Limits:

- Headline only; the story text and any customer statement were not read.
- Not stated does not mean no such role exists at detoxi, only that the sources checked do not name one.
- No named person, job title or budget authority is evidenced.
- The headline is a company assertion, not customer testimony.

Research requests (what is missing):

- {'missing_fact': 'Roles of the people at detoxi who used, recommended, approved and paid for the product', 'source_sought': 'full detoxi story page on the Secfix site, any customer-side statement', 'affected_decision': 'whose job the product must serve in this partnerships deal', 'stop_condition': 'story text read with roles quoted, or documented absence of roles in the text'}

Claims cited:

- claim 19: A selected company-published detoxi story links certification to partnerships. (https://www.secfix.com/customers)

Earlier outcomes cited:

- customer-segments-named / company / item usecase-detoxi-partnerships

## Outcome for: usecase-brand-leadership-questionnaires

Status: **not enough evidence**

Reasoning:

Bound to candidate segment usecase-brand-leadership-questionnaires. The customer-segments-named outcome records this candidate from claim 20, a company-published headline, with customer role unresolved because the story text was not read. The headline contains no person, function or title. Each of the four functions is therefore listed as not stated, with the answer type not public from the sources checked. Roles from the mid-market page (claim 24) belong to a different candidate and are not carried over. No typical industry buying committee is used.

Result:

```yaml
coverage: 'Four purchase functions checked for the Brand Leadership questionnaires use case: user, recommender,
  approver, payer. No role is evidenced for any of them. The only source is a company headline naming
  Brand Leadership and a claimed cut in security questionnaire time.'
items:
- item_key: usecase-brand-leadership-questionnaires-user
  text: 'User role: not stated. The headline names the customer Brand Leadership but no person, function
    or job title who uses the product.'
  answer_type: not public from the sources checked
  claim_numbers:
  - 20
  outcome_references:
  - job: customer-segments-named
    run_item_key: company
    result_item_key: usecase-brand-leadership-questionnaires
    study_version: secfix-pilot-2026-11-30
  role_kind: user
  job_title: not stated
- item_key: usecase-brand-leadership-questionnaires-recommender
  text: 'Recommender role: not stated. No source says who proposed or evaluated the product at Brand Leadership.'
  answer_type: not public from the sources checked
  claim_numbers:
  - 20
  outcome_references:
  - job: customer-segments-named
    run_item_key: company
    result_item_key: usecase-brand-leadership-questionnaires
    study_version: secfix-pilot-2026-11-30
  role_kind: recommender
  job_title: not stated
- item_key: usecase-brand-leadership-questionnaires-approver
  text: 'Approver role: not stated. No source says who approved the purchase; no authority is inferred
    from seniority or from a typical buying committee.'
  answer_type: not public from the sources checked
  claim_numbers:
  - 20
  outcome_references:
  - job: customer-segments-named
    run_item_key: company
    result_item_key: usecase-brand-leadership-questionnaires
    study_version: secfix-pilot-2026-11-30
  role_kind: approver
  job_title: not stated
- item_key: usecase-brand-leadership-questionnaires-payer
  text: 'Payer role: not stated. No source says who pays or holds the budget.'
  answer_type: not public from the sources checked
  claim_numbers:
  - 20
  outcome_references:
  - job: customer-segments-named
    run_item_key: company
    result_item_key: usecase-brand-leadership-questionnaires
    study_version: secfix-pilot-2026-11-30
  role_kind: payer
  job_title: not stated

```

Limits:

- Headline only; the story text and any customer statement were not read.
- Not stated does not mean no such role exists at Brand Leadership, only that the sources checked do not name one.
- No named person, job title or budget authority is evidenced.
- The headline and its over 50 percent figure are company assertions, not customer testimony.

Research requests (what is missing):

- {'missing_fact': 'Roles of the people at Brand Leadership who used, recommended, approved and paid for the product', 'source_sought': 'full Brand Leadership story page on the Secfix site, any customer-side statement', 'affected_decision': 'whose job the product must serve in a questionnaire-driven deal', 'stop_condition': 'story text read with roles quoted, or documented absence of roles in the text'}

Claims cited:

- claim 20: A selected company-published Brand Leadership story claims reduced questionnaire time. (https://www.secfix.com/customers)

Earlier outcomes cited:

- customer-segments-named / company / item usecase-brand-leadership-questionnaires

## Rejected attempts

- usecase-detoxi-partnerships: FAIL: Input changed after execution started; retry against current snapshot
- usecase-brand-leadership-questionnaires: FAIL: Input changed after execution started; retry against current snapshot
