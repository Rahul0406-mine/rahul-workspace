> History only. Written before the handoff-audit template was used, and superseded by `handoff-04.md` in this folder. Its bug and fix lists are carried into the bug log there. Do not audit this file as the current state.

# Handoff: Secfix segmentation artifact, pilot run and audit (2026-12-22)

## FIXED (only Rahul changes this section)
- Internal test only. Nothing goes to founders or hiring managers until the fixes below are done. (Rahul, Dec 22)
- Do not even out counts: show pains and gains by importance and impact, not three each. (Rahul, Dec 22)

## 1. What was built
- Artifact (private): https://claude.ai/artifact/GHVePJTrLy7zZkchgYqDNj, three tabs (flow, table, cards), same content. Source: `secfix-segmentation/gen.py`, `index.html`.
- Content: segments A (small, blocked by missing certificate), B (mid-sized, stalled by security reviews), C (regulated, parked), each with jobs, pains, gains, value proposition, lead magnet, microservice.
- Built only from saved research. Nothing sent, no contact, no new research.

## 2. Pilot run result
| Phase | State |
| --- | --- |
| 1 understand | Has content, gate passed on the desk test (27 of 37 vendor stories name a buyer request). No evidence ledger file exists, so later steps cannot cite evidence IDs |
| 2 segment | Steps 5 to 7 run once (`02-segment/grouping.md`, `check.md`). No unit meets the evidence floor, A and B are provisional, C parked. Stopped at the gate |
| 2 lists, 3, 4 | Not run. Lists need new research and Rahul's phase 1 approval |
Pipeline faults: phase 1 passed without its ledger; vendor evidence cannot clear the floor; segment and lists parts disagree on file folders; second independent ranking run skipped; offers were shown before the segment gate approval.

## 3. Audit (fresh reviewer, information only). Verdict: pass with fixes, usable only as a labelled test
- Invented: B pain "review work lands on one person". Wrong segment: B's price pain belongs to small companies.
- False line in the artifact: "every part is vendor-sourced". Reddit, a consultant and G2 also support some pains.
- "27 of 37" is shown without limits: three vendors pooled, size and language unchecked, success stories only (circular test, vendor stories used to test a vendor belief). Some rows coded inconsistently.
- Segment B: pain is supported, the size link is not. It may be a situation, not a size. Segments were not fully exclusive (the certificate rules were dropped).
- The research's own challenge points to regulated and mid-market buyers, not the cheapest small buyer. Not shown in the artifact.
- Lead magnets: A decoder is strongest. A self-check mixes two stages. B worksheet is the wrong stage (B is already certified). B time estimator is weakest (multiplies the user's own inputs). The "microservices" are really second free tools, not a service.
- Most lines carry no evidence or assumption tag.

## 4. Why three each (answer to Rahul)
It was a suggested cap from the coordinator, which I accepted without testing it. It was wrong: it broke the rule against evening out counts, dropped A's onboarding pain without reason, and padded C with "Unknown". Impact cannot be ranked from the research: win rates and loss reasons are unknown. What the evidence allows:
- Most direct revenue link: a deal waiting on a certificate (vendor claim only).
- Best independent evidence: remaining staff workload and price (not about Secfix).
- Plausible compounding, inference: blocked deal plus long route plus scarce staff time; price plus workload weakening the buy.
- Apparently minor: onboarding friction (author's judgment).
- Unknown: revenue effect of questionnaires.

## 5. Recommended fixes, in order
1. Remove the invented B pain, return the price pain to A.
2. Park B as an unproven situation or restore its certificate rules; close the gaps between segments.
3. Correct "every part is vendor-sourced"; add the limits of 27 of 37; call the desk test a preliminary signal.
4. Tag every line as evidence or assumption with its source.
5. Drop equal counts: list pains by importance with the compounding combinations, minor ones marked low; restore onboarding; leave C empty.
6. Replace B's worksheet and estimator; for A, build a buyer-request reply kit (decode the clause, questions to ask, draft reply in German and English, dated plan).
7. Recode borderline desk-test rows with a second reader; add non-vendor evidence.
8. Show the regulated and mid-market counter-evidence.
9. Rahul approves segments, then run the free-resource audit on offers.
10. Replace grade codes such as E1 with plain words.

## 6. Open decision for Rahul
Approve phase 1 so the company list can start? Needs new research (about 12 searches, first segment only). Nothing is committed to git.

## 7. Update after Rahul said fix them
Fixes 1 to 8 and 10 applied to the artifact source and files using existing research; fix 7 (second reader) and fix 9 remain open. Record: `changes-2026-12-22.md`. New: `01-understand/evidence-ledger.md`. Phase 1 approval still open, company list on hold.

## 8. Second audit and correction pass (ChatGPT, then Claude)
ChatGPT audited this pull request and returned 23 findings. Verdict: do not merge as is; method-only dry run. Corrections applied from existing research, status per item in `changes-2026-12-22.md`. Artifact not checked in a browser. Still open: second reader, source id check against `claims.yaml`, Rahul's phase 1 approval, selection threshold decision, job-based grouping question, the fact that this proof is about Secfix's customers while Secfix described a different problem (separate data, outreach and communication setups).
