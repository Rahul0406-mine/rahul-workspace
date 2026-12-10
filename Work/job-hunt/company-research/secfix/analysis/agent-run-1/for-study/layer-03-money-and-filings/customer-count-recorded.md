# customer-count-recorded

Layer 3: Money and filings. Shape: labelled_list. Status: done.

## What the job asks

When the company or others report how many customers it has, I want to record the count with its date and what it counts, so I can see how many customers the revenue is spread over.

Success rule:

- count, date, who said it, and whether it counts paying accounts or sign ups

Reads: claim-answer-types

## The fixed prompt (what the worker was told)

```yaml
role: You record how many customers are reported and what is counted.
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
  question: When the company or others report how many customers it has, I want to record the count with
    its date and what it counts, so I can see how many customers the revenue is spread over.
  method:
  - Inventory dated customer observations with counted population, entity and original speaker.
  - Keep paying organizations, users, registered accounts, sign-ups, cumulative logos and active customers
    distinct.
  - Preserve lower bounds such as over 100 and source uncertainty; do not turn a logo gallery into a count
    of current paying customers.
  - Return separate keyed observations without summing overlapping populations.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- Inventory dated customer observations with counted population, entity and original speaker.
- Keep paying organizations, users, registered accounts, sign-ups, cumulative logos and active customers
  distinct.
- Preserve lower bounds such as over 100 and source uncertainty; do not turn a logo gallery into a count
  of current paying customers.
- Return separate keyed observations without summing overlapping populations.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields:
- what_is_counted
self_check:
- count, date, who said it, and whether it counts paying accounts or sign ups
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome for: company

Status: **not enough evidence**

Reasoning:

Test: a customer count needs a number, what it counts (paying organizations, users, accounts, sign-ups, logos), who said it and when. No claim gives a number of customers. Three named customers appear only as headlines of company-published stories that the claim-answer-types outcome marks as claimed, headline only. Turning those into a count of three would treat selected stories as a population, which the method forbids, and would say nothing about paying or current status. The staff figure in claim 16 is a different population and is not used. The list is empty and what_is_counted is null for that reason.

Result:

```yaml
coverage: Checked all 25 logged claims for a reported number of customers. None found. Claims 18, 19 and
  20 name three customers (Fastgen, detoxi, Brand Leadership) through selected story headlines; these
  are individual stories, not a count. Claim 16 is a headcount of staff, not customers. Complete for the
  25 logged claims only; the customers page was read for story headlines in the logged claims, and no
  logo gallery or count is in the packet.
items: []
what_is_counted: null

```

Limits:

- No customer count, lower bound or logo gallery is in the logged claims.
- Named customers come from headline wording only; whether they pay, are current or are the full set is unknown.
- Every statement is from Secfix itself; no third party count exists in the packet.
- Empty list means no count found in the logged claims, not that Secfix publishes none.

Research requests (what is missing):

- {'missing_fact': 'Any stated number of customers, with what it counts and its date', 'source_sought': 'full homepage and customers page text (counts, logo galleries with wording), press releases, investor announcements, third-party profiles', 'affected_decision': 'whether a customer count observation can be recorded and over how many customers revenue is spread', 'stop_condition': 'a dated count statement read with its counted population, or documented absence'}

Claims cited:

- claim 16: Secfix currently describes a team of more than fifty people across Europe. (https://www.secfix.com/about-us)
- claim 18: A selected company-published Fastgen story links certification to enterprise sales and claims two months. (https://www.secfix.com/customers)
- claim 19: A selected company-published detoxi story links certification to partnerships. (https://www.secfix.com/customers)
- claim 20: A selected company-published Brand Leadership story claims reduced questionnaire time. (https://www.secfix.com/customers)

Earlier outcomes cited:

- claim-answer-types / company / item claim-16
- claim-answer-types / company / item claim-18
- claim-answer-types / company / item claim-19
- claim-answer-types / company / item claim-20

## Rejected attempts

- company: FAIL: Input changed after execution started; retry against current snapshot; FAIL: ('customer-count-recorded', 'company'): declared job field missing what_is_counted
