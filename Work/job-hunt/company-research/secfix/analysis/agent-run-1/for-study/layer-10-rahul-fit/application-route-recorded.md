# application-route-recorded

Layer 10: Rahul fit. Shape: labelled_list. Status: done.

## What the job asks

When a role is open, I want to record how one applies, so I can know the exact step I must take.

Success rule:

- board link, form or address, as the posting states

Reads: open-roles-listed

## The fixed prompt (what the worker was told)

```yaml
role: You record how to apply.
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
  question: When a role is open, I want to record how one applies, so I can know the exact step I must
    take.
  method:
  - For role [item], inventory exact employer-stated submission route and required materials or exercises.
  - Preserve channel restrictions, request for a resume or proof, and specific content instructions.
  - Listing a route does not authorize sending, completing an exercise or paying.
  - Unknown route gives targeted evidence request; never invent a contact channel.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- For role [item], inventory exact employer-stated submission route and required materials or exercises.
- Preserve channel restrictions, request for a resume or proof, and specific content instructions.
- Listing a route does not authorize sending, completing an exercise or paying.
- Unknown route gives targeted evidence request; never invent a contact channel.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields:
- route
- required_materials
self_check:
- board link, form or address, as the posting states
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

The list is empty because no employer-stated route could be read. Claim 25 shows a script shell and the open-roles-listed item states the application route is not confirmed. The posting address itself is the link where the role was found, but whether it is the application route is unverified, so it is not recorded as a route. The homepage book-a-demo route (claim 2) is for product demos, not applications, and is not used. No contact channel is invented, and listing a route would not authorize sending anything.

Result:

```yaml
coverage: Incomplete. The only role source, the employer posting address, returned a JavaScript-required
  notice. No submission route, form field, address, required material or exercise was read, and the role
  is not confirmed open.
items: []
route: null
required_materials: null

```

Limits:

- Empty items means no readable evidence, not that no route exists.
- Required materials, resume or proof requests and exercises are unknown.
- The role is not confirmed open, so the premise of this job is unmet.

Research requests (what is missing):

- {'missing_fact': 'Exact submission route, application form fields, required materials and any exercises or channel restrictions for the role', 'source_sought': 'rendered Ashby posting and application form, Secfix careers page', 'affected_decision': 'the exact step Rahul must take to apply', 'stop_condition': 'route and form read, or the page shows an explicit closed notice, or two failed retrievals logged'}

Claims cited:

- claim 25: The current retrieved employer page is a JavaScript shell; it does not establish role openness. (https://jobs.ashbyhq.com/secfix/59670476-4f25-48a3-a11e-66c7a72416bf)

Earlier outcomes cited:

- open-roles-listed / company / item role-ashby-posting-59670476
