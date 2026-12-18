# Measurement fields and metric definitions (prerequisite inside slice 3)

Status: hypothetical diagnostic, definitions only. Nothing is measured yet. Built from workflow 2 (`02-customer-relationship-system-design.md`) and plan v2. Fixed now so the later dashboard slice counts events instead of inventing them. Nothing here predicts results.

## Minimum event fields

Every event the system writes carries these fields.

| Field | Meaning |
| --- | --- |
| event id | Unique, never reused |
| company id | Unchanging internal identifier; the normalized domain is the matching key |
| event type | One of the types below |
| event date | When it happened in the world |
| observed date | When the system saw it |
| source | Link or file the event came from |
| data origin | public source, hypothetical assumption or synthetic |
| evidence status | supported, conflicting, incomplete, stale, unverified |
| actor | system, human reviewer or synthetic |
| rule version | Version of the rule that produced it, if any |

## Event types

| Event type | Written when | Slice that first writes it |
| --- | --- | --- |
| company listed | A company enters the cohort | 3 |
| company researched | A research record is complete | 3 |
| fit assessed | A fit result is stored | 4 |
| signal observed | A dated public event is stored | 5 |
| account ranked | A ranking is stored with reasons | 6 |
| draft created | An outreach draft is stored, never sent | 7 |
| human reviewed | A person accepts or rejects a record or draft | 3 onward |
| inbound received | A synthetic message arrives | 8 |
| inbound classified | A class is assigned | 8 |
| meeting brief created | A brief is generated | 9 |
| stage changed | A lifecycle stage changes | 10 |
| write rejected | An invalid transition or duplicate is refused | 10 |

## Metric definitions

Each metric names its events. All counts are over the synthetic or hypothetical sandbox only.

| Metric | Definition | Events used | Needs |
| --- | --- | --- | --- |
| Records completed | Companies with a company researched event | company listed, company researched | Nothing |
| Field coverage | Fields with a sourced value divided by all fields, per record | company researched | Source on every field |
| Unknown rate | Fields marked unknown divided by all fields | company researched | Unknown kept apart from negative |
| Review acceptance | Records accepted divided by records reviewed | human reviewed | Human review status |
| Fit distribution | Count of companies per fit class (no known objection, partial, cannot assess, unverified certificate claim, no fit), each shown with N of 5 known and the critical unknowns; completeness shown separately | fit assessed | Fit classes from slice 4 |
| Stale signal share | Signals past their freshness rule divided by all signals | signal observed | Per type freshness rule, a guess |
| Time to record | Observed date of researched minus listed | company listed, company researched | Dates |
| Draft traceability | Drafts whose every claim links to a saved source divided by all drafts | draft created | Claim links |
| Inbound class mix | Count per class | inbound classified | Synthetic messages |
| Unclear queue size | Inbound items sent to the human queue | inbound classified | Human queue |
| Rejected writes | Count of write rejected events | write rejected | Slice 10 |
| Cost per slice | Tokens and calls per slice | run reports | Run report numbers |

## Tightened definitions (after the ChatGPT review of slice 3)

- Field coverage counts only fields whose source supports the recorded value; unknown fields are reported separately. A record can be complete and still poor: report completeness and evidence quality apart, and never combine them into one data quality score.
- Add to every event: recorded at (when the system wrote it, apart from event date and observed date), and confidence and review status when the event is an evidence or fit decision.
- Human reviewed carries the reviewed entity, outcome, reviewer, review time and reason.
- Stage changed carries from stage, to stage, actor, timestamp and reason.
- Write rejected carries a reason: duplicate attempt or invalid transition.
- Time to record uses the first successful researched event; a re-research is a separate event and does not reset it.
- Stale signal share counts only signals that have a freshness rule; signals without a rule are reported apart.
- Fit distribution describes the classes slice 4 assigned, not the share of the market that fits. Stage counts from synthetic history are labelled synthetic funnel progression, never a conversion benchmark.

## What this does not show

No conversion, revenue, win rate or attribution metric is defined: the data is synthetic or hypothetical and would invent them. Funnel conversion waits until a real or clearly synthetic stage history exists (slice 12).
