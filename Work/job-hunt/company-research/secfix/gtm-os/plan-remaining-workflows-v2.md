# Plan v2: remaining workflows of the One-Person GTM Operating System, Secfix test run

Replaces `plan-remaining-workflows.md` (version 1). Written 2026-12-12 after two ChatGPT reviews (`chatgpt-review-of-plan.md`, `chatgpt-review-of-plan-second-pass.md`). Run order set by DEC-285: all slices, one fresh chat each, no pause for Rahul's review between slices. Nothing below is built yet.

## Goal
A small end-to-end version of a one-person GTM system, run as a hypothetical diagnostic on Secfix (DEC-285), shown as proof of work for GTM Engineer roles. It claims nothing about Secfix's real systems or results. Every output is labelled hypothetical, lists its assumptions and says what it does not prove.

## What changed from version 1
| Change | Source |
| --- | --- |
| Fit is assessed before timing; version 1 slices 4 and 5 become fit, timing and prioritization (slices 4, 5, 6) | ChatGPT, accepted |
| Meeting preparation and handoff split from customer relationship updates (slices 9, 10) | ChatGPT, accepted |
| Measurement events and metrics defined before any dashboard data (a prerequisite at the start of slice 3, not a workflow) | ChatGPT, accepted |
| Provenance and data origin on every record | ChatGPT, accepted |
| Audit log, idempotency key, allowed transitions added when the first write that needs them appears, not all up front | ChatGPT, accepted in modified form |
| Interfaces between neighbouring slices tested as each slice is built; the full routing slice stays near the end | ChatGPT, accepted in modified form |
| Dashboard stays one thin slice; split only if the definitions prove large | ChatGPT, accepted (split rejected for now) |
| Ten companies stay the cohort; no more | ChatGPT, accepted |
| Revenue forecasting cut | ChatGPT, accepted |
| Rahul no longer reviews between slices | DEC-285 |
| "No visible certificate" check fixed in workflow 1: a missing badge is unknown, never "no certificate" | ChatGPT, done 2026-12-12 |

## Fixed rules for every slice
- One workflow per slice, one fresh chat per slice. Start from a small input pack: HANDOFF, DEC-285, this plan, the files that slice names. Do not re-read master documents; pass saved extracts.
- Zero spend: no paid tools, paid calls or paid enrichment. Free public sources only; cap searches and log every call.
- Drafts only. Nothing sent. No personal contact data: role-level and company-level public data only.
- The ten companies are a hypothetical test cohort of candidate accounts picked from public information and the draft ideal customer profile. They are not Secfix customers, prospects or competitors. A missing public certificate is never written as "uncertified".
- Every record carries: source, source published date, event date, observed date, data origin (public source, hypothetical assumption or synthetic), evidence status (supported, conflicting, incomplete, stale, unverified), confidence (low, medium, high; an assessment, not a probability) and review status (pending, accepted, rejected, needs review).
- Every company gets an unchanging internal company identifier; the normalized domain is the matching key; subsidiaries stay separate.
- Freshness is set per signal type and labelled a guess until tested; dates are kept after a signal turns stale.
- Reuse the account evidence demonstration (`../demonstration/`) for reliability patterns and its test harness, never its business rules or its 90 day window.
- Each slice ends with: a small test set (known cases plus one deliberate failure), a failure log, a short procedure, an interface test with the neighbouring slice, and a run report with calls, tokens by category (cached reads, cache writes, output), failures and what is weak. Token counts are recorded each slice to compare against the 1.58 million baseline; no ceiling yet.
- After each slice: update state, tick the checklist, write a short handoff note for the next chat's input pack.

