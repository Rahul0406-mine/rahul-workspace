# segment-business-job

Layer 4: Audience. Shape: labelled_list. Status: done.

## What the job asks

When I look at one customer segment and the promises made to it, I want to state the core business job it hires the product for, so I can know what outcome the segment's company needs.

Success rule:

- One core customer outcome per candidate use case, with context and higher purpose; additional core jobs return as new candidate use cases.

Reads: customer-segments-named, value-propositions-listed

## The fixed prompt (what the worker was told)

```yaml
role: You state the core business job of one candidate segment in the fixed form, with one verb.
definitions:
- jobs_to_be_done_as_taught_in_the_video
- ajtbd_public_canon
input_contract:
  required_outcomes:
  - customer-segments-named
  - value-propositions-listed
  selection: Same company, business model and study version. Bind [item] with its parent keys; same-scope
    parents and matching child records only. Pair runs load both candidates.
  additional_sources:
  - research_log for coverage and freshness only
  - personal_evidence only for Rahul assessments
reasoning_contract:
  question: When I look at one customer segment and the promises made to it, I want to state the core
    business job it hires the product for, so I can know what outcome the segment's company needs.
  method:
  - For candidate segment [item], identify the customer actor and concrete progress sought, separately
    from this company product.
  - Write When situation and trigger, I want to one core outcome, so I can higher purpose. One customer
    outcome may require several grammatical verbs; grammar is not the atomicity test.
  - Trace situation, outcome and purpose separately; company messaging gives a claimed or inferred job,
    not customer testimony.
  - If several distinct core outcomes occur, return candidate-boundary revision requests rather than hiding
    secondary jobs. Unknown customer motivation stays unknown.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- For candidate segment [item], identify the customer actor and concrete progress sought, separately from
  this company product.
- Write When situation and trigger, I want to one core outcome, so I can higher purpose. One customer
  outcome may require several grammatical verbs; grammar is not the atomicity test.
- Trace situation, outcome and purpose separately; company messaging gives a claimed or inferred job,
  not customer testimony.
- If several distinct core outcomes occur, return candidate-boundary revision requests rather than hiding
  secondary jobs. Unknown customer motivation stays unknown.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields:
- situation_claims
- motivation_claims
- outcome_claims
self_check:
- One core customer outcome per candidate use case, with context and higher purpose; additional core jobs
  return as new candidate use cases.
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

Bound to candidate segment label-mid-market. The customer-segments-named outcome marks this item as a label only with customer role and core job unresolved (claim 21 is the only claim tied to the label). The same page carries three different company-worded outcomes: reuse of one control set across frameworks (claim 21), separate programs per subsidiary, product or business unit (claim 22), and scheduled, assigned and tracked recurring work (claim 23). Claim 24 names collaborating functions but not who buys. These are three distinct core outcomes, so they are not merged into one job here. They already exist as separate candidate use cases (usecase-mid-market-one-control-set, usecase-mid-market-group-programs, usecase-mid-market-recurring-work), and each should receive its own business job run. A candidate-boundary revision is requested: the label should not be treated as one segment with one job. No higher purpose or customer motivation is evidenced, and none is inferred from company marketing.

Result:

```yaml
coverage: 'Empty inventory, reason incomplete: label-mid-market is a source label taken from a page address.
  The page text read does not say who counts as mid-market, so no customer actor, situation, trigger or
  single core outcome can be stated for the label itself.'
items: []
situation_claims: null
motivation_claims: null
outcome_claims: null

