# contract-type-recorded

Layer 10: Rahul fit. Shape: one_choice. Status: done.

## What the job asks

When I read a posting, I want to record whether the role is full time, part time, contract or internship, so I can know what kind of work arrangement it is.

Success rule:

- one value from the posting

Reads: open-roles-listed

## The fixed prompt (what the worker was told)

```yaml
role: You record the contract type from the posting.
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
  question: When I read a posting, I want to record whether the role is full time, part time, contract
    or internship, so I can know what kind of work arrangement it is.
  method:
  - For role [item], extract full-time, part-time, contract, freelance or internship terms as distinct
    attributes.
  - Choose the closest supported allowed class but preserve exact wording; internship is not itself a
    weekly-hours classification.
  - A full-time contractor remains contract for exclusion purposes; missing hours or employee status remains
    unknown.
  - No assumption that every internship is allowed regardless of arrangement.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- For role [item], extract full-time, part-time, contract, freelance or internship terms as distinct attributes.
- Choose the closest supported allowed class but preserve exact wording; internship is not itself a weekly-hours
  classification.
- A full-time contractor remains contract for exclusion purposes; missing hours or employee status remains
  unknown.
- No assumption that every internship is allowed regardless of arrangement.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields:
- posting_words
self_check:
- one value from the posting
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

Claim 25 shows the employer page was a script shell. The open-roles-listed item records no role title or content seen. Without posting text there are no full-time, part-time, contract, freelance or internship terms to extract, and hours and employee status are unknown. Missing evidence does not select an allowed class, so the permitted value not stated is used with status not enough evidence.

Result:

```yaml
choice: not stated
reason_line: The posting page returned only a JavaScript-required notice, so no full time, part time,
  contract or internship wording was seen; not stated here means no wording was available.
posting_words: null

```

Limits:

- The value not stated reflects missing evidence and not an absence of contract wording in the real posting.
- Hours, employee status and any contractor arrangement are unknown.
- No internship or contract assumption is made.

Research requests (what is missing):

- {'missing_fact': 'Employment type wording (full time, part time, contract, freelance, internship) in the rendered posting', 'source_sought': 'rendered Ashby posting at the employer address, Secfix careers page', 'affected_decision': 'what kind of work arrangement the role is and whether contract exclusion applies', 'stop_condition': 'employment type wording read, or two failed retrievals logged'}

Claims cited:

- claim 25: The current retrieved employer page is a JavaScript shell; it does not establish role openness. (https://jobs.ashbyhq.com/secfix/59670476-4f25-48a3-a11e-66c7a72416bf)

Earlier outcomes cited:

- open-roles-listed / company / item role-ashby-posting-59670476
