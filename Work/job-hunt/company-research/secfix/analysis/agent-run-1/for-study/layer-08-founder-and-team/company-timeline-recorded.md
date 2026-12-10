# company-timeline-recorded

Layer 8: Founder and team. Shape: labelled_list. Status: done.

## What the job asks

When I look at the company's past, I want to record dated events such as founding, funding, launches and pivots, so I can see how it got here.

Success rule:

- each event has date, source and tier
- founding, funding, launches and pivots all appear when found

Reads: funding-history-recorded, leaders-listed

## The fixed prompt (what the worker was told)

```yaml
role: You record dated events in the company's past.
definitions: []
input_contract:
  required_outcomes:
  - funding-history-recorded
  - leaders-listed
  selection: Same company, business model and study version. Load every relevant repeated item for each
    named dependency, retaining parent keys; never select one arbitrary child.
  additional_sources:
  - research_log for coverage and freshness only
  - personal_evidence only for Rahul assessments
reasoning_contract:
  question: When I look at the company's past, I want to record dated events such as founding, funding,
    launches and pivots, so I can see how it got here.
  method:
  - Inventory dated company events from source passages and upstream funding or leader records.
  - Distinguish event date, announcement date and source-check date.
  - Preserve event type and original assertion scope, including pivots, launches and leadership changes.
  - Order chronologically without inferring that adjacent events caused each other.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- Inventory dated company events from source passages and upstream funding or leader records.
- Distinguish event date, announcement date and source-check date.
- Preserve event type and original assertion scope, including pivots, launches and leadership changes.
- Order chronologically without inferring that adjacent events caused each other.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields:
- date
- event_kind
self_check:
- each event has date, source and tier
- founding, funding, launches and pivots all appear when found
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome for: company

Status: **partial**

Reasoning:

Evidence: claim 11 gives the year 2021 from the about page; claim 15 gives a cumulative funding total with no date; the funding outcome confirms no dated round exists in the inputs. The leaders outcome names three co-founders (claims 12 to 14) but every start date is null, so no leadership change or appointment event can be dated and none is recorded. Test: each event needs date, source and tier. Story start meets date (year only), source and tier claimed; the funding total has source and tier but no date, so it fails the date test and is kept as undated. Chronological order: 2021 first, then the undated total; no causal link between them is inferred. Status is partial because founding is only company-asserted and funding has no date.

Result:

```yaml
coverage: Two dated or dateable events found in the 25 logged claims and the upstream funding and leader
  records. Complete for those inputs only. No launch, pivot, financing round, leadership change or acquisition
  event with a date appears in the packet.
items:
- item_key: story-start-2021
  text: Secfix dates its own story to 2021 (about page wording Since 2021). This is a company assertion;
    whether 2021 is the legal founding date is not stated. Event date is the year only; announcement date
    is not given; the page was checked on 2026-11-30.
  answer_type: claimed
  claim_numbers:
  - 11
  outcome_references: []
  date: 2021 (year only, as printed by the company)
  event_kind: founding (company-stated story start; exact founding meaning not confirmed)
- item_key: cumulative-funding-total-claimed
  text: Secfix states a cumulative total of 17 million dollars raised from unnamed European investors.
    This is a company total, not a dated round and not current cash. The event has no date, so it cannot
    be placed on the timeline and is listed after dated events.
  answer_type: claimed
  claim_numbers:
  - 15
  outcome_references:
  - job: funding-history-recorded
    run_item_key: company
    result_item_key: cumulative-total-claimed
    study_version: secfix-pilot-2026-11-30
  date: null
  event_kind: funding

```

Limits:

- Both events rest on one company page (about page); no independent confirmation.
- 2021 is a year only; the exact founding date, legal entity date and registry record are not in the packet.
- The funding total has no round, date or named investor; it cannot be ordered against other events.
- No product launches, pivots or leadership changes were found in the 25 claims; none is claimed absent, only not found in these inputs.
- Publication date of the page is null; the check date is 2026-11-30.

Research requests (what is missing):

- {'missing_fact': 'Dated company events: exact founding date, individual funding rounds with dates, product launches, pivots, leadership changes', 'source_sought': 'company registry record, investor announcements, third-party press, funding databases, company blog or changelog (to be tagged reported by others or claimed)', 'affected_decision': 'whether the timeline can move from two undated or year-only items to a dated, ordered history', 'stop_condition': 'one independent dated source per event, or documented absence'}

Claims cited:

- claim 11: Secfix dates its story to 2021. (https://www.secfix.com/about-us)
- claim 15: Secfix claims seventeen million dollars raised; this is not current cash. (https://www.secfix.com/about-us)

Earlier outcomes cited:

- funding-history-recorded / company / item cumulative-total-claimed
