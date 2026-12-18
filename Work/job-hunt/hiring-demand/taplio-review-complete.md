# Taplio review, complete (written 2026-12-12, cross-verified and corrected)

Method: every call and result count was recounted from the raw logs with scripts, then recounted again by an independent check. No Taplio call was made. "Unverified" means no file proves it. "The interface" means the Taplio programming interface. Times are Coordinated Universal Time unless said; India time is plus 5:30. Paths are relative to the workspace root; F means Work/job-hunt/hiring-demand/taplio-final.

## 1. Use, plan and trial terms

- Two uses: (a) the interface, called from scripts; (b) the Taplio website in the Orca browser (Viral posts, Ask Taplio, lead magnet) on 9 Dec and 12 Dec [.machine/chats/2026-12-09-taplio-segment-verification/state.yaml; F/browser/browser-search-2026-12-12.md].
- Purpose: Content Creation research first, then Job Hunt research on who hires GTM Engineers [.machine/chats/2026-12-06-taplio-api-key-test/state.yaml; .machine/chats/2026-12-11-taplio-chatgpt-pack/state.yaml].
- Trial runs to 2026-12-12 [.machine/archive/records/decisions-archive.jsonl, DEC-257]. Taplio's help article: 7 day free trial with Pro features and limited AI; the plan starts at day 7 or when the trial AI limit is reached; cancel in Settings, Billing [.machine/chats/2026-12-06-taplio-api-key-test/taplio-api-key-test-conversation.md, lines 759 to 790]. End hour unknown, open in [.machine/chats/2026-12-12-decisions-cleanup/state.yaml] and [.machine/chats/2026-12-12-taplio-second-pull/state.yaml].
- Plan name: the settings screen showed "STANDARD", a name the current help pages do not list (Starter, Growth, Pro) [same conversation, line 2397]. Price and charge date: unverified, in no file.
- 36 endpoints: unverified by recount, stated in both chat records [.machine/chats/2026-12-06-taplio-api-key-test/state.yaml]. Documented trial caps: 50 post search calls a day, every page counts as a call; 100 leads a day, counted per lead returned, a call returning no lead costs nothing; over 2,000 calls in 24 hours gives 429; leads and comments need Pro or the trial [same conversation, lines 629 to 631, 1364 to 1370]. Day resets at 00:00, which is 05:30 India time [.machine/chats/2026-12-12-decisions-cleanup/state.yaml]. No limit seen on comment reading [F/README.md].
- Our own cap from 6 Dec: 45 post searches a day [.machine/archive/records/decisions-archive.jsonl, DEC-254; .machine/scripts/taplio-search.py, CAP = 45].
- Whether interface calls spend artificial intelligence credits: unverified; the website counter showed "infinity", unresolved [.machine/chats/2026-12-06-taplio-api-key-test/state.yaml].
- Taplio Connect failed in the Helium browser; Google Chrome is needed [same state.yaml].
- Cost: none recorded. DEC-277 says Rahul will cancel on 12 Dec and not pay [.machine/decisions.jsonl]. No file confirms the cancel happened: unverified.

## 2. Every pull, in date order

