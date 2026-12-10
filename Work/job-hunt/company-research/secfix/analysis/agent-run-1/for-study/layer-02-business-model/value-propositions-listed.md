# value-propositions-listed

Layer 2: Business model. Shape: labelled_list. Status: done.

## What the job asks

When I read what the company says it delivers, I want to list each promise it makes, so I can test every promise against evidence later.

Success rule:

- each proposition is a quoted or near quoted company statement
- each is tied to the segment it speaks to or the words not stated

Reads: claim-answer-types

## The fixed prompt (what the worker was told)

```yaml
role: You list the promises the company makes. You do not test them here.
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
  question: When I read what the company says it delivers, I want to list each promise it makes, so I
    can test every promise against evidence later.
  method:
  - Extract each distinct company promise with an exact short passage or labelled faithful paraphrase.
  - Name intended candidate use case or unresolved audience; separate desired outcome from the feature
    offered to produce it.
  - Preserve claimed status for promised benefits; a demonstration only supports what was actually tested.
  - Consolidate duplicate promises without broadening them; record product and source-date scope.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- Extract each distinct company promise with an exact short passage or labelled faithful paraphrase.
- Name intended candidate use case or unresolved audience; separate desired outcome from the feature offered
  to produce it.
- Preserve claimed status for promised benefits; a demonstration only supports what was actually tested.
- Consolidate duplicate promises without broadening them; record product and source-date scope.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields:
- quote
- segment_addressed
self_check:
- each proposition is a quoted or near quoted company statement
- each is tied to the segment it speaks to or the words not stated
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome for: company

Status: **partial**

Reasoning:

Test: a promise is a company statement of a delivered result or capability, quoted from the claim quotation. All nine are claimed in the claim-answer-types outcome, so none is presented as tested. Left out: claims 2 to 9 are listings of a demo route, feature names and integration names; they name what is offered, not a promised result. Claims 11 to 16 are history, people, funding and headcount. Claim 24 is a list of internal functions without a verb or result, so it is not a distinct promise. Claim 25 is a script-shell notice. Segment: most quotes do not name who they speak to, so the field says not stated; the mid-market page address is noted for claims 21 and 22 but is not treated as a segment statement. The customer story headlines (18 to 20) are kept because each headline states a result, with the headline-only limit recorded.

Result:

```yaml
coverage: Examined all 25 logged claims. Nine promises listed (claims 1, 10, 17, 18, 19, 20, 21, 22, 23).
  Claims 2 to 9 are page listings of routes, features and integrations, not promises, and claims 11 to
  16, 24 and 25 are not promises (explained in reasoning). Complete for the 25 logged claims only; diagnostic
  direct read of five pages.
items:
- item_key: promise-automation-with-experts
  text: 'Promise of compliance automation for named frameworks, paired with dedicated experts. Desired
    outcome: framework compliance with expert help. Feature offered: automation plus experts.'
  answer_type: claimed
  claim_numbers:
  - 1
  outcome_references:
  - job: claim-answer-types
    run_item_key: company
    result_item_key: claim-1
    study_version: secfix-pilot-2026-11-30
  quote: Secfix automates ISO 27001, NIS2, GDPR, and more, and pairs it with dedicated experts
  segment_addressed: not stated in the quoted words
- item_key: promise-platform-and-expert-team
  text: Promise of a compliance platform and an expert security team delivered as one offer.
  answer_type: claimed
  claim_numbers:
  - 10
  outcome_references:
  - job: claim-answer-types
    run_item_key: company
    result_item_key: claim-10
    study_version: secfix-pilot-2026-11-30
  quote: Secfix is a compliance platform and CISO team in one.
  segment_addressed: not stated in the quoted words
- item_key: promise-guidance-kickoff-to-certificate
  text: 'Promise of expert guidance across the whole certification path. Desired outcome: reaching certification;
    feature: expert guidance.'
  answer_type: claimed
  claim_numbers:
  - 17
  outcome_references:
  - job: claim-answer-types
    run_item_key: company
    result_item_key: claim-17
    study_version: secfix-pilot-2026-11-30
  quote: guide you from kickoff to certificate.
  segment_addressed: not stated in the quoted words
- item_key: promise-fastgen-fast-certification
  text: 'Company-published customer story headline promising ISO 27001 certification in two months to
    unlock enterprise sales. Desired outcome: faster certification and enterprise sales. Headline only;
    the story was not read.'
  answer_type: claimed
  claim_numbers:
  - 18
  outcome_references:
  - job: claim-answer-types
    run_item_key: company
    result_item_key: claim-18
    study_version: secfix-pilot-2026-11-30
  quote: How Fastgen got ISO 27001 certification in just 2 months to unlock enterprise sales
  segment_addressed: not stated; the headline names one customer, Fastgen, whose segment is not given
