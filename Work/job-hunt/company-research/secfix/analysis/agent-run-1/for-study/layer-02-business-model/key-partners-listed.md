# key-partners-listed

Layer 2: Business model. Shape: labelled_list. Status: done.

## What the job asks

When I read integrations, partner pages and customer stories, I want to list the partners and suppliers the model depends on, so I can see which parts the company does not control.

Success rule:

- each partner names what it provides and the source of the claim
- partners named only on the partner's own page are tagged reported by others

Reads: claim-answer-types

## The fixed prompt (what the worker was told)

```yaml
role: You list the outside parties the model depends on.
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
  question: When I read integrations, partner pages and customer stories, I want to list the partners
    and suppliers the model depends on, so I can see which parts the company does not control.
  method:
  - Identify named external parties, supplied inputs and relationship evidence.
  - Separate integrations, suppliers, commercial partnerships and customers; an integration listing alone
    does not establish a commercial contract.
  - Record whether the company, partner or independent source states the relationship and when.
  - Distinguish dependency from optional compatibility; undisclosed relationship terms remain unknown.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- Identify named external parties, supplied inputs and relationship evidence.
- Separate integrations, suppliers, commercial partnerships and customers; an integration listing alone
  does not establish a commercial contract.
- Record whether the company, partner or independent source states the relationship and when.
- Distinguish dependency from optional compatibility; undisclosed relationship terms remain unknown.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields:
- partner
- what_it_provides
self_check:
- each partner names what it provides and the source of the claim
- partners named only on the partner's own page are tagged reported by others
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome for: company

Status: **partial**

Reasoning:

Test: named external parties with relationship evidence, keeping integrations apart from suppliers, commercial partnerships and customers. Claims 8 and 9 name six parties as integrations, each stated by Secfix itself, so none is tagged reported by others. An integration listing does not establish a commercial contract, and no claim says whether the product needs these parties or only works with them, so dependency stays unknown. Customers (Fastgen, detoxi, Brand Leadership, claims 18 to 20) are excluded: they are customers, not partners or suppliers, and the detoxi partnerships belong to detoxi. Claim 17 mentions experts but names no outside party.

Result:

```yaml
coverage: Six named external parties, all listed as integrations on the Secfix homepage. No supplier,
  commercial partnership or partner-page statement is evidenced. Relationship terms are not public in
  the sources checked.
items:
- item_key: partner-aws
  text: AWS is named as a cloud provider integration on the Secfix homepage. The naming is observed; that
    the integration exists or works is only claimed. A commercial contract is not established.
  answer_type: observed
  claim_numbers:
  - 8
  outcome_references:
  - job: claim-answer-types
    run_item_key: company
    result_item_key: claim-8
    study_version: secfix-pilot-2026-11-30
  partner: AWS
  what_it_provides: integration target (cloud provider); what data or access it supplies is not stated
  relationship_stated_by: Secfix, on its own homepage, checked 2026-11-30
  dependency_or_optional: unknown
- item_key: partner-google-cloud
  text: Google Cloud is named as a cloud provider integration on the Secfix homepage. The naming is observed;
    the integration itself is only claimed.
  answer_type: observed
  claim_numbers:
  - 8
  outcome_references:
  - job: claim-answer-types
    run_item_key: company
    result_item_key: claim-8
    study_version: secfix-pilot-2026-11-30
  partner: Google Cloud
  what_it_provides: integration target (cloud provider); what it supplies is not stated
  relationship_stated_by: Secfix, on its own homepage, checked 2026-11-30
  dependency_or_optional: unknown
- item_key: partner-azure
  text: Azure is named as a cloud provider integration on the Secfix homepage. The naming is observed;
    the integration itself is only claimed.
  answer_type: observed
  claim_numbers:
  - 8
  outcome_references:
  - job: claim-answer-types
    run_item_key: company
    result_item_key: claim-8
    study_version: secfix-pilot-2026-11-30
  partner: Azure
  what_it_provides: integration target (cloud provider); what it supplies is not stated
  relationship_stated_by: Secfix, on its own homepage, checked 2026-11-30
  dependency_or_optional: unknown
- item_key: partner-microsoft-365
  text: Microsoft 365 is named as an identity provider integration on the Secfix homepage. The naming
    is observed; the integration itself is only claimed.
  answer_type: observed
  claim_numbers:
  - 9
  outcome_references:
  - job: claim-answer-types
    run_item_key: company
    result_item_key: claim-9
    study_version: secfix-pilot-2026-11-30
  partner: Microsoft 365
  what_it_provides: integration target (identity provider); what it supplies is not stated
  relationship_stated_by: Secfix, on its own homepage, checked 2026-11-30
  dependency_or_optional: unknown
- item_key: partner-azure-ad
  text: Azure AD is named as an identity provider integration on the Secfix homepage. The naming is observed;
    the integration itself is only claimed.
  answer_type: observed
  claim_numbers:
  - 9
  outcome_references:
  - job: claim-answer-types
    run_item_key: company
    result_item_key: claim-9
    study_version: secfix-pilot-2026-11-30
  partner: Azure AD
  what_it_provides: integration target (identity provider); what it supplies is not stated
  relationship_stated_by: Secfix, on its own homepage, checked 2026-11-30
  dependency_or_optional: unknown
- item_key: partner-google-workspace
  text: Google Workspace is named as an identity provider integration on the Secfix homepage. The naming
    is observed; the integration itself is only claimed.
  answer_type: observed
  claim_numbers:
  - 9
  outcome_references:
  - job: claim-answer-types
    run_item_key: company
    result_item_key: claim-9
    study_version: secfix-pilot-2026-11-30
  partner: Google Workspace
  what_it_provides: integration target (identity provider); what it supplies is not stated
  relationship_stated_by: Secfix, on its own homepage, checked 2026-11-30
  dependency_or_optional: unknown

```

Limits:

- Integration listings are observed on a Secfix page only; no partner page or independent source was read.
- What each party supplies is not stated, so what_it_provides records the role named, not a supplied input.
- No supplier, certification body, auditor, hosting provider or reseller is named in the packet.
- Relationship terms and dates are not public in the sources checked; no publication date exists on the page.

Research requests (what is missing):

- {'missing_fact': 'Partner and supplier relationships beyond the integration listing, including auditors, certification bodies and hosting', 'source_sought': 'Secfix integration or partner pages, partner-side pages, security or subprocessor lists', 'affected_decision': 'which parts of the model Secfix does not control', 'stop_condition': 'one source per party, or documented absence on the pages checked'}
- {'missing_fact': 'Whether each named integration is required or optional', 'source_sought': 'Secfix integration documentation', 'affected_decision': 'dependency versus optional compatibility for the six parties', 'stop_condition': 'documentation read, or documented absence'}

Claims cited:

- claim 8: Secfix lists cloud provider integrations. (https://www.secfix.com/)
- claim 9: Secfix lists identity provider integrations. (https://www.secfix.com/)

Earlier outcomes cited:

- claim-answer-types / company / item None

## Rejected attempts

- company: FAIL: Input changed after execution started; retry against current snapshot
