# claim-answer-types

Layer 1: Evidence base. Shape: labelled_list. Status: done.

## What the job asks

When research has logged claims from many sources, I want to give every claim one answer type, so I can know how strong each piece is before any layer uses it.

Success rule:

- Every raw claim is classified by what its evidence establishes; opening a page never verifies its performance assertions.

Reads: nothing (starts from the claims)

## The fixed prompt (what the worker was told)

```yaml
role: You are the evidence clerk for one company study. You label claims; you add no facts.
definitions: []
input_contract:
  required_outcomes: []
  selection: Same company, business model and study version. Load every relevant repeated item for each
    named dependency, retaining parent keys; never select one arbitrary child.
  additional_sources:
  - research_log for coverage and freshness only
  - personal_evidence only for Rahul assessments
reasoning_contract:
  question: When research has logged claims from many sources, I want to give every claim one answer type,
    so I can know how strong each piece is before any layer uses it.
  method:
  - Inventory all raw claim numbers and distinguish the supporting passage from its truth.
  - Label directly inspected artifact properties observed only within what was inspected; a price printed
    on a page can be observed, but a promise of savings remains claimed.
  - Label self-reported revenue, customer outcomes and intentions claimed; identify the person or company
    asserting them. Independent third-party statements are reported by others unless the exact underlying
    behavior was inspected.
  - Label analytical conclusions inferred with premises. Keep conflicts as separate source claims plus
    a conflict relationship. Missing public information belongs to coverage, not a fabricated factual
    claim.
  - Return one classification per raw claim, with retrieval, source date and verification scope. Snippets
    are never direct observation.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- Inventory all raw claim numbers and distinguish the supporting passage from its truth.
- Label directly inspected artifact properties observed only within what was inspected; a price printed
  on a page can be observed, but a promise of savings remains claimed.
- Label self-reported revenue, customer outcomes and intentions claimed; identify the person or company
  asserting them. Independent third-party statements are reported by others unless the exact underlying
  behavior was inspected.
- Label analytical conclusions inferred with premises. Keep conflicts as separate source claims plus a
  conflict relationship. Missing public information belongs to coverage, not a fabricated factual claim.
- Return one classification per raw claim, with retrieval, source date and verification scope. Snippets
  are never direct observation.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields:
- source_page_or_product
- date_seen
self_check:
- Every raw claim is classified by what its evidence establishes; opening a page never verifies its performance
  assertions.
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome for: company

Status: **supported**

Reasoning:

Inventory: claims 1 to 25, all from Secfix own pages, all opened and read, none a snippet. Test: a property of an inspected page (a route, a listed name, returned page text) is observed; a statement about what the product does, what customers achieved, funding, headcount, history or people is a company assertion and stays claimed. Features and integrations (3 to 9) are observed only as listings on the page, because the claim statements say lists. No claim is reported by others, inferred or in conflict: no third party source and no analytic conclusion is in the packet, and no two claims contradict each other. Strongest limit: every claim has the single speaker Secfix, so no claim is independently verified.

Result:

```yaml
coverage: All 25 raw claims classified, one item per claim. Complete for the 25 logged claims only; the
  research run was a diagnostic direct read of five pages and is not a completed research library, so
  nothing here says other claims do not exist.
