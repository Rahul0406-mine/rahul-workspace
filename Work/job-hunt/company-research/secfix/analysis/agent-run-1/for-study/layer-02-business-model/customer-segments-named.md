# customer-segments-named

Layer 2: Business model. Shape: labelled_list. Status: done.

## What the job asks

When company and customer evidence name groups or use cases, I want to inventory candidate customer job groups, so I can test their boundaries before calling them final segments.

Success rule:

- Candidates retain source wording, customer role and provisional core job; demographics are descriptive only.
- A company label containing different jobs is represented by separate candidate use cases with stable names.

Reads: claim-answer-types

## The fixed prompt (what the worker was told)

```yaml
role: You inventory candidate customer job groups from company and customer evidence. Company labels stay
  as source labels.
definitions:
- business_model_canvas.blocks
input_contract:
  required_outcomes:
  - claim-answer-types
  selection: Same company, business model and study version. Load every relevant repeated item for each
    named dependency, retaining parent keys; never select one arbitrary child.
  additional_sources:
  - research_log for coverage and freshness only
  - personal_evidence only for Rahul assessments
reasoning_contract:
  question: When company and customer evidence name groups or use cases, I want to inventory candidate
    customer job groups, so I can test their boundaries before calling them final segments.
  method:
  - Inventory company audience labels and customer use cases, preserving original wording, source, platform
    side and business model.
  - For each candidate identify an evidenced core customer outcome, context and buyer role; when only
    the label is known, keep the job unresolved.
  - A broad label containing different core jobs creates separate provisional use cases; assign stable
    item keys without assuming demographic groups are segments.
  - Keep source labels separate from analytical candidate names. Final segmentation is deferred to the
    pair tests and final segment decision.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- Inventory company audience labels and customer use cases, preserving original wording, source, platform
  side and business model.
- For each candidate identify an evidenced core customer outcome, context and buyer role; when only the
  label is known, keep the job unresolved.
- A broad label containing different core jobs creates separate provisional use cases; assign stable item
  keys without assuming demographic groups are segments.
- Keep source labels separate from analytical candidate names. Final segmentation is deferred to the pair
  tests and final segment decision.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields:
- company_wording
- where_seen
self_check:
- Candidates retain source wording, customer role and provisional core job; demographics are descriptive
  only.
- A company label containing different jobs is represented by separate candidate use cases with stable
  names.
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome for: company

Status: **partial**

Reasoning:

Inventory: claims 18 to 24, the only claims that name a customer, a use case or an audience label. All are company assertions. The mid-market label contains three different jobs (one control set, separate group programs, recurring work), so each became its own use case. The three customer stories each name a different job (enterprise sales, partnerships, questionnaire time), so they stay separate. Claim 1 names frameworks but no customer group, so it creates no candidate. No final segmentation is made. Strongest limit: every candidate rests on Secfix wording alone.

Result:

```yaml
coverage: Candidates come from one mid-market solutions page and three customer story headlines. No other
  audience page was read. This is an inventory of candidates, not final segments.
