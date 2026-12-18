# Run report: slice 3, account research records, 2026-12-12

Status: hypothetical diagnostic. Public pages only, no paid calls, nothing sent.

## Result
- Measurement fields file written: `../03-measurement-fields.md` (12 event types, 12 metrics, no predictive metric).
- Ten company records in `records.jsonl` with provenance on every field; cohort table in `cohort.md`.
- Test set passed 23 of 23 (after the second review fixes) including one deliberate failure (a "not certified" from a missing badge is rejected) and the interface test with workflow 2 (`test-results.txt`).
- Finding: 5 of 10 cohort companies state an ISO 27001 certificate themselves, so they are disqualifiers on the profile; this shows the disqualifier rule matters for this ten-company cohort found through funding news. It says nothing about how common certificates are among small German speaking software companies: the cohort is not a random sample and size is unknown for 8 of 10. Open candidates for slice 4: clarait, Sipfront, reebuild, Delta Labs, Valuemize.

## Cost
- Calls: 9 web searches (free, built in), 4 fetch agents, about 42 page fetches, 2 failed fetches (403) and one timeout.
- Tokens, this chat (script reading): 1,808,082 total: 1,684,427 cache reads, 103,417 cache writes, 20,198 output, 40 input. Fetch agents add about 325,000 tokens on top (8k, 77k, 145k, 95k as reported by each agent).
- Compared with the 1.58 million baseline of slice 1: higher. The cause is the same: the chat's own context is re-read on every call (about 190k of start-up context on this chat before any work). The fetch agents kept raw pages out of the chat.

## Changes after the ChatGPT review (saved in `../chatgpt-review-of-slice-3.md`)
- Atmen now follows the same certificate rule as Atira and Klarent (supported, medium confidence, not independently verified); verification status added to every certificate field.
- Search state added to every field; segment labelled a hypothetical assumption; identity source and a hypothetical label on the match note added. Tests grew from 11 to 16 after the first review and to 23 after the second review (23 of 23 pass, see `test-results.txt`; the earlier "17 of 17" figure was wrong, the file held 16).
- The expected good and bad companies are test expectations from the same research, not independent validation.
- Not applied: no live re-check of the ten sites and no certificate document opened (needs new fetches).

## What is weak
- Headcount known for 2 of 10; segment empty until slice 4.
- No certificate document opened; all certificate statements are company claims.
- Cohort found from funding news, so it leans toward funded companies; that is a bias for any later fit result.
- Search tool is US oriented and weak for German companies; 13 candidates found, three needed extra searches.

## Next slice
Slice 4, account fit assessment. Input pack: HANDOFF, DEC-285, plan v2, `01-ideal-customer-profile.md`, `03-account-research-records/records.jsonl` and `cohort.md`, task extract for fit assessment from the classification file. Known good and bad checks: use Delta Labs and Valuemize as expected good, pretix and Atira as expected bad.

## Changes after the ChatGPT review of slices 4 to 6
- Records now carry an `identity` object with its own source, evidence status and confidence for name, domain, country and hq_city. Name and domain rest on the company homepage (supported, medium). Country and city were transcribed from the homepage or the funding article and the exact page and quote were not saved, so they are incomplete at low confidence. Slice 4 reads this to mark region as weak evidence.
- New tests: per-field identity provenance, identity values equal flat fields, country and city not marked supported without a quote, pretix city unknown, Klarent certificate claim recorded as not checked, Atira and Atmen read on a page.
