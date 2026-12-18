# Plan: remaining workflows of the One-Person GTM Operating System, Secfix test run

Draft for review, written 2026-12-12. Nothing here is built yet. Covers workflows 3 to 10 of the build order in `Brain/MACHINE/knowledge/gtm-238-task-classification.md`, plus the checks that run with every workflow. Workflows 1 and 2 are done (`01-ideal-customer-profile.md`, `02-customer-relationship-system-design.md`, `run-report.md`).

## Goal
A small end-to-end version of a one-person GTM system, run as a hypothetical diagnostic on Secfix (DEC-284), that Rahul can show as proof of work for GTM Engineer roles. It claims nothing about Secfix's real systems or results. Every output is labelled hypothetical, lists its assumptions and says what it does not prove.

## Fixed rules for every slice
- One workflow per slice, one fresh chat per slice, started from this plan and the two or three files that slice needs. Reason: workflows 1 and 2 cost 1.58 million tokens, almost all re-reads of start-up context.
- Saved research first. Web searches only where the slice says so. No parallel workers, no paid tools, no paid calls (zero spend rule).
- Drafts only. Nothing is sent to a real person. No personal contact data: role-level and company-level public data only.
- Raw pages saved to disk, capped excerpts read. A run report at the end of each slice with calls, tokens, failures and what is weak.
- Rahul reviews each slice before the next starts.
- Monitoring, testing and documentation are part of every slice, not a last step: each slice ends with a small test set (known cases and one deliberate failure), a failure log and a procedure of a few lines.

## Slices

### Slice 3: Account research records (5 tasks)
- Input: ideal customer profile, schema from workflow 2, a hand-picked list of about ten real European small software companies.
- Output: one structured record per company in the SQLite sandbox, with sourced fields and a source file per claim, plus a short method note.
- Method: copy Rahul's own company study method (saved pages, sourced claims, unknown marked unknown). Not invented from scratch.
- Needs from Rahul: approve the company list (Claude proposes from public evidence, Rahul approves or swaps).
- Done when: every field is sourced or marked unknown, the test set passes, and a reader can see why each company does or does not match the profile.
- Searches start here; cap them and log every call.

### Slice 4: Buying signals (5 tasks)
- Input: research records. Output: dated signal records per company (hiring posts, funding, technology change, security or compliance events) with a source and an age.
- Method: same shape as the Secfix account evidence demonstration already built (`Work/job-hunt/company-research/secfix/demonstration/`). Reuse its fixtures and recovery tests.
- Done when: every signal has a source, a date and an expiry rule (the 6 month age is a guess and is labelled), and the test set includes one stale signal and one false signal that the system rejects.

### Slice 5: Account scoring and prioritization (6 tasks)
- Input: profile, records, signals. Output: a ranked list with the reasons shown, scoring rules in a plain file, and a check against known cases.
- Done when: the order can be explained line by line, two known good and two known bad accounts land where expected, and a changed rule visibly changes the ranking. No score without a stated reason.

### Slice 6: Outreach drafting from research (6 tasks)
- Input: scored accounts. Output: drafts for the top accounts, never sent, each citing the evidence it uses.
- Done when: the name-swap test passes (swapping the company name breaks the draft), every claim in a draft links to a saved source, and no draft contains personal contact data.

### Slice 7: Inbound intake and reply handling (5 tasks)
- Input: schema. Output: classification, routing and draft replies for a set of synthetic messages written for the test. No real inbox.
- Done when: the classes cover positive, negative, out of office, wrong person and unclear; unclear goes to a human queue; the failure log shows what the classifier got wrong.

### Slice 8: Meeting briefs, handoff and customer relationship updates (10 tasks)
- Input: schema, scored accounts. Output: a meeting brief from the account record, a handoff note, and write-back to the sandbox only. Booking is prepared or simulated.
- Done when: a brief can be generated for any account in the sandbox, writes are logged and reversible, and nothing touches a real company record.
- Risk: the largest slice after slice 10 by task count; may split in two after Rahul reviews it.

### Slice 9: Routing and workflow automation (7 tasks)
- Input: the parts above. Output: a free workflow tool or small script wiring slices 3 to 8 with webhooks, with retries and a failure list.
- Done when: one synthetic company goes from research record to brief with no manual copy step, and a forced failure is caught, logged and shown.
- Company-level permitted enrichment only; no personal contact discovery, no paid enrichment.

### Slice 10: Funnel dashboards and reporting (16 tasks)
- Input: fixed measurement definitions, synthetic data from the earlier slices. Output: a small dashboard that explains why and what to change, not only what happened.
- Done when: definitions are written first, each number traces to a record, and the dashboard says what it cannot show because the data is synthetic.
- Largest by task count; build a thin version first and deepen only if the earlier slices hold.

## After the slices
- Write-up as proof of work (the content project): what was built, what it cost in tokens and time, what failed. The hypothetical label stays.
- Held back on purpose: contact finding and enrichment, real sending and follow-up, everything under Defer under current constraints.

## What is known and what is assumed
- Known: the build order and prerequisites (classification file), the accepted answers for workflows 1 and 2, the cost of the first slice.
- Assumed: Secfix's real buyer, size limits and win rates are not sourced; whether Secfix already uses a customer relationship tool and Clay is unconfirmed; the 6 month signal age is a guess; the free sandbox (SQLite) is enough for slices 3 to 8.

## Questions for review
1. Is the order right, or should signals or scoring move earlier or later?
2. Which slices should be merged or split (slice 8 and slice 10 look too large)?
3. What is missing for a hiring manager to trust the result: tests, a failure story, a cost story, something else?
4. Which risks to the hypothetical label or the zero spend and no personal data rules did I miss?
5. Is a hand-picked list of about ten companies enough to show the system works, or too few or too many?
6. Where would a one-person system realistically break first?
