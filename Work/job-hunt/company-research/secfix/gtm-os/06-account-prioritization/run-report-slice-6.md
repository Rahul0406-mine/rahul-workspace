# Run report: slice 6, account prioritization, rule version 2, 2026-12-12

Status: hypothetical diagnostic on public data. No Secfix or company internal system was accessed. Nothing was sent. Review status is pending on every row. No web calls and no paid calls: this slice only reads the saved files of slices 3 to 5.

## Results
- This is a triage view, not evidence of prospect quality. Opportunity group, triage ranks 1 to 5: 1 Sipfront, 2 Delta Labs, 3 Valuemize (no known objection, 2 of 5 criteria known each); 4 clarait (partial); 5 reebuild (cannot assess). Review before any outreach, no rank: Klarent (unverified certificate claim, needs review; not drafted for). Disposition, no rank, recheck flags on all four: Atmen, Atira, pretix, Kickscale (no fit, each provisional).
- Recheck of the ten after slice 5: no position changed against slice 4. Timing is only a tie-break after fit evidence, and no tie among the ten could be broken by it (Sipfront and Delta Labs are equal on timing too). One effect exists: Kickscale carries a recheck flag (fresh trust page change on 2026-11-10 while the disqualifier is a certificate claim). Fresh signals on Atira, Klarent and Kickscale did not move them. Every disposition company has recheck flags (provisional certificate basis); Kickscale's also says its page update stamp is not a verified content change.
- A changed rule changes the ranking: with timing before evidence and a funding window of 200 days, Valuemize moves to first, ahead of Sipfront and Delta Labs. With only the shorter window the order stays the same, which shows how small the timing influence is under version 1.
- A synthetic unit test shows the default timing tie-break working: two identical fit assessments reorder when only one has a fresh signal. Among the real ten it breaks no tie.
- Tests: 59 of 59 passed (`test-results.txt`), including six deliberate failures (no reason, missing reason, negative wording, rank on a no fit company, old overstated label, orphan signal) and interface tests joining the three files with no orphans.
- Overfit check: `overfit-check.md`. Short result: certificate status decides all four no fit and the unverified claim; region and larger buyers matter only through the cannot assess rule; size and segment decide nothing. The add-companies suggestion is removed; an independent blind classification of the ten (design only, not run) and synthetic edge cases replace it.

## Task ids used
Task 5.20 Score and prioritize accounts (without a numeric score; ordered by stated keys with reasons). One task. Tasks of slices 4 and 5 were reused, not rerun.

## Cost
| Item | Number |
| --- | --- |
| Web calls | 0 |
| Paid calls | 0 |
| Files written | 11 in the build folder, nothing edited elsewhere |
| Tokens | not measured from inside this worker; the main session records them |

## What is weak
- The key order, and timing as a last tie-break, are guesses; the weight of timing is Rahul's to set.
- Under the default rules the ranking adds no order information beyond slice 4 for this cohort; its value is the joined view, the gaps and the traceable reasons.
- No known objection still rests on 2 of 5 known criteria for each such company.
- The four no fit companies rest on company claims nobody verified and are provisional; their order inside the disposition group carries no meaning about prospect quality.
- All inputs are pending review; timing has one observation date and guessed windows.
- Tests share the builder's code and the ten records, so they cannot show a wrong rule.
- Region is marked weak evidence for all ten, because the country field has incomplete, low confidence evidence in slice 3.

## What it does not prove
That a higher position is a better prospect, that any window or key order is right, that a no fit company could never buy, that a fresh signal means purchase intent, or anything about Secfix's accounts. It shows only that fit and timing can be joined by id, shown beside each other with gaps and review status, and that a rule change is visible.

## Hand-off note for slice 7, outreach drafting
- Draft candidates are no known objection and partial rows only. Do not draft for cannot assess (research first), the unverified certificate claim group (Klarent) or the no fit group.
- Every factual claim in a draft must link to a field and a source in `records.jsonl` or `signals.jsonl`, not the homepage. Use `evidence_gaps` in `priority.jsonl` to know which claims have no support.
- Never use a certificate claim as a personalization hook: it is unverified, and for the fit companies it is unknown anyway.
- A funding or hiring signal is usable as a fact only with its date and basis; funding dates for most companies are assumed from article dates. The clarait funding and hiring evidence conflict; write nothing from them without saying so.
- Test insufficient evidence on Sipfront (size, certificate and segment unknown, hiring not found) and contradictory evidence on clarait.
- Keep drafts hypothetical and unsent.