```

Limits:

- The label comes from the page address; no definition of mid-market, such as size or other descriptors, is in the claims.
- All wording is Secfix marketing, so any job would be claimed or inferred, not customer testimony.
- Customer situation, trigger and higher purpose are not stated in any claim.
- Empty items here do not show that no job exists, only that the label alone does not support one.

Research requests (what is missing):

- {'missing_fact': 'Who Secfix defines as mid-market, with size or other descriptors, situation and buyer role', 'source_sought': 'mid-market solutions page text beyond the saved passages, other Secfix solutions pages', 'affected_decision': 'whether label-mid-market resolves to a customer actor and a single core job', 'stop_condition': 'definition read, or documented absence on the pages checked'}
- {'missing_fact': 'Candidate-boundary revision: confirm that the three mid-market use cases replace the label as the units for business job statements', 'source_sought': 'the customer-segments-named outcome and the mid-market page', 'affected_decision': 'which candidate items receive a business job run', 'stop_condition': 'the three use cases are accepted as separate candidates, or the label is given a source definition that unifies them'}

Claims cited:

- claim 21: Secfix markets reuse of a control set across frameworks. (https://www.secfix.com/solutions/mid-market)
- claim 22: Secfix markets separate compliance programs within a group. (https://www.secfix.com/solutions/mid-market)
- claim 23: Secfix markets recurring work coordination for ongoing audit readiness. (https://www.secfix.com/solutions/mid-market)
- claim 24: The marketed collaboration spans several internal functions. (https://www.secfix.com/solutions/mid-market)

Earlier outcomes cited:

- customer-segments-named / company / item label-mid-market
- customer-segments-named / company / item usecase-mid-market-one-control-set
- customer-segments-named / company / item usecase-mid-market-group-programs
- customer-segments-named / company / item usecase-mid-market-recurring-work

## Outcome for: usecase-mid-market-one-control-set

Status: **partial**

Reasoning:

Claim 21 gives the marketed outcome, running every framework from one control set. The outcome is claimed, and the job wording is inferred from it by naming the progress sought separately from the product. Claim 24 names the internal functions that collaborate (compliance, IT, quality management, legal, HR, management), which gives the actor context only; it does not name a buyer or a trigger. No claim states why the organisation wants this, so motivation stays empty and the personal job is unknown. One core outcome was found, so no boundary revision is requested.

Result:

```yaml
coverage: One candidate use case examined, using claims 21 and 24 and the two required outcomes. The outcome
  is claimed by Secfix; situation, trigger, purpose and success criteria are not stated in any claim.
items:
- item_key: job-statement-one-control-set
  text: When an organisation must satisfy several compliance frameworks (trigger and exact situation not
    stated), I want to run every framework from one shared control set without repeating control work,
    so I can (higher purpose not stated, unknown). Core outcome is claimed by Secfix marketing wording
    and the job form is inferred from it; this is not customer testimony.
  answer_type: inferred
  claim_numbers:
  - 21
  - 24
  outcome_references:
  - job: customer-segments-named
    run_item_key: company
    result_item_key: usecase-mid-market-one-control-set
    study_version: secfix-pilot-2026-11-30
  - job: value-propositions-listed
    run_item_key: company
    result_item_key: promise-one-control-set
    study_version: secfix-pilot-2026-11-30
  situation_claims:
  - 24
  motivation_claims: []
  outcome_claims:
  - 21

```

Limits:

- Every statement rests on Secfix marketing wording; no customer account was read.
- The mid-market label comes from the page address and the page text does not define the group.
- Trigger, negative emotions, success criteria and higher level job are not evidenced.
- Buyer role is not stated, so the decision maker and personal job are unknown.

Research requests (what is missing):

- {'missing_fact': 'Trigger event, success criteria and higher purpose for running several frameworks from one control set', 'source_sought': 'Customer-side statements, full customer stories and the rest of the mid-market page text', 'affected_decision': 'whether situation, motivation and success criteria can move from unknown to sourced', 'stop_condition': 'customer statement or page text read, or documented absence'}
- {'missing_fact': 'Buyer and decision maker role for this use case', 'source_sought': 'Secfix solutions pages and customer stories naming who buys', 'affected_decision': 'personal job of the decision maker', 'stop_condition': 'buyer role quoted, or documented absence'}

Claims cited:

- claim 21: Secfix markets reuse of a control set across frameworks. (https://www.secfix.com/solutions/mid-market)
- claim 24: The marketed collaboration spans several internal functions. (https://www.secfix.com/solutions/mid-market)

Earlier outcomes cited:

- customer-segments-named / company / item usecase-mid-market-one-control-set
- value-propositions-listed / company / item promise-one-control-set

## Outcome for: usecase-mid-market-group-programs

Status: **partial**

Reasoning:

Claim 22 gives the marketed outcome, a distinct compliance program for each subsidiary, product or business unit. The situation, an organisation with several units, is only implied by that wording, so it is inferred, not observed. The job form is inferred from company messaging with the progress sought stated separately from the product. No claim states a trigger or why separate programs matter, so motivation stays empty and the personal job is unknown. One core outcome was found, so no boundary revision is requested.

Result:

```yaml
coverage: One candidate use case examined, using claim 22 and the two required outcomes. The outcome is
  claimed by Secfix; the trigger, purpose and success criteria are not stated in any claim.
