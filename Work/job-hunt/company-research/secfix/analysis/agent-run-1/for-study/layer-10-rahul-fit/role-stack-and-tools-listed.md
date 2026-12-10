# role-stack-and-tools-listed

Layer 10: Rahul fit. Shape: labelled_list. Status: done.

## What the job asks

When I read a posting, I want to list the tools and stack it names, so I can see what I would work in.

Success rule:

- each tool quoted
- tools implied but not named are tagged inferred

Reads: open-roles-listed

## The fixed prompt (what the worker was told)

```yaml
role: You list the tools and stack the posting names.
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
  question: When I read a posting, I want to list the tools and stack it names, so I can see what I would
    work in.
  method:
  - For role [item], extract tools, languages and systems actually attached to role duties or qualifications.
  - Distinguish required, preferred, currently used and incidental mentions.
  - An inferred tool requirement needs a supporting responsibility and explicit inferred label, never
    the same status as named requirement.
  - Return scoped inventory; company technology elsewhere does not establish this role tool demand.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- For role [item], extract tools, languages and systems actually attached to role duties or qualifications.
- Distinguish required, preferred, currently used and incidental mentions.
- An inferred tool requirement needs a supporting responsibility and explicit inferred label, never the
  same status as named requirement.
- Return scoped inventory; company technology elsewhere does not establish this role tool demand.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields:
- quote
self_check:
- each tool quoted
- tools implied but not named are tagged inferred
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

Evidence: claim 25 shows the page was a script shell, and the open-roles-listed outcome records the role content as unseen. Test: a listed tool must be quoted from the posting and attached to a duty or qualification; an inferred tool needs a supporting responsibility and an inferred label. There is no posting text and no extracted responsibility, so neither a named nor an inferred tool is supported. Cloud and identity providers on the company homepage (claims 8 and 9) describe the company product and, under the method, do not establish this role's tool demand, so they are not listed. The list is empty and the extra field quote is null.

Result:

```yaml
coverage: Incomplete. The posting address was opened once and returned only a JavaScript-required notice.
  No tool, language or system attached to this role was read, and no responsibility exists from which
  a tool could be inferred. This is not a finding that the role names no tools.
items: []
quote: null

```

Limits:

- Empty because the source was unreadable, not because the role names no tools.
- Required, preferred and incidental mentions could not be distinguished.
- Company technology elsewhere on the site is not evidence of this role's stack.
- One retrieval on 2026-11-30; no rendered copy exists.

Research requests (what is missing):

- {'missing_fact': 'Full rendered posting text naming tools, languages and systems for the role', 'source_sought': 'rendered Ashby posting at the same address, the Secfix Ashby board index, Secfix careers page', 'affected_decision': 'whether any tool can be quoted or inferred for this role', 'stop_condition': 'posting text read and saved, or an explicit closed notice, or two failed retrievals logged'}

Claims cited:

- claim 25: The current retrieved employer page is a JavaScript shell; it does not establish role openness. (https://jobs.ashbyhq.com/secfix/59670476-4f25-48a3-a11e-66c7a72416bf)

Earlier outcomes cited:

- open-roles-listed / company / item role-ashby-posting-59670476
