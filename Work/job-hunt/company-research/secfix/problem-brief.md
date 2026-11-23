# Secfix: one supported problem and a bounded test

Status: research-backed local demonstration proposal. No Secfix system, private data, operator interview or commercial outcome is involved. Applications are deferred.

## Observation

The [primary GTM Engineer posting](https://jobs.ashbyhq.com/secfix/59670476-4f25-48a3-a11e-66c7a72416bf), checked November 11, says team members maintain separate data and outreach setups and requests centralized account data, deduplication, scoring, routing and reliability. This is the employer’s statement about the work, not a measurement of loss.

Secfix’s [customer stories](https://www.secfix.com/customers), checked November 11, connect certification with enterprise sales and a health-insurance partnership. These company-published examples support testing explicit customer security requirements as useful evidence. They do not establish a universal buying signal or an independently verified outcome.

## Problem hypothesis

A representative may receive duplicate, incomplete or stale account information and lack a reliable reason for deciding which account to review next. A small account-evidence ledger with transparent routing could make that decision inspectable. This is an inference; no representative has validated it.

Alternative explanations: existing systems already handle this; provider coverage is the real constraint; territory policy matters more than scoring; operator adoption is the main problem. A local build cannot distinguish these explanations. Later operator feedback should test whether the output would change a real decision before expanding it.

## First solution

Accept a small synthetic account-event fixture. Normalize web domains without merging unrelated subsidiaries, validate evidence dates, keep source references, prevent duplicate event processing, and assign one review owner from explicit demonstration rules. An explicit request tied to an enterprise deal receives review priority; a generic funding event alone does not. Missing data, stale evidence, conflicting replay and excluded records must be visible.

Use Python and SQLite with a transactional outbox and local sink. No paid data, model calls, email, employer system or private contact information. Manual evidence intake is deliberate until source access and usefulness are known.

## Test and disproof

Freeze expected decisions before testing. Check accepted, incomplete, stale, suppressed and conflicting inputs. Replaying an event must not create a second account or assignment. A sink failure must remain pending, and a write followed by a lost acknowledgement must recover without duplicates. Output explains each decision and records source and observation date.

Passing proves those fixture cases and local recovery behavior only. If priority depends on invented evidence, different subsidiaries merge, an eligible account loses ownership, or replay creates duplicates, the demonstration fails. A passing result does not prove production readiness, sales lift, correct regulatory applicability or Secfix adoption.

## People and next decision

Hiring perspective: the employer explicitly asks for central data and reliable systems. Candidate perspective: Rahul confirms no employment or internship experience and basic, mostly AI-assisted coding. The assistant writes the initial implementation; Rahul’s own review, execution and changes must be recorded separately. He should be able to explain why domain identity, event identity and retry identity differ.

Next decision after local tests: Rahul reviews the actual outputs and explanation, identifies what he understands and changes one rule. Then use that real experience for a post in his words. Do not present a generated artifact as a system Rahul independently engineered.

## Update after the second research pass (2026-11-11)

One aggregator snippet says Secfix's GTM team already uses Clay and HubSpot (unconfirmed, see research.md section 8). The problem stays a hypothesis. The only firm basis remains the posting's wording about separate data and outreach setups and the request for central account data, scoring, routing and reliability. Do not describe the demo as filling a tooling gap. The demo shows how evidence-backed routing and safe retries could work on synthetic data, nothing more.