items:
- item_key: job-statement-group-programs
  text: When an organisation has several subsidiaries, products or business units (implied by the wording;
    trigger not stated), I want to run a distinct compliance program for each unit, so I can (higher purpose
    not stated, unknown). Core outcome is claimed by Secfix marketing wording and the job form is inferred
    from it; this is not customer testimony.
  answer_type: inferred
  claim_numbers:
  - 22
  outcome_references:
  - job: customer-segments-named
    run_item_key: company
    result_item_key: usecase-mid-market-group-programs
    study_version: secfix-pilot-2026-11-30
  - job: value-propositions-listed
    run_item_key: company
    result_item_key: promise-separate-programs-per-unit
    study_version: secfix-pilot-2026-11-30
  situation_claims:
  - 22
  motivation_claims: []
  outcome_claims:
  - 22

```

Limits:

- Every statement rests on Secfix marketing wording; no customer account was read.
- The buyer role is unresolved and the mid-market label is not defined by the page text read.
- Trigger, negative emotions, success criteria and higher level job are not evidenced.
- Whether separate programs are needed for legal, audit or customer reasons is unknown.

Research requests (what is missing):

- {'missing_fact': 'Why organisations need a separate program per unit, the trigger, and success criteria', 'source_sought': 'Customer-side statements, customer stories and the full mid-market page text', 'affected_decision': 'whether situation, motivation and success criteria can move from unknown to sourced', 'stop_condition': 'customer statement or page text read, or documented absence'}
- {'missing_fact': 'Buyer and decision maker role for group-level compliance programs', 'source_sought': 'Secfix solutions pages and customer stories naming who buys', 'affected_decision': 'personal job of the decision maker', 'stop_condition': 'buyer role quoted, or documented absence'}

Claims cited:

- claim 22: Secfix markets separate compliance programs within a group. (https://www.secfix.com/solutions/mid-market)

Earlier outcomes cited:

- customer-segments-named / company / item usecase-mid-market-group-programs
- value-propositions-listed / company / item promise-separate-programs-per-unit

## Outcome for: usecase-mid-market-recurring-work

Status: **partial**

Reasoning:

Claim 23 gives the marketed outcome, recurring work scheduled, assigned and tracked, and its statement words the purpose as ongoing audit readiness; both are company assertions. Claim 24 names the internal functions that collaborate, which gives actor context only. The job form is inferred from company messaging with the progress sought stated separately from the product. No claim states a trigger, success criteria or the personal job of the decision maker, so those stay unknown. One core outcome was found, so no boundary revision is requested.

Result:

```yaml
coverage: One candidate use case examined, using claims 23 and 24 and the two required outcomes. The outcome
  and a purpose of ongoing audit readiness are claimed by Secfix; trigger and success criteria are not
  stated in any claim.