| Date | Endpoint or page | Query or input | Calls | Results | Saved at |
| --- | --- | --- | --- | --- | --- |
| 2026-12-06 about 10:34 to 11:06 | posts, analytics, drafts, comments, feeds, engagement feed, inspirations, leads, connections, media, leads header check | read-only key tests, limit 1 to 3 | at least 12, in no log | not saved; the leads call returned 3 leads | only in .machine/chats/2026-12-06-taplio-api-key-test/taplio-api-key-test-conversation.md lines 193, 420, 493 |
| 2026-12-06 13:27:35 to 13:27:37 | post search | six test queries, first try | 6 | 0 (all status 403) | Work/Taplio Research/results/raw/, results/calls.jsonl |
| 2026-12-06 13:27:49 to 13:28:08 | post search | same six, limit 10 | 6 | 60 | same |
| 2026-12-06 16:27 | cache check | repeated query | 0 (cache hit) | 0 | Work/Taplio Research/results/calls.jsonl |
| 2026-12-06 16:28 to 16:42 | post search | six planned queries, limit 20 | 6 | 120 | same |
| 2026-12-09 | website Ask Taplio | blind rounds one to three (round two strict filter 0 posts, round three 5) | 3 rounds, not interface calls | text | .machine/chats/2026-12-09-taplio-segment-verification/taplio-log/ |
| 2026-12-09 | website Viral posts | 24 queries | 24 | 524 unique posts (recounted) | taplio-log/viral/ |
| 2026-12-09 | website lead magnet | 32 successful queries plus 2 failed filtered queries, 34 attempts | 32 | 410 unique posts (recounted) | taplio-log/leadmagnet/, leadmagnet-fail/ |
| 2026-12-09 | website Viral posts, broad | 30 queries | 30 | 228 unique (recounted) | .machine/chats/2026-12-09-taplio-post-analysis/taplio-log-top/ |
| 2026-12-10 13:36 to 13:58 | post search by author, 25 handles | limit 20 then 30, 365 days | 44 | 132 | Work/job-hunt/hiring-demand/calls.jsonl, raw/ |
| 2026-12-10 13:37:55 to 13:37:59 | author test lines | manual | 3, not in calls.jsonl | one test returned 5 posts, two empty | Work/job-hunt/hiring-demand/raw/author-tests.log |
| 2026-12-11 15:36 to 15:38 | people search | titles: Head of GTM Engineering, GTM recruiter, founders, Head of GTM, RevOps | 15 ok | 100 | F/calls.jsonl, raw/ |
| 2026-12-11 15:39 to 16:25 | post search by author | 50 handles; 49 calls limit 20, the vaanand call limit 30 with a cursor | 50 | 60 (7 handles had posts, 43 empty) | same |
| 2026-12-11 15:41 to 15:57 | comments | 67 distinct post addresses plus cursor pages | 143 | 1,019 | same |
| 2026-12-11 19:39:34 | people search | GTM, Recruitment Consultant | 1 | 0, status 429 | same |
| 2026-12-12 13:23:20 to 13:23:40 | people search | GTM plus Recruitment Consultant, Talent Partner, Headhunter, Recruitment Founder, Executive Search Consultant, limit 20 | 5 | 74 (12, 13, 15, 17, 17) | same |
| 2026-12-12 13:23:44 to 13:24:49 | post search by author | 25 handles in F/second-pull.sh | 25 | 0 | same |
| 2026-12-12 | website Viral posts | four recruiter queries | 4 | no recruiters | F/browser/ |

Counted: Work/Taplio Research/results/calls.jsonl 18 calls and 1 cache hit (19 lines); Work/job-hunt/hiring-demand/calls.jsonl 44; F/calls.jsonl 239 (143 comments, 50 post searches on 11 Dec, 25 on 12 Dec, 16 plus 5 people searches). Logged interface total 301. Unlogged: at least 12 on 6 Dec plus 3 test lines on 10 Dec, so at least 316 interface calls in all.

Scripts: .machine/scripts/taplio-search.py (6 Dec); hiring-demand/pull.py and export.py (10 Dec, export makes no network call); F/call.py (11 and 12 Dec, GET only, never repeats an identical successful call).

## 3. Limits, quota, errors

| When | What | Exact text | Source |
| --- | --- | --- | --- |
| 6 Dec 13:27 | six post searches | status 403, body `error code: 1010` | Work/Taplio Research/results/raw/20261206T132735-t1-plain-gtm-engineer.json |
| 6 Dec 13:27 to 13:28 | same queries 12 to 33 seconds later | status 200, all six worked | Work/Taplio Research/results/calls.jsonl |
| 11 Dec 15:49 | one comments call | 503 `upstream_unavailable`, "Request exceeded the 40s server deadline." | F/calls.jsonl |
| 11 Dec 19:39 | people search | 429 `rate_limit_exceeded`, "You have used today's allowance of 100 leads. It resets at 00:00 UTC.", retryAfter 15625, header Retry-After 15625 (19:39:34 plus 15625 seconds is 23:59:59) | F/calls.jsonl |

