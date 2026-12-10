# channel-phases-covered

Layer 2: Business model. Shape: labelled_list. Status: done.

## What the job asks

When I hold the list of channels, I want to mark which of awareness, evaluation, purchase, delivery and after sales each one covers, so I can find phases where the company has no visible channel.

Success rule:

- Every phase is checked for this channel; unsupported phases are not shown, not declared absent from the business.

Reads: channels-listed

## The fixed prompt (what the worker was told)

```yaml
role: You check coverage of the five channel phases for one channel.
definitions:
- business_model_canvas.blocks
input_contract:
  required_outcomes:
  - channels-listed
  selection: Same company, business model and study version. Bind [item] with its parent keys; same-scope
    parents and matching child records only. Pair runs load both candidates.
  additional_sources:
  - research_log for coverage and freshness only
  - personal_evidence only for Rahul assessments
reasoning_contract:
  question: When I hold the list of channels, I want to mark which of awareness, evaluation, purchase,
    delivery and after sales each one covers, so I can find phases where the company has no visible channel.
  method:
  - For channel [item], test awareness, evaluation, purchase, delivery and after sales separately against
    its actual visible functions.
  - Mark each phase shown, asserted, inferred or not shown with evidence; not shown does not mean the
    phase is absent from the business.
  - Return one phase-coverage record for this channel, preserving audience and business model scope.
  - Do not create a new cross-channel gap judgment here; a deterministic assembly may collect unshown
    phases.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- For channel [item], test awareness, evaluation, purchase, delivery and after sales separately against
  its actual visible functions.
- Mark each phase shown, asserted, inferred or not shown with evidence; not shown does not mean the phase
  is absent from the business.
- Return one phase-coverage record for this channel, preserving audience and business model scope.
- Do not create a new cross-channel gap judgment here; a deterministic assembly may collect unshown phases.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields:
- phases_covered
self_check:
- Every phase is checked for this channel; unsupported phases are not shown, not declared absent from
  the business.
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
- Confirm the run item and every cited child have matching parent scope keys.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome for: channel-book-demo-route

Status: **partial**

Reasoning:

Each of the five phases tested separately against the one visible function of this channel, a book-demo route on the homepage (claim 2, observed as words on the page, not tested). Evaluation and purchase are marked inferred from the route's nature and the channels list, not observed. Awareness, delivery and after sales have no evidence on this channel and are marked not shown, not absent from the business. No cross-channel gap judgment is made here.

Result:

```yaml
phases_covered:
  awareness: not shown
  evaluation: inferred
  purchase: inferred
  delivery: not shown
  after sales: not shown
items:
- item_key: phase-awareness
  text: Awareness is not shown for the book-demo route. It is a printed route on the homepage; no evidence
    that it brings new customers to learn the company exists. Not shown does not mean absent from the
    business.
  answer_type: not public from the sources checked
  phases_covered: not shown
  claim_numbers:
  - 2
  outcome_references:
  - job: channels-listed
    run_item_key: company
    result_item_key: channel-book-demo-route
    study_version: secfix-pilot-2026-11-30
- item_key: phase-evaluation
  text: Evaluation is inferred. The homepage shows a book-demo route (observed, route not tested). A demo
    is a way for a buyer to assess the product; this follows from the route wording and the channels list
    placing it in evaluation or purchase.
  answer_type: inferred
  phases_covered: inferred
  claim_numbers:
  - 2
  outcome_references:
  - job: channels-listed
    run_item_key: company
    result_item_key: channel-book-demo-route
    study_version: secfix-pilot-2026-11-30
  - job: claim-answer-types
    run_item_key: company
    result_item_key: claim-2
    study_version: secfix-pilot-2026-11-30
- item_key: phase-purchase
  text: Purchase is inferred. The route could open a sales conversation, but no purchase, pricing or contract
    step is seen; the pricing page was inaccessible, so self-service purchase is neither seen nor ruled
    out.
  answer_type: inferred
  phases_covered: inferred
  claim_numbers:
  - 2
  outcome_references:
  - job: channels-listed
    run_item_key: company
    result_item_key: channel-book-demo-route
    study_version: secfix-pilot-2026-11-30