items:
- item_key: job-statement-recurring-work
  text: When compliance work recurs across internal functions such as compliance, IT, quality management,
    legal, HR and management (trigger not stated), I want to have recurring work scheduled, assigned and
    tracked, so I can keep ongoing audit readiness (purpose as worded in the claim statement, claimed
    by Secfix; the personal job is unknown). The job form is inferred from company marketing wording;
    this is not customer testimony.
  answer_type: inferred
  claim_numbers:
  - 23
  - 24
  outcome_references:
  - job: customer-segments-named
    run_item_key: company
    result_item_key: usecase-mid-market-recurring-work
    study_version: secfix-pilot-2026-11-30
  - job: value-propositions-listed
    run_item_key: company
    result_item_key: promise-recurring-work-tracked
    study_version: secfix-pilot-2026-11-30
  situation_claims:
  - 24
  motivation_claims:
  - 23
  outcome_claims:
  - 23

```

Limits:

- Every statement rests on Secfix marketing wording; no customer account was read.
- The purpose of ongoing audit readiness comes from the claim statement wording, not from the quoted page passage, which only states scheduling, assignment and tracking.
- Buyer role is not stated and the mid-market label is not defined by the page text read.
- Trigger, negative emotions, success criteria and personal job are not evidenced.

Research requests (what is missing):

- {'missing_fact': 'Trigger, success criteria and personal motivation for running recurring compliance work', 'source_sought': 'Customer-side statements, customer stories and the full mid-market page text', 'affected_decision': 'whether situation, motivation and success criteria can move from unknown to sourced', 'stop_condition': 'customer statement or page text read, or documented absence'}
- {'missing_fact': 'Page passage that states audit readiness as the purpose of recurring work', 'source_sought': 'Secfix mid-market page text around the recurring work passage', 'affected_decision': 'whether the higher purpose is quoted by Secfix or only paraphrased in the claim statement', 'stop_condition': 'passage located, or documented absence'}

Claims cited:

- claim 23: Secfix markets recurring work coordination for ongoing audit readiness. (https://www.secfix.com/solutions/mid-market)
- claim 24: The marketed collaboration spans several internal functions. (https://www.secfix.com/solutions/mid-market)

Earlier outcomes cited:

- customer-segments-named / company / item usecase-mid-market-recurring-work
- value-propositions-listed / company / item promise-recurring-work-tracked

## Outcome for: usecase-fastgen-enterprise-sales

Status: **partial**

Reasoning:

Actor and progress sought were taken from claim 18, a Secfix headline: a customer named Fastgen got ISO 27001 certification in two months to unlock enterprise sales. The job is written in the fixed form with one core outcome (obtain certification) and the higher purpose stated in the headline (unlock enterprise sales). The situation is only implied by the headline, so it is inferred from claim 18 and the inference rule is that a headline linking certification to enterprise sales implies certification was needed for those sales. The two month figure is a company claim and is the only success criterion visible. The related promise and candidate entries cite the same claim and add no new fact. Only one core outcome appears, so no boundary revision is requested.

Result:

```yaml
coverage: One candidate use case examined (Fastgen enterprise sales). One core job stated. Evidence is
  one company-published headline plus company promises; the story text was not read.
items:
- item_key: job-fastgen-enterprise-sales
  text: When a company wants to sell to enterprise buyers and certification stands between it and those
    sales (situation inferred from the headline, trigger not stated), I want to obtain ISO 27001 certification
    quickly, with the headline claiming two months, so I can unlock enterprise sales. Company wording
    only, so this is a claimed job and not customer testimony. Customer role, buyer role, personal job,
    negative emotions and consideration set are unknown.
  answer_type: claimed
  claim_numbers:
  - 18
  outcome_references:
  - job: customer-segments-named
    run_item_key: company
    result_item_key: usecase-fastgen-enterprise-sales
    study_version: secfix-pilot-2026-11-30
  - job: value-propositions-listed
    run_item_key: company
    result_item_key: promise-fastgen-fast-certification
    study_version: secfix-pilot-2026-11-30
  - job: claim-answer-types
    run_item_key: company
    result_item_key: claim-18
    study_version: secfix-pilot-2026-11-30
  situation_claims:
  - 18
  motivation_claims:
  - 18
  outcome_claims:
  - 18
situation_claims:
- 18
motivation_claims:
- 18
outcome_claims:
- 18