items:
- item_key: label-mid-market
  text: 'Source label only: the solutions page path names mid-market. The page text read does not state
    who counts as mid-market, so the customer, context and core job stay unresolved at label level.'
  answer_type: claimed
  claim_numbers:
  - 21
  outcome_references:
  - job: claim-answer-types
    run_item_key: company
    result_item_key: claim-21
    study_version: secfix-pilot-2026-11-30
  company_wording: mid-market (from the page address https://www.secfix.com/solutions/mid-market)
  where_seen: Secfix mid-market solutions page address, checked 2026-11-30
  customer_role: unresolved
  provisional_core_job: unresolved
- item_key: usecase-mid-market-one-control-set
  text: 'Candidate use case: run several compliance frameworks from one shared control set. Company marketing
    wording.'
  answer_type: claimed
  claim_numbers:
  - 21
  outcome_references:
  - job: claim-answer-types
    run_item_key: company
    result_item_key: claim-21
    study_version: secfix-pilot-2026-11-30
  company_wording: Run every framework from one control set
  where_seen: Secfix mid-market solutions page
  customer_role: compliance, IT, quality management, legal, HR and management are named as collaborating
    functions (claim 24); who buys is not stated
  provisional_core_job: cover several frameworks without repeating control work
- item_key: usecase-mid-market-group-programs
  text: 'Candidate use case: run a separate compliance program per subsidiary, product or business unit.
    Company marketing wording.'
  answer_type: claimed
  claim_numbers:
  - 22
  outcome_references:
  - job: claim-answer-types
    run_item_key: company
    result_item_key: claim-22
    study_version: secfix-pilot-2026-11-30
  company_wording: Run a distinct compliance program for each subsidiary, product, or business unit
  where_seen: Secfix mid-market solutions page
  customer_role: unresolved; organisations with several units are implied by the wording, buyer role not
    stated
  provisional_core_job: keep separate compliance programs inside one group
- item_key: usecase-mid-market-recurring-work
  text: 'Candidate use case: schedule, assign and track recurring compliance work. Company marketing wording.'
  answer_type: claimed
  claim_numbers:
  - 23
  outcome_references:
  - job: claim-answer-types
    run_item_key: company
    result_item_key: claim-23
    study_version: secfix-pilot-2026-11-30
  company_wording: Recurring work is scheduled, assigned, and tracked
  where_seen: Secfix mid-market solutions page
  customer_role: unresolved; internal functions named in claim 24
  provisional_core_job: keep ongoing audit readiness running through assigned recurring tasks
- item_key: usecase-fastgen-enterprise-sales
  text: 'Candidate use case from a company-published story headline: get ISO 27001 certification in two
    months to unlock enterprise sales. Customer named Fastgen. Headline only.'
  answer_type: claimed
  claim_numbers:
  - 18
  outcome_references:
  - job: claim-answer-types
    run_item_key: company
    result_item_key: claim-18
    study_version: secfix-pilot-2026-11-30
  company_wording: How Fastgen got ISO 27001 certification in just 2 months to unlock enterprise sales
  where_seen: Secfix customers page, story headline
  customer_role: unresolved; the story text was not read
  provisional_core_job: obtain certification to meet buyer requirements for enterprise sales
- item_key: usecase-detoxi-partnerships
  text: 'Candidate use case from a company-published story headline: streamline ISO 27001 certification
    to enable health insurance partnerships. Customer named detoxi. Headline only.'
  answer_type: claimed
  claim_numbers:
  - 19
  outcome_references:
  - job: claim-answer-types
    run_item_key: company
    result_item_key: claim-19
    study_version: secfix-pilot-2026-11-30
  company_wording: How detoxi streamlined ISO 27001 certification to enable health insurance partnerships
  where_seen: Secfix customers page, story headline
  customer_role: unresolved; the story text was not read
  provisional_core_job: obtain certification to qualify for partnerships
- item_key: usecase-brand-leadership-questionnaires
  text: 'Candidate use case from a company-published story headline: cut security questionnaire time.
    Customer named Brand Leadership. Headline only.'
  answer_type: claimed
  claim_numbers:
  - 20
  outcome_references:
  - job: claim-answer-types
    run_item_key: company
    result_item_key: claim-20
    study_version: secfix-pilot-2026-11-30
  company_wording: How Brand Leadership cut security questionnaire time by over 50%
  where_seen: Secfix customers page, story headline
  customer_role: unresolved; the story text was not read
  provisional_core_job: answer customer security questionnaires faster

```

Limits:

- The mid-market label comes from the page address; the page text read does not define the group.
- Customer roles and buyer roles are not stated in any claim, so they are unresolved, not inferred.
- Story candidates rest on headlines; the stories and customers were not checked.
- Demographic or size descriptors are not evidenced and are not used as segments.
- Whether any candidate is a distinct segment is deferred to later boundary tests.

Research requests (what is missing):

- {'missing_fact': 'Who Secfix defines as mid-market, with size or other descriptors and buyer role', 'source_sought': 'Secfix mid-market page text beyond the saved passages, and other solutions pages', 'affected_decision': 'whether label-mid-market resolves to a customer and job', 'stop_condition': 'definition read, or documented absence on the pages checked'}
- {'missing_fact': 'Full story text and customer role for Fastgen, detoxi and Brand Leadership', 'source_sought': 'the three story pages and customer-side statements', 'affected_decision': 'customer role and context for the three story use cases', 'stop_condition': 'story text read, or documented absence'}

Claims cited:

- claim 18: A selected company-published Fastgen story links certification to enterprise sales and claims two months. (https://www.secfix.com/customers)
- claim 19: A selected company-published detoxi story links certification to partnerships. (https://www.secfix.com/customers)
- claim 20: A selected company-published Brand Leadership story claims reduced questionnaire time. (https://www.secfix.com/customers)
- claim 21: Secfix markets reuse of a control set across frameworks. (https://www.secfix.com/solutions/mid-market)
- claim 22: Secfix markets separate compliance programs within a group. (https://www.secfix.com/solutions/mid-market)
- claim 23: Secfix markets recurring work coordination for ongoing audit readiness. (https://www.secfix.com/solutions/mid-market)
- claim 24: The marketed collaboration spans several internal functions. (https://www.secfix.com/solutions/mid-market)

Earlier outcomes cited:

- claim-answer-types / company / item None

## Rejected attempts

- company: FAIL: Input changed after execution started; retry against current snapshot
