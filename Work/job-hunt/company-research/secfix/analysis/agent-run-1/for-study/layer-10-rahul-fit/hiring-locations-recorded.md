# hiring-locations-recorded

Layer 10: Rahul fit. Shape: labelled_list. Status: done.

## What the job asks

When a posting or its application form limits where the employer hires, I want to record the countries or regions, so I can apply the remote preference without rejecting on location alone.

Success rule:

- each limit quoted from the posting or the application form, or the words none stated

Reads: open-roles-listed

## The fixed prompt (what the worker was told)

```yaml
role: You record where the employer says it hires.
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
  question: When a posting or its application form limits where the employer hires, I want to record the
    countries or regions, so I can apply the remote preference without rejecting on location alone.
  method:
  - For role [item], extract employer-stated countries, regions, time zones and onsite expectations.
  - Record work authorization, sponsorship and relocation wording separately where stated.
  - A country dropdown is not proof the employer hires in every listed country.
  - Keep absent rules as none stated, preserving source and missing checks; do not fill from another department.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- For role [item], extract employer-stated countries, regions, time zones and onsite expectations.
- Record work authorization, sponsorship and relocation wording separately where stated.
- A country dropdown is not proof the employer hires in every listed country.
- Keep absent rules as none stated, preserving source and missing checks; do not fill from another department.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields:
- quote
- where_found
self_check:
- each limit quoted from the posting or the application form, or the words none stated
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

The list is empty because completeness cannot be established, not because none stated was confirmed. Claim 25 shows an unreadable script shell and the open-roles-listed item records workplace unknown. The about page statement of a team across Europe (claim 16) describes the company team, not this posting, and is not used to fill a hiring location. The quote and where_found fields are null for this reason.

Result:

```yaml
coverage: Incomplete. The only role source, the employer posting address, returned a JavaScript-required
  notice, so no posting text or application form was read. No hiring location limit, time zone, onsite
  expectation, work authorization, sponsorship or relocation wording could be checked.
items: []
quote: null
where_found: null

```

Limits:

- Empty items means no readable evidence, not that the posting states no limits.
- Application form fields were not seen, so a country dropdown or eligibility question could not be checked.
- No location is inferred from other pages or departments.

Research requests (what is missing):

- {'missing_fact': 'Employer-stated countries, regions, time zones, onsite expectations, work authorization, sponsorship and relocation wording in the posting and application form', 'source_sought': 'rendered Ashby posting and its application form, Secfix careers page', 'affected_decision': 'how to record location limits for this role without rejecting on location alone', 'stop_condition': 'posting and form read, or two failed retrievals logged'}

Claims cited:

- claim 25: The current retrieved employer page is a JavaScript shell; it does not establish role openness. (https://jobs.ashbyhq.com/secfix/59670476-4f25-48a3-a11e-66c7a72416bf)

Earlier outcomes cited:

- open-roles-listed / company / item role-ashby-posting-59670476
