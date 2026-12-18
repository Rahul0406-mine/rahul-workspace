# Run report, slice 5: public timing indicators

Status: hypothetical diagnostic on public data, 2026-12-12. No Secfix or company internal system was accessed. Nothing was sent to anyone. Review status is pending on every record.

## Results
| Item | Count |
| --- | --- |
| Signal records (signals.jsonl) | 33 |
| Synthetic fixtures (synthetic-fixtures.jsonl, never counted with real signals) | 8 |
| Tests run | 74, all passed (test-results.txt), 15 of them deliberate failures that must be rejected |
| Signals found | 23 |
| Not found after search | 6 |
| Not checked (page not read) | 4 |
| Rule applied, 12 in all | split below |
| Fresh on a stated event date | 1 (Atira funding) |
| Fresh on an assumed event date (article date proxy) | 5 (Sipfront, reebuild, Klarent, Delta Labs, Valuemize funding) |
| Fresh on a page update stamp, content change not verified | 1 (Kickscale trust page, recheck flag kept) |
| Currently listed at observation | 4 (clarait, Kickscale, Klarent, Delta Labs hiring; clarait is also marked conflicting) |
| Stale on an assumed event date (article date proxy) | 1 (Kickscale funding, 577 days against the 365 day guess) |
| Rule not applied ("no rule") | 21, reported apart from the stale share |
| Evidence conflicting | 3 (clarait funding, clarait hiring, Atira hiring plan against headcount) |
| Evidence unverified | 1 (pretix unlabelled page date) |

Stale signal share, over the 12 signals a rule could be applied to: 1 of 12. This is a count under guessed windows, not a market statistic. Only 1 of the 12 rests on a stated event date; 5 rest on an article date proxy, 1 on an update stamp and 4 on the day the listing was read.

Per type: funding 10 records (9 found, 1 not found); hiring 11 (5 found, 2 not found, 4 not checked); security or compliance 10 (7 found of which 5 are baselines, 3 not found); other public event 2 (both found, no rule); technology change 0; leadership change 0.

What the data shows without interpretation: six of the nine found funding records are inside the guessed 365 days (one on a stated date, five on article dates), one is stale and two have no usable date; the only dated trust page update is Kickscale (2026-11-10); Klarent shows the longest role list; four companies have no readable role list. Funding recency is partly an artefact of the discovery method (companies were found through funding news).

## Cost
| Item | Number |
| --- | --- |
| Free page fetches | 13 |
| Free web searches | 2 |
| New public lookups in all | 15 |
| Paid calls | 0 |
| Files written in the slice folder | 9, plus a cache folder from running Python |
| Data reused from slice 3 | funding amounts and dates, certificate statements, the clarait conflicts |

## What is weak
- Quotes: several come from search or fetch summaries, not direct page text.
- Event dates for six of the seven dated funding rounds are assumed from article dates, and the result label says so.
- Hiring results show a role was listed on the day it was read, not that the need is new.
- The Kickscale update stamp is not a verified content change; no earlier copy exists.
- Technology change and leadership change have rules but no data; the rules are placeholders.
- One observation date, so no real change detection.
- Four hiring signals are not checked; ten companies and a single pass is a small sample.
- Every window is a guess; none was tested against any outcome.
- Relevance labels are a guess.
- The cohort was selected on funding news, which biases funding recency.

## What it does not prove
That any signal means a company will buy, that the freshness windows are right, that a missing signal means nothing is happening, that certificate claims are valid, or anything about Secfix's real accounts. It shows only that dated public signals can be recorded with separate dates, sources and interpretations, and that bad or misleading ones are caught by tests.

## Hand-off note for slice 6, account prioritization (updated for version 2)
- Read `fit.jsonl` and `signals.jsonl` as two separate inputs joined by company id; show both beside each other in the ranking, never one blended number.
- A strong timing signal must not lift a company whose fit class is no fit (for example a stated certificate) unless an explicit written rule says so. Kickscale and Klarent are the test cases: no fit, with fresh signals.
- Show missing evidence in the ranking: count not found, not checked, conflicting and no rule signals per company, and carry review status.
- Treat "no rule" as unknown, not as zero timing; never turn not found into a low timing rank.
- Use the freshness group field (fresh, listed, stale, no rule) rather than parsing labels; call the top timing level fresh public signal with hypothesized relevance and never imply purchase intent.
- Count fresh and stale only where a rule applied; keep the guessed windows visible and make a changed window visibly change the order.
- Exclude fixtures and not a timing indicator signals from any timing count; show them as flagged.
- Overfit: see the blind classification design in slice 6; do not add companies to the same cohort.