- item_key: phase-delivery
  text: Delivery is not shown for the book-demo route. The route text carries no delivery function. Not
    shown does not mean absent from the business.
  answer_type: not public from the sources checked
  phases_covered: not shown
  claim_numbers:
  - 2
  outcome_references:
  - job: channels-listed
    run_item_key: company
    result_item_key: channel-book-demo-route
    study_version: secfix-pilot-2026-11-30
- item_key: phase-after-sales
  text: After sales is not shown for the book-demo route. Not shown does not mean absent from the business.
  answer_type: not public from the sources checked
  phases_covered: not shown
  claim_numbers:
  - 2
  outcome_references:
  - job: channels-listed
    run_item_key: company
    result_item_key: channel-book-demo-route
    study_version: secfix-pilot-2026-11-30

```

Limits:

- Route presence is observed; whether it works, where it leads and any result are not tested.
- Purchase is inferred only; the pricing page was inaccessible, so the purchase route is unverified.
- Direct read of five owned pages; not shown is not absence.
- The phases_covered extra field is given both as a mapping in result and as a per-item value, because the brief is ambiguous on which is wanted.

Research requests (what is missing):

- {'missing_fact': 'Where the book-demo route leads and whether a purchase or contract step follows', 'source_sought': 'Secfix demo booking page and pricing page by a retrievable route', 'affected_decision': 'whether purchase is supported for this channel or only inferred', 'stop_condition': 'page read, or documented failed retrieval'}

Claims cited:

- claim 2: Homepage exposes a book-demo route. (https://www.secfix.com/)

Earlier outcomes cited:

- channels-listed / company / item channel-book-demo-route
- claim-answer-types / company / item claim-2

## Outcome for: channel-about-page

Status: **partial**

Reasoning:

Five phases tested separately against what the about page visibly does. Evaluation is shown from the page describing the company and offer (claim 10, observed presence, self-description). Delivery is asserted only because the page states expert guidance from kickoff to certificate (claim 17, claimed). Awareness, purchase and after sales have no evidence here and are marked not shown, not absent from the business. No cross-channel gap judgment is made.

Result:

```yaml
phases_covered:
  awareness: not shown
  evaluation: shown
  purchase: not shown
  delivery: asserted
  after sales: not shown
items:
- item_key: phase-awareness
  text: Awareness is not shown. An owned about page is not shown to bring customers in. Not shown does
    not mean absent from the business.
  answer_type: not public from the sources checked
  phases_covered: not shown
  claim_numbers:
  - 10
  outcome_references:
  - job: channels-listed
    run_item_key: company
    result_item_key: channel-about-page
    study_version: secfix-pilot-2026-11-30
- item_key: phase-evaluation
  text: Evaluation is shown. The about page describes the company, team and expert offer (compliance platform
    and CISO team in one), which a buyer can read to assess the company. Page presence is observed; the
    description is a company self-description.
  answer_type: observed
  phases_covered: shown
  claim_numbers:
  - 10
  outcome_references:
  - job: channels-listed
    run_item_key: company
    result_item_key: channel-about-page
    study_version: secfix-pilot-2026-11-30
  - job: claim-answer-types
    run_item_key: company
    result_item_key: claim-10
    study_version: secfix-pilot-2026-11-30
- item_key: phase-purchase
  text: Purchase is not shown. No buying, pricing or demo step is evidenced on the about page in the packet.
  answer_type: not public from the sources checked
  phases_covered: not shown
  claim_numbers:
  - 10
  outcome_references:
  - job: channels-listed
    run_item_key: company
    result_item_key: channel-about-page
    study_version: secfix-pilot-2026-11-30
- item_key: phase-delivery
  text: Delivery is asserted. The about page states that experts guide customers from kickoff to certificate.
    This is a company statement about a delivery route; the page itself does not deliver and delivery
    was not inspected. The separate channel expert guidance delivery carries the same assertion.
  answer_type: claimed
  phases_covered: asserted
  claim_numbers:
  - 17
  outcome_references:
  - job: channels-listed
    run_item_key: company
    result_item_key: channel-about-page
    study_version: secfix-pilot-2026-11-30
  - job: claim-answer-types
    run_item_key: company
    result_item_key: claim-17
    study_version: secfix-pilot-2026-11-30