items:
- item_key: claim-1
  text: Company assertion about its own offer (automation paired with dedicated experts). Opening the
    page shows what Secfix says, not that the offer performs as described.
  answer_type: claimed
  claim_numbers:
  - 1
  outcome_references: []
  source_page_or_product: Secfix homepage (https://www.secfix.com/)
  date_seen: '2026-11-30'
  retrieval: opened and read
  source_date: not published on the page
  verification_scope: wording of the page only; the offer itself was not inspected
- item_key: claim-2
  text: A book-demo route is printed on the homepage. This is a property of the inspected page. Whether
    the route works was not tested.
  answer_type: observed
  claim_numbers:
  - 2
  outcome_references: []
  source_page_or_product: Secfix homepage (https://www.secfix.com/)
  date_seen: '2026-11-30'
  retrieval: opened and read
  source_date: not published on the page
  verification_scope: presence of the words on the saved page only
- item_key: claim-3
  text: The homepage lists Employee Compliance as a feature. The listing is observed; that the feature
    exists and works is only claimed.
  answer_type: observed
  claim_numbers:
  - 3
  outcome_references: []
  source_page_or_product: Secfix homepage (https://www.secfix.com/), feature list
  date_seen: '2026-11-30'
  retrieval: opened and read
  source_date: not published on the page
  verification_scope: presence of the listing on the saved page only; product was not inspected
- item_key: claim-4
  text: The homepage lists Automated Checklist as a feature. The listing is observed; the feature itself
    is not verified.
  answer_type: observed
  claim_numbers:
  - 4
  outcome_references: []
  source_page_or_product: Secfix homepage (https://www.secfix.com/), feature list
  date_seen: '2026-11-30'
  retrieval: opened and read
  source_date: not published on the page
  verification_scope: presence of the listing on the saved page only; product was not inspected
- item_key: claim-5
  text: The homepage lists Vendor Management as a feature. The listing is observed; the feature itself
    is not verified.
  answer_type: observed
  claim_numbers:
  - 5
  outcome_references: []
  source_page_or_product: Secfix homepage (https://www.secfix.com/), feature list
  date_seen: '2026-11-30'
  retrieval: opened and read
  source_date: not published on the page
  verification_scope: presence of the listing on the saved page only; product was not inspected
- item_key: claim-6
  text: The homepage lists Risk Management as a feature. The listing is observed; the feature itself is
    not verified.
  answer_type: observed
  claim_numbers:
  - 6
  outcome_references: []
  source_page_or_product: Secfix homepage (https://www.secfix.com/), feature list
  date_seen: '2026-11-30'
  retrieval: opened and read
  source_date: not published on the page
  verification_scope: presence of the listing on the saved page only; product was not inspected
- item_key: claim-7
  text: The homepage lists Policy Management as a feature. The listing is observed; the feature itself
    is not verified.
  answer_type: observed
  claim_numbers:
  - 7
  outcome_references: []
  source_page_or_product: Secfix homepage (https://www.secfix.com/), feature list
  date_seen: '2026-11-30'
  retrieval: opened and read
  source_date: not published on the page
  verification_scope: presence of the listing on the saved page only; product was not inspected
- item_key: claim-8
  text: The homepage names AWS, Google Cloud and Azure as integrations. The naming is observed on the
    page; that the integrations exist or work is only claimed.
  answer_type: observed
  claim_numbers:
  - 8
  outcome_references: []
  source_page_or_product: Secfix homepage (https://www.secfix.com/), integrations
  date_seen: '2026-11-30'
  retrieval: opened and read
  source_date: not published on the page
  verification_scope: presence of the names on the saved page only; no integration was tested
- item_key: claim-9
  text: The homepage names Microsoft 365, Azure AD and Google Workspace as integrations. The naming is
    observed; that the integrations exist or work is only claimed.
  answer_type: observed
  claim_numbers:
  - 9
  outcome_references: []
  source_page_or_product: Secfix homepage (https://www.secfix.com/), integrations
  date_seen: '2026-11-30'
  retrieval: opened and read
  source_date: not published on the page
  verification_scope: presence of the names on the saved page only; no integration was tested
- item_key: claim-10
  text: Company self-description as a compliance platform and CISO team in one. Self-description, not
    checked.
  answer_type: claimed
  claim_numbers:
  - 10
  outcome_references: []
  source_page_or_product: Secfix about page (https://www.secfix.com/about-us)
  date_seen: '2026-11-30'
  retrieval: opened and read
  source_date: not published on the page
  verification_scope: wording of the page only
- item_key: claim-11
  text: Company states its story dates to 2021. Founding date or entity history not checked against any
    registry.
  answer_type: claimed
  claim_numbers:
  - 11
  outcome_references: []
  source_page_or_product: Secfix about page (https://www.secfix.com/about-us)
  date_seen: '2026-11-30'
  retrieval: opened and read
  source_date: not published on the page
  verification_scope: wording of the page only
- item_key: claim-12
  text: Secfix names Fabiola Munguia as co-founder and CEO. Company assertion about a person; no independent
    confirmation. Human evidence tier is the company's own statement about the person, not the person's
    verbatim statement.
  answer_type: claimed
  claim_numbers:
  - 12
  outcome_references: []
  source_page_or_product: Secfix about page (https://www.secfix.com/about-us), team section
  date_seen: '2026-11-30'
  retrieval: opened and read
  source_date: not published on the page
  verification_scope: wording of the page only
- item_key: claim-13
  text: Secfix names Grigory Emelianov as co-founder and CTO. Company assertion; no independent confirmation.
  answer_type: claimed
  claim_numbers:
  - 13
  outcome_references: []
  source_page_or_product: Secfix about page (https://www.secfix.com/about-us), team section
  date_seen: '2026-11-30'
  retrieval: opened and read
  source_date: not published on the page
  verification_scope: wording of the page only
- item_key: claim-14
  text: Secfix names Branko Dzakula as co-founder and CISO. Company assertion; no independent confirmation.
  answer_type: claimed
  claim_numbers:
  - 14
  outcome_references: []
  source_page_or_product: Secfix about page (https://www.secfix.com/about-us), team section
  date_seen: '2026-11-30'
  retrieval: opened and read
  source_date: not published on the page
  verification_scope: wording of the page only
- item_key: claim-15
  text: Secfix claims $17M raised. Self-reported funding; not verified with investors or filings, and
    not current cash.
  answer_type: claimed
  claim_numbers:
  - 15
  outcome_references: []
  source_page_or_product: Secfix about page (https://www.secfix.com/about-us)
  date_seen: '2026-11-30'
  retrieval: opened and read
  source_date: not published on the page
  verification_scope: wording of the page only
- item_key: claim-16
  text: Secfix states a team of 50+ people across Europe. Self-reported headcount; not independently counted.
  answer_type: claimed
  claim_numbers:
  - 16
  outcome_references: []
  source_page_or_product: Secfix about page (https://www.secfix.com/about-us)
  date_seen: '2026-11-30'
  retrieval: opened and read
  source_date: not published on the page
  verification_scope: wording of the page only
- item_key: claim-17
  text: Secfix claims experts guide customers from kickoff to certificate. Service assertion; delivery
    not inspected.
  answer_type: claimed
  claim_numbers:
  - 17
  outcome_references: []
  source_page_or_product: Secfix about page (https://www.secfix.com/about-us)
  date_seen: '2026-11-30'
  retrieval: opened and read
  source_date: not published on the page
  verification_scope: wording of the page only
- item_key: claim-18
  text: Company-published Fastgen story headline claims ISO 27001 in 2 months to unlock enterprise sales.
    Self-reported customer outcome; only a headline was read, no customer confirmation.
  answer_type: claimed
  claim_numbers:
  - 18
  outcome_references: []
  source_page_or_product: Secfix customers page (https://www.secfix.com/customers), Fastgen story headline
  date_seen: '2026-11-30'
  retrieval: opened and read
  source_date: not published on the page
  verification_scope: headline wording only; the story itself and the customer were not checked
- item_key: claim-19
  text: Company-published detoxi story headline links ISO 27001 certification to health insurance partnerships.
    Self-reported customer outcome; headline only.
  answer_type: claimed
  claim_numbers:
  - 19
  outcome_references: []
  source_page_or_product: Secfix customers page (https://www.secfix.com/customers), detoxi story headline
  date_seen: '2026-11-30'
  retrieval: opened and read
  source_date: not published on the page
  verification_scope: headline wording only; the story itself and the customer were not checked
- item_key: claim-20
  text: Company-published Brand Leadership story headline claims security questionnaire time cut by over
    50%. Self-reported customer outcome; no method or customer confirmation seen.
  answer_type: claimed
  claim_numbers:
  - 20
  outcome_references: []
  source_page_or_product: Secfix customers page (https://www.secfix.com/customers), Brand Leadership story
    headline
  date_seen: '2026-11-30'
  retrieval: opened and read
  source_date: not published on the page
  verification_scope: headline wording only; the story itself and the customer were not checked
- item_key: claim-21
  text: Marketing statement that every framework runs from one control set. Product-capability assertion,
    not tested.
  answer_type: claimed
  claim_numbers:
  - 21
  outcome_references: []
  source_page_or_product: Secfix mid-market solutions page (https://www.secfix.com/solutions/mid-market)
  date_seen: '2026-11-30'
  retrieval: opened and read
  source_date: not published on the page
  verification_scope: wording of the page only
- item_key: claim-22
  text: Marketing statement that a distinct compliance program can be run per subsidiary, product or business
    unit. Capability assertion, not tested.
  answer_type: claimed
  claim_numbers:
  - 22
  outcome_references: []
  source_page_or_product: Secfix mid-market solutions page (https://www.secfix.com/solutions/mid-market)
  date_seen: '2026-11-30'
  retrieval: opened and read
  source_date: not published on the page
  verification_scope: wording of the page only
- item_key: claim-23
  text: Marketing statement that recurring work is scheduled, assigned and tracked. Capability assertion,
    not tested.
  answer_type: claimed
  claim_numbers:
  - 23
  outcome_references: []
  source_page_or_product: Secfix mid-market solutions page (https://www.secfix.com/solutions/mid-market)
  date_seen: '2026-11-30'
  retrieval: opened and read
  source_date: not published on the page
  verification_scope: wording of the page only
- item_key: claim-24
  text: Marketing statement that collaboration spans compliance, IT, quality management, legal, HR and
    management. Describes the intended audience or use, not observed practice.
  answer_type: claimed
  claim_numbers:
  - 24
  outcome_references: []
  source_page_or_product: Secfix mid-market solutions page (https://www.secfix.com/solutions/mid-market)
  date_seen: '2026-11-30'
  retrieval: opened and read
  source_date: not published on the page
  verification_scope: wording of the page only
- item_key: claim-25
  text: The retrieved employer job page returned only a JavaScript-required notice. That is a direct property
    of the retrieved page. It does not show whether the role is open or closed.
  answer_type: observed
  claim_numbers:
  - 25
  outcome_references: []
  source_page_or_product: Secfix Ashby job page (https://jobs.ashbyhq.com/secfix/59670476-4f25-48a3-a11e-66c7a72416bf)
  date_seen: '2026-11-30'
  retrieval: opened and read
  source_date: not published on the page
  verification_scope: the retrieved script shell only; no role content seen

```

Limits:

- Every source is a Secfix-owned page; there is no third-party source, so reported by others and sources conflict do not appear.
- Observed applies only to what the saved pages show, not to whether the product or route works.
- Publication dates are null for all claims; date_seen is the checked date 2026-11-30 only.
- The customer story claims (18 to 20) rest on headlines only.
- Diagnostic direct read of five pages, not a completed research library; the pricing page was inaccessible, so nothing is said about pricing.
- Claims about named people (12 to 14) are company statements, not the persons' own statements or independent accounts.

Research requests (what is missing):

- {'missing_fact': 'Independent confirmation of funding, headcount and founders', 'source_sought': 'company registry, investor announcements, or third-party press', 'affected_decision': 'whether claims 12 to 16 could move from claimed to reported by others', 'stop_condition': 'one independent source per fact, or documented absence'}
- {'missing_fact': 'Full text and customer confirmation of the Fastgen, detoxi and Brand Leadership stories', 'source_sought': 'the story pages and customer-side statements', 'affected_decision': 'strength of claims 18 to 20', 'stop_condition': 'story text read, or customer statement found or documented absent'}
- {'missing_fact': 'Current role openness and application route', 'source_sought': 'rendered Ashby posting or Secfix careers page', 'affected_decision': 'what claim 25 can support about the role', 'stop_condition': 'role text read or confirmed closed'}

Claims cited:

- claim 1: Secfix describes compliance automation paired with expert support. (https://www.secfix.com/)
- claim 2: Homepage exposes a book-demo route. (https://www.secfix.com/)
- claim 3: The homepage lists employee compliance as an offered feature. (https://www.secfix.com/)
- claim 4: The homepage lists an automated checklist as an offered feature. (https://www.secfix.com/)
- claim 5: The homepage lists vendor management as an offered feature. (https://www.secfix.com/)
- claim 6: The homepage lists risk management as an offered feature. (https://www.secfix.com/)
- claim 7: The homepage lists policy management as an offered feature. (https://www.secfix.com/)
- claim 8: Secfix lists cloud provider integrations. (https://www.secfix.com/)
- claim 9: Secfix lists identity provider integrations. (https://www.secfix.com/)
- claim 10: Secfix describes a combined platform and expert-team offer. (https://www.secfix.com/about-us)
- claim 11: Secfix dates its story to 2021. (https://www.secfix.com/about-us)
- claim 12: Secfix identifies Fabiola Munguia as co-founder and chief executive. (https://www.secfix.com/about-us)
- claim 13: Secfix identifies Grigory Emelianov as co-founder and technology leader. (https://www.secfix.com/about-us)
- claim 14: Secfix identifies Branko Džakula as co-founder and security leader. (https://www.secfix.com/about-us)
- claim 15: Secfix claims seventeen million dollars raised; this is not current cash. (https://www.secfix.com/about-us)
- claim 16: Secfix currently describes a team of more than fifty people across Europe. (https://www.secfix.com/about-us)
- claim 17: Secfix claims expert guidance from kickoff to certificate. (https://www.secfix.com/about-us)
- claim 18: A selected company-published Fastgen story links certification to enterprise sales and claims two months. (https://www.secfix.com/customers)
- claim 19: A selected company-published detoxi story links certification to partnerships. (https://www.secfix.com/customers)
- claim 20: A selected company-published Brand Leadership story claims reduced questionnaire time. (https://www.secfix.com/customers)
- claim 21: Secfix markets reuse of a control set across frameworks. (https://www.secfix.com/solutions/mid-market)
- claim 22: Secfix markets separate compliance programs within a group. (https://www.secfix.com/solutions/mid-market)
- claim 23: Secfix markets recurring work coordination for ongoing audit readiness. (https://www.secfix.com/solutions/mid-market)
- claim 24: The marketed collaboration spans several internal functions. (https://www.secfix.com/solutions/mid-market)
- claim 25: The current retrieved employer page is a JavaScript shell; it does not establish role openness. (https://jobs.ashbyhq.com/secfix/59670476-4f25-48a3-a11e-66c7a72416bf)
