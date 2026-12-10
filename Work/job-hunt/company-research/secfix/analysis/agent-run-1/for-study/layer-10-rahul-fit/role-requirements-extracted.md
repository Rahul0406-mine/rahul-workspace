# role-requirements-extracted

Layer 10: Rahul fit. Shape: labelled_list. Status: done.

## What the job asks

When a posting describes qualifications, I want to inventory its actual requirements, so I can check experience, degree and other conditions separately from responsibilities.

Success rule:

- Every required or preferred qualification is quoted with alternatives, source and stable role-parented item key.

Reads: open-roles-listed

## The fixed prompt (what the worker was told)

```yaml
role: You copy a posting's qualification requirements, kept apart from its responsibilities.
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
  question: When a posting describes qualifications, I want to inventory its actual requirements, so I
    can check experience, degree and other conditions separately from responsibilities.
  method:
  - For role [item], inventory explicit qualification requirements with exact passage and stable requirement
    item key.
  - Separate required from preferred and degree, experience, authorization, language and technical capability.
  - Preserve alternatives and equivalencies; do not convert preferences into hard blockers.
  - Attach role parent and source date so matches cannot leak between postings.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- For role [item], inventory explicit qualification requirements with exact passage and stable requirement
  item key.
- Separate required from preferred and degree, experience, authorization, language and technical capability.
- Preserve alternatives and equivalencies; do not convert preferences into hard blockers.
- Attach role parent and source date so matches cannot leak between postings.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields:
- requirement_kind
- required_or_preferred
- quote
- alternatives
self_check:
- Every required or preferred qualification is quoted with alternatives, source and stable role-parented
  item key.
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

Bound to role role-ashby-posting-59670476. The open-roles-listed outcome records this posting address as unreadable (claim 25: the retrieved page only says that JavaScript must be enabled). No requirement, degree, experience, authorization, language or technical qualification text exists in the packet, so none can be quoted. Inventing requirements from the company homepage or from role title assumptions would break the contract, so the list is left empty and the result extra fields are null.

Result:

```yaml
coverage: 'Empty inventory, reason incomplete: the only retrieved posting page returned a JavaScript-required
  notice, so no qualification text was seen. None found does not apply, because the posting content was
  never read.'
items: []
requirement_kind: null
required_or_preferred: null
quote: null
alternatives: null

```

Limits:

- The page was a script shell; no posting text, role title or date of publication was seen.
- An empty list here means the text was not read, not that the posting has no requirements.
- Whether the role is still open is not established.
- No degree, experience or language condition can be assessed against Rahul from this packet.

Research requests (what is missing):

- {'missing_fact': 'Rendered posting text with qualifications, required and preferred, for this role', 'source_sought': 'rendered Ashby posting page or its public job data for posting 59670476, Secfix careers page', 'affected_decision': 'which requirements the role states and whether any is a hard condition', 'stop_condition': 'posting text read in full, or an explicit closed notice, or two failed retrievals logged'}

Claims cited:

- claim 25: The current retrieved employer page is a JavaScript shell; it does not establish role openness. (https://jobs.ashbyhq.com/secfix/59670476-4f25-48a3-a11e-66c7a72416bf)

Earlier outcomes cited:

- open-roles-listed / company / item role-ashby-posting-59670476
