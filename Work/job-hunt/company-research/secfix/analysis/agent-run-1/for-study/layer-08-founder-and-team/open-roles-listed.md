# open-roles-listed

Layer 8: Founder and team. Shape: labelled_list. Status: done.

## What the job asks

When I look at the employer's job board, I want to list every open role with date seen and link, so I can see what the company is trying to add.

Success rule:

- Listing, apply-route, closure and inaccessible states remain distinct; missing page alone is not closed.

Reads: claim-answer-types

## The fixed prompt (what the worker was told)

```yaml
role: You list every open role on the company's own job board.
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
  question: When I look at the employer's job board, I want to list every open role with date seen and
    link, so I can see what the company is trying to add.
  method:
  - Inventory employer postings and other logged role evidence with source, date and exact status.
  - Distinguish employer listing, working application route, aggregator-only listing, explicit closed
    notice and unreadable page.
  - A missing page or inaccessible board does not prove closure. Preserve previously known and uncertain
    roles for later checking.
  - Listing presence does not certify active hiring intent; role-open-checked assesses current evidence
    separately.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- Inventory employer postings and other logged role evidence with source, date and exact status.
- Distinguish employer listing, working application route, aggregator-only listing, explicit closed notice
  and unreadable page.
- A missing page or inaccessible board does not prove closure. Preserve previously known and uncertain
  roles for later checking.
- Listing presence does not certify active hiring intent; role-open-checked assesses current evidence
  separately.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields:
- team
- workplace
- date_seen
- link
- date_closed
self_check:
- Listing, apply-route, closure and inaccessible states remain distinct; missing page alone is not closed.
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome for: company

Status: **not enough evidence**

Reasoning:

Inventory: claim 25 is the only role evidence. The page returned a script shell, so title, team, workplace and apply route are unknown. Under the rule that a missing or unreadable page does not prove closure, date_closed is null and the item is preserved for later checking. Listing presence does not certify active hiring intent and is not assessed here. No other role evidence is in the packet.

Result:

```yaml
coverage: One employer posting address was opened. It returned an unreadable script shell, so no role
  content was seen. The employer job board as a whole and any aggregator listing were not read.
items:
- item_key: role-ashby-posting-59670476
  text: 'An employer-hosted posting address exists and was opened on 2026-11-30, but it returned only
    a JavaScript-required notice. State: unreadable page. This is not a confirmed listing, not a confirmed
    application route and not a closure.'
  answer_type: observed
  claim_numbers:
  - 25
  outcome_references:
  - job: claim-answer-types
    run_item_key: company
    result_item_key: claim-25
    study_version: secfix-pilot-2026-11-30
  team: unknown
  workplace: unknown
  date_seen: '2026-11-30'
  link: https://jobs.ashbyhq.com/secfix/59670476-4f25-48a3-a11e-66c7a72416bf
  date_closed: null
  state: unreadable page; listing, apply route and closure all unverified
  role_title: unknown

```

Limits:

- No role content was seen, so no role is confirmed open.
- The employer job board index was not read, so other open roles are unknown, not absent.
- No aggregator listing was checked.
- The research log marks this read as not useful and the role details and application route as not verified.

Research requests (what is missing):

- {'missing_fact': 'Rendered role text, team, workplace and application route for the posting, and the full list of roles on the employer board', 'source_sought': 'rendered Ashby posting, the Secfix Ashby board index, Secfix careers page', 'affected_decision': 'whether the role is open and what it asks for', 'stop_condition': 'role text read, or the page shows an explicit closed notice, or two failed retrievals logged'}

Claims cited:

- claim 25: The current retrieved employer page is a JavaScript shell; it does not establish role openness. (https://jobs.ashbyhq.com/secfix/59670476-4f25-48a3-a11e-66c7a72416bf)

Earlier outcomes cited:

- claim-answer-types / company / item claim-25

## Rejected attempts

- company: FAIL: Input changed after execution started; retry against current snapshot
