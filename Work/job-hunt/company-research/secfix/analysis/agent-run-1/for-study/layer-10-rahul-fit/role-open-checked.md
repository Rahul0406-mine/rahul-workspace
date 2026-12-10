# role-open-checked

Layer 10: Rahul fit. Shape: yes_no_unknown. Status: done.

## What the job asks

When I have found a role, I want to check whether it is open on the employer's own board today, so I can avoid spending time on a closed role.

Success rule:

- yes, no or unknown, with link, date and time of the check

Reads: open-roles-listed

## The fixed prompt (what the worker was told)

```yaml
role: You check whether a role is open on the employer's own board now.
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
  question: When I have found a role, I want to check whether it is open on the employer's own board today,
    so I can avoid spending time on a closed role.
  method:
  - For role [item], inspect latest logged employer listing, application-route evidence and checked time.
  - Yes means employer listing and available application route are supported as of that check, not confirmed
    hiring intent.
  - No requires explicit closure or equivalent authoritative confirmation; inaccessible, removed without
    context or stale evidence gives unknown and refresh request.
  - Do not submit or interact with application forms; record freshness limits.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- For role [item], inspect latest logged employer listing, application-route evidence and checked time.
- Yes means employer listing and available application route are supported as of that check, not confirmed
  hiring intent.
- No requires explicit closure or equivalent authoritative confirmation; inaccessible, removed without
  context or stale evidence gives unknown and refresh request.
- Do not submit or interact with application forms; record freshness limits.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields:
- link
- checked_at
self_check:
- yes, no or unknown, with link, date and time of the check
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

Evidence: claim 25 quotes the retrieved page text You need to enable JavaScript to run this app, and the open-roles-listed outcome records the same item as an unreadable page with listing, apply route and closure all unverified. Test: yes needs a supported employer listing and an available application route as of the check; no needs explicit closure or equivalent authoritative confirmation. Neither is present. A script shell is not a closure notice, and an unreadable page is not a listing, so the rule gives unknown with a refresh request. No application form was opened or used.

Result:

```yaml
answer: unknown
reason_line: The employer posting address returned only a JavaScript-required shell, so neither a live
  listing, an application route nor an explicit closure was seen.
link: https://jobs.ashbyhq.com/secfix/59670476-4f25-48a3-a11e-66c7a72416bf
checked_at: '2026-11-30T18:59:52'

```

Limits:

- The check is a single direct read on 2026-11-30 at 18:59:52; it is stale by any later reading.
- No role title, team, workplace or application route was seen.
- The employer board index and the Secfix careers page were not read, so other states of this posting are unknown.
- Even a yes would show listing presence only, not verified hiring intent.

Research requests (what is missing):

- {'missing_fact': 'Rendered role page or board entry showing the listing and application route, or an explicit closed notice', 'source_sought': 'rendered Ashby posting at the same address, the Secfix Ashby board index, the Secfix careers page', 'affected_decision': 'whether the answer moves from unknown to yes or no', 'stop_condition': 'role text and application route read, or an explicit closed notice seen, or two failed retrievals logged'}

Claims cited:

- claim 25: The current retrieved employer page is a JavaScript shell; it does not establish role openness. (https://jobs.ashbyhq.com/secfix/59670476-4f25-48a3-a11e-66c7a72416bf)

Earlier outcomes cited:

- open-roles-listed / company / item role-ashby-posting-59670476
