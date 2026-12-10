# leader-backgrounds-recorded

Layer 8: Founder and team. Shape: labelled_list. Status: done.

## What the job asks

When I look at one leader, I want to record their earlier roles and companies, so I can see what they have seen before and what they tend to build.

Success rule:

- each earlier role has company, years and source

Reads: leaders-listed

## The fixed prompt (what the worker was told)

```yaml
role: You record earlier roles of one leader.
definitions: []
input_contract:
  required_outcomes:
  - leaders-listed
  selection: Same company, business model and study version. Bind [item] with its parent keys; same-scope
    parents and matching child records only. Pair runs load both candidates.
  additional_sources:
  - research_log for coverage and freshness only
  - personal_evidence only for Rahul assessments
reasoning_contract:
  question: When I look at one leader, I want to record their earlier roles and companies, so I can see
    what they have seen before and what they tend to build.
  method:
  - For leader [item], inventory earlier roles, organizations and dates with matching identity evidence.
  - Separate confirmed dates from profile ranges and self-reported biography.
  - Do not infer competence, personality or what the person always builds from prior employers.
  - Return dated background record with identity and coverage limits.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- For leader [item], inventory earlier roles, organizations and dates with matching identity evidence.
- Separate confirmed dates from profile ranges and self-reported biography.
- Do not infer competence, personality or what the person always builds from prior employers.
- Return dated background record with identity and coverage limits.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields:
- company
- title
- years
self_check:
- each earlier role has company, years and source
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
- Confirm the run item and every cited child have matching parent scope keys.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome for: leader-fabiola-munguia

Status: **not enough evidence**

Reasoning:

Test: an earlier role needs a company, years and a source tied to this person. The leaders-listed outcome and claim 12 identify her as co-founder and chief executive of Secfix, a company assertion on the about page and a current title, not an earlier role. Claim 11 (Since 2021) dates the company story, not her career, and is not used as a start date. No claim describes any previous employer, title or period, so the list is empty. Empty means no earlier role in the logged evidence, not that none exists. No competence or tendency is inferred.

Result:

```yaml
company: null
title: null
years: null
coverage: 'Checked all 25 logged claims and the leaders-listed outcome for Fabiola Munguia. The only claim
  naming her is claim 12, which gives her current public title and no earlier role, company or years.
  Incomplete: no profile site, registry or third-party source was read.'
items: []

```

Limits:

- The list is empty because no earlier role appears in the 25 logged claims; this is a coverage gap, not evidence of no prior career.
- Her current title rests on one company page and is a company assertion, not independently confirmed.
- No profile site, company registry, press or interview source was read, so no biography is tagged reported by others or self-reported.
- Page publication date is null; title is as seen on 2026-11-30.

Research requests (what is missing):

- {'missing_fact': 'Earlier roles, employers, titles and years for Fabiola Munguia', 'source_sought': 'professional profile site, company registry officer records, investor announcements, third-party interviews or press', 'affected_decision': 'whether any earlier role can be recorded with company, years and source', 'stop_condition': 'one dated source per earlier role with identity match, or documented absence after checking'}

Claims cited:

- claim 12: Secfix identifies Fabiola Munguia as co-founder and chief executive. (https://www.secfix.com/about-us)

Earlier outcomes cited:

- leaders-listed / company / item leader-fabiola-munguia

## Outcome for: leader-grigory-emelianov

Status: **not enough evidence**

Reasoning:

Test: an earlier role needs a company, years and a source tied to this person. The leaders-listed outcome and claim 13 identify him as co-founder and technology leader (page title CTO) of Secfix, a company assertion on the about page and a current title, not an earlier role. Claim 11 (Since 2021) dates the company story, not his career, and is not used as a start date. No claim describes any previous employer, title or period, so the list is empty. Empty means no earlier role in the logged evidence, not that none exists. No competence or tendency is inferred.

Result:

```yaml
company: null
title: null
years: null
coverage: 'Checked all 25 logged claims and the leaders-listed outcome for Grigory Emelianov. The only
  claim naming him is claim 13, which gives his current public title and no earlier role, company or years.
  Incomplete: no profile site, registry or third-party source was read.'
items: []

```

Limits:

- The list is empty because no earlier role appears in the 25 logged claims; this is a coverage gap, not evidence of no prior career.
- His current title rests on one company page and is a company assertion, not independently confirmed.
- No profile site, company registry, press or interview source was read, so no biography is tagged reported by others or self-reported.
- Page publication date is null; title is as seen on 2026-11-30.

Research requests (what is missing):

- {'missing_fact': 'Earlier roles, employers, titles and years for Grigory Emelianov', 'source_sought': 'professional profile site, company registry officer records, investor announcements, third-party interviews or press', 'affected_decision': 'whether any earlier role can be recorded with company, years and source', 'stop_condition': 'one dated source per earlier role with identity match, or documented absence after checking'}

Claims cited:

- claim 13: Secfix identifies Grigory Emelianov as co-founder and technology leader. (https://www.secfix.com/about-us)

Earlier outcomes cited:

- leaders-listed / company / item leader-grigory-emelianov

## Outcome for: leader-branko-dzakula

Status: **not enough evidence**

Reasoning:

Test: an earlier role needs a company, years and a source tied to this person. The leaders-listed outcome and claim 14 identify him as co-founder and security leader (page title CISO) of Secfix, a company assertion on the about page and a current title, not an earlier role. Claim 11 (Since 2021) dates the company story, not his career, and is not used as a start date. No claim describes any previous employer, title or period, so the list is empty. Empty means no earlier role in the logged evidence, not that none exists. No competence or tendency is inferred.

Result:

```yaml
company: null
title: null
years: null
coverage: 'Checked all 25 logged claims and the leaders-listed outcome for Branko Džakula. The only claim
  naming him is claim 14, which gives his current public title and no earlier role, company or years.
  Incomplete: no profile site, registry or third-party source was read.'
items: []

```

Limits:

- The list is empty because no earlier role appears in the 25 logged claims; this is a coverage gap, not evidence of no prior career.
- His current title rests on one company page and is a company assertion, not independently confirmed.
- No profile site, company registry, press or interview source was read, so no biography is tagged reported by others or self-reported.
- Page publication date is null; title is as seen on 2026-11-30.

Research requests (what is missing):

- {'missing_fact': 'Earlier roles, employers, titles and years for Branko Džakula', 'source_sought': 'professional profile site, company registry officer records, investor announcements, third-party interviews or press', 'affected_decision': 'whether any earlier role can be recorded with company, years and source', 'stop_condition': 'one dated source per earlier role with identity match, or documented absence after checking'}

Claims cited:

- claim 14: Secfix identifies Branko Džakula as co-founder and security leader. (https://www.secfix.com/about-us)

Earlier outcomes cited:

- leaders-listed / company / item leader-branko-dzakula