- item_key: phase-after-sales
  text: After sales is not shown. The kickoff to certificate wording does not state support after certification
    or renewal; no after-sales function is evidenced.
  answer_type: not public from the sources checked
  phases_covered: not shown
  claim_numbers:
  - 17
  outcome_references:
  - job: channels-listed
    run_item_key: company
    result_item_key: channel-about-page
    study_version: secfix-pilot-2026-11-30

```

Limits:

- Page presence is observed; every description on it is Secfix's own assertion.
- Delivery assertion is not inspected and the page is not itself a delivery route.
- Direct read of five owned pages; not shown is not absence.
- The channels-listed outcome cites only claim 10 for this channel; claim 17 is taken from the packet's claims and the sibling delivery channel item.
- The phases_covered extra field is given both as a mapping in result and as a per-item value, because the brief is ambiguous on which is wanted.

Research requests (what is missing):

- {'missing_fact': 'Awareness role of the about page and any post-certification support or renewal described', 'source_sought': 'Secfix support, renewal and help pages; third-party mentions', 'affected_decision': 'whether awareness or after sales can be marked', 'stop_condition': 'one source per phase, or documented absence on pages checked'}

Claims cited:

- claim 10: Secfix describes a combined platform and expert-team offer. (https://www.secfix.com/about-us)
- claim 17: Secfix claims expert guidance from kickoff to certificate. (https://www.secfix.com/about-us)

Earlier outcomes cited:

- channels-listed / company / item channel-about-page
- claim-answer-types / company / item claim-10
- claim-answer-types / company / item claim-17

## Outcome for: channel-customer-stories-page

Status: **partial**

Reasoning:

The upstream channel record says the customers page carries company-published story headlines (claims 18 to 20), observed as page presence, with outcomes only claimed. Each phase was tested separately against that function. Evaluation is inferred because story headlines plausibly inform a buyer, but no claim states it. The other four phases have no supporting claim and are marked not shown, which does not mean the business lacks them. Strongest limit - only headlines were read.

Result:

```yaml
coverage: Five phases checked for the customers page channel (owned, https://www.secfix.com/customers,
  checked 2026-11-30). Only the page headlines were read; story bodies were not read. One phase is inferred,
  four are not shown.
phases_covered:
  awareness: not shown
  evaluation: inferred
  purchase: not shown
  delivery: not shown
  after sales: not shown
items:
- item_key: phase-awareness
  phase: awareness
  phases_covered: not shown
  text: Not shown. The packet does not show customers arriving at the customers page or the page being
    promoted. This does not mean awareness is absent from the business.
  answer_type: not public from the sources checked
  claim_numbers: []
  outcome_references:
  - job: channels-listed
    run_item_key: company
    result_item_key: channel-customer-stories-page
    study_version: secfix-pilot-2026-11-30
- item_key: phase-evaluation
  phase: evaluation
  phases_covered: inferred
  text: Inferred. The page carries company-published story headlines about certification results (enterprise
    sales, partnerships, questionnaire time). Page presence is observed; the story outcomes are only claimed.
    Reading such headlines as help for a buyer who is evaluating is an inference from the page function;
    the packet does not state that this page is an evaluation route.
  answer_type: inferred
  claim_numbers:
  - 18
  - 19
  - 20
  outcome_references:
  - job: channels-listed
    run_item_key: company
    result_item_key: channel-customer-stories-page
    study_version: secfix-pilot-2026-11-30
- item_key: phase-purchase
  phase: purchase
  phases_covered: not shown
  text: Not shown. No purchase route is visible in the claims for the customers page. The book-demo route
    is a separate homepage channel.
  answer_type: not public from the sources checked
  claim_numbers: []
  outcome_references:
  - job: channels-listed
    run_item_key: company
    result_item_key: channel-customer-stories-page
    study_version: secfix-pilot-2026-11-30
- item_key: phase-delivery
  phase: delivery
  phases_covered: not shown
  text: Not shown. The customers page headlines do not describe delivering the product or service.
  answer_type: not public from the sources checked
  claim_numbers: []
  outcome_references:
  - job: channels-listed
    run_item_key: company
    result_item_key: channel-customer-stories-page
    study_version: secfix-pilot-2026-11-30
- item_key: phase-after-sales
  phase: after sales
  phases_covered: not shown
  text: Not shown. No after-sales function of the customers page is evidenced.
  answer_type: not public from the sources checked
  claim_numbers: []
  outcome_references:
  - job: channels-listed
    run_item_key: company
    result_item_key: channel-customer-stories-page
    study_version: secfix-pilot-2026-11-30

