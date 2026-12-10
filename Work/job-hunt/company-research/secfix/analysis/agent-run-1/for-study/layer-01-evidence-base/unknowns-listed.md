# unknowns-listed

Layer 1: Evidence base. Shape: labelled_list. Status: done.

## What the job asks

When some information slots come back empty, I want to list each with the queries that were run, so I can tell not public apart from not searched.

Success rule:

- Every applicable research slot has a coverage state, query references and access limits; not applicable and not searched are distinct.

Reads: claim-answer-types

## The fixed prompt (what the worker was told)

```yaml
role: You are the gap keeper. You tell not public apart from not searched.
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
  question: When some information slots come back empty, I want to list each with the queries that were
    run, so I can tell not public apart from not searched.
  method:
  - Compare every applicable fixed research slot with the actual logged queries and slot result.
  - Distinguish found, partly found, searched without result, inaccessible, not searched and not applicable.
  - Verify the library-specific query order and absence conditions; two searches alone do not establish
    an exhaustive search. An inapplicable filing slot needs the applicability reason, not invented searches.
  - Return coverage gaps with query references, access limits and the missing fact; not public means not
    found in sources checked, never nonexistent.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- Compare every applicable fixed research slot with the actual logged queries and slot result.
- Distinguish found, partly found, searched without result, inaccessible, not searched and not applicable.
- Verify the library-specific query order and absence conditions; two searches alone do not establish
  an exhaustive search. An inapplicable filing slot needs the applicability reason, not invented searches.
- Return coverage gaps with query references, access limits and the missing fact; not public means not
  found in sources checked, never nonexistent.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields:
- slot
- queries_run
- searches
- kind_of_unknown
self_check:
- Every applicable research slot has a coverage state, query references and access limits; not applicable
  and not searched are distinct.
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome for: company

Status: **partial**

Reasoning:

Test: compare each slot in the research log with its logged query and result. All six logged slots used the single query reference diagnostic-direct-read, a direct URL read, not a search, so no library query order or absence condition was followed. Four slots returned readable page content, one returned an unreadable script shell, one was inaccessible. Slot results are empty, so no slot has a recorded absence finding. The strongest limit: nothing here shows any fact is not public, because no slot had an exhaustive search.

Result:

```yaml
coverage: Six research slots appear in the research log, each with one direct URL read and no search query.
  Slot results are empty, and the log states this is not a completed forty-two-slot research run. Every
  slot outside those six has no logged query.
items:
- item_key: slot-website-and-product-pages
  text: Found. The homepage was opened and read by direct URL. No search query was run for this slot.
  answer_type: observed
  claim_numbers:
  - 1
  - 2
  outcome_references:
  - job: claim-answer-types
    run_item_key: company
    result_item_key: claim-1
    study_version: secfix-pilot-2026-11-30
  slot: website-and-product-pages
  queries_run:
  - diagnostic-direct-read
  searches: No search. One direct read of https://www.secfix.com/, opened and read, retrieved 2026-11-30.
  kind_of_unknown: not an unknown; found (direct read only, library query order not followed)
- item_key: slot-about-page
  text: Found. The about page was opened and read by direct URL. No search query was run for this slot.
  answer_type: observed
  claim_numbers:
  - 10
  - 11
  - 16
  outcome_references:
  - job: claim-answer-types
    run_item_key: company
    result_item_key: claim-10
    study_version: secfix-pilot-2026-11-30
  slot: about-page
  queries_run:
  - diagnostic-direct-read
  searches: No search. One direct read of https://www.secfix.com/about-us, opened and read, retrieved
    2026-11-30.
  kind_of_unknown: not an unknown; found (direct read only)
- item_key: slot-testimonials
  text: Partly found. The customers page was opened and read, but the claims rest on three story headlines
    only. Story text and customer-side statements were not read.
  answer_type: observed
  claim_numbers:
  - 18
  - 19
  - 20
  outcome_references:
  - job: claim-answer-types
    run_item_key: company
    result_item_key: claim-18
    study_version: secfix-pilot-2026-11-30
  slot: testimonials
  queries_run:
  - diagnostic-direct-read
  searches: No search. One direct read of https://www.secfix.com/customers, opened and read, retrieved
    2026-11-30.
  kind_of_unknown: partly found; story text and customer confirmation not read
- item_key: slot-stated-customers-and-icp
  text: Found on one page only. The mid-market solutions page was opened and read. No other page for this
    slot was logged.
  answer_type: observed
  claim_numbers:
  - 21
  - 22
  - 23
  - 24
  outcome_references:
  - job: claim-answer-types
    run_item_key: company
    result_item_key: claim-24
    study_version: secfix-pilot-2026-11-30
  slot: stated-customers-and-icp
  queries_run:
  - diagnostic-direct-read
  searches: No search. One direct read of https://www.secfix.com/solutions/mid-market, opened and read,
    retrieved 2026-11-30.
  kind_of_unknown: found on one page; other pages and third-party sources not checked
