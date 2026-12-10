# funding-history-recorded

Layer 3: Money and filings. Shape: labelled_list. Status: done.

## What the job asks

When I look at how much money the company has raised, I want to record each round with date, amount and investor, so I can see who backs it and how much.

Success rule:

- each round has date, amount, currency and a source
- database figures are tagged reported by others

Reads: claim-answer-types

## The fixed prompt (what the worker was told)

```yaml
role: You record each funding round as stated. You add no round.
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
  question: When I look at how much money the company has raised, I want to record each round with date,
    amount and investor, so I can see who backs it and how much.
  method:
  - Inventory separately dated financing events with amount, currency, instrument, round label and named
    investors where disclosed.
  - Distinguish new proceeds, cumulative funding, valuation, debt facility and actual drawdown; never
    add overlapping totals.
  - Preserve conflicting reports and assertion provenance. Missing terms remain unknown.
  - Do not treat amount raised as cash balance, revenue, runway or proof of available capital today.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- Inventory separately dated financing events with amount, currency, instrument, round label and named
  investors where disclosed.
- Distinguish new proceeds, cumulative funding, valuation, debt facility and actual drawdown; never add
  overlapping totals.
- Preserve conflicting reports and assertion provenance. Missing terms remain unknown.
- Do not treat amount raised as cash balance, revenue, runway or proof of available capital today.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields:
- date
- amount
- currency
- round_name
- investors
self_check:
- each round has date, amount, currency and a source
- database figures are tagged reported by others
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome for: company

Status: **partial**

Reasoning:

Evidence: claim 15 quotes 17M raised from leading European investors, spoken by Secfix on its about page, and the claim-answer-types outcome tags it claimed (self-reported, not verified with investors or filings, not current cash). Test: a round needs its own date, amount, currency and source. The statement gives an amount and a vague investor description but no date, round label or instrument, so it is recorded as one cumulative item with the missing fields set to null rather than guessed. Currency: the dollar sign is the only evidence, so the currency is described as printed. No second figure exists, so nothing is summed. Status is partial because the success test (each round has date, amount, currency and source) cannot be met.

Result:

```yaml
coverage: One funding statement in the 25 logged claims (claim 15), a cumulative total with no round,
  date or named investor. No dated financing round is recorded. Complete for the 25 logged claims only;
  no funding database or third-party source was read.
items:
- item_key: cumulative-total-claimed
  text: Secfix states a cumulative total of 17 million dollars raised from unnamed European investors.
    This is a company total, not a dated round, and it is not current cash. It is not a database figure,
    so it is not tagged reported by others.
  answer_type: claimed
  claim_numbers:
  - 15
  outcome_references:
  - job: claim-answer-types
    run_item_key: company
    result_item_key: claim-15
    study_version: secfix-pilot-2026-11-30
  date: null
  amount: 17000000
  currency: dollars as printed with a dollar sign; which dollar currency is not stated
  round_name: null
  investors: not named; the page says leading European investors

```

Limits:

- Self-reported total from the company's own page; no investor, filing or database confirmation.
- No round dates, round names, instruments, valuations or investor names recorded.
- Amount raised is not cash balance, runway or capital available today.
- No database figures are in the packet, so none could be tagged reported by others.
- Publication date of the statement is null; it was read on 2026-11-30.

Research requests (what is missing):

- {'missing_fact': 'Individual funding rounds with date, amount, currency, round label and named investors', 'source_sought': 'investor announcements, company registry or filings, third-party press, funding databases (to be tagged reported by others)', 'affected_decision': 'whether the single cumulative item can be replaced by dated rounds and whether the 17 million total matches them', 'stop_condition': 'one independent source per round, or documented absence'}

Claims cited:

- claim 15: Secfix claims seventeen million dollars raised; this is not current cash. (https://www.secfix.com/about-us)

Earlier outcomes cited:

- claim-answer-types / company / item claim-15

## Rejected attempts

- company: FAIL: Input changed after execution started; retry against current snapshot
