# Verification of taplio-review-complete.md (2026-12-12)

Method: every number recounted with python and shell from the raw files. No network call. Paths are relative to the workspace root. H = Work/job-hunt/hiring-demand, R = Work/Taplio Research/results, F = Work/job-hunt/hiring-demand/taplio-final (written out in full below).

## Checked claims

| Claim in review | Source path | Result |
| --- | --- | --- |
| 6 Dec: 6 first-try calls, all 403, 0 results | Work/Taplio Research/results/calls.jsonl | match |
| 6 Dec first-try time 13:27 | same | match (13:27:35 to 13:27:37) |
| 6 Dec "same six" at 13:27, limit 10, 60 results | same | mismatch: time is 13:27:49 to 13:28:08; 6 calls, 60 results match |
| 6 Dec six planned queries 16:28 to 16:42, limit 20, 120 results | same | match |
| 6 Dec cache check 16:27, 0 calls | same | match (id cachecheck2, event cache hit) |
| R totals: 18 calls and 1 cache hit | same (19 lines), raw/ has 18 files | match |
| 403 body `error code: 1010` | Work/Taplio Research/results/raw/20261206T132735-t1-plain-gtm-engineer.json | match |
| 403 passed seconds later | calls.jsonl | match (about 12 seconds) |
| 157 different posts, 134 authors, 180 observations | R/raw/*.json recounted | mismatch: 180 observations, 172 distinct post addresses, 157 distinct post texts, 134 distinct authors (README line also says this) |
| 6x10 + 6x20 = 180 | calls.jsonl | match |
| 10 Dec: 44 calls, 13:36 to 13:58, 25 handles, 132 posts, 9 handles with posts, 16 empty | Work/job-hunt/hiring-demand/calls.jsonl, raw/ | match (18 calls limit 20, 26 calls limit 30 with 365 days; 132 distinct addresses) |
| 10 Dec per person table sums to 132 | hiring-people-posts.md | match |
| 10 Dec 3 test lines, one with 5 posts, two empty, not in calls.jsonl | Work/job-hunt/hiring-demand/raw/author-tests.log | match (13:37:55, 13:37:57, 13:37:59 UTC) |
| 11 Dec people: 15 ok calls, 15:36 to 15:38, 100 results | F/calls.jsonl | match |
| 11 Dec people: 96 distinct, 86 README rows | F/raw, F/README.md | match (96 by name and by address; 86 profile rows) |
| 429 at 19:39, text, retryAfter 15625, header 15625 | F/calls.jsonl | match; 19:39:34 plus 15625 s is 23:59:59 |
| 19:39 is 01:09 India time on 12 Dec | computed | match |
| 11 Dec post searches: 50 calls, 15:39 to 16:25, 60 results, 7 with posts, 43 empty | F/calls.jsonl | match |
| 11 Dec post searches "limit 20" | same | partly: 49 calls limit 20; the vaanand call (27 posts) used limit 30 with a cursor |
| Per person counts nicolasdruelle 15, skhanna3 2, luirichard 1, rubenvleurick 7, faraz-ahmed-delta 7, leszekl1 1, vaanand 27 | same | match |
| 11 Dec comments: 143 calls, 1,019 results, from 15:41 | same | match (15:41:27 to 15:57:51) |
| 1,019 unique comments, 727 commenters, 59 posts with comments, 67 distinct post addresses | F/raw | match |
| 15 of 143 comment calls empty with status 200 | same | match (16 with zero results including the 503) |
| 503 at 15:49, text "Request exceeded the 40s server deadline." | same | match |
| 503 post called again, empty 200 | same | match (15:51:07, post 7438593858306908160) |
| 12 Dec people: 5 calls, 74 results (12, 13, 15, 17, 17), 13:23 | same | match |
| 12 Dec 25 post searches, 13:23 to 13:24, 0 results, status 200 | same, second-pull.sh (25 handles) | match |
| 12 Dec 63 listed, 11 removed | talent-hunters.md | match (63 data rows) |
| First 12 Dec call has_more true | second-pull.log | match |
| 169 distinct over both days | F/raw | match (96 + 74 minus 1) |
| F/calls.jsonl 239 lines: 143 comments, 50 and 25 post searches, 16 and 5 people | same | match |
| Interface total 301 logged | 18 + 44 + 239 | match |
| "plus 3 unlogged test lines" | | mismatch: at least 15 unlogged calls (see omissions) |
| Only 1 of 239 calls has a rate header | F/calls.jsonl | match |
| No errors on 12 Dec in 30 calls | same | match |
| 9 Dec: 24 viral queries, 524; 32 lead magnet, 410; 30 broad, 228 | .machine/chats/2026-12-09-taplio-segment-verification/taplio-log/, 2026-12-09-taplio-post-analysis/taplio-log-top/ | match, now recounted (query files 24, 32, 30; all-unique.json 524, 410, 228) |
| 934 niche posts "unverified" | state.yaml of post-analysis | mismatch of status: 934 is 524 + 410, the logged niche posts |
| Ask Taplio three blind rounds | taplio-log/01 to 03 files | match (round two strict filter gave 0 posts, round three 5 founder posts) |
| 36 endpoints | api-key-test conversation, state.yaml | unverified by recount; stated in both |
| Trial caps 50 post searches and 100 leads a day, resets 00:00 UTC | api-key-test conversation lines 629 to 631, 1364 | match |
| 100 leads counts people not calls "inference" | same line 631 | mismatch: documented, "each lead returned counts ... a call that returns no lead costs nothing" |
| Our cap 45 | .machine/scripts/taplio-search.py (CAP = 45), DEC-254 | match |
| Index floor about 40 likes | api-key-test conversation lines 2100, 2134 | match |
| AI credit counter "infinity" unresolved | state.yaml, PARK text | match |
| Plan name unverified, in no file | api-key-test conversation line 2397, park text | mismatch: screen showed "STANDARD" (name not in current help pages); price and charge date still unknown |
| Trial said to run to 2026-12-12 (DEC-257) | .machine/archive/records/decisions-archive.jsonl line 152 | match |
| Trial charge date | help article in same conversation | trial is 7 days; plan starts at day 7 or when the trial AI limit is reached: omitted by review |
| Trial end hour open | decisions-cleanup and second-pull state.yaml | match |
| DEC-253, DEC-254, DEC-257 archived, one lines | decisions-archive.jsonl | match |
| DEC-258, DEC-277 live | .machine/decisions.jsonl | match |
| DEC-278 in a Taplio list | .machine/decisions.jsonl | partly: text does not mention Taplio; source chat is the Taplio results chat |
| DEC-255, DEC-256 not found | .machine/chats/2026-12-06-review-codex-value-proposition/review-codex-value-proposition-conversation.md lines 547 to 548 | mismatch: both exist only in that chat export, cut off; DEC-255 chat first via Taplio's own chat; DEC-256 no Taplio search until foundation laid; DEC-257 lifted the gate |
| Test call named in decisions-cleanup unlogged | decisions-cleanup state.yaml, F/calls.jsonl | mismatch: it is the 429 call at 19:39:34 UTC (01:09 India), logged |
| "two recruiter post searches" no log entry | taplio-results-and-hunters state.yaml | mismatch: the two 16:25 UTC calls (jakewillerton, rhea-joy-guinang-6bb629292), empty, logged |
| README says 48 post calls, 15 people 0 failed, 503 not retried; progress.json 48 | F/README.md, F/progress.json | match (discrepancies are real; progress.json written 15:59 UTC) |
| talent-hunters.md "database holds none" | talent-hunters.md line before Method | match (still states it as fact) |
| 4 browser searches on 12 Dec | F/browser/browser-search-2026-12-12.md | match |
| PARK-205, 209, 216, 217, 222 | .machine/parked.jsonl | match (PARK-215 is archived) |
| DEC-277 cancel recorded; cancel happened | decisions.jsonl | unverified |

## Omissions found

1. At least 12 unlogged interface calls on 6 Dec in the api-key-test chat (about 10:34 to 11:06 UTC, local 16:04 to 16:36): one posts call, ten read-only calls (analytics overview, analytics posts, post drafts, comments, feeds, engagement feed limit 3, inspirations limit 3, leads limit 3, connections, media), one leads call limit 1 for headers. The leads call with 3 results counts toward that day's 100 leads. Source: .machine/chats/2026-12-06-taplio-api-key-test/taplio-api-key-test-conversation.md lines 193, 420, 493. The review said only 3 unlogged calls.
2. Interface rules from the spec: each post search page counts as a call; leads cost per lead returned, empty calls cost nothing; more than 2,000 calls in 24 hours gives 429; a same moment collision gives 429 with retryAfter 1; leads and comments need Pro or the free trial (403 insufficient_plan after trial on lower plans).
3. Trial terms: 7 day free trial with Pro features and limited AI; plan starts at day 7 or at the AI limit; cancel at Settings, Billing. Plan row showed "STANDARD".
4. DEC-255 and DEC-256 (see table), and that DEC-257 lifted the gate.
5. Two failed lead magnet queries in taplio-log/leadmagnet-fail (filtered rerun).
6. Browser folder content: 12 Dec notes name Piyush Agarwal (Reo.Dev, Bangalore, India route), Dan Rosenthal (Workflows.io), Michel Lieben, Darrell Clack; raw copies raw-q1.txt, raw-r52b462.txt, raw-r59addf.txt, raw-rb85959.txt; search.sh, parse.py; placement.yaml.
7. Taplio Connect failed in Helium; use Chrome (api-key-test state.yaml).
8. talent-hunters.md line 7 still says the 12 Dec Taplio search is "still to be added", stale.
9. The 11 Dec vaanand call was a cursor page with limit 30.
10. Second pull script: second-pull.log has 109 lines; a known 12 Dec first call returned next_cursor eyJvZmZzZXQiOjIwfQ.
