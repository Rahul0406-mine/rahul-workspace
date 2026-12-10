# role-responsibilities-extracted

Layer 10: Rahul fit. Shape: labelled_list. Status: done.

## What the job asks

When I read a posting, I want to extract the responsibilities in its own words, so I can judge the role by what it does.

Success rule:

- each responsibility quoted

Reads: open-roles-listed

## The fixed prompt (what the worker was told)

```yaml
role: You copy the responsibilities of one role in the posting's own words.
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
  question: When I read a posting, I want to extract the responsibilities in its own words, so I can judge
    the role by what it does.
  method:
  - For role [item], extract distinct responsibility passages with exact source locators.
  - Separate duties from qualifications, company history and employee benefits.
  - Preserve required scope, seniority and ownership language; short excerpts reference complete saved
    text.
  - Incomplete or noisy source leaves an extraction limit, not a reconstructed plausible responsibility.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- For role [item], extract distinct responsibility passages with exact source locators.
- Separate duties from qualifications, company history and employee benefits.
- Preserve required scope, seniority and ownership language; short excerpts reference complete saved text.
- Incomplete or noisy source leaves an extraction limit, not a reconstructed plausible responsibility.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields:
- quote
self_check:
- each responsibility quoted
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

Evidence: claim 25 quotes the retrieved page as a script shell, and the open-roles-listed outcome records role title, team and workplace as unknown and the page as unreadable. Test: each responsibility must be a quoted passage from the posting with a locator. The only text read is the JavaScript notice, which is not a duty. The method forbids reconstructing a plausible responsibility from a missing source, so the list is empty and the extra field quote is null. Company marketing claims on other pages describe the product, not this role, and are not used as duties.

Result:

```yaml
coverage: Incomplete. The posting address was opened once and returned only a JavaScript-required notice.
  No responsibility text was read, so no responsibility can be extracted. This is not a finding that the
  role has no stated responsibilities.
items: []
quote: null

```

Limits:

- Empty because the source was unreadable, not because the role lists no duties.
- No role title, seniority, ownership language or required scope is known.
- One retrieval on 2026-11-30; no second attempt or rendered copy exists.
- Duties, qualifications and benefits could not be separated because no posting text was seen.

Research requests (what is missing):

- {'missing_fact': 'Full rendered posting text including responsibilities, with locators', 'source_sought': 'rendered Ashby posting at the same address, the Secfix Ashby board index, Secfix careers page', 'affected_decision': 'whether any responsibilities can be quoted and the role judged by what it does', 'stop_condition': 'posting text read and saved, or an explicit closed notice, or two failed retrievals logged'}

Claims cited:

- claim 25: The current retrieved employer page is a JavaScript shell; it does not establish role openness. (https://jobs.ashbyhq.com/secfix/59670476-4f25-48a3-a11e-66c7a72416bf)

Earlier outcomes cited:

- open-roles-listed / company / item role-ashby-posting-59670476
