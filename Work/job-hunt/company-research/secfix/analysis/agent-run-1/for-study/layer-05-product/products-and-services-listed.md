# products-and-services-listed

Layer 5: Product. Shape: labelled_list. Status: done.

## What the job asks

When I read the product pages, documentation and screens, I want to list each product, service and feature, so I can know exactly what is on offer and not only what is promised.

Success rule:

- Offer inventory distinguishes shipped, announced, optional and proposed items with source provenance.

Reads: value-propositions-listed

## The fixed prompt (what the worker was told)

```yaml
role: You list what is on offer, as seen.
definitions:
- value_proposition_canvas
input_contract:
  required_outcomes:
  - value-propositions-listed
  selection: Same company, business model and study version. Load every relevant repeated item for each
    named dependency, retaining parent keys; never select one arbitrary child.
  additional_sources:
  - research_log for coverage and freshness only
  - personal_evidence only for Rahul assessments
reasoning_contract:
  question: When I read the product pages, documentation and screens, I want to list each product, service
    and feature, so I can know exactly what is on offer and not only what is promised.
  method:
  - Inventory the actual offered products and services with their distinct feature records.
  - Distinguish shipped, announced, beta, optional integration and proposed roadmap item.
  - Record source date, product scope and free or paid status only as disclosed.
  - Do not treat a feature name as proof that its advertised benefit works.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- Inventory the actual offered products and services with their distinct feature records.
- Distinguish shipped, announced, beta, optional integration and proposed roadmap item.
- Record source date, product scope and free or paid status only as disclosed.
- Do not treat a feature name as proof that its advertised benefit works.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields:
- free_or_paid
self_check:
- Offer inventory distinguishes shipped, announced, optional and proposed items with source provenance.
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome for: company

Status: **partial**

Reasoning:

Test: an offer item is a product, service, feature or integration the company itself lists on a page that was opened and read. Claims 1 and 10 give the platform and expert offer, claim 17 the expert guidance service, claims 3 to 7 five feature names, claims 8 and 9 the integrations, and claims 21 to 23 three marketed capabilities from the mid-market page. Every item is a company assertion, so each is claimed. Left out on purpose: claim 2 is a demo route, not an offer; claims 11 to 16 are history, people, funding and headcount; claims 18 to 20 are customer story headlines that describe results, not offers; claim 24 lists internal functions; claim 25 is a script shell notice and shows no offer. Shipped, announced, beta and proposed status is not given in any claim, so no item is labelled shipped or beta. A feature name is not treated as proof that its benefit works.

Result:

```yaml
free_or_paid: null
items:
- item_key: offer-compliance-automation-platform
  text: Compliance automation software for named frameworks (ISO 27001, NIS2, GDPR and more), as described
    by the company. Shipped or announced status is not stated on the page.
  answer_type: claimed
  offer_status: listed by the company, status not stated
  free_or_paid: not disclosed
  claim_numbers:
  - 1
  - 10
  outcome_references:
  - job: value-propositions-listed
    run_item_key: company
    result_item_key: promise-automation-with-experts
    study_version: secfix-pilot-2026-11-30
- item_key: offer-expert-support-service
  text: Dedicated expert support and a CISO team paired with the platform, with guidance claimed from
    kickoff to certificate. This is a service, described by the company; delivery was not tested.
  answer_type: claimed
  offer_status: listed by the company, status not stated
  free_or_paid: not disclosed
  claim_numbers:
  - 1
  - 10
  - 17
  outcome_references:
  - job: value-propositions-listed
    run_item_key: company
    result_item_key: promise-platform-and-expert-team
    study_version: secfix-pilot-2026-11-30
  - job: value-propositions-listed
    run_item_key: company
    result_item_key: promise-guidance-kickoff-to-certificate
    study_version: secfix-pilot-2026-11-30
- item_key: feature-employee-compliance
  text: The homepage lists Employee Compliance as an offered feature. Its function is not described in
    the captured text.
  answer_type: claimed
  offer_status: listed by the company, status not stated
  free_or_paid: not disclosed
  claim_numbers:
  - 3
  outcome_references: []
- item_key: feature-automated-checklist
  text: The homepage lists Automated Checklist as an offered feature. Its function is not described in
    the captured text.
  answer_type: claimed
  offer_status: listed by the company, status not stated
  free_or_paid: not disclosed
  claim_numbers:
  - 4
  outcome_references: []
- item_key: feature-vendor-management
  text: The homepage lists Vendor Management as an offered feature. Its function is not described in the
    captured text.
  answer_type: claimed
  offer_status: listed by the company, status not stated
  free_or_paid: not disclosed
  claim_numbers:
  - 5
  outcome_references: []
- item_key: feature-risk-management
  text: The homepage lists Risk Management as an offered feature. Its function is not described in the
    captured text.
  answer_type: claimed
  offer_status: listed by the company, status not stated
  free_or_paid: not disclosed
  claim_numbers:
  - 6
  outcome_references: []
