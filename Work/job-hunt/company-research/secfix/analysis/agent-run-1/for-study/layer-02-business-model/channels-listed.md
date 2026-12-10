# channels-listed

Layer 2: Business model. Shape: labelled_list. Status: done.

## What the job asks

When I look at how customers find and reach the company, I want to list every channel it uses, so I can see how customers meet it.

Success rule:

- each channel names where it is observed
- owned and partner channels are marked

Reads: claim-answer-types

## The fixed prompt (what the worker was told)

```yaml
role: You list how customers meet the company. You use only seen routes.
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
  question: When I look at how customers find and reach the company, I want to list every channel it uses,
    so I can see how customers meet it.
  method:
  - Inventory evidenced routes for awareness, evaluation, purchase, delivery and support, not only acquisition.
  - Record provider, ownership and any evidenced candidate audience; owned website does not prove an acquisition
    source.
  - Separate channel existence from traffic, effectiveness and exclusivity, each of which requires its
    own evidence.
  - Keep partner or distributor statements attributed; do not invent routes from industry norms.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- Inventory evidenced routes for awareness, evaluation, purchase, delivery and support, not only acquisition.
- Record provider, ownership and any evidenced candidate audience; owned website does not prove an acquisition
  source.
- Separate channel existence from traffic, effectiveness and exclusivity, each of which requires its own
  evidence.
- Keep partner or distributor statements attributed; do not invent routes from industry norms.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields:
- owned_or_partner
- where_observed
self_check:
- each channel names where it is observed
- owned and partner channels are marked
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome for: company

Status: **partial**

Reasoning:

Inventory: routes a customer can see on the pages read, grouped by phase. Awareness and acquisition sources are not evidenced: an owned website does not prove customers arrive through it. Evaluation is covered by the owned pages, purchase by the book-demo route (the route and any pricing page are unverified; the pricing page was inaccessible), delivery and support by the claimed expert guidance. Integrations (claims 8 and 9) are not channels and are excluded. The Ashby posting (claim 25) is an employer route, not a customer route, and is excluded. No partner channel is named, so none is listed and none is assumed from industry norms.

Result:

```yaml
coverage: Routes seen on five Secfix-owned pages. No partner, distributor, marketplace or third-party
  route is evidenced. Traffic, effectiveness and exclusivity are not evidenced for any route.
items:
- item_key: channel-book-demo-route
  text: The homepage shows a book-demo route. Presence of the words is observed; whether the route works
    was not tested. It fits the evaluation or purchase phase.
  answer_type: observed
  claim_numbers:
  - 2
  outcome_references:
  - job: claim-answer-types
    run_item_key: company
    result_item_key: claim-2
    study_version: secfix-pilot-2026-11-30
  owned_or_partner: owned
  where_observed: Secfix homepage (https://www.secfix.com/), checked 2026-11-30
- item_key: channel-website-product-pages
  text: The homepage presents the offer, its feature list and its integrations. As an owned page it is
    an evaluation route; it is not shown to be an acquisition source.
  answer_type: observed
  claim_numbers:
  - 1
  - 3
  outcome_references:
  - job: claim-answer-types
    run_item_key: company
    result_item_key: claim-3
    study_version: secfix-pilot-2026-11-30
  owned_or_partner: owned
  where_observed: Secfix homepage (https://www.secfix.com/), checked 2026-11-30
- item_key: channel-about-page
  text: An about page describes the company, team and expert offer. Page presence is observed; it is an
    evaluation route.
  answer_type: observed
  claim_numbers:
  - 10
  outcome_references:
  - job: claim-answer-types
    run_item_key: company
    result_item_key: claim-10
    study_version: secfix-pilot-2026-11-30
  owned_or_partner: owned
  where_observed: Secfix about page (https://www.secfix.com/about-us), checked 2026-11-30
- item_key: channel-customer-stories-page
  text: A customers page carries company-published story headlines. Page presence is observed; the story
    outcomes are only claimed.
  answer_type: observed
  claim_numbers:
  - 18
  - 19
  - 20
  outcome_references:
  - job: claim-answer-types
    run_item_key: company
    result_item_key: claim-18
    study_version: secfix-pilot-2026-11-30
  owned_or_partner: owned
  where_observed: Secfix customers page (https://www.secfix.com/customers), checked 2026-11-30
- item_key: channel-mid-market-solutions-page
  text: A solutions page addressed to a mid-market audience label exists. Page presence is observed; it
    is an evaluation route.
  answer_type: observed
  claim_numbers:
  - 21
  - 22
  - 23
  - 24
  outcome_references:
  - job: claim-answer-types
    run_item_key: company
    result_item_key: claim-21
    study_version: secfix-pilot-2026-11-30
  owned_or_partner: owned
  where_observed: Secfix mid-market solutions page (https://www.secfix.com/solutions/mid-market), checked
    2026-11-30
- item_key: channel-expert-guidance-delivery
  text: Secfix claims its experts guide customers from kickoff to certificate. This is a stated delivery
    and support route run by the company; delivery was not inspected.
  answer_type: claimed
  claim_numbers:
  - 17
  outcome_references:
  - job: claim-answer-types
    run_item_key: company
    result_item_key: claim-17
    study_version: secfix-pilot-2026-11-30
  owned_or_partner: owned
  where_observed: Secfix about page (https://www.secfix.com/about-us), checked 2026-11-30

```

Limits:

- Channel existence is separated from traffic, effectiveness and exclusivity; none of those three is evidenced.
- No awareness channel such as search, social, events, referrals or partners is evidenced in the packet.
- The pricing page was inaccessible, so a self-service purchase route is neither seen nor ruled out.
- The research was a direct read of five pages, so absence of other channels is not shown.

Research requests (what is missing):

- {'missing_fact': 'Awareness and acquisition channels such as social profiles, events, referral or partner programs', 'source_sought': 'Secfix social and press pages, partner pages, third-party mentions', 'affected_decision': 'whether any partner or third-party channel exists', 'stop_condition': 'one source per channel, or documented absence on the pages checked'}
- {'missing_fact': 'Pricing and purchase route', 'source_sought': 'Secfix pricing page by a retrievable route', 'affected_decision': 'whether purchase is contact-sales only or also self-service', 'stop_condition': 'page read, or documented failed retrieval'}

Claims cited:

- claim 1: Secfix describes compliance automation paired with expert support. (https://www.secfix.com/)
- claim 2: Homepage exposes a book-demo route. (https://www.secfix.com/)
- claim 3: The homepage lists employee compliance as an offered feature. (https://www.secfix.com/)
- claim 10: Secfix describes a combined platform and expert-team offer. (https://www.secfix.com/about-us)
- claim 17: Secfix claims expert guidance from kickoff to certificate. (https://www.secfix.com/about-us)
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
