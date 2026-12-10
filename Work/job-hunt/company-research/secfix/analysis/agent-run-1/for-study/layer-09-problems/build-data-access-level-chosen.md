# build-data-access-level-chosen

Layer 9: Problems. Shape: one_choice. Status: not reached.

## What the job asks

When I know the data a build needs, I want to choose the highest access level that exists, from real company data to public proxies to synthetic events, so I can state what the build can and cannot prove.

Success rule:

- Selected level supports the actual test with per-field provenance; unavailable meaningful test returns not enough evidence.

Reads: build-data-needed-listed

## The fixed prompt (what the worker was told)

```yaml
role: You choose the highest data access level that exists.
definitions: []
input_contract:
  required_outcomes:
  - build-data-needed-listed
  selection: Same company, business model and study version. Bind [item] with its parent keys; same-scope
    parents and matching child records only. Pair runs load both candidates.
  additional_sources:
  - research_log for coverage and freshness only
  - personal_evidence only for Rahul assessments
reasoning_contract:
  question: When I know the data a build needs, I want to choose the highest access level that exists,
    from real company data to public proxies to synthetic events, so I can state what the build can and
    cannot prove.
  method:
  - For build [item], inspect availability and permission for every required input.
  - Real company data requires actual authorized access to all critical data; public proxies require explicit
    proxy limitations; synthetic events require a justified simulation design.
  - Choose the level that can support the stated test, not an automatic highest label. Mixed inputs retain
    per-field provenance.
  - If no available level can test the claimed outcome, return not enough evidence rather than automatically
    defaulting to synthetic.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- For build [item], inspect availability and permission for every required input.
- Real company data requires actual authorized access to all critical data; public proxies require explicit
  proxy limitations; synthetic events require a justified simulation design.
- Choose the level that can support the stated test, not an automatic highest label. Mixed inputs retain
  per-field provenance.
- If no available level can test the claimed outcome, return not enough evidence rather than automatically
  defaulting to synthetic.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields: []
self_check:
- Selected level supports the actual test with per-field provenance; unavailable meaningful test returns
  not enough evidence.
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
- Confirm the run item and every cited child have matching parent scope keys.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome

No outcome yet.
