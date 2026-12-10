# filings-available-listed

Layer 3: Money and filings. Shape: labelled_list. Status: done.

## What the job asks

When the filing slots of the research have run, I want to list which filings and registers exist, so I can know which money jobs can use primary sources.

Success rule:

- each filing names type, country or register, period and link
- none found lists the slots and queries run

Reads: unknowns-listed

## The fixed prompt (what the worker was told)

```yaml
role: You list which filings and registers exist, with links.
definitions:
- financial_statements
input_contract:
  required_outcomes:
  - unknowns-listed
  selection: Same company, business model and study version. Load every relevant repeated item for each
    named dependency, retaining parent keys; never select one arbitrary child.
  additional_sources:
  - research_log for coverage and freshness only
  - personal_evidence only for Rahul assessments
reasoning_contract:
  question: When the filing slots of the research have run, I want to list which filings and registers
    exist, so I can know which money jobs can use primary sources.
  method:
  - Use filing coverage and logged retrieved documents to inventory actual entity-specific filings.
  - Record legal entity, register, filing type, reporting period, filing date and exact source reference.
  - Distinguish company, parent and subsidiary; a registration entry is not a financial statement.
  - If filings are inapplicable, inaccessible or not found, report that exact state with coverage; draw
    no legal-duty conclusion.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- Use filing coverage and logged retrieved documents to inventory actual entity-specific filings.
- Record legal entity, register, filing type, reporting period, filing date and exact source reference.
- Distinguish company, parent and subsidiary; a registration entry is not a financial statement.
- If filings are inapplicable, inaccessible or not found, report that exact state with coverage; draw
  no legal-duty conclusion.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields:
- filing_type
- register
- period
- link
self_check:
- each filing names type, country or register, period and link
- none found lists the slots and queries run
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome for: company

Status: **not enough evidence**

Reasoning:

The list is empty because the research run logged no filing or register query. The unknowns-listed outcome shows six slots read by direct URL and every other slot of the research library as not searched. The only financial wording in the claims is claim 15 (seventeen million dollars raised, a Secfix website assertion), which is not a filing and names no register or period, so it is not listed. The legal entity and its country of registration are not stated in the packet, so no register can be named. The four extra fields in result are null because the list has no items. No legal-duty conclusion is drawn.

Result:

```yaml
coverage: No filing or register entry is evidenced in any logged claim. The research log holds six slots
  (website and product pages, about page, testimonials, stated customers, job posting, pricing), all run
  as one direct URL read with query reference diagnostic-direct-read and no search. None of the six is
  a filing or register slot, and slot results are empty. No other slot has a logged query. The list is
  incomplete, not confirmed empty.
items: []
filing_type: null
register: null
period: null
link: null

```

Limits:

- Empty list means filing slots not run, not that no filings exist.
- The legal entity name and country of registration are not in the packet; parent and subsidiary entities are unknown.
- Slots and queries run were only the six direct reads with query reference diagnostic-direct-read; no search query was run for any filing slot.
- A claimed funding amount on the website is not a filing and does not show any financial statement is public.

Research requests (what is missing):

- {'missing_fact': 'Legal entity name and country of registration of Secfix', 'source_sought': 'website imprint or legal notice, company register entries', 'affected_decision': 'which register to search and whether any filing exists', 'stop_condition': 'entity and register identified, or documented absence'}
- {'missing_fact': 'Filings and register entries for the legal entity, such as annual accounts or registration records, with period and link', 'source_sought': "the company register of the entity's country and any filing aggregator", 'affected_decision': 'whether money jobs can use primary sources', 'stop_condition': 'filing slots run with logged queries, or documented not found'}

Earlier outcomes cited:

- unknowns-listed / company / item slots-not-in-research-log
