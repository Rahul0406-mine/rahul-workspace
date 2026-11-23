# Commercial and lifecycle capabilities

STATUS: LEARNING AND DESIGN REFERENCE. These are proposed operating methods, not descriptions of work already performed. Acceptance criteria are local proposals until agreed for a real case.

## The common contract

For any capability, record: business problem, affected operator, prerequisites, decision, implementation, simpler alternative, likely failure, acceptance test, evidence and hiring relevance. Technical reliability comes from [the engineering guide](10-reliable-engineering.md); outcome interpretation comes from [measurement](11-experiments-and-measurement.md).

Work deeply on the first integrated case. Explore adjacent lifecycle capabilities in small bounded experiments. Do not claim working depth across this entire guide because the reference covers it.

## Commercial diagnosis and offer judgment

**Problem and operator.** A founder or revenue operator cannot tell which segment, message or handoff deserves effort. Automation without a sound commercial premise scales the wrong work.

**Prerequisites.** Product use case, buyer versus user, purchase trigger, existing alternative, pricing structure if public, and an account of how a customer reaches value. Unknown budget and buying authority remain unknown.

**Judgment.** Choose a narrow segment with a shared problem and observable selection criteria. Distinguish fit from intent: company size may indicate capacity to buy, while a relevant event may indicate timing. Neither proves willingness to purchase. Explain the cost of doing nothing and why the proposed offer is credible.

**Implementation.** Write three segment candidates and a comparison using evidence availability, problem consequence and ability to test. For the selected segment, map discovery, evaluation, purchase, activation and renewal. At each transition name the operator, required information and next decision. Define qualified account before defining a score.

**Alternative.** Interview or manually review a small set before automation. It produces less volume but can expose an incorrect premise sooner.

**Failure and test.** If one segment combines unrelated buyers, split it. If every company qualifies, criteria lack discrimination. Proposed acceptance: another reader can classify ten synthetic examples using the written criteria, explain disagreements and identify at least one clear exclusion. This is a clarity test, not proof of customer demand.

**Evidence and hiring relevance.** Save the sourced segment comparison, lifecycle map, exclusions and changed hypothesis. This demonstrates commercial reasoning when paired with explanation. A successful sales result requires separate outcome evidence.

## Worked commercial comparison, synthetic only

This example makes an offer decision before choosing an automation. Every quantity below is an assumption for teaching the decision, not observed demand, a market benchmark or Rahul's result.

Assumed product: support-analysis software that groups customer issues and prepares a reviewed weekly report. Assumed buyer: a head of support. Current alternative: an analyst tags issues and assembles a spreadsheet. Proposed offer: one monthly subscription at 500 units of currency, including issue grouping and a report draft. Customer review and implementation remain necessary.

| Assumption | Small support team | Larger support team |
| --- | --- | --- |
| Current analyst work | 6 hours per month | 40 hours per month |
| Loaded analyst cost | 40 per hour | 40 per hour |
| Time the proposed product might remove | 3 hours per month | 24 hours per month |
| Assumed labor capacity released | 3 × 40 = 120 per month | 24 × 40 = 960 per month |
| Proposed subscription | 500 per month | 500 per month |
| Capacity value less subscription | 120 minus 500 = minus 380 | 960 minus 500 = 460 |

On these assumptions, the larger team is the stronger segment to investigate. The smaller team does not justify this offer on time savings alone. Neither calculation establishes willingness to pay. Capacity released is not cash saved unless staffing cost actually falls, and it is not revenue generated. Integration cost, review time, report quality and procurement may change the decision.

Now test the seller's economics for the larger-team segment. Assumed first-month funnel: 100 eligible accounts contacted by an authorized operator, 20 meetings and 5 new paying customers. Denominators: meeting rate is 20 / 100 = 20 percent; meeting-to-customer rate is 5 / 20 = 25 percent; account-to-customer rate is 5 / 100 = 5 percent. No outreach is authorized or performed by this example.

At 500 per customer per month, new-customer first-month revenue is 5 × 500 = 2,500. Assume variable service and support cost of 100 per customer for that month. Contribution before acquisition is 5 × (500 minus 100) = 2,000. Assume the cycle's research, outreach and selling cost is 2,000. First-month contribution after that acquisition cost is therefore zero, before fixed overhead, taxes and other costs. Acquisition cost per new customer is 2,000 / 5 = 400. This is a one-month cohort calculation, not lifetime value or a recurring-profit forecast.

Sensitivity changes the decision:

- If only 3 customers buy, first-month contribution after the same acquisition cost is 3 × 400 minus 2,000 = minus 800. The proposed motion may need lower acquisition cost, stronger conversion or demonstrated retention before scaling.
- If larger teams save only 10 hours, assumed capacity value becomes 400, below the 500 price. The buyer-value premise fails on time alone. Test actual work removed and report quality before building a larger outreach machine.
- If price rises to 700 while 5 customers still buy, contribution after acquisition would be 5 × (700 minus 100) minus 2,000 = 1,000. Keeping conversion unchanged is an additional assumption, not a valid pricing conclusion. Test price acceptance rather than selecting the flattering arithmetic.

