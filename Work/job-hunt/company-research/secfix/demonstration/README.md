# Account evidence and routing demonstration

A local learning build based on the account-data and reliability work requested in Secfix’s hiring post. Code was written and tested by Codex under Rahul’s direction. Rahul has not yet reviewed, executed or modified it himself. All six account records and their evidence are synthetic. No Secfix data, customer tool, email, model service or paid tool is used.

## Run it

From the workspace root:

```bash
python3 Work/job-hunt/company-research/secfix/demonstration/run_demo.py
python3 -m unittest discover -s Work/job-hunt/company-research/secfix/demonstration -p test_account_flow.py -v
```

The runner uses a temporary database, prints the result, verifies replay produces identical output, and removes its own temporary database when finished. Saved example output is in [example-output.json](example-output.json). Actual test output is in [test-results.txt](test-results.txt).

## What the six records show

| Synthetic account | Evidence condition | Expected decision |
| --- | --- | --- |
| alpha.example | Explicit enterprise security request | Review now; one review owner |
| beta.example | Funding only | Watch; no assignment |
| gamma.example | Missing source | Needs review; no assignment |
| delta.example | Old evidence | Needs review; no assignment |
| epsilon.example | Suppression flag | Suppressed; no assignment |
| subsidiary.alpha.example | Distinct subsidiary, no explicit request | Watch; kept separate |

The flags and 90-day freshness window are demonstration policy, not Secfix’s rules or validated buying-intent criteria. A real reviewer would first verify the underlying evidence; the code does not infer truth from a website or determine legal obligations.

## How it works

1. Normalize an account web domain. A leading www is removed, but subsidiary domains remain separate. Domain identity is a narrow demonstration choice, not a universal company-matching solution.
2. Validate the event and preserve its evidence source and observation date. A changed replay under the same event identity is rejected rather than silently accepted.
3. Record the decision and pending assignment together in one SQLite transaction. An outbox is the table of work still to deliver.
4. Deliver to a local assignment table. Failed delivery remains visible and pending. A lost acknowledgement can be retried without creating a second assignment.

Account identity answers which account. Event identity answers which observation. Retry identity answers whether the same delivery already had an effect. Confusing them creates duplicate records or lost updates.

## Actual checks

Nine tests passed on November 11. They cover the frozen decision list, normalization and replay, conflicting replay, outage before write, lost acknowledgement after write, older evidence, suppression, invalid input and database restart. A fresh command-line run and replay produced identical output.

## Limits

This is a serial, local demonstration. It does not establish behavior under concurrent workers, an external customer tool, authentication failures, live rate limits, real account matching or company use. An external destination would need its own verified idempotency and recovery design. Rule correctness on synthetic examples is not proof of commercial value or reduced manual work at Secfix. No before-and-after time saving is claimed.

## Rahul’s next learning task

Read fixture.json and predict each decision before running the code. Then explain why a funding announcement does not trigger assignment, why missing evidence stays visible and what happens after an acknowledgement is lost. Make one deliberate rule change on a copy and update its expected test. Record what you understood, changed and observed. Until that happens, public proof should credit assistant implementation rather than imply independent engineering.