## Slices
| Slice | Workflow | Tasks | Input | Output | Done when |
| --- | --- | --- | --- | --- | --- |
| Prerequisite, inside slice 3 | Measurement and event fields | none | Classification file, workflow 2 | One short file naming the minimum event fields and the metric definitions the dashboard will use | Each metric names its events and fields; nothing predictive |
| 3 | Account research records | 5 | Profile, workflow 2, the ten companies (Claude proposes from public evidence; the cohort is a default Rahul may swap later) | One sourced record per company in the sandbox, unknown marked unknown, plus a method note | Every field sourced or unknown; test set passes; each company shows why it matches or not |
| 4 | Account fit assessment | to count from classification | Records, profile | Fit per company from the profile and research only, with criteria shown; unknown kept apart from negative | Order explainable line by line; two known good and two known bad land as expected |
| 5 | Public timing indicators | 5 | Records | Dated public events (hiring, funding, technology change, security or compliance events) with source, age and per-type freshness rule | Fixtures include irrelevant hiring, old funding, conflicting dates, a duplicate, a vanished source, a real but irrelevant signal |
| 6 | Account prioritization | 6 | Fit and timing, kept separate | Ranked list showing both assessments and the reasons; rules in a plain file | A changed rule visibly changes the ranking; no score without a reason |
| 7 | Outreach drafting from research | 6 | Ranked accounts | Evidence-linked drafts for top accounts, never sent | Name-swap test breaks the draft; every claim links to a saved source; no personal contact data |
| 8 | Inbound intake and reply handling | 5 | Schema, synthetic messages | Classes: positive, negative, out of office, wrong person, unclear; unclear goes to a human queue | Failure log shows classifier errors |
| 9 | Meeting preparation and handoff | to count | Account record, simulated meeting context | Meeting brief and handoff note for any sandbox account | Brief generated for every account; nothing touches a real record |
| 10 | Customer relationship updates | to count | Synthetic outcomes | Writes to the sandbox with audit log, idempotency key, allowed transitions and reversal by compensating entry | A duplicate write has no second effect; an invalid transition is rejected; history never overwritten |
| 11 | Routing and workflow automation | 7 | Slices 3 to 10 | One thin free-tool or script path from research record to brief with retries and a failure list | One synthetic company runs end to end with no manual copy; a forced failure is caught and shown |
| 12 | Funnel dashboard and reporting | 16 | Defined measurements, synthetic data | Thin dashboard that says what to change, not only what happened | Every number traces to a record; says what synthetic data cannot show; deepen only if earlier slices hold |

Task counts marked "to count" are taken from `Brain/MACHINE/knowledge/gtm-238-task-classification.md` at the start of that slice; slices 4, 9 and 10 split tasks that version 1 grouped, so their counts are not yet known.

## After the slices (DEC-285)
1. Diagnose the 238 task map against what was built: what each workflow really needed, what was missing.
2. Stress test the pipeline: forced failures, bad inputs, a changed profile, a second company.
3. Freeze the pipeline as a reusable record.
4. Rahul learns the map, then moves to content: write-up of what was built, cost in tokens and time, what failed (hypothetical label stays).
5. Work out how one person does the work of 2 to 10 GTM people (DEC-279), using the evidence from the run.
Held back on purpose: contact finding and enrichment, real sending and follow-up, everything under Defer under current constraints, revenue forecasting.

## Known and assumed
- Known: build order and prerequisites (classification file); accepted workflow 1 and 2 answers; first slice cost; Taplio is closed.
- Assumed: Secfix's real buyer, size limits and win rates are not sourced; whether Secfix uses a customer relationship tool or Clay is unconfirmed; freshness periods are guesses; the free sandbox (SQLite) is enough; the ten companies can be found from public pages without paid data.
- Workflow 2 is a design, not a built schema; fields above are added when a slice first writes them.

## Slice 3 input pack
HANDOFF, DEC-285, this plan, `01-ideal-customer-profile.md`, `02-customer-relationship-system-design.md`, `run-report.md`, `../research.md`, a task definitions extract for slice 3 from the classification file, and `../demonstration/README.md` is not needed until slice 5.
