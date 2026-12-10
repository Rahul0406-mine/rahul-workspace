# competitors-listed

Layer 6: Vertical and industry. Shape: labelled_list. Status: not reached.

## What the job asks

When I know the category and what segments consider instead, I want to list the companies selling the same job to the same segment, so I can know who the buyer compares against.

Success rule:

- each competitor names the segment it shares
- found by two or more independent sources or tagged single source

Reads: category-named, segment-consideration-set

## The fixed prompt (what the worker was told)

```yaml
role: You list companies selling the same job to the same segment.
definitions:
- five_forces
input_contract:
  required_outcomes:
  - category-named
  - segment-consideration-set
  selection: Same company, business model and study version. Load every relevant repeated item for each
    named dependency, retaining parent keys; never select one arbitrary child.
  additional_sources:
  - research_log for coverage and freshness only
  - personal_evidence only for Rahul assessments
reasoning_contract:
  question: When I know the category and what segments consider instead, I want to list the companies
    selling the same job to the same segment, so I can know who the buyer compares against.
  method:
  - Identify vendors serving the same core customer job with a comparable solution in the scoped market.
  - Retain leaders and broader incumbents; record product similarity, customer overlap and company-stage
    similarity separately.
  - A directory mention alone is a discovery lead, not verified competitive overlap; copied articles are
    not independent sources.
  - Return evidence-backed competitor inventory with uncertainty, without arbitrary source-count or stage
    exclusions.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- Identify vendors serving the same core customer job with a comparable solution in the scoped market.
- Retain leaders and broader incumbents; record product similarity, customer overlap and company-stage
  similarity separately.
- A directory mention alone is a discovery lead, not verified competitive overlap; copied articles are
  not independent sources.
- Return evidence-backed competitor inventory with uncertainty, without arbitrary source-count or stage
  exclusions.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields:
- segment_shared
- sources_count
self_check:
- each competitor names the segment it shares
- found by two or more independent sources or tagged single source
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome

No outcome yet.