```

Limits:

- Headline only; the Fastgen story text was not read and the customer was not checked.
- Trigger, negative emotions, consideration set, customer role and buyer role are not stated in any claim and stay unknown.
- The personal job of the decision maker is unknown; no interviews exist.
- The two month figure and the enterprise sales result are Secfix assertions, not verified outcomes.

Research requests (what is missing):

- {'missing_fact': 'Full Fastgen story text, customer role, what triggered the certification effort and what enterprise buyers required', 'source_sought': 'The Fastgen story page on the Secfix customers site and any customer side statement', 'affected_decision': 'Whether situation, trigger and higher purpose can move from inferred to observed or claimed', 'stop_condition': 'Story text read, or documented absence'}

Claims cited:

- claim 18: A selected company-published Fastgen story links certification to enterprise sales and claims two months. (https://www.secfix.com/customers)

Earlier outcomes cited:

- customer-segments-named / company / item usecase-fastgen-enterprise-sales
- value-propositions-listed / company / item promise-fastgen-fast-certification
- claim-answer-types / company / item claim-18

## Outcome for: usecase-detoxi-partnerships

Status: **partial**

Reasoning:

Actor and progress sought were taken from claim 19, a Secfix headline: a customer named detoxi streamlined ISO 27001 certification to enable health insurance partnerships. The job is written in the fixed form with one core outcome (complete certification smoothly) and the higher purpose stated in the headline (enable health insurance partnerships). The situation is only implied, so it is inferred from claim 19 on the rule that a headline linking certification to partnerships implies certification was a condition for those partnerships. Whether the real core outcome is certification itself or the partnership is a boundary question the headline cannot settle. Only one core outcome appears, so no boundary revision is requested.

Result:

```yaml
coverage: One candidate use case examined (detoxi health insurance partnerships). One core job stated.
  Evidence is one company-published headline plus company promises; the story text was not read.
items:
- item_key: job-detoxi-partnerships
  text: When a company wants to partner with health insurers and ISO 27001 certification is part of getting
    there (situation inferred from the headline, trigger not stated), I want to complete ISO 27001 certification
    in a streamlined way, so I can enable health insurance partnerships. Company wording only, so this
    is a claimed job and not customer testimony. Success criteria are not stated beyond the word streamlined,
    which is not measurable. Customer role, buyer role, personal job, negative emotions and consideration
    set are unknown.
  answer_type: claimed
  claim_numbers:
  - 19
  outcome_references:
  - job: customer-segments-named
    run_item_key: company
    result_item_key: usecase-detoxi-partnerships
    study_version: secfix-pilot-2026-11-30
  - job: value-propositions-listed
    run_item_key: company
    result_item_key: promise-detoxi-partnerships
    study_version: secfix-pilot-2026-11-30
  - job: claim-answer-types
    run_item_key: company
    result_item_key: claim-19
    study_version: secfix-pilot-2026-11-30
  situation_claims:
  - 19
  motivation_claims:
  - 19
  outcome_claims:
  - 19
situation_claims:
- 19
motivation_claims:
- 19
outcome_claims:
- 19

```

Limits:

- Headline only; the detoxi story text was not read and the customer was not checked.
- Streamlined is not a measurable success criterion and no level or direction is stated.
- Trigger, negative emotions, consideration set, customer role and buyer role are not stated in any claim and stay unknown.
- The personal job of the decision maker is unknown; no interviews exist.
- Whether certification was required by the insurers is not stated.

Research requests (what is missing):

- {'missing_fact': 'Full detoxi story text, customer role, what the health insurance partners required and what triggered the certification effort', 'source_sought': 'The detoxi story page on the Secfix customers site and any customer side statement', 'affected_decision': 'Whether situation, trigger, success criteria and higher purpose can move from inferred to observed or claimed', 'stop_condition': 'Story text read, or documented absence'}

Claims cited:

- claim 19: A selected company-published detoxi story links certification to partnerships. (https://www.secfix.com/customers)

Earlier outcomes cited:

- customer-segments-named / company / item usecase-detoxi-partnerships
- value-propositions-listed / company / item promise-detoxi-partnerships
- claim-answer-types / company / item claim-19

## Outcome for: usecase-brand-leadership-questionnaires

Status: **partial**

Reasoning:

Actor and progress sought were taken from claim 20, a Secfix headline: a customer named Brand Leadership cut security questionnaire time by over 50 percent. The outcome (answer security questionnaires faster) and the one visible success criterion (a cut of over 50 percent, direction down) come from that headline and are company assertions. The situation is inferred: the headline implies the customer faces security questionnaires. No claim states why this matters to the customer, so the higher purpose stays unknown and motivation_claims is empty. Unknown customer motivation stays unknown by the method rule, so the status is partial. Only one core outcome appears, so no boundary revision is requested.

Result:

```yaml
coverage: One candidate use case examined (Brand Leadership security questionnaires). One core job stated;
  the higher purpose is not stated in any claim. Evidence is one company-published headline plus a company
  promise; the story text was not read.
