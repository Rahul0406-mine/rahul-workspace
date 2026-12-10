# leaders-listed

Layer 8: Founder and team. Shape: labelled_list. Status: done.

## What the job asks

When I look for who runs the company, I want to list the founders and senior leaders with role and start date, so I can know who decides.

Success rule:

- each person has role, start date and source
- profile site data tagged reported by others

Reads: claim-answer-types

## The fixed prompt (what the worker was told)

```yaml
role: You list who runs the company, as shown.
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
  question: When I look for who runs the company, I want to list the founders and senior leaders with
    role and start date, so I can know who decides.
  method:
  - Inventory named founders and current leaders using dated source passages.
  - Separate historical from current appointments and legal role from public title; conflicting role dates
    remain visible.
  - Preserve company assertions and third-party provenance.
  - Missing start date stays unstated; do not infer current employment from an old profile.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- Inventory named founders and current leaders using dated source passages.
- Separate historical from current appointments and legal role from public title; conflicting role dates
  remain visible.
- Preserve company assertions and third-party provenance.
- Missing start date stays unstated; do not infer current employment from an old profile.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields:
- name
- role
- start_date
self_check:
- each person has role, start date and source
- profile site data tagged reported by others
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome for: company

Status: **partial**

Reasoning:

Evidence: claims 12, 13 and 14 each quote a name and title from the Secfix about page and are tagged claimed by the claim-answer-types outcome. Test: each person needs a role, a start date and a source. Role and source are present; start date is not stated anywhere. Claim 11 (Since 2021) dates the company story, not any person's appointment, so it is not used as a start date and start_date stays null. Co-founder wording suggests an early role, but that is an inference and is not recorded as a date. The titles are public titles; the legal role is unknown. No profile site data exists in the packet, so none is tagged reported by others. Human evidence for each person is the company's own statement about them; the contract's human_evidence categories have no exact match, so the nearest, secondhand account, is used and noted.

Result:

```yaml
coverage: Three named co-founders listed from the Secfix about page (claims 12, 13, 14). No other senior
  leader appears in the logged claims. Complete for the 25 logged claims only; no profile site or third-party
  source was read, so no person is tagged reported by others.
items:
- item_key: leader-fabiola-munguia
  text: Secfix names Fabiola Munguia as co-founder and chief executive. Company assertion about a person;
    no independent confirmation; current status is as shown on the page read on 2026-11-30.
  answer_type: claimed
  claim_numbers:
  - 12
  outcome_references:
  - job: claim-answer-types
    run_item_key: company
    result_item_key: claim-12
    study_version: secfix-pilot-2026-11-30
  name: Fabiola Munguia
  role: co-founder and chief executive (public title on the Secfix about page; legal role not stated)
  start_date: null
  human_evidence: 'secondhand account: the company''s own page statement about the person, not the person''s
    words and not observed behavior'
- item_key: leader-grigory-emelianov
  text: Secfix names Grigory Emelianov as co-founder and technology leader. Company assertion; no independent
    confirmation.
  answer_type: claimed
  claim_numbers:
  - 13
  outcome_references:
  - job: claim-answer-types
    run_item_key: company
    result_item_key: claim-13
    study_version: secfix-pilot-2026-11-30
  name: Grigory Emelianov
  role: co-founder and technology leader (public title on the Secfix about page; legal role not stated)
  start_date: null
  human_evidence: 'secondhand account: the company''s own page statement about the person, not the person''s
    words and not observed behavior'
- item_key: leader-branko-dzakula
  text: Secfix names Branko Džakula as co-founder and security leader. Company assertion; no independent
    confirmation.
  answer_type: claimed
  claim_numbers:
  - 14
  outcome_references:
  - job: claim-answer-types
    run_item_key: company
    result_item_key: claim-14
    study_version: secfix-pilot-2026-11-30
  name: Branko Džakula
  role: co-founder and security leader (public title on the Secfix about page; legal role not stated)
  start_date: null
  human_evidence: 'secondhand account: the company''s own page statement about the person, not the person''s
    words and not observed behavior'

```

Limits:

- All three entries rest on one company page; no independent confirmation of the people, roles or that they are current.
- Start dates are not stated for any person.
- No senior leaders beyond the three co-founders are in the packet; the team of more than fifty people is not enumerated.
- Public titles only; legal roles (such as registered directors) are unknown.
- Publication date of the page is null; roles are as seen on 2026-11-30.

Research requests (what is missing):

- {'missing_fact': 'Start dates and independent confirmation of roles for the founders, and any other senior leaders', 'source_sought': 'company registry officer records, professional profile sites (to be tagged reported by others), investor announcements, third-party press', 'affected_decision': 'whether start_date can be filled and whether claims 12 to 14 can move from claimed to reported by others', 'stop_condition': 'one independent dated source per person, or documented absence'}

Claims cited:

- claim 12: Secfix identifies Fabiola Munguia as co-founder and chief executive. (https://www.secfix.com/about-us)
- claim 13: Secfix identifies Grigory Emelianov as co-founder and technology leader. (https://www.secfix.com/about-us)
- claim 14: Secfix identifies Branko Džakula as co-founder and security leader. (https://www.secfix.com/about-us)

Earlier outcomes cited:

- claim-answer-types / company / item claim-12
- claim-answer-types / company / item claim-13
- claim-answer-types / company / item claim-14

## Rejected attempts

- company: FAIL: Input changed after execution started; retry against current snapshot