- item_key: slot-job-posting
  text: Searched without usable result. The employer posting URL was opened but returned only a JavaScript-required
    notice. Role content and application route were not seen. This is an unreadable page, not a closed
    role and not a missing role.
  answer_type: observed
  claim_numbers:
  - 25
  outcome_references:
  - job: claim-answer-types
    run_item_key: company
    result_item_key: claim-25
    study_version: secfix-pilot-2026-11-30
  slot: job-posting
  queries_run:
  - diagnostic-direct-read
  searches: No search. One direct read of the Ashby posting URL, marked not useful, retrieved 2026-11-30.
  kind_of_unknown: unreadable page (script shell); no board listing or aggregator check logged
- item_key: slot-pricing
  text: Inaccessible. A direct read of the pricing page failed. This is not evidence that pricing is hidden
    behind contact sales and not evidence that no pricing exists.
  answer_type: observed
  claim_numbers: []
  outcome_references:
  - job: claim-answer-types
    run_item_key: company
    result_item_key: null
    study_version: secfix-pilot-2026-11-30
  slot: pricing
  queries_run:
  - diagnostic-direct-read
  searches: No search. One direct read of https://www.secfix.com/pricing, retrieval inaccessible, 2026-11-30.
  kind_of_unknown: inaccessible (retrieval failed); not a finding of not public
- item_key: slots-not-in-research-log
  text: Not searched. All other slots of the fixed research library have no logged query and no slot result.
    Their names are not in this packet, so they cannot be listed individually here.
  answer_type: inferred
  claim_numbers: []
  outcome_references:
  - job: claim-answer-types
    run_item_key: company
    result_item_key: null
    study_version: secfix-pilot-2026-11-30
  slot: all other slots of the fixed research library (names not in packet)
  queries_run: []
  searches: None logged. The research log states no search query or research gate is claimed.
  kind_of_unknown: not searched

```

Limits:

- Slot coverage is read from the packet research log, which lists six slots and no slot results.
- Names of the remaining slots of the forty-two-slot library are not in the packet, so they are grouped in one item.
- Not public cannot be assigned to any slot; two searches alone would not establish it and none were run.
- The answer type for logged coverage states follows the observed logged state; the contract has no type for coverage states.

Research requests (what is missing):

- {'missing_fact': 'Slot results and search queries for every slot of the fixed research library', 'source_sought': 'the research library run for Secfix with its query order', 'affected_decision': 'which empty slots are not public and which are not searched', 'stop_condition': 'every applicable slot has a logged state, or is marked not applicable with a reason'}
- {'missing_fact': 'Pricing page content', 'source_sought': 'Secfix pricing page by a retrievable route or a third-party description', 'affected_decision': 'whether pricing is public, behind contact sales, or unknown', 'stop_condition': 'page read, or documented failed retrieval by two routes'}

Claims cited:

- claim 1: Secfix describes compliance automation paired with expert support. (https://www.secfix.com/)
- claim 2: Homepage exposes a book-demo route. (https://www.secfix.com/)
- claim 10: Secfix describes a combined platform and expert-team offer. (https://www.secfix.com/about-us)
- claim 11: Secfix dates its story to 2021. (https://www.secfix.com/about-us)
- claim 16: Secfix currently describes a team of more than fifty people across Europe. (https://www.secfix.com/about-us)
- claim 18: A selected company-published Fastgen story links certification to enterprise sales and claims two months. (https://www.secfix.com/customers)
- claim 19: A selected company-published detoxi story links certification to partnerships. (https://www.secfix.com/customers)
- claim 20: A selected company-published Brand Leadership story claims reduced questionnaire time. (https://www.secfix.com/customers)
- claim 21: Secfix markets reuse of a control set across frameworks. (https://www.secfix.com/solutions/mid-market)
- claim 22: Secfix markets separate compliance programs within a group. (https://www.secfix.com/solutions/mid-market)
- claim 23: Secfix markets recurring work coordination for ongoing audit readiness. (https://www.secfix.com/solutions/mid-market)
- claim 24: The marketed collaboration spans several internal functions. (https://www.secfix.com/solutions/mid-market)
- claim 25: The current retrieved employer page is a JavaScript shell; it does not establish role openness. (https://jobs.ashbyhq.com/secfix/59670476-4f25-48a3-a11e-66c7a72416bf)

Earlier outcomes cited:

- claim-answer-types / company / item None

## Rejected attempts

- company: FAIL: Input changed after execution started; retry against current snapshot