items:
- item_key: job-brand-leadership-questionnaires
  text: When a company has to answer security questionnaires (situation inferred from the headline, trigger
    not stated), I want to answer them in much less time, with the headline claiming a cut of over 50
    percent, so I can reach a higher purpose that is unknown. Company wording only, so this is a claimed
    job and not customer testimony. Higher purpose, customer role, buyer role, personal job, negative
    emotions and consideration set are unknown.
  answer_type: claimed
  claim_numbers:
  - 20
  outcome_references:
  - job: customer-segments-named
    run_item_key: company
    result_item_key: usecase-brand-leadership-questionnaires
    study_version: secfix-pilot-2026-11-30
  - job: value-propositions-listed
    run_item_key: company
    result_item_key: promise-brand-leadership-questionnaire-time
    study_version: secfix-pilot-2026-11-30
  - job: claim-answer-types
    run_item_key: company
    result_item_key: claim-20
    study_version: secfix-pilot-2026-11-30
  situation_claims:
  - 20
  motivation_claims: []
  outcome_claims:
  - 20
situation_claims:
- 20
motivation_claims: []
outcome_claims:
- 20

```

Limits:

- Headline only; the Brand Leadership story text was not read, and the method and customer confirmation for the over 50 percent figure were not seen.
- Higher purpose is not stated in any claim and is left unknown, not inferred.
- Trigger, negative emotions, consideration set, customer role and buyer role are not stated and stay unknown.
- The personal job of the decision maker is unknown; no interviews exist.
- Who sends the questionnaires and what they gate is not stated.

Research requests (what is missing):

- {'missing_fact': 'Full Brand Leadership story text, customer role, who sends the questionnaires, what they gate, the baseline time and how the over 50 percent cut was measured', 'source_sought': 'The Brand Leadership story page on the Secfix customers site and any customer side statement', 'affected_decision': 'Whether situation, trigger, success criteria and higher purpose can move from inferred or unknown to observed or claimed', 'stop_condition': 'Story text read, or documented absence'}

Claims cited:

- claim 20: A selected company-published Brand Leadership story claims reduced questionnaire time. (https://www.secfix.com/customers)

Earlier outcomes cited:

- customer-segments-named / company / item usecase-brand-leadership-questionnaires
- value-propositions-listed / company / item promise-brand-leadership-questionnaire-time
- claim-answer-types / company / item claim-20

## Rejected attempts

- label-mid-market: FAIL: Input changed after execution started; retry against current snapshot
- usecase-mid-market-one-control-set: FAIL: Input changed after execution started; retry against current snapshot
- usecase-mid-market-group-programs: FAIL: Input changed after execution started; retry against current snapshot
- usecase-mid-market-recurring-work: FAIL: Input changed after execution started; retry against current snapshot
- usecase-fastgen-enterprise-sales: FAIL: Input changed after execution started; retry against current snapshot
- usecase-detoxi-partnerships: FAIL: Input changed after execution started; retry against current snapshot
- usecase-brand-leadership-questionnaires: FAIL: Input changed after execution started; retry against current snapshot