```

Limits:

- Not shown means not evidenced for this channel, not absent from the business.
- Story text and customers were not read; story outcomes are only claimed by Secfix.
- No traffic or effectiveness evidence for this page.
- Not-shown phases cite the upstream channel record as coverage, not as a positive claim.

Research requests (what is missing):

- {'missing_fact': 'Whether the customers page is linked from acquisition or purchase paths, and what the full stories say', 'source_sought': 'Three story pages and the site navigation or calls to action on the customers page', 'affected_decision': 'whether the page covers evaluation only or also awareness or purchase', 'stop_condition': 'story pages and page calls to action read, or documented absence'}

Claims cited:

- claim 18: A selected company-published Fastgen story links certification to enterprise sales and claims two months. (https://www.secfix.com/customers)
- claim 19: A selected company-published detoxi story links certification to partnerships. (https://www.secfix.com/customers)
- claim 20: A selected company-published Brand Leadership story claims reduced questionnaire time. (https://www.secfix.com/customers)

Earlier outcomes cited:

- channels-listed / company / item channel-customer-stories-page

## Outcome for: channel-mid-market-solutions-page

Status: **partial**

Reasoning:

The upstream channel record lists this owned page as an evaluation route with claims 21 to 24 behind it. Evaluation is therefore shown, with the content being company marketing. The other four phases have no supporting claim and are marked not shown, which does not mean the business lacks them. Strongest limit - the page text read does not define who counts as mid-market and no call to action on the page was recorded.

Result:

```yaml
coverage: Five phases checked for the mid-market solutions page channel (owned, https://www.secfix.com/solutions/mid-market,
  checked 2026-11-30). Evaluation is shown as company marketing content; the other four phases are not
  shown.
phases_covered:
  awareness: not shown
  evaluation: shown
  purchase: not shown
  delivery: not shown
  after sales: not shown
items:
- item_key: phase-awareness
  phase: awareness
  phases_covered: not shown
  text: Not shown. The packet does not show how customers reach this page. The mid-market audience label
    is not evidence of a traffic source. Not a claim that awareness is absent from the business.
  answer_type: not public from the sources checked
  claim_numbers: []
  outcome_references:
  - job: channels-listed
    run_item_key: company
    result_item_key: channel-mid-market-solutions-page
    study_version: secfix-pilot-2026-11-30
- item_key: phase-evaluation
  phase: evaluation
  phases_covered: shown
  text: Shown as owned marketing content addressed to a mid-market audience label. The page presents multi-framework
    use from one control set, separate programs per subsidiary, product or business unit, recurring work
    that is scheduled, assigned and tracked, and collaboration across several internal functions. Page
    presence is observed; the descriptions are Secfix marketing wording, so what they say is only claimed.
    The upstream channel record classifies the page as an evaluation route.
  answer_type: observed
  claim_numbers:
  - 21
  - 22
  - 23
  - 24
  outcome_references:
  - job: channels-listed
    run_item_key: company
    result_item_key: channel-mid-market-solutions-page
    study_version: secfix-pilot-2026-11-30
- item_key: phase-purchase
  phase: purchase
  phases_covered: not shown
  text: Not shown. No purchase or contact route is evidenced for this page in the claims.
  answer_type: not public from the sources checked
  claim_numbers: []
  outcome_references:
  - job: channels-listed
    run_item_key: company
    result_item_key: channel-mid-market-solutions-page
    study_version: secfix-pilot-2026-11-30
- item_key: phase-delivery
  phase: delivery
  phases_covered: not shown
  text: Not shown. The page content describes product use, but delivery through this page was not evidenced.
  answer_type: not public from the sources checked
  claim_numbers: []
  outcome_references:
  - job: channels-listed
    run_item_key: company
    result_item_key: channel-mid-market-solutions-page
    study_version: secfix-pilot-2026-11-30
- item_key: phase-after-sales
  phase: after sales
  phases_covered: not shown
  text: Not shown. No after-sales function of this page is evidenced.
  answer_type: not public from the sources checked
  claim_numbers: []
  outcome_references:
  - job: channels-listed
    run_item_key: company
    result_item_key: channel-mid-market-solutions-page
    study_version: secfix-pilot-2026-11-30

