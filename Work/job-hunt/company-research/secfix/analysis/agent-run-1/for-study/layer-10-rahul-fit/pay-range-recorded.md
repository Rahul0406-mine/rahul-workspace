# pay-range-recorded

Layer 10: Rahul fit. Shape: figure. Status: done.

## What the job asks

When a posting or a source states pay, I want to record the range with currency and period, so I can tag roles under 60 thousand a year without rejecting them.

Success rule:

- range or not stated; converted figure labelled inferred

Reads: open-roles-listed

## The fixed prompt (what the worker was told)

```yaml
role: You record the pay range as stated.
definitions: []
input_contract:
  required_outcomes:
  - open-roles-listed
  selection: Same company, business model and study version. Bind [item] with its parent keys; same-scope
    parents and matching child records only. Pair runs load both candidates.
  additional_sources:
  - research_log for coverage and freshness only
  - personal_evidence only for Rahul assessments
reasoning_contract:
  question: When a posting or a source states pay, I want to record the range with currency and period,
    so I can tag roles under 60 thousand a year without rejecting them.
  method:
  - For role [item], record stated lower and upper base pay, currency, period and employment basis; scalar
    value remains null for a range.
  - Separate base, variable compensation, equity, total target earnings and third-party estimate.
  - Under-sixty-thousand tag requires a comparable annual currency basis with rate and date if converted;
    overlapping range or missing basis stays qualified.
  - Low pay is tagged, never alone rejected; preserve original currency and do not invent an exchange
    rate.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- For role [item], record stated lower and upper base pay, currency, period and employment basis; scalar
  value remains null for a range.
- Separate base, variable compensation, equity, total target earnings and third-party estimate.
- Under-sixty-thousand tag requires a comparable annual currency basis with rate and date if converted;
  overlapping range or missing basis stays qualified.
- Low pay is tagged, never alone rejected; preserve original currency and do not invent an exchange rate.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields:
- low
- high
- currency
- period
- compensation_kind
- under_sixty_thousand_tag
self_check:
- range or not stated; converted figure labelled inferred
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
- Confirm the run item and every cited child have matching parent scope keys.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome for: role-ashby-posting-59670476

Status: **not enough evidence**

Reasoning:

Claim 25 shows the posting page returned only a script shell, so no pay wording was seen. No other claim states pay for this role. The pricing page retrieval also failed and concerns product pricing, not salary. Without a stated range, currency and period, no value, no conversion and no under sixty thousand tag can be made. The tag is null, not no, and low pay would only be tagged, never rejected.

Result:

```yaml
value: null
unit: null
currency: null
definition: Stated lower and upper base pay for this role with currency and period; scalar value stays
  null for a range.
entity_scope: Secfix, role-ashby-posting-59670476
period: null
source_date: '2026-11-30'
formula: null
inputs: []
answer_type: not public from the sources checked
low: null
high: null
compensation_kind: null
under_sixty_thousand_tag: null

```

Limits:

- The answer_type value is the closest allowed word; the real state is that the posting was unreadable, so pay could not be checked at all.
- The figure shape field period and the packet extra field period share one name, so a single period key is written (null) and serves both; currency likewise.
- No third-party salary estimate was in the packet.

Research requests (what is missing):

- {'missing_fact': 'Stated base pay range, currency, period and employment basis in the rendered posting', 'source_sought': 'rendered Ashby posting at the employer address', 'affected_decision': 'whether the role should carry the under sixty thousand tag', 'stop_condition': 'pay wording read, or the page shows no pay after a successful read, or two failed retrievals logged'}

Claims cited:

- claim 25: The current retrieved employer page is a JavaScript shell; it does not establish role openness. (https://jobs.ashbyhq.com/secfix/59670476-4f25-48a3-a11e-66c7a72416bf)

Earlier outcomes cited:

- open-roles-listed / company / item role-ashby-posting-59670476
