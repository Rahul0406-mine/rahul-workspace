# company-one-sentence

Layer 2: Business model. Shape: one_sentence. Status: done.

## What the job asks

When I start reading a new company, I want to say in one sentence what it sells and to whom, so I can give every later job the same starting point.

Success rule:

- At most 30 words; every factual proposition has evidence and its original provenance; no promotional claim becomes fact.

Reads: claim-answer-types

## The fixed prompt (what the worker was told)

```yaml
role: You write one plain sentence. You use only observed claims.
definitions: []
input_contract:
  required_outcomes:
  - claim-answer-types
  selection: Same company, business model and study version. Load every relevant repeated item for each
    named dependency, retaining parent keys; never select one arbitrary child.
  additional_sources:
  - research_log for coverage and freshness only
  - personal_evidence only for Rahul assessments
reasoning_contract:
  question: When I start reading a new company, I want to say in one sentence what it sells and to whom,
    so I can give every later job the same starting point.
  method:
  - Extract the offered product or service, intended buyer and concrete customer outcome from scoped claims.
  - State what the company offers to whom in at most 30 words. Preserve attribution where source only
    asserts performance.
  - Trace each factual proposition, not each noun, to its claim and type. Omit marketing adjectives and
    unsupported uniqueness.
  - If buyer or offer remains ambiguous, preserve that uncertainty or return insufficient evidence rather
    than a polished guess.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- Extract the offered product or service, intended buyer and concrete customer outcome from scoped claims.
- State what the company offers to whom in at most 30 words. Preserve attribution where source only asserts
  performance.
- Trace each factual proposition, not each noun, to its claim and type. Omit marketing adjectives and
  unsupported uniqueness.
- If buyer or offer remains ambiguous, preserve that uncertainty or return insufficient evidence rather
  than a polished guess.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields: []
self_check:
- At most 30 words; every factual proposition has evidence and its original provenance; no promotional
  claim becomes fact.
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome for: company

Status: **partial**

Reasoning:

Offer taken from claims 1 and 10, both typed claimed (company assertions), so the sentence opens with "says" and keeps the attribution. The sentence is 25 words. Claims 21 to 24 come from a page with a mid-market label, but no claim states who the buyer is, so a buyer is not named rather than guessed. Customer outcomes (claims 18 to 20) are headline-only company assertions and are left out.

Result:

```yaml
sentence: Secfix says it sells compliance automation for ISO 27001, NIS2 and GDPR, paired with dedicated
  experts, as a compliance platform and CISO team in one.
proposition_trace:
- item_key: proposition-offer-automation-with-experts
  text: Secfix describes automating ISO 27001, NIS2, GDPR and more, paired with dedicated experts. Company
    assertion; page wording only.
  answer_type: claimed
  claim_numbers:
  - 1
  outcome_references:
  - job: claim-answer-types
    run_item_key: company
    result_item_key: claim-1
    study_version: secfix-pilot-2026-11-30
- item_key: proposition-offer-platform-and-ciso-team
  text: Secfix self-describes as a compliance platform and CISO team in one. Self-description, not checked.
  answer_type: claimed
  claim_numbers:
  - 10
  outcome_references:
  - job: claim-answer-types
    run_item_key: company
    result_item_key: claim-10
    study_version: secfix-pilot-2026-11-30
- item_key: proposition-buyer
  text: No intended buyer is stated in the sentence. No claim in the packet states who the buyer is.
  answer_type: not public from the sources checked
  claim_numbers:
  - 1
  outcome_references:
  - job: claim-answer-types
    run_item_key: company
    result_item_key: claim-1
    study_version: secfix-pilot-2026-11-30

```

Limits:

- Every source is a Secfix-owned page, so nothing is independently verified.
- The buyer (to whom) is not stated in any claim, so the sentence covers only what is sold, not to whom.
- The job role says use only observed claims, but every claim describing the offer is typed claimed; the sentence uses them with attribution.
- Diagnostic direct read of five pages, not a completed research library.

Research requests (what is missing):

- {'missing_fact': 'Intended buyer of the offer (company size, role, industry) stated by Secfix', 'source_sought': 'Secfix pages stating who the product is for, such as a customers or ideal buyer statement, or third-party description', 'affected_decision': 'whether the sentence can name a buyer', 'stop_condition': 'one explicit buyer statement read, or documented absence on pages checked'}

Claims cited:

- claim 1: Secfix describes compliance automation paired with expert support. (https://www.secfix.com/)
- claim 10: Secfix describes a combined platform and expert-team offer. (https://www.secfix.com/about-us)

Earlier outcomes cited:

- claim-answer-types / company / item claim-1
- claim-answer-types / company / item claim-10

## Rejected attempts

- company: FAIL: Input changed after execution started; retry against current snapshot
- company: FAIL: ('company-one-sentence', 'company'): proposition trace outcome omitted from outcome provenance
