# headcount-trend-recorded

Layer 3: Money and filings. Shape: labelled_list. Status: done.

## What the job asks

When profile sites and the company show team size, I want to record the headcount at two or more dates, so I can see whether the company hires faster than it earns.

Success rule:

- each count has date and source
- profile site counts are tagged reported by others

Reads: claim-answer-types

## The fixed prompt (what the worker was told)

```yaml
role: You record headcount at dated points.
definitions: []
input_contract:
  required_outcomes:
  - claim-answer-types
  selection: Same company, business model and study version. Load every relevant repeated item for each
    named dependency, retaining parent keys; never select one arbitrary child.
  additional_sources:
  - research_log for coverage and freshness only
  - personal_evidence only for Rahul assessments
reasoning_contract:
  question: When profile sites and the company show team size, I want to record the headcount at two or
    more dates, so I can see whether the company hires faster than it earns.
  method:
  - Inventory dated headcount observations with population and entity scope.
  - Distinguish employees, contractors, platform members and self-reported company size bands.
  - Compare only matching populations, retaining ranges and provenance; profile counts are not payroll
    counts.
  - Return the observation series; do not invent hiring or layoffs to explain a count change.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- Inventory dated headcount observations with population and entity scope.
- Distinguish employees, contractors, platform members and self-reported company size bands.
- Compare only matching populations, retaining ranges and provenance; profile counts are not payroll counts.
- Return the observation series; do not invent hiring or layoffs to explain a count change.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields:
- counted_group
self_check:
- each count has date and source
- profile site counts are tagged reported by others
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome for: company

Status: **partial**

Reasoning:

Inventory: claim 16 is the only headcount observation. It is a company statement, so it stays claimed. The count is an open-ended band for an unspecified group, so it could not be compared with any other observation even if one existed. The job asks for two or more dates; only one exists, so the series is incomplete and no change in size is stated. Claim 15 (funding) and claim 11 (since 2021) are not headcount observations and are not used.

Result:

```yaml
coverage: One dated headcount observation, from the company's own about page. No profile-site count and
  no second date exists in the packet, so no trend can be formed.
items:
- item_key: headcount-company-about-page-2026-11-30
  text: Secfix states a team of more than fifty people across Europe, seen on its about page on 2026-11-30.
    Self-reported size band, not a payroll count. No publication date is on the page, so the date is the
    date seen.
  answer_type: claimed
  claim_numbers:
  - 16
  outcome_references:
  - job: claim-answer-types
    run_item_key: company
    result_item_key: claim-16
    study_version: secfix-pilot-2026-11-30
  counted_group: people across Europe, as worded by the company; whether employees, contractors or others
    is not stated
  date: 2026-11-30 (date seen; page publication date not shown)
  source: Secfix about page (https://www.secfix.com/about-us)
  figure: 50+ (open-ended band, no upper bound)
  reported_by: company itself (not a profile site, so not tagged reported by others)

```

Limits:

- Only one dated observation; no comparison and no trend are possible.
- The figure is a band, 50 or more, with no upper bound.
- The counted group is not specified, and a self-described team size is not a payroll count.
- No profile-site count (for example from a professional network or a company-data site) was read, so none is tagged reported by others.
- No hiring or layoff conclusion is drawn.

Research requests (what is missing):

- {'missing_fact': 'Headcount at one or more other dates, and profile-site counts with their dates', 'source_sought': 'professional network company page, company-data profile sites, archived copies of the Secfix about page, registry filings', 'affected_decision': 'whether a headcount trend can be recorded at all', 'stop_condition': 'at least two dated counts of the same group, or documented absence'}

Claims cited:

- claim 16: Secfix currently describes a team of more than fifty people across Europe. (https://www.secfix.com/about-us)

Earlier outcomes cited:

- claim-answer-types / company / item claim-16

## Rejected attempts

- company: FAIL: Input changed after execution started; retry against current snapshot