```

Limits:

- Not shown means not evidenced for this channel, not absent from the business.
- The audience is a label from the page address; the page text read does not define it.
- No traffic, conversion or effectiveness evidence.
- Not-shown phases cite the upstream channel record as coverage, not as a positive claim.

Research requests (what is missing):

- {'missing_fact': 'Calls to action, links and traffic sources for the mid-market page', 'source_sought': 'Full mid-market page including navigation and calls to action, plus inbound links', 'affected_decision': 'whether the page also covers awareness or purchase', 'stop_condition': 'page calls to action read, or documented absence'}

Claims cited:

- claim 21: Secfix markets reuse of a control set across frameworks. (https://www.secfix.com/solutions/mid-market)
- claim 22: Secfix markets separate compliance programs within a group. (https://www.secfix.com/solutions/mid-market)
- claim 23: Secfix markets recurring work coordination for ongoing audit readiness. (https://www.secfix.com/solutions/mid-market)
- claim 24: The marketed collaboration spans several internal functions. (https://www.secfix.com/solutions/mid-market)

Earlier outcomes cited:

- channels-listed / company / item channel-mid-market-solutions-page

## Outcome for: channel-expert-guidance-delivery

Status: **partial**

Reasoning:

Claim 17 is the only claim for this channel, a Secfix statement that experts guide customers from kickoff to certificate. That asserts delivery. After sales is inferred from the same claim and the upstream support label. The other three phases have no supporting claim and are marked not shown, which does not mean the business lacks them. Strongest limit - one company sentence, no inspection of delivery.

Result:

```yaml
coverage: Five phases checked for the expert guidance channel (owned, stated on https://www.secfix.com/about-us,
  checked 2026-11-30). Delivery is asserted by Secfix; after sales is inferred; three phases are not shown.
  Delivery itself was not inspected.
phases_covered:
  awareness: not shown
  evaluation: not shown
  purchase: not shown
  delivery: asserted
  after sales: inferred
items:
- item_key: phase-awareness
  phase: awareness
  phases_covered: not shown
  text: Not shown. Nothing in the packet shows expert guidance reaching customers before they know the
    company. Not a claim that awareness is absent from the business.
  answer_type: not public from the sources checked
  claim_numbers: []
  outcome_references:
  - job: channels-listed
    run_item_key: company
    result_item_key: channel-expert-guidance-delivery
    study_version: secfix-pilot-2026-11-30
- item_key: phase-evaluation
  phase: evaluation
  phases_covered: not shown
  text: Not shown. The statement sits on the about page, but this channel is the guidance itself, and
    no evaluation function of the guidance is evidenced. The about page is a separate channel in the upstream
    record.
  answer_type: not public from the sources checked
  claim_numbers: []
  outcome_references:
  - job: channels-listed
    run_item_key: company
    result_item_key: channel-expert-guidance-delivery
    study_version: secfix-pilot-2026-11-30
- item_key: phase-purchase
  phase: purchase
  phases_covered: not shown
  text: Not shown. No purchase function of the expert guidance is evidenced.
  answer_type: not public from the sources checked
  claim_numbers: []
  outcome_references:
  - job: channels-listed
    run_item_key: company
    result_item_key: channel-expert-guidance-delivery
    study_version: secfix-pilot-2026-11-30
- item_key: phase-delivery
  phase: delivery
  phases_covered: asserted
  text: Asserted by Secfix. The company claims its experts guide customers from kickoff to certificate,
    a stated delivery route run by the company. Delivery was not inspected, so this is Secfix wording
    only.
  answer_type: claimed
  claim_numbers:
  - 17
  outcome_references:
  - job: channels-listed
    run_item_key: company
    result_item_key: channel-expert-guidance-delivery
    study_version: secfix-pilot-2026-11-30
- item_key: phase-after-sales
  phase: after sales
  phases_covered: inferred
  text: Inferred. The upstream record calls the route a delivery and support route, and guidance from
    kickoff onward would continue after purchase. Premises are claim 17 and the upstream label; the rule
    is that ongoing guidance after kickoff is post-purchase support. Support after the certificate is
    not stated.
  answer_type: inferred
  claim_numbers:
  - 17
  outcome_references:
  - job: channels-listed
    run_item_key: company
    result_item_key: channel-expert-guidance-delivery
    study_version: secfix-pilot-2026-11-30

