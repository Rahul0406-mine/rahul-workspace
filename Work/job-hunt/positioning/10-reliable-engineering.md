# Reliable engineering

STATUS: DESIGN AND TEST REFERENCE. The fixture and thresholds below are proposed local acceptance tests. No integration has been executed by writing this guide.

## Design from the decision

Choose the smallest architecture that preserves identity, decisions and recoverability. For a single local workflow, a database, script and visible review queue may be enough. Add orchestration, queues or external services only when the failure model or actual environment requires them.

Suggested flow: raw input → validation → normalized account → versioned decision → pending action → sink confirmation → reconciled result. Store raw evidence separately from mutable current state. A dashboard is a view of those records, not a second source of truth.

## Minimal data contract

| Record | Required fields | Rule |
| --- | --- | --- |
| Input event | event identifier, source, source record identifier, event time, received time, schema version, payload | Event identity controls duplicate delivery handling |
| Account | internal account identifier, normalized domain, source identity, required attributes, provenance | Domain is a matching candidate, not always unique business identity |
| Decision | account identifier, rule version, feature snapshot, outcome, reason, decision time | A changed rule creates a new decision, not rewritten history |
| Action | action identifier, account identifier, intended effect, stable deduplication key, status, attempt count | Track uncertain outcomes separately from confirmed failure |
| Review item | related record, reason, missing information, owner, resolution | Unknowns enter an explicit queue |
| Run | run identifier, start/end time, input/output counts, version, error summary | Reconcile counts and make incomplete runs visible |

Example action states: pending, processing, confirmed, retryable failure, review required. A timeout after sending a request means the remote result may be unknown. Do not assume the write failed and create a second record.

## Worked synthetic fixture

Illustrative qualification rule: a declared business-software company with at least 50 employees qualifies. Missing employee count goes to review. Other industries are excluded for this demonstration. Qualified European accounts route to Mira; qualified North American accounts route to Sam. Unknown region goes to review. Existing ownership takes precedence. These are arbitrary fixture rules, not recommended targeting criteria for a real company.

| Input event identifier | Account identifier | Industry | Employees | Region | Existing owner | Expected result |
| --- | --- | --- | --- | --- | --- | --- |
| event-one | acme | Business software | 80 | Europe | none | Qualified, assign Mira once |
| event-one, redelivered | acme | Business software | 80 | Europe | none | Duplicate delivery, no second effective action |
| event-two | birch | Business software | missing | Europe | none | Review: missing employee count; no assignment |
| event-three | cedar | Retail | 120 | North America | none | Excluded by declared rule; no assignment |
| event-four | delta | Business software | 200 | North America | none | Qualified, assign Sam; test timeout after sink write |
| event-five | elm | Business software | 60 | unknown | none | Review: region unresolved; no assignment |
| event-six | fir | Business software | 90 | Europe | Priya | Preserve Priya; no reassignment |

Expected reconciliation: seven deliveries, six unique events, six accounts. Four accounts meet the industry-and-size eligibility rule, one has unknown eligibility and one is excluded. Of the four eligible accounts, three have resolvable ownership and elm requires region review. Overall: three ownership decisions, two review cases and one exclusion. Two new assignments are intended, one existing assignment is preserved. After recovery there are exactly two new effective assignments, not three. Keep duplicate delivery count separate from account qualification counts.

### Partial failure and replay

For delta, simulate the sink accepting the assignment but the response being lost before local confirmation. The action stays uncertain. On recovery, query the sink by stable account identity or supported action key before retrying. If the sink proves the assignment exists, mark it confirmed without another effect. If state cannot be established safely, require review rather than blindly repeating the side effect.