- item_key: feature-policy-management
  text: The homepage lists Policy Management as an offered feature. Its function is not described in the
    captured text.
  answer_type: claimed
  offer_status: listed by the company, status not stated
  free_or_paid: not disclosed
  claim_numbers:
  - 7
  outcome_references: []
- item_key: feature-shared-control-set
  text: Marketed reuse of one control set across every framework, from the mid-market solutions page.
    A marketed capability, not tested.
  answer_type: claimed
  offer_status: marketed, status not stated
  free_or_paid: not disclosed
  claim_numbers:
  - 21
  outcome_references:
  - job: value-propositions-listed
    run_item_key: company
    result_item_key: promise-one-control-set
    study_version: secfix-pilot-2026-11-30
- item_key: feature-separate-programs-per-unit
  text: Marketed ability to run a distinct compliance program for each subsidiary, product or business
    unit, from the mid-market solutions page. A marketed capability, not tested.
  answer_type: claimed
  offer_status: marketed, status not stated
  free_or_paid: not disclosed
  claim_numbers:
  - 22
  outcome_references:
  - job: value-propositions-listed
    run_item_key: company
    result_item_key: promise-separate-programs-per-unit
    study_version: secfix-pilot-2026-11-30
- item_key: feature-recurring-work-tracking
  text: Marketed scheduling, assigning and tracking of recurring compliance work, from the mid-market
    solutions page. A marketed capability, not tested.
  answer_type: claimed
  offer_status: marketed, status not stated
  free_or_paid: not disclosed
  claim_numbers:
  - 23
  outcome_references:
  - job: value-propositions-listed
    run_item_key: company
    result_item_key: promise-recurring-work-tracked
    study_version: secfix-pilot-2026-11-30
- item_key: integration-cloud-providers
  text: 'Listed cloud provider integrations: AWS, Google Cloud and Azure. Treated as optional integrations;
    depth and availability are not stated.'
  answer_type: claimed
  offer_status: optional integration, listed
  free_or_paid: not disclosed
  claim_numbers:
  - 8
  outcome_references: []
- item_key: integration-identity-providers
  text: 'Listed identity provider integrations: Microsoft 365, Azure AD and Google Workspace. Treated
    as optional integrations; depth and availability are not stated.'
  answer_type: claimed
  offer_status: optional integration, listed
  free_or_paid: not disclosed
  claim_numbers:
  - 9
  outcome_references: []

```

Limits:

- All items are company assertions from five directly read pages; none was tested, and the pricing page was inaccessible.
- Shipped, announced, beta and roadmap status is not stated in the claims, so the inventory cannot separate them.
- Free or paid status is not disclosed for any item; the top-level free_or_paid is null.
- Feature records for claims 3 to 7 hold names only; what each feature does is not captured.
- Publication dates are null; all wording is as seen on 2026-11-30. The inventory is complete for the 25 logged claims only.

Research requests (what is missing):

- {'missing_fact': 'Product and feature descriptions, release status and any beta or roadmap labels for each listed feature', 'source_sought': 'product pages, documentation, changelog or help centre of Secfix', 'affected_decision': 'whether each item can be marked shipped, beta, announced or proposed', 'stop_condition': 'status quoted per item, or documented absence'}
- {'missing_fact': 'Free or paid status and pricing for each product, service and integration', 'source_sought': 'pricing page (inaccessible in this run) or sales statement', 'affected_decision': 'free_or_paid value for each item', 'stop_condition': 'price or plan wording quoted, or documented as contact sales only'}

Claims cited:

- claim 1: Secfix describes compliance automation paired with expert support. (https://www.secfix.com/)
- claim 3: The homepage lists employee compliance as an offered feature. (https://www.secfix.com/)
- claim 4: The homepage lists an automated checklist as an offered feature. (https://www.secfix.com/)
- claim 5: The homepage lists vendor management as an offered feature. (https://www.secfix.com/)
- claim 6: The homepage lists risk management as an offered feature. (https://www.secfix.com/)
- claim 7: The homepage lists policy management as an offered feature. (https://www.secfix.com/)
- claim 8: Secfix lists cloud provider integrations. (https://www.secfix.com/)
- claim 9: Secfix lists identity provider integrations. (https://www.secfix.com/)
- claim 10: Secfix describes a combined platform and expert-team offer. (https://www.secfix.com/about-us)
- claim 17: Secfix claims expert guidance from kickoff to certificate. (https://www.secfix.com/about-us)
- claim 21: Secfix markets reuse of a control set across frameworks. (https://www.secfix.com/solutions/mid-market)
- claim 22: Secfix markets separate compliance programs within a group. (https://www.secfix.com/solutions/mid-market)
- claim 23: Secfix markets recurring work coordination for ongoing audit readiness. (https://www.secfix.com/solutions/mid-market)

Earlier outcomes cited:

- value-propositions-listed / company / item promise-automation-with-experts
- value-propositions-listed / company / item promise-platform-and-expert-team
- value-propositions-listed / company / item promise-guidance-kickoff-to-certificate
- value-propositions-listed / company / item promise-one-control-set
- value-propositions-listed / company / item promise-separate-programs-per-unit
- value-propositions-listed / company / item promise-recurring-work-tracked