- Leads 11 Dec: exactly 100 results in 15 successful calls, then the 429. The allowance counts people returned, not calls; Taplio documents this ("each lead returned counts ... a call that returns no lead costs nothing") [.machine/chats/2026-12-06-taplio-api-key-test/taplio-api-key-test-conversation.md, line 631].
- The 429 call is the "test call" named in the decisions-cleanup chat: 19:39:34 UTC is 01:09 India time on 12 Dec, and that chat ended at 01:10 [.machine/chats/2026-12-12-decisions-cleanup/state.yaml]. It is logged.
- Post searches 11 Dec: exactly 50 calls, equal to the daily allowance; no error. Whether call 51 would fail: unverified.
- Only 1 of 239 calls recorded a rate header (the 429). No errors on 12 Dec in 30 calls.

## 4. What was found

| Item | Count | How reached | Source |
| --- | --- | --- | --- |
| 6 Dec posts | 180 observations, 172 distinct post addresses, 157 distinct post texts, 134 authors | recounted from raw; 6x10 + 6x20 = 180 | Work/Taplio Research/results/raw/; Work/Taplio Research/README.md |
| 9 Dec posts | 524 viral, 410 lead magnet, 228 broad | recounted from all-unique.json | .machine/chats/2026-12-09-taplio-segment-verification/taplio-log/; .machine/chats/2026-12-09-taplio-post-analysis/taplio-log-top/ |
| 934 niche posts analysed | 934 rows, 902 distinct posts (viral and lead magnet share 32 posts) | sum of the two logged sets 524 + 410; overlap found in the cross-check [Work/job-hunt/hiring-demand/taplio-cross-verification.md] | .machine/chats/2026-12-09-taplio-post-analysis/state.yaml |
| 10 Dec author posts | 132 posts, 9 of 25 people had any | summed results; unique addresses 132 | Work/job-hunt/hiring-demand/calls.jsonl; hiring-people-posts.md |
| 11 Dec people | 100 returned, 96 distinct profile addresses (4 repeats), 10 more off target (engineering, pre-sales, sales titles), 86 rows in README; same 96 by name and by address | counted raw; counted README profile rows | F/raw/; F/README.md |
| 11 Dec author posts | 60 posts, 7 people (nicolasdruelle 15, skhanna3 2, luirichard 1, rubenvleurick 7, faraz-ahmed-delta 7, leszekl1 1, vaanand 27) | per call results | F/calls.jsonl |
| 11 Dec comments | 1,019 comments, 727 commenters, 59 posts with comments | unique comment ids, commenter addresses, post addresses counted from raw | F/raw/ |
| 12 Dec people | 74 returned, 74 distinct; 63 listed, 11 removed as not GTM recruiters | counted raw; counted 63 table rows | F/raw/; Work/job-hunt/hiring-demand/talent-hunters.md |
| Both days people | 169 distinct (96 + 74 minus 1 overlap) | set union | F/raw/ |

Hiring signals from posts: Vanta, The Revenue Architects, The Workflow Company, Clay, Noemie Jacquemin [F/README.md]. Names seen in the 12 Dec website search, not yet checked: Piyush Agarwal (Reo.Dev, Bangalore, an India route), Dan Rosenthal (Workflows.io), Michel Lieben, Darrell Clack [F/browser/browser-search-2026-12-12.md]. Web check and recruiter channels in web-check-2026-12-11.md and talent-hunters.md came from web search, not Taplio.

## 5. What is empty or failed

