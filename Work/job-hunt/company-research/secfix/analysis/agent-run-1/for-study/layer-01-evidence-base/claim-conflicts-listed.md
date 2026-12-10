# claim-conflicts-listed

Layer 1: Evidence base. Shape: labelled_list. Status: done.

## What the job asks

When two sources give different facts about the same thing, I want to list both side by side, so I can settle or keep visible every disagreement before it reaches the story.

Success rule:

- each pair names both claim numbers and what would settle it
- no pair is silently resolved

Reads: claim-answer-types

## The fixed prompt (what the worker was told)

```yaml
role: You are a disagreement spotter. You never settle a conflict; you list it.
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
  question: When two sources give different facts about the same thing, I want to list both side by side,
    so I can settle or keep visible every disagreement before it reaches the story.
  method:
  - Group comparable propositions by entity, metric definition, population, period and unit.
  - Compare only like propositions; changed prices over time or different employee populations are not
    automatically contradictions.
  - Preserve both passages, their provenance and dates when a genuine disagreement remains.
  - State the disputed proposition and a specific source or observation that could settle it; never average
    or silently select a winner.
  limits: Report only the stated result. Unknown fields do not prove an absent capability, motive, process
    or operational failure.
steps:
- Bind study scope and the selected item, then verify declared inputs and their completion status.
- Group comparable propositions by entity, metric definition, population, period and unit.
- Compare only like propositions; changed prices over time or different employee populations are not automatically
  contradictions.
- Preserve both passages, their provenance and dates when a genuine disagreement remains.
- State the disputed proposition and a specific source or observation that could settle it; never average
  or silently select a winner.
- Write the specified answer shape with evidence, concise reasoning, limits and targeted research requests.
  Run all self-checks before saving.
extra_fields:
- claim_number_a
- value_a
- claim_number_b
- value_b
- what_would_settle_it
self_check:
- each pair names both claim numbers and what would settle it
- no pair is silently resolved
- Verify factual propositions against exact scoped claims or outcomes; preserve provenance and explicit
  uncertainty.
- Reapply the method decision rule; material unsupported premises cannot yield an affirmative conclusion.
backup: Use the shape uncertainty contract and the method-specific stop rule. Name the missing fact, exact
  affected conclusion and next observation needed; never guess an allowed answer.

```

## Outcome for: company

Status: **partial**

Reasoning:

The list is empty because no two claims give different facts about the same entity, metric, period and unit. The nearest candidates were compared and rejected. Claim 11 (story dates to 2021) and claim 16 (more than fifty people now) describe different things, a start year and a present headcount. Claim 1 (automation paired with dedicated experts) and claim 10 (platform and expert team in one) agree. Claims 18 to 20 are three different customer stories with different outcomes, not rival statements about one outcome. The claim-answer-types outcome also records that no two claims contradict each other. Status is partial rather than supported because every source is a single speaker (Secfix) and the library is diagnostic, so an empty list shows no conflict inside the logged claims, not that none exists.

Result:

```yaml
coverage: Checked all 25 logged claims (all opened and read, all spoken by Secfix) for pairs that describe
  the same thing with different facts. No genuine pair found. Complete for the 25 logged claims only;
  the research run was a diagnostic direct read of five pages, so a conflict with a source not in the
  log cannot be ruled out.
items: []
claim_number_a: null
value_a: null
claim_number_b: null
value_b: null
what_would_settle_it: null

```

Limits:

- Every claim has the single speaker Secfix, so a disagreement between sources cannot appear in this packet by construction.
- Empty list means none found among 25 claims, not that other sources were searched and agree.
- The pricing page was inaccessible and the role page was only a script shell, so those topics have no claims to compare.
- Publication dates are null for all claims, so a change over time could not be separated from a conflict.

Research requests (what is missing):

- {'missing_fact': 'A third party statement on funding, headcount, founders or founding year to compare with the Secfix statements (claims 11, 12, 13, 14, 15, 16)', 'source_sought': 'company registry, investor announcements, third-party press', 'affected_decision': 'whether any Secfix self-reported fact conflicts with an independent source', 'stop_condition': 'one independent source per fact read, or documented absence'}

Earlier outcomes cited:

- claim-answer-types / company / item None

## Rejected attempts

- company: FAIL: Input changed after execution started; retry against current snapshot; FAIL: ('claim-conflicts-listed', 'company'): declared job field missing claim_number_a; FAIL: ('claim-conflicts-listed', 'company'): declared job field missing value_a; FAIL: ('claim-conflicts-listed', 'company'): declared 