The highest-value next evidence is a permitted workflow observation establishing current effort and the amount a reviewed product can remove, followed by buyer feedback on value and price. If the larger-team premise fails, revise segment or offer. If it holds, investigate acquisition conversion and retention. A faster internal enrichment workflow may reduce acquisition effort; it cannot by itself prove customer demand or revenue lift.

## Sourcing, enrichment and data quality

**Problem and operator.** A revenue operator has incomplete or inconsistent account records and cannot select a useful working list.

**Prerequisites.** Segment definition, permitted sources, minimum required fields, stable account identity and a labeled review sample. A provider returning a field does not establish its accuracy.

**Judgment.** Decide which missing fields change a decision. Separate sourced fact, inferred value and unknown. Prefer a smaller traceable list over a larger opaque one. Treat enrichment cost as cost per usable decision, not cost per returned row.

**Implementation.** Store source identifier, source location, retrieval time, raw value, normalized value, match method and confidence basis. Normalize domains carefully; parent and subsidiary accounts may require distinct identities. Keep a rejection table with reasons. Resolve conflicting sources by declared precedence and preserve both values for audit. Do not guess a missing company size.

**Alternative.** Hand-curated sample with a written review guide. Better for learning labels; unsuitable as a throughput claim without measured effort.

**Failure and test.** Test duplicate domains, aliases, stale values, missing required fields and a false entity match. Proposed fixture acceptance: every input is accepted, held or rejected with a reason; no input disappears; every accepted required field has provenance. For an independently labeled sample, report correct entity matches divided by reviewed matches, with the sample construction and uncertainty. Do not call a self-labeled test independent validation.

**Evidence and hiring relevance.** Save raw-to-clean reconciliation, review labels, errors and cost. It supports data-quality competence on the tested dataset, not universal contact accuracy.

## Qualification, scoring and inbound routing

**Problem and operator.** Inbound accounts wait, receive conflicting owners or reach sales without necessary context.

**Prerequisites.** Account/contact model, eligibility definition, territory or ownership policy, operator capacity and treatment of existing customers. A score must lead to a named decision.

**Judgment.** Begin with readable rules. Decide whether a missing field means hold, reject or ask for review. Keep fit, intent and recency separate so one large number does not hide why an account qualified. Agree how existing ownership takes precedence.

**Implementation.** Validate the record, compute versioned features, apply the rule, assign one owner and write the reason. Store decision time and rule version. Send uncertain cases to review with enough context for a person to resolve them. Define response-time measurement from accepted eligible input to confirmed assignment, not merely receipt of an event.

**Alternative.** Manual queue ordered by arrival. Reasonable at low volume; measure whether automation removes enough decisions to justify maintenance.

**Failure and test.** Test duplicate submissions, no matching territory, two matching rules, owner unavailable, existing owner, missing data and repeated delivery after a partial write. Use the concrete fixture in the engineering guide. Proposed acceptance: one effective assignment per eligible account and no silent loss; ambiguous cases enter review.

**Evidence and hiring relevance.** Save rule rationale, decisions, replay results and operator feedback if available. Technical tests prove routing behavior. Faster sales response or more opportunities needs real operational measurement.

## Outbound research and sequencing support

**Problem and operator.** A salesperson spends time researching accounts and preparing relevant outreach, or works an inaccurate list.

**Prerequisites.** Segment, verified source evidence, permitted contact data, exclusion list, review owner and an existing way to record contact status. Cold calling remains outside Rahul's scope.

**Judgment.** Decide what observation makes a message relevant. A funding event is not automatically a buying signal. Prefer a short sourced reason over invented personalization. A language model may draft, but cannot establish that its own claim is true.

**Implementation.** Extract structured observations with source and date, draft one explanation, display the supporting passage and require human review. Preserve exclusions and contact history so the workflow does not requeue suppressed accounts. Local demonstrations write drafts to a file; they do not send.

**Alternative.** Manual research of a small account set. Compare factual error rate and time using the same review rubric.

**Failure and test.** Include a misleading source, no relevant signal, duplicate account, stale event, unsupported generated claim and suppressed account. Proposed acceptance: every factual claim links to inspected evidence; unsupported claims are removed or flagged; suppressed accounts produce no send-ready draft. No reply prediction is accepted as evidence.

**Evidence and hiring relevance.** Save reviewed drafts, source checks, error categories and time comparison. It demonstrates research automation and judgment. Reply, meeting and revenue claims require real permitted sending and sufficient observation, performed by Rahul or an authorized operator.

## Activation and onboarding

**Problem and operator.** New accounts sign up but do not reach a meaningful first value. An onboarding operator cannot distinguish product friction from the wrong audience.

**Prerequisites.** Account identity, starting event, a proposed value event, event quality, observation window and segment. Do not assume login is value; justify the event using product behavior or a testable hypothesis.

**Judgment.** Decide whether the next intervention belongs in product, education, support or sales. A broad reminder may be less useful than fixing a broken step. Keep account-level and user-level activation separate when several users share a purchase.