- 25 post searches on 12 Dec: all `data: []`, status 200, no error [F/calls.jsonl]. Fact: empty without error, not a quota block (people searches in the same minute returned 74). Reason: guess, Taplio's post search holds only some posts (index floor about 40 likes, from .machine/chats/2026-12-06-taplio-api-key-test/taplio-api-key-test-conversation.md lines 2100, 2134). talent-hunters.md states "Taplio's post database holds none for them" as fact; no file proves it.
- 11 Dec: 43 of 50 post searches empty, including the last two at 16:25 (jakewillerton, rhea-joy-guinang-6bb629292), which are the "two recruiter post searches" in [.machine/chats/2026-12-11-taplio-results-and-hunters/state.yaml]. 10 Dec: 16 of 25 handles empty [hiring-people-posts.md].
- 15 of 143 comment calls empty with status 200: guess, cursor pages past the end or posts without comments.
- 503 on 11 Dec: the same post address was called again at 15:51 and returned empty with status 200 [F/calls.jsonl, post 7438593858306908160]. README says "not retried" [F/README.md].
- 403 code 1010 on 6 Dec: reason unverified; guess, a request signature filter, since it passed seconds later.
- Four website searches on 12 Dec matched topics, not recruiter profiles [F/browser/browser-search-2026-12-12.md]. Comments are top level only [F/README.md].

## 6. Unknown

- Trial end hour, price, charge date, whether cancelled. Plan name shown as "STANDARD".
- Whether interface calls spend artificial intelligence credits.
- Taplio terms on storing and quoting output (PARK-205) [.machine/parked.jsonl]; not read.
- Whether call 51 of post search would be refused.
- Why the 25 post searches were empty.
- Number of endpoints (36) not recounted.

## 7. Remains to do

- Rahul checks billing, end hour, cancels (DEC-277). No call needed.
- Open the 63 profiles and read recent posts (talent-hunters.md). No call needed.
- More people pages: the first 12 Dec call had `has_more: True`; allowance resets 13 Dec 00:00, likely after the trial. Needs more Taplio calls: not planned.
- Parked: only PARK-209 (limit and filter test) needs a call; PARK-216, 217, 222 need none [.machine/parked.jsonl].
- Fix talent-hunters.md line 7, which still says the 12 Dec Taplio search is "still to be added".

## 8. Decisions touching Taplio

| Id | Date | One line | Source |
| --- | --- | --- | --- |
| DEC-253 | 2026-12-06 | Taplio profile title Aspiring GTM Engineer, three audiences (archived) | .machine/archive/records/decisions-archive.jsonl |
| DEC-254 | 2026-12-06 | Post research through the interface, cache all, cap 45 of 50 (archived) | same |
| DEC-255 | 2026-12-06 | Taplio research is chat first, through Taplio's own chat. Full text only in a cut-off chat export; in no records file | .machine/chats/2026-12-06-review-codex-value-proposition/review-codex-value-proposition-conversation.md line 547 |
| DEC-256 | 2026-12-06 | No Taplio search of any kind until the foundation is laid; lifted by DEC-257 | same file, line 548 |
| DEC-257 | 2026-12-06 | Taplio gate lifted, trial to 2026-12-12, every call logged (archived) | .machine/archive/records/decisions-archive.jsonl |
| DEC-258 | 2026-12-09 | Founder statement fixed; foundation built without earlier Taplio research | .machine/decisions.jsonl |
| DEC-277 | 2026-12-11 | Cancel trial 12 Dec; last use a read only pull in taplio-final/ | .machine/decisions.jsonl |
| DEC-278 | 2026-12-11 | Agency recruiters and talent hunters matter more than single company hiring managers (text does not name Taplio; it steered the second pull) | .machine/decisions.jsonl |

## 8a. Cross-check by ChatGPT, adjudicated