When a provider supports request idempotency, use its documented semantics. Stripe, for example, stores the first response for an idempotency key, including error responses; this is provider-specific and not a universal behavior of every customer tool. See [Stripe idempotent requests](https://docs.stripe.com/api/idempotent_requests).

### Out-of-order update

Add a newer acme update changing employees to 30, then deliver an older update stating 80. Apply a declared version or freshness rule; do not let the older snapshot silently restore eligibility. If source versioning is unavailable or conflicting, hold for review. Record whether an eligibility change should affect an existing owner; changing eligibility does not automatically authorize reassignment.

## Reliability decisions and failure tests

| Risk | Design choice | Proposed local acceptance test |
| --- | --- | --- |
| Duplicate delivery | Unique event ledger plus stable action identity | Deliver event-one ten times; retain one decision effect and nine duplicate observations |
| Two different events for one action | Account/action key separate from event key | Two events representing the same assignment produce one effective assignment |
| Concurrent workers | Atomic claim or uniqueness constraint | Two workers attempt one pending action; only one wins the claim |
| Partial database write | Transaction for related local state | Interrupt before commit; no half-written local decision survives |
| Remote write plus local failure | Pending-action record, reconciliation and safe replay | Simulate accepted remote write and lost response; recover without duplicate effect |
| Rate limit | Bounded retry using provider guidance, delay and retry budget | Simulated limit response retries within budget; exhaustion becomes visible |
| Authentication failure | Stop unauthorized work and notify owner | Expired credential produces no repeated blind writes and no credential in logs |
| Missing or malformed data | Validation and review queue | Every rejected or held record has a reason; no silent coercion |
| Unavailable source | Checkpoint and partial-run status | Resume from confirmed point without skipping records |
| Late or old event | Event time plus version/freshness policy | Older fixture cannot overwrite newer state silently |
| Unsupported generated content | Restricted schema and human review before action | Unsupported claim or instruction remains data and causes no external action |

The tests are proposals. Record actual outputs before marking them passed. A local simulation cannot prove provider behavior; real integration checks are a later authorized step.

## Vendor-specific checks

Stripe documents duplicate webhook delivery, non-guaranteed event order, signature verification and asynchronous handling. Apply the corresponding principles where relevant, while checking the actual provider's contract. Do not copy Stripe retry timing into a HubSpot workflow. See [Stripe webhooks](https://docs.stripe.com/webhooks).

HubSpot limits depend on account, application and endpoint context; limit errors use status 429. Confirm authorization behavior, current limits, pagination and available unique identifiers for the exact endpoint before implementation. See [HubSpot usage guidelines](https://developers.hubspot.com/docs/developer-tooling/platform/usage-guidelines).

n8n provides error workflows and execution inspection. Trigger failures can expose different execution information from later workflow failures, so test both. A failure handler that assumes every run has a normal execution link can itself fail. See [n8n error handling](https://docs.n8n.io/build/flow-logic/handle-errors-gracefully.md).

## Restartable connector procedure

This is a proposed local connector design. Pagination tokens, token expiry, snapshot consistency and refresh support depend on the actual provider. Check the endpoint contract before implementing a real connector; do not assume a cursor is an offset or can be reused forever.

1. Persist a run record with the source, endpoint, filter, schema version and initial cursor. A checkpoint belongs to that exact query definition. Changing the filter or schema starts an explicit new run or migration.
2. Fetch one page using the current cursor. Persist the raw page and its request cursor before processing it. Record the returned next cursor and any provider snapshot marker. Keep credentials out of this record.
3. Validate each record and derive its stable event/source identity. In a local transaction, insert the event if unseen, record the decision or review reason, and create any pending action. Existing events must not create another action. Process external effects through the action ledger rather than inside an unrepeatable page loop.
4. Advance the page checkpoint only after every returned record has a durable accounted state: accepted, held or rejected, with any intended action durably recorded. A queued action is not a confirmed remote effect. Track connector completion and action completion separately.
5. On restart, inspect the last page and checkpoint. If a page was fetched but not fully accounted, replay that durable page from its beginning; uniqueness checks make already committed records harmless. If the page was accounted but the next checkpoint was not committed, replay and then advance. Resume external actions from their own confirmed or uncertain state, using reconciliation for uncertain writes.
6. Keep a set of seen request/next cursors. If the endpoint returns the same cursor again without a documented valid meaning, or cycles to an earlier cursor, stop with a visible pagination-stalled error. Preserve the page and counts. Never mark the run complete because a page repeated or because no new unique record appeared.
7. Finish only on the provider's documented terminal condition. Reconcile fetched deliveries to unique accepted, held and rejected events plus duplicate observations. If the source can change while paging and offers no consistent snapshot, record that limitation and use a documented overlap/watermark reconciliation strategy before claiming a complete extract.

Proposed local retry policy: at most three retries after the initial request for a transient failure, within the cycle's time ceiling. For a rate-limit response, respect the provider's documented delay; if the required delay exceeds the budget, persist the checkpoint and stop visibly for later resumption. Do not turn a permanent validation or permission error into a retry loop.

On expired credentials, refresh once only if the provider's documented flow and current permissions support it. Retry the same page request, not a guessed next page. If refresh fails, the second authentication attempt fails, or refresh is unsupported, stop safely and require the owner to restore access. Never log the credential. Persistent failures leave the run incomplete, with cursor, attempt count, last error category and next recovery action. They do not produce an apparently successful empty result.

### Connector fixture and acceptance tests

Use the same six events as the routing fixture, split across three synthetic pages: first page has event-one and event-two; second page has event-one again, event-three and event-four; third page has event-five and event-six. Expected totals remain seven deliveries and six unique events. This fixture deliberately overlaps pages; event identity, not page position, controls deduplication.

| Injection | Required restart or failure behavior | Proposed acceptance |
| --- | --- | --- |
| Interrupt second page after committing event-three, before event-four and before checkpoint advance | Replay the stored second page; event-one and event-three are already accounted; process event-four once, then advance | Finish with six unique events, one duplicate delivery observation from source overlap, no missing event and two new effective assignments after action recovery; replay attempts are counted separately from source deliveries |
| Second page returns its own request cursor as next cursor | Persist diagnostic state and stop as pagination stalled | Run is incomplete, no fabricated terminal page and no repeated external effects |
| Any page receives four consecutive rate-limit responses | Initial request plus three retries exhausts the proposed budget; persist unchanged checkpoint and stop | Run is incomplete; previously committed pages stay intact; no silently skipped page |
| Credential expires before second-page fetch; refresh succeeds | Refresh once under documented flow, then request the same second page | Remaining pages process once through deduplication; no restart at an invented position |
| Credential refresh fails or is unsupported | Stop before processing an unavailable page; preserve prior checkpoint | Owner action required, no credential in logs, no claim of full extraction |
| Resume repeats an already committed page | Replay using stable event and action identities | Counts distinguish source overlap from replay attempts; no additional assignment effect |

For each injected failure, save actual run state and counts. The expected outcomes above are specifications until tested. Provider-side deletions, mutable pagination and expired cursors may require a new reconciled extract rather than direct resumption; document that choice instead of pretending local checkpoints solve every source behavior.

## Authentication, permissions and data handling

Keep credentials outside fixtures and source-controlled files. Grant only permissions needed for the test. Separate local demonstration credentials from live systems. Validate webhook origin according to the provider's documented signature procedure before processing an external event.

Log record identifiers, state transitions, error categories and timing. Avoid logging access tokens and unnecessary personal data. Retain only data required for the declared experiment and recovery. A real deployment requires an owner-approved retention and access decision; this document does not assume one exists.

## Monitoring and recovery runbook

For each workflow, write:

- Normal trigger, expected volume and last successful checkpoint.
- Health indicators: accepted inputs, held/rejected records, pending age, failures and reconciliation difference.
- Alert destination and named owner, established before live operation.
- Recovery steps: pause effects, inspect ledger, reconcile uncertain actions, replay only safe items, verify counts and resume.
- Manual fallback when the service or credential is unavailable.
- Cost drivers, including enrichment calls, model calls, storage and review time.
- Change and rollback procedure, including schema and rule version compatibility.

A proposed local drill: interrupt delta's write, recover it, then have a reviewer follow the runbook using the fixture. If no second person is available, label the drill self-reviewed. Do not claim independent handover validation.

## Acceptance and evidence package

A reliable demonstration must show actual fixture outputs, failure and recovery results, reconciled counts, known limitations and reproduction steps. A changed requirement must be tested: for example, add a third territory or change the eligibility threshold and re-run prior cases. Passing tests supports the documented environment and cases only.

The commercial point is dependable handoffs and inspectable decisions. Reliability matters because a workflow that loses or duplicates accounts can damage the very work it aims to accelerate. Actual commercial harm or benefit still requires observation; do not invent it from the architecture.