**Implementation.** Map the shortest path from signup to value. Define ordered events and a conversion window. Inspect drop-off by a prespecified segment, then propose one intervention. In a synthetic demonstration, create accounts completing, skipping and delaying steps. Funnel configuration must state event order and segmentation timing; these choices affect interpretation in [Amplitude's funnel documentation](https://amplitude.com/docs/analytics/charts/funnel-analysis/funnel-analysis-build).

**Alternative.** A manual onboarding walkthrough or usability session. Better for discovering friction; it does not estimate population-wide lift.

**Failure and test.** Test repeated events, several users in one account, late events and missing instrumentation. Proposed acceptance: expected fixture counts match reported counts; accounts with incomplete windows are identifiable; the value-event assumption is explicit.

**Evidence and hiring relevance.** Save event definitions, account timelines, observed friction and proposed intervention. A synthetic funnel proves calculation logic, not improved real activation.

## Retention and expansion

**Problem and operator.** Customer-facing teams cannot distinguish healthy use, temporary inactivity and a credible expansion opportunity.

**Prerequisites.** Cohort entry, meaningful return event, account identity, mature observation window, plan and usage history where authorized. Revenue data is optional for a usage demonstration and must not be invented.

**Judgment.** Separate retention from engagement frequency and expansion readiness. Low usage may reflect a naturally infrequent product. High usage may reflect a problem, not buying intent. Compare like segments and avoid labeling customers from a single signal.

**Implementation.** Choose entry and return events, time grain and cohort eligibility. Report a cohort table and inspection queue with reasons. For expansion, define a transparent hypothesis such as repeated capacity limits plus multiple active teams, then require human review. Retention interpretation depends on starting and return events, windows and incomplete periods as described in [Amplitude's retention documentation](https://amplitude.com/docs/analytics/charts/retention-analysis/retention-analysis-interpret).

**Alternative.** Manual account review with customer-facing context. Slower, but often more informative before reliable history exists.

**Failure and test.** Test newly entered cohorts, seasonal accounts, missing return events, merged accounts and an account that cancels despite high usage. Proposed acceptance: incomplete periods are not treated as completed failures; every intervention reason is inspectable; unknown is a valid state.

**Evidence and hiring relevance.** Save cohort definitions, fixture calculations and review decisions. Predictive accuracy needs held-out real labels. Reduced churn and expansion revenue require actual outcomes and a suitable comparison.

## Partner workflows

**Problem and operator.** Partner-sourced accounts have conflicting ownership, duplicate registration or unclear credit.

**Prerequisites.** Partner identity, account identity, registration time, existing ownership and an explicit credit policy. The policy must come from the business, not the implementation.

**Judgment.** Distinguish partner source, influence and ownership. Decide how an existing opportunity affects eligibility and what happens when two partners register the same account. Attribution is a rule for credit, not causal proof.

**Implementation.** Create a registration record linked to the account, validate minimum fields, check previous registrations and existing ownership, then approve or queue a conflict. Record policy version and decision reason. A local fixture needs no partner portal.

**Alternative.** Reviewed registration spreadsheet with locked policy fields. Suitable at low volume and easier to inspect, but weaker for concurrent updates.

**Failure and test.** Include two partners for one account, a late registration, an existing open opportunity and a replayed submission. Proposed acceptance: no silent overwrite of ownership or credit; conflicts remain visible until resolved; original registrations remain recoverable.

**Evidence and hiring relevance.** Save policy translation, conflict examples and audit history. This demonstrates revenue operations judgment and data modeling; it does not prove partner revenue contribution.

## Analytics, operation and communication

**Problem and operator.** Teams cannot trust a dashboard or maintain the workflow behind it.

**Prerequisites.** Stage definitions, event contract, owner, observation window and source reconciliation. Establish what decision each report supports before designing charts.

**Judgment.** Choose leading indicators that the operator can act on and outcomes that matter commercially. Explain their limitations. A short-lived increase in records may be a tracking change rather than growth.

**Implementation.** Reconcile input to accepted, held, rejected and failed outputs. Calculate metrics from stable account identities. Link each number to its definition and underlying query. Add a runbook stating normal operation, failure detection, recovery, cost and responsible person. Ask a reviewer to reproduce one result and explain the next action.

**Alternative.** A static decision note with a reproducible query. It may be better than a dashboard when decisions are infrequent.

**Failure and test.** Test missing events, timezone boundaries, changed stage definitions, duplicate accounts and a broken source. Proposed acceptance: fixture totals reconcile exactly, missing data is visible, a recovery drill succeeds and the handover reader can reproduce the result or document where they cannot.

**Evidence and hiring relevance.** Save the metric contract, calculation, recovery run and actual feedback. No teammate access means handover remains unvalidated; a self-check must be labeled as such.

## Choosing the next experiment

Choose the capability with the strongest combination of an observable problem, available safe inputs, a clear decision and a bounded test. Do not rank solely by tool popularity. If the problem changes, preserve the lesson and reuse useful foundations. A stopped experiment with a clear reason can be stronger evidence of judgment than an elaborate irrelevant build.