ChatGPT reviewed this file: [Work/job-hunt/hiring-demand/taplio-chatgpt-review.md]. Each of its 29 findings was checked against the raw files: [Work/job-hunt/hiring-demand/taplio-cross-verification.md]. Result: 20 confirmed, 1 rejected (finding 3, the name versus address concern; the address recount gives the same 96, 74 and 169), 2 open (17, 20; evidence sits only in ChatGPT's own files), 6 judgment calls for the account owner.

Corrections now in this review:
- 44 author search calls for 25 handles: 18 handles had two calls, 1 handle had two cursor calls, 6 handles had one call [cross-verification file].
- Author search yield: 9 of 25 handles on 10 Dec, 7 of 50 on 11 Dec, 0 of 25 on 12 Dec. The empty result is a failed method for checking recruiters, not a finding about recruiters.
- The four 12 Dec website Viral posts searches found no recruiter profiles: a failed discovery method, not proof recruiters are absent.
- 100 leads a day and 50 post search calls a day are documented trial limits; the observed 429 on 11 Dec confirms the lead limit for this account. Call 51 was never tested. The 316 interface call total is a minimum, not an audited exact figure.
- Every people list (86 on 11 Dec, 63 on 12 Dec) is a list of leads from headline text only. None is a verified channel for early career roles.
- Not raised by ChatGPT: the cross-check agent said the 11 people removed from the 74 included recruiters. Rechecked against the raw headlines: 8 were rightly removed and 3 (Rebecca Herbert, Luisiana Cruz, Caitlin Gardner) were restored, so the list is now 66 [Work/job-hunt/hiring-demand/talent-hunters.md]. The cross-check agent's descriptions of Gillow, Gonzalez, Yadav and Ganguli did not match the raw files [Work/job-hunt/hiring-demand/taplio-final/raw/v1-leads-20261212T132335-b9c018.json].
- Billing check and cancellation confirmation stay the top open item.

## 8b. ChatGPT independent research (public sources, 2026-12-12)

Full reply: [Work/job-hunt/hiring-demand/taplio-chatgpt-research.md]. ChatGPT did not see the raw files. Points that change this review:
- 403 with body `error code: 1010` is a Cloudflare browser-signature block, not Taplio's subscription meaning of 403. Our own scripts used different client names: `research-client` [Work/job-hunt/hiring-demand/pull.py], `curl/8.5.0` [Work/job-hunt/hiring-demand/taplio-final/call.py]. Whether the 6 Dec scripts differed is unverified; it is a testable lead for cause, but cause stays unknown.
- Taplio's public API reference documents 50 successful post search calls a day on the trial, resetting 00:00 UTC. The 100 leads a day figure is not in any public page ChatGPT found: it is an observed limit on this account (the 429), and earlier claims that it is documented came from Taplio's own chat, not a public page.
- The same reference says that when an author is given, the minimum likes, minimum length and follower cap defaults go to zero. So the "engagement floor" guess for the empty author searches is less likely; incomplete indexing of Taplio's post library is the remaining guess. Unverified whether our requests overrode those defaults.
- Taplio's in-app Viral posts search (300 searches a day) is a separate counter from the API's 50.
- Trial: 7 days; the plan starts at day 7 or when the trial AI allowance runs out; no end hour is published. Cancellation: Settings, Billing, Cancel subscription.
- Terms: Taplio's terms ban robots and automatic copying in broad words; it also publishes an API for programmatic use; LinkedIn's agreement separately restricts copying. ChatGPT's view: compliance is ambiguous, not proven violated and not certified. Not a legal opinion.
- Recruiters: a headline is a lead; a post naming a client role is stronger; a placement or live agency mandate is strongest. The 66 stay headline-screened leads.
- ChatGPT agrees: close research; billing check is top open item; archive PARK-209; record the removed people with raw headlines (done in talent-hunters.md).

## 9. Discrepancies

| Item | Summary says | Recount | Paths |
| --- | --- | --- | --- |
| Post searches 11 Dec | 48 | 50 (two at 16:25, after progress.json written about 15:59) | F/progress.json, F/README.md; F/calls.jsonl |
| People searches 11 Dec | 15 calls, 0 failed | 16 calls, 1 failed (429 at 19:39) | same |
| 503 retry | not retried | retried once, empty 200 | F/README.md; F/calls.jsonl |
| Empty post searches | "database holds none" (fact) | only "empty" is proven | talent-hunters.md; F/calls.jsonl |
| 6 Dec distinct posts | 157 | 172 addresses; 157 is distinct texts | Work/Taplio Research/README.md |
| Unlogged calls | 3 | at least 15 | section 2 |