- item_key: promise-detoxi-partnerships
  text: Company-published customer story headline promising streamlined ISO 27001 certification that enables
    health insurance partnerships. Headline only.
  answer_type: claimed
  claim_numbers:
  - 19
  outcome_references:
  - job: claim-answer-types
    run_item_key: company
    result_item_key: claim-19
    study_version: secfix-pilot-2026-11-30
  quote: How detoxi streamlined ISO 27001 certification to enable health insurance partnerships
  segment_addressed: not stated; the headline names one customer, detoxi, whose segment is not given
- item_key: promise-brand-leadership-questionnaire-time
  text: Company-published customer story headline promising security questionnaire time cut by over 50
    percent. Headline only; no method or customer confirmation seen.
  answer_type: claimed
  claim_numbers:
  - 20
  outcome_references:
  - job: claim-answer-types
    run_item_key: company
    result_item_key: claim-20
    study_version: secfix-pilot-2026-11-30
  quote: How Brand Leadership cut security questionnaire time by over 50%
  segment_addressed: not stated; the headline names one customer, Brand Leadership, whose segment is not
    given
- item_key: promise-one-control-set
  text: 'Promise of reusing one control set across every framework. Desired outcome: less duplicate work
    across frameworks; feature: shared control set.'
  answer_type: claimed
  claim_numbers:
  - 21
  outcome_references:
  - job: claim-answer-types
    run_item_key: company
    result_item_key: claim-21
    study_version: secfix-pilot-2026-11-30
  quote: Run every framework from one control set
  segment_addressed: not stated in the quoted words; the quote comes from the page at the address solutions/mid-market
- item_key: promise-separate-programs-per-unit
  text: Promise of a separate compliance program for each subsidiary, product or business unit. Speaks
    to groups with several units.
  answer_type: claimed
  claim_numbers:
  - 22
  outcome_references:
  - job: claim-answer-types
    run_item_key: company
    result_item_key: claim-22
    study_version: secfix-pilot-2026-11-30
  quote: Run a distinct compliance program for each subsidiary, product, or business unit
  segment_addressed: organizations with subsidiaries, products or business units, as implied by the quoted
    words; no segment name stated
- item_key: promise-recurring-work-tracked
  text: 'Promise that recurring compliance work is scheduled, assigned and tracked. Desired outcome: ongoing
    audit readiness (the claim statement words it this way); feature: work coordination.'
  answer_type: claimed
  claim_numbers:
  - 23
  outcome_references:
  - job: claim-answer-types
    run_item_key: company
    result_item_key: claim-23
    study_version: secfix-pilot-2026-11-30
  quote: Recurring work is scheduled, assigned, and tracked
  segment_addressed: not stated in the quoted words

```

Limits:

- All promises are company assertions; no delivery was tested or confirmed by a customer.
- Segment addressed is mostly not stated; no customer segment wording was captured in the claims.
- Customer story promises rest on headlines only.
- Publication dates are null; all wording is as seen on 2026-11-30.
- Pricing page inaccessible; no price based promise could be assessed.

Research requests (what is missing):

- {'missing_fact': 'Segment wording that goes with each promise (who the page says it is for)', 'source_sought': 'full text of the homepage, solutions pages and customer stories with segment statements quoted', 'affected_decision': 'whether segment_addressed can move from not stated to a quoted segment for each promise', 'stop_condition': 'segment statement quoted per promise, or documented absence'}
- {'missing_fact': 'Full text of the Fastgen, detoxi and Brand Leadership stories', 'source_sought': 'the story pages and customer-side statements', 'affected_decision': 'strength and scope of promises from claims 18 to 20', 'stop_condition': 'story text read, or customer statement found or documented absent'}

Claims cited:

- claim 1: Secfix describes compliance automation paired with expert support. (https://www.secfix.com/)
- claim 10: Secfix describes a combined platform and expert-team offer. (https://www.secfix.com/about-us)
- claim 17: Secfix claims expert guidance from kickoff to certificate. (https://www.secfix.com/about-us)
- claim 18: A selected company-published Fastgen story links certification to enterprise sales and claims two months. (https://www.secfix.com/customers)
- claim 19: A selected company-published detoxi story links certification to partnerships. (https://www.secfix.com/customers)
- claim 20: A selected company-published Brand Leadership story claims reduced questionnaire time. (https://www.secfix.com/customers)
- claim 21: Secfix markets reuse of a control set across frameworks. (https://www.secfix.com/solutions/mid-market)
- claim 22: Secfix markets separate compliance programs within a group. (https://www.secfix.com/solutions/mid-market)
- claim 23: Secfix markets recurring work coordination for ongoing audit readiness. (https://www.secfix.com/solutions/mid-market)

Earlier outcomes cited:

- claim-answer-types / company / item claim-1
- claim-answer-types / company / item claim-10
- claim-answer-types / company / item claim-17
- claim-answer-types / company / item claim-18
- claim-answer-types / company / item claim-19
- claim-answer-types / company / item claim-20
- claim-answer-types / company / item claim-21
- claim-answer-types / company / item claim-22
- claim-answer-types / company / item claim-23

## Rejected attempts

- company: FAIL: Input changed after execution started; retry against current snapshot
