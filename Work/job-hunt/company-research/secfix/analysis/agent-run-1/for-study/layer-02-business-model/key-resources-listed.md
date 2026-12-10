# key-resources-listed

Layer 2: Business model. Shape: labelled_list. Status: done.

## What the job asks

When I know the promises, channels and revenue streams, I want to list the resources the model cannot run without, so I can see what a rival or a build would have to match.

Success rule:

- each resource is tagged physical, intellectual, human or financial
- each ties to a value proposition, channel, relationship or revenue stream

Reads: value-propositions-listed, channels-listed, revenue-streams-listed

## The fixed prompt (what the worker was told)

```yaml
role: You list what the model cannot run without, as shown or strongly implied.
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
  question: When I know the promises, channels and revenue streams, I want to list the resources the model
    cannot run without, so I can see what a rival or a build would have to match.
  method:
  - Trace each promise, channel and revenue stream to the physical, intellectual, human or financial resource
    it requires.
  - Distinguish disclosed resource from analytical necessity; the latter is inferred and does not establish
    ownership, adequacy or exclusivity.
  - Name the specific resource and the supported function, not broad labels such as data or people without
    context.
  - Include only relevant resources and retain unknown owner or access conditions.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- Trace each promise, channel and revenue stream to the physical, intellectual, human or financial resource
  it requires.
- Distinguish disclosed resource from analytical necessity; the latter is inferred and does not establish
  ownership, adequacy or exclusivity.
- Name the specific resource and the supported function, not broad labels such as data or people without
  context.
- Include only relevant resources and retain unknown owner or access conditions.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields:
- kind
- tied_to
self_check:
- each resource is tagged physical, intellectual, human or financial
- each ties to a value proposition, channel, relationship or revenue stream
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome for: company

Status: **partial**

Reasoning:

Each listed promise and channel was traced to the resource it needs. The expert team, platform and control set are named in Secfix wording, so they are disclosed resources (claimed, not verified). The integration access resource is an analytical necessity for the automation promise and is marked inferred; it does not establish ownership, adequacy or exclusivity. Revenue streams are empty (revenue-streams-listed has no items, pricing inaccessible), so no resource could be tied to a revenue stream. The 17 million dollars raised (claim 15) is a financial claim but is not current cash and ties to no promise, channel or stream, so it is not listed as a resource. Claim 16 (50+ people) does not say the people are experts, so it is not used for the expert team. Strongest limit: all disclosed resources are company assertions.

Result:

```yaml
coverage: Four resources are listed from the promises and channels in the packet. Revenue streams are
  an empty list (pricing page inaccessible), so no resource is tied to a revenue stream. No physical or
  financial resource is listed. Coverage is limited to the 25 logged claims from a direct read of five
  pages.
items:
- item_key: resource-expert-team
  text: Dedicated compliance experts and a CISO team that guide customers from kickoff to certificate.
    Disclosed by Secfix as part of the offer; headcount, qualifications and capacity are not evidenced.
  answer_type: claimed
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
  - job: channels-listed
    run_item_key: company
    result_item_key: channel-expert-guidance-delivery
    study_version: secfix-pilot-2026-11-30
  kind: human
  tied_to:
  - promise-platform-and-expert-team
  - promise-guidance-kickoff-to-certificate
  - channel-expert-guidance-delivery
- item_key: resource-compliance-platform
  text: The compliance automation software platform that automates ISO 27001, NIS2 and GDPR work and offers
    features such as an automated checklist. The platform is disclosed by Secfix; who owns the code and
    its adequacy are not evidenced.
  answer_type: claimed
  claim_numbers:
  - 1
  - 4
  - 10
  outcome_references:
  - job: value-propositions-listed
    run_item_key: company
    result_item_key: promise-automation-with-experts
    study_version: secfix-pilot-2026-11-30
  - job: value-propositions-listed
    run_item_key: company
    result_item_key: promise-platform-and-expert-team
    study_version: secfix-pilot-2026-11-30
  - job: channels-listed
    run_item_key: company
    result_item_key: channel-website-product-pages
    study_version: secfix-pilot-2026-11-30
  kind: intellectual
  tied_to:
  - promise-automation-with-experts
  - promise-platform-and-expert-team
  - channel-website-product-pages
- item_key: resource-shared-control-set
  text: A shared set of compliance controls that is reused across frameworks. Marketed by Secfix; its
    content, size and ownership are not evidenced.
  answer_type: claimed
  claim_numbers:
  - 21
  outcome_references:
  - job: value-propositions-listed
    run_item_key: company
    result_item_key: promise-one-control-set
    study_version: secfix-pilot-2026-11-30
  kind: intellectual
  tied_to:
  - promise-one-control-set
- item_key: resource-integration-access
  text: Technical access to customer cloud and identity systems (AWS, Google Cloud, Azure, Microsoft 365,
    Azure AD, Google Workspace), which the listed integrations would need. Existence of the integrations
    is claimed; that they are a resource the model cannot run without is an inference from the automation
    promise. Access terms and ownership of the connectors are unknown.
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
  kind: intellectual
  tied_to:
  - promise-automation-with-experts

```

Limits:

- All disclosed resources are Secfix assertions; ownership, adequacy and exclusivity are not evidenced.
- No physical resource is evidenced or listed; none is assumed.
- No financial resource is listed: the claimed 17 million dollars is not current cash and cannot be tied to a promise, channel or revenue stream here.
- Revenue streams are an empty, incomplete list, so resources needed to capture revenue are unknown.
- The integration access resource is inferred, not disclosed as a resource.

Research requests (what is missing):

- {'missing_fact': 'How Secfix charges and what it bills for, so resources can be tied to revenue streams', 'source_sought': 'rendered pricing page or archived copy', 'affected_decision': 'whether any resource ties to a revenue stream', 'stop_condition': 'pricing text read, or documented that no pricing is public'}
- {'missing_fact': 'Size, qualification and role of the expert team and who builds and owns the platform', 'source_sought': 'team and careers pages, customer story text', 'affected_decision': 'adequacy and ownership of the human and intellectual resources', 'stop_condition': 'source read, or documented absence'}

Claims cited:

- claim 1: Secfix describes compliance automation paired with expert support. (https://www.secfix.com/)
- claim 4: The homepage lists an automated checklist as an offered feature. (https://www.secfix.com/)
- claim 8: Secfix lists cloud provider integrations. (https://www.secfix.com/)
- claim 9: Secfix lists identity provider integrations. (https://www.secfix.com/)
- claim 10: Secfix describes a combined platform and expert-team offer. (https://www.secfix.com/about-us)
- claim 17: Secfix claims expert guidance from kickoff to certificate. (https://www.secfix.com/about-us)
- claim 21: Secfix markets reuse of a control set across frameworks. (https://www.secfix.com/solutions/mid-market)

Earlier outcomes cited:

- value-propositions-listed / company / item promise-platform-and-expert-team
- value-propositions-listed / company / item promise-guidance-kickoff-to-certificate
- value-propositions-listed / company / item promise-automation-with-experts
- value-propositions-listed / company / item promise-one-control-set
- channels-listed / company / item channel-expert-guidance-delivery
- channels-listed / company / item channel-website-product-pages
- revenue-streams-listed / company / item None

## Rejected attempts

- company: FAIL: ('key-resources-listed', 'company'): missing claim_numbers; FAIL: ('key-resources-listed', 'company'): missing outcome_references
