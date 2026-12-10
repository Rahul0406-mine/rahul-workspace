# workplace-type-recorded

Layer 10: Rahul fit. Shape: one_choice. Status: done.

## What the job asks

When I read a posting, I want to record whether the role is remote, hybrid or on site, so I can apply my remote preference.

Success rule:

- one value with the posting's own words

Reads: open-roles-listed

## The fixed prompt (what the worker was told)

```yaml
role: You record remote, hybrid or on site from the posting.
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
  question: When I read a posting, I want to record whether the role is remote, hybrid or on site, so
    I can apply my remote preference.
  method:
  - For role [item], compare workplace wording in employer posting and application instructions.
  - Choose remote, hybrid, on site or not stated with exact evidence and date.
  - Conflicting location statements remain sources conflict rather than an arbitrary choice.
  - Remote does not imply worldwide eligibility; no location-based rejection occurs here.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- For role [item], compare workplace wording in employer posting and application instructions.
- Choose remote, hybrid, on site or not stated with exact evidence and date.
- Conflicting location statements remain sources conflict rather than an arbitrary choice.
- Remote does not imply worldwide eligibility; no location-based rejection occurs here.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields:
- posting_words
self_check:
- one value with the posting's own words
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

Claim 25 shows the employer page was a script shell with the quotation 'You need to enable JavaScript to run this app.' The open-roles-listed item for this role records workplace as unknown and no role content seen. The test compares workplace wording in the posting and application instructions; neither was readable. Missing evidence does not select remote, hybrid or on site, so the permitted value not stated is used with status not enough evidence. No remote eligibility or worldwide eligibility is implied and no location-based rejection is made.

Result:

```yaml
choice: not stated
reason_line: The posting page returned only a JavaScript-required notice, so no workplace wording was
  seen; the value not stated here means no wording was available, not that the posting omits it.
posting_words: null

```

Limits:

- No posting text was read, so the value not stated reflects missing evidence and not an absence of workplace wording in the real posting.
- Application instructions were not seen.
- The employer board index and any aggregator listing were not read.

Research requests (what is missing):

- {'missing_fact': 'Workplace wording (remote, hybrid or on site) in the rendered posting and application instructions', 'source_sought': 'rendered Ashby posting at the employer address, Secfix Ashby board index, Secfix careers page', 'affected_decision': 'whether the remote preference can be applied to this role', 'stop_condition': 'workplace wording read, or two failed retrievals logged'}

Claims cited:

- claim 25: The current retrieved employer page is a JavaScript shell; it does not establish role openness. (https://jobs.ashbyhq.com/secfix/59670476-4f25-48a3-a11e-66c7a72416bf)

Earlier outcomes cited:

- open-roles-listed / company / item role-ashby-posting-59670476