```

Limits:

- Not shown means not evidenced for this channel, not absent from the business.
- Delivery is a company assertion; no customer or third-party evidence.
- Post-certificate support is not stated.
- Not-shown phases cite the upstream channel record as coverage, not as a positive claim.

Research requests (what is missing):

- {'missing_fact': 'What the expert guidance includes before purchase and after certification, and any customer-side confirmation', 'source_sought': 'Secfix service descriptions, onboarding or support pages, customer statements', 'affected_decision': 'whether the channel also covers evaluation, purchase or after sales beyond the inference', 'stop_condition': 'service pages read, or documented absence on the pages checked'}

Claims cited:

- claim 17: Secfix claims expert guidance from kickoff to certificate. (https://www.secfix.com/about-us)

Earlier outcomes cited:

- channels-listed / company / item channel-expert-guidance-delivery

## Outcome for: channel-website-product-pages

Status: **partial**

Reasoning:

Bound to channel channel-website-product-pages, an owned homepage route. The channels-listed outcome describes it as presenting the offer, feature list and integrations, supported by claims 1 and 3, and classes it as an evaluation route that is not shown to be an acquisition source. Each phase was tested separately against these visible functions. Only evaluation has affirmative evidence. The other four are marked not shown, which is a statement about this channel and the pages read, not about the business. No cross-channel gap judgment is made here.

Result:

```yaml
coverage: 'One phase-coverage record for the owned homepage channel. Five phases checked: awareness, evaluation,
  purchase, delivery, after sales. Only evaluation has evidence for this channel.'
items:
- item_key: channel-website-product-pages-phase-coverage
  text: The homepage channel presents the offer, its features and its integrations, which is shown as
    an evaluation function. Awareness, purchase, delivery and after sales are not shown for this channel;
    not shown does not mean the phase is absent from the business.
  answer_type: observed
  claim_numbers:
  - 1
  - 3
  outcome_references:
  - job: channels-listed
    run_item_key: company
    result_item_key: channel-website-product-pages
    study_version: secfix-pilot-2026-11-30
  phases_covered:
    awareness: 'not shown: no evidence that customers arrive through this page'
    evaluation: 'shown: the page lists the offer (claim 1) and features such as employee compliance (claim
      3); page presence observed, effectiveness not tested'
    purchase: 'not shown for this channel: the book-demo route is a separate channel item, channel-book-demo-route'
    delivery: 'not shown for this channel: the claimed expert guidance is a separate channel item, channel-expert-guidance-delivery'
    after_sales: 'not shown: no support or renewal function on this channel is evidenced'
phases_covered:
  awareness: not shown
  evaluation: shown
  purchase: not shown for this channel
  delivery: not shown for this channel
  after_sales: not shown

```

Limits:

- Page presence is observed; traffic, effectiveness and exclusivity are not evidenced.
- Not shown for awareness does not mean the company has no awareness channel.
- The pricing page was inaccessible, so a self-service purchase function on the website is neither seen nor ruled out.
- Only five pages were read directly; this is not a full research run.

Research requests (what is missing):

- {'missing_fact': 'Awareness and acquisition sources that lead customers to the website', 'source_sought': 'Secfix social, press, partner and referral pages, third-party mentions', 'affected_decision': 'whether the website channel also covers awareness', 'stop_condition': 'one source per route found, or documented absence on the pages checked'}
- {'missing_fact': 'Pricing and purchase route on the website', 'source_sought': 'Secfix pricing page by a retrievable route', 'affected_decision': 'whether the website channel covers purchase', 'stop_condition': 'page read, or documented failed retrieval'}

Claims cited:

- claim 1: Secfix describes compliance automation paired with expert support. (https://www.secfix.com/)
- claim 3: The homepage lists employee compliance as an offered feature. (https://www.secfix.com/)

Earlier outcomes cited:

- channels-listed / company / item channel-website-product-pages

## Rejected attempts

- channel-website-product-pages:  "mapping values are not allowed here",
            self.get_mark())
yaml.scanner.ScannerError: mapping values are not allowed here
  in "<unicode string>", line 104, column 157:
     ... ly evaluation has direct support: the page content is observed,  ... 
                                         ^
- channel-website-product-pages: FAIL: Input changed after execution started; retry against current snapshot
