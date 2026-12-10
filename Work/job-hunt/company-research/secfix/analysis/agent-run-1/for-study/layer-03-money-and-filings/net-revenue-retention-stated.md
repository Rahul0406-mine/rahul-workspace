# net-revenue-retention-stated

Layer 3: Money and filings. Shape: figure. Status: done.

## What the job asks

When the company or a filing reports net revenue retention, I want to record it with its period, so I can see whether existing customers spend more or less over time.

Success rule:

- figure with period and who reported it
- or not public

Reads: claim-answer-types

## The fixed prompt (what the worker was told)

```yaml
role: You copy net revenue retention as reported. You do not calculate it.
definitions:
- software_metrics
input_contract:
  required_outcomes:
  - claim-answer-types
  selection: Same company, business model and study version. Load every relevant repeated item for each
    named dependency, retaining parent keys; never select one arbitrary child.
  additional_sources:
  - research_log for coverage and freshness only
  - personal_evidence only for Rahul assessments
reasoning_contract:
  question: When the company or a filing reports net revenue retention, I want to record it with its period,
    so I can see whether existing customers spend more or less over time.
  method:
  - Identify the reported retention figure, beginning cohort, interval and recurring revenue definition.
  - Compare its formula with the named definition; new customers must not enter that cohort measure.
  - Preserve source qualification and distinguish net from gross revenue retention and customer retention.
  - Return the reported scalar with any unresolved definition gaps; do not reconstruct an undisclosed
    cohort from customer logos.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- Identify the reported retention figure, beginning cohort, interval and recurring revenue definition.
- Compare its formula with the named definition; new customers must not enter that cohort measure.
- Preserve source qualification and distinguish net from gross revenue retention and customer retention.
- Return the reported scalar with any unresolved definition gaps; do not reconstruct an undisclosed cohort
  from customer logos.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields:
- formula_given_by_source
self_check:
- figure with period and who reported it
- or not public
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome for: company

Status: **not enough evidence**

Reasoning:

None of the 25 claims reports net revenue retention, gross revenue retention, customer retention or any recurring revenue figure. Claims 18 to 20 are customer story headlines and report customer-side outcomes, not Secfix retention. The figure is recorded as not found in the sources checked, and no figure is calculated or reconstructed from customer logos. Strongest limit: only five Secfix-owned pages were read, with no filings, third-party sources or investor material, so this is not a finding that the figure does not exist.

Result:

```yaml
value: null
unit: null
currency: null
definition: Net revenue retention as defined in software_metrics (starting recurring revenue plus expansion
  minus contraction minus churn, divided by starting recurring revenue, one cohort, one period, excluding
  new customers). No reported figure exists to compare against it.
entity_scope: Secfix
period: null
source_date: null
formula: null
inputs: []
answer_type: not public from the sources checked
formula_given_by_source: null

```

Limits:

- Sources checked were five Secfix pages read directly, plus one inaccessible pricing page; no filings or third-party sources.
- The claim-answer-types outcome states the run is not a completed research library, so not public here means not found in those pages.
- Not reported is not the same as not tracked; nothing here concerns how Secfix measures retention internally.

Research requests (what is missing):

- {'missing_fact': 'Any company or filing statement of net revenue retention with period, cohort and formula', 'source_sought': 'company filings or annual reports, investor announcements, funding press, Secfix blog or press pages', 'affected_decision': 'whether the figure is public and what it says about existing customer spend', 'stop_condition': 'figure found with period and speaker, or documented absence across filings, press and investor pages'}

Earlier outcomes cited:

- claim-answer-types / company / item None

## Rejected attempts

- company: FAIL: Input changed after execution started; retry against current snapshot
