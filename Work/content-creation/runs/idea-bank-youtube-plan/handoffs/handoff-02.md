# Handoff 02: plan for analyzing the YouTube creators, ready for the list step

## 1. Header
- Task: a plan for choosing videos from 67 creators and counting what is new, repeated and important. Round 2, 2026-12-23 India time.
- Written by the Claude cloud session that wrote the plan and checked the audit. Previous handoff: `handoff-01.md`. Auditor's reply: `reply-01.md`.
- Version under review: `plan.md` version 3, first pushed in commit `f69d12b` on branch `content/youtube-analysis-plan-2026-12-23`, pull request 17, not merged.
- Audit type: none asked for now. Rahul goes to the list step next. This file is the record for whoever continues the work, or for a later audit.
- **Is another paper audit useful before the list?** No. The list reads only public titles, dates, views and lengths, it can be done again, and sections 2 and 3 of the plan are all it needs. What is still in doubt is whether the method works on other creators (B3) and what it costs (B4). Only the test can answer those. A paper audit could still find loose wording in the parts for steps 2 to 4. The right time to look at those again is after the list and before the captions of the 30 test videos.

## 2. FIXED: audit protocol

Identical in every handoff. No agent changes it; only the owner does.

1. First fix every bug with status open in section 13, including bugs the worker logged in round 0, and show proof for each fix. For each bug marked disputed, weigh both sides and either confirm the fix or reopen the bug, with the reason; if it turns on something only the owner can decide, mark it awaiting owner and add it to section 16.
2. Check section 14 to make sure no rule in section 3 and no decision agreed in earlier rounds was dropped.
3. Then audit the current version for new bugs.
4. Try to fix every new bug you find.
5. Write the next handoff using this template. Copy sections 2 and 3 unchanged, except for changes the owner stated during this round, recorded as section 3 describes.

Don’t report bugs already in section 13, whatever their status; add new evidence to the existing entry instead. If you think an earlier fix is wrong, mark it disputed, give the reason, and don’t quietly undo it. If you think a fixed rule causes a problem, raise it in section 16 and keep following the rule.

Approved by the owner on Dec 20.

Owner note, Dec 22: where the auditor cannot edit files, "fix" means exact before and after text, applied by the session that ran the audit.

## 3. FIXED: owner rules for this task
| ID | Rule | Reason | Source and where recorded | Date | Items |
|---|---|---|---|---|---|
| R1 | "eliminate the creators if "n" dont delete them from the list, just dont consider them for analysis" | Reason not given | Rahul's words, FIXED section of the plan | Dec 23 | W1 |
| R2 | "this plan should have the creator list only which i selected to analyze" | Reason not given | Rahul's words, FIXED section of the plan | Dec 23 | W1 |
| R3 | "categorize the channels with podcast, single creator based" | Each channel is different in size, pace and old against new | Rahul's words, FIXED section of the plan | Dec 23 | W1 |
| R4 | "some kind of criteria where we can only pull the important vidoes" | Reason not given | Rahul's words, FIXED section of the plan | Dec 23 | W2 |
| R5 | "only consider long form, no short form and also only videos from the past 1 year" | Reason not given | Rahul's words, FIXED section of the plan | Dec 23 | W2 |
| R6 | "see how much of informaition you get from all the scrtipts is repeating vs important and new" | Reason not given | Rahul's words, FIXED section of the plan | Dec 23 | W3 |
| R7 | "dont pull any yt videos yet". Since Dec 23 R15 allows the list only | Reason not given | Rahul's words, FIXED sections of `pick-videos` and `topic-map` | Dec 22 | all |
| R8 | A blank in his table means yes. Jordan Crawford and Maja Voje stay out: "their long form are not importnat" | Given in the quote | Rahul's words, FIXED section of the plan | Dec 23 | W1 |
| R9 | ~~The number of videos per channel is open: "i am not sure ... after i having conversation with chatgpt i will come to a cnclusion"~~ Replaced by R16 on Dec 23 | He wants the audit first | Rahul's words, FIXED section of the plan | Dec 23 | W2 |
| R10 | "keep it public, only that way chatgpt can view it" | ChatGPT must read the repo | Rahul's words, pilot `handoff-00.md` rule R4 | Dec 22 | all |
| R11 | The idea bank "will be backend, it will not be visible to anyone online" | For use in his own system only | Rahul's words, first message of the project. Older than R10, and the two conflict: section 16 | Dec 22 | W3 |
| R12 | Every short and every long script is analyzed line by line, no sampling, with locked tags, on Opus 5.5 | Reason not given | FIXED section of `sentiment-analysis`, not word for word | Dec 20 | W4 |
| R13 | Transcripts and reports go in git, videos and frames don't | Git is not a storage place | Pilot `handoff-00.md` rule R5, may not be his exact words | Dec 22 | W3 |
| R14 | vicky does only the bare minimum that needs vicky, then pushes | Cloud sessions can go on without it | FIXED section of `CLAUDE.md`, not word for word | Dec 20 | W4 |
| R15 | "Yes to both", to: "Can I pull that list once the fixes are in?" The list was described as "titles, dates, views and lengths only, no scripts or videos" | Real figures instead of guesses | Rahul's words, FIXED section of the plan | Dec 23 | W4 |
| R16 | "Yes to both", to: "Are you okay with starting at 2 and stopping at 5?" | Reason not given | Rahul's words, FIXED section of the plan | Dec 23 | W2 |

## 4. Goal, done, and stopping rule
- End goal: Rahul becomes known in go-to-market (GTM) for his own work. The idea bank feeds his videos and articles on LinkedIn and X.
- Goal of this plan: find the videos worth reading, and know which information is foundation, which is new and which is only repeated, at a cost he can carry.
- Done: the list step can start from the plan alone. It can: Rahul approved it and nothing it needs is open.
- Stopping rule (skill default): stop after one audit with no critical or major defect. It is not met on paper, because B3 and B4 are major and open. They need real data, so Rahul chose to go on to the list.

## 5. Work items and live state
| ID | Name | Round | Version | Status | Waits on |
|---|---|---|---|---|---|
| W1 | Creator list, formats and roles | 2 | plan version 3 | done | the list, to settle nine guesses |
| W2 | Rule for picking videos | 2 | plan version 3 | done | the list |
| W3 | Rule for new, repeated, important, and stopping | 2 | plan version 3 | ready to test | the test |
| W4 | Steps and test | 2 | plan version 3 | step 1 approved, a separate job on vicky | see section 16 |

## 6. Background and terms
- Rahul: the owner. Claude builds, ChatGPT audits, Rahul decides.
- Idea bank: a map of topics and how they connect. Today it holds 18 topics and 124 points from three videos by one creator.
- vicky: Rahul's own Linux computer. It can reach YouTube, cloud sessions cannot.
- Point: one claim, example or tool from a script. Group: all points that say the same thing. Voice: a person or company that speaks, wherever they appear.
- Standout, average and gap: the three kinds of picks, in section 3 of the plan.

## 7. How the work was done
1. Saved ChatGPT's reply as `reply-01.md` and checked it against the plan and the data.
2. Tried several limits for the matching search on the 37 known matches ([search-test.py](../../../idea-bank/youtube-analysis/search-test.py)).
3. Rewrote the plan shorter and moved what cannot matter before the test to a list for later.
4. Recorded Rahul's two new decisions, R15 and R16.

## 8. Where the work lives
- Repository `Rahul0406-mine/rahul-workspace` (public), branch `content/youtube-analysis-plan-2026-12-23`, pull request 17, not merged.
- The list job writes `video-list.csv` on its own branch. This branch does not hold that file.
- Creator search data: branch `content/idea-bank-youtube-creators-2026-12-22` (pull request 10), not on `main`.
- Out of an auditor's reach: Rahul's table (a private document) and the search notes behind three channels.
- Chat log: the audit ran in Rahul's own ChatGPT chat. `reply-01.md` is the record.
- Side effects: none. No skill or existing script was changed.

## 9. The work under review
| File | What it is | Changed this round |
|---|---|---|
| `Work/content-creation/idea-bank/youtube-analysis/plan.md` | The plan, version 3 | yes |
| `Work/content-creation/idea-bank/youtube-analysis/creators.csv` | The 67 creators, now with format and role apart | yes |
| `Work/content-creation/idea-bank/youtube-analysis/search-test.py` | The search test, so it can be repeated | new |
| `Work/content-creation/idea-bank/youtube-analysis/repeat-test.csv` | Two readers' labels for the 124 points | no |
| `Work/content-creation/runs/idea-bank-youtube-plan/handoffs/reply-01.md` | ChatGPT's second audit | new |

## 10. Changes this round

| ChatGPT said | What was done |
|---|---|
| B33: the search has no real limit | Fixed. At most 45 groups per point, whatever the size of the bank. It is tighter than the limit ChatGPT proposed, which allows 90 plus the word search. It finds 37 of 37, reading 24 on average |
| B35: no rule when no gap topic is left | Fixed as proposed: the place stays empty, with the reason |
| Question 1: the picks are samples, not a ranking | Added, and results are reported apart. The rest repeats the plan |
| Question 2: start with 2, one at a time, up to 5 | Taken, and approved by Rahul (R16) |
| Question 3: labels not proven, test on new scripts with a human | Taken: the test uses only new scripts, and half of Rahul's 30 pairs are ones the readers disagreed on. The proposed definitions say the same as the plan, so they were not swapped |
| Question 4: check every new group in the test, mark unclear voices | Taken. Cost: maybe more than 1,000 groups against the whole bank. It is measured on the first 10 videos, then Rahul decides about the other 20 |
| Question 5: important is not the same as true | One line added |
| Question 6: the stop numbers are not proven | Taken: removed from the rule, kept only as a starting idea for after the test |
| Question 7: feasibility only, cost is not a pass or fail | Taken. Eight checks, each reported by itself, and cost is a report for Rahul. Not taken: testing several orders for late videos, because each order means reading everything again. The share per video and position is reported instead |
| Question 8: format and role are two things | Taken. Podcast or show 14, one person 36, company channel 17. Role: agency 25, company 17, independent 23, unknown 2 |
| Question 9: mark 3 to 8 minute videos | Taken |
| R12: name the skill for the emotional analysis | Taken |

**One statement in the reply is wrong.** It says reader 2 marked point 21 important with no backing. In `repeat-test.csv` that reader marked it not important, and no point is marked important without backing. Its remark on point 6 is right, and the wording has excluded forecasts since round 1.

**Removed to make the plan shorter:** the option table and the questions for ChatGPT (both answered), the stop table, the limit of 2 videos for channels that are mostly off GTM and the one-round limit for product-only companies (R16 sets the same limit for every channel).

## 11. Decisions and assumptions
| Decision | Why | Confirmed by Rahul |
|---|---|---|
| Start with 2 videos, stop at 5 | R16 | yes, Dec 23 |
| Pull the list | R15 | yes, Dec 23 |
| Descriptions are not part of the list | He was told titles, dates, views and lengths only | not asked yet |
| Format decides the pick, role shows who gains | ChatGPT's point, and it matches how the rule already worked | no |
| Every new group is checked in the test | A sample could hide up to 10% wrong ones | no |
| All marks and stop numbers are starting numbers | No evidence yet | no |

Assumptions: 20 minutes for a normal video and 50 for a podcast. The list replaces them.

## 12. Verification and known limits
- By script: Rahul's table, the plan and `creators.csv` still hold the same 67 channels.
- By script, on the 37 known matches between different videos: words only finds 33, the new search finds 37 and reads at most 34 groups. With 325 notes on other subjects mixed into the bank it still finds 37, at most 35.
- Limit of that test: no topic holds more than 17 points, so the search sees nearly all of the topic. It says little about a topic with hundreds of points.
- A search by meaning, with a small language model, was not tried: the model could not be downloaded in the cloud session. It is the next thing to try if check 3 fails.
- Not checked by anyone else: version 3 of the plan. The list step does not depend on the parts that are untested.
- Roll back: close the pull request.

Pre-audit check output:

```
== pre-audit check 2026-12-22 for Work/content-creation/runs/idea-bank-youtube-plan/handoffs/handoff-02.md ==
bug rows: 47
RESULT: pass
```

## 13. Bug log
| ID | Item | What is wrong | Kind | Severity | Found | Status | Fix or note | Checked by |
|---|---|---|---|---|---|---|---|---|
| B1 | W1 | Six channels have almost no figures, three more have few, and the type of all nine is a guess | work defect | minor | round 0, worker | open | r1 still open (ChatGPT). Step 1a fills them, which R7 blocks. r2 still open (ChatGPT). The list is now approved (R15) | ChatGPT, r1 |
| B2 | W1 | "Past year, rough" multiplies one month by 12 and may count Shorts | work defect | minor | round 0, worker | open | r1 still open (ChatGPT). Replaced by real counts after step 1a. r2 still open (ChatGPT). The list is now approved (R15) | ChatGPT, r1 |
| B3 | W3 | The repeat test covers one creator | work defect | major | round 0, worker | open | r1 still open (ChatGPT). Eased: a second reader was added. Only the test in section 7 can close it. r2 still open (ChatGPT) | ChatGPT, r1 |
| B4 | W4 | The reading load rests on assumed video lengths and one creator's points per minute | work defect | major | round 0, worker | open | r1 still open (ChatGPT). Real lengths come with step 1a, real use with step 3a. r2 still open (ChatGPT) | ChatGPT, r1 |
| B5 | W2 | Topic is read from titles, so good videos with vague titles can be missed | work defect | minor | round 0, worker | open | r1 still open (ChatGPT). The check of 20 rejected titles now has a step. r2 still open (ChatGPT) | ChatGPT, r1 |
| B6 | W4 | The new parts of the scripts and skills are not built | work defect | minor | round 0, worker | open | r1 still open (ChatGPT). Built after the plan is agreed. r2 still open (ChatGPT) | ChatGPT, r1 |
| B7 | W3 | The bank is meant to be private (R11), but the repo is public (R10) and holds it | process defect | major | round 0, worker | awaiting owner | Section 16, question 1. r2 still open | none |
| B8 | W4 | With scripts only on vicky, cloud sessions cannot read them, which works against R13 and R14 | process defect | major | round 0, worker | awaiting owner | Same decision as B7. r2 still open | none |
| B9 | W3 | "Important" rests on a feeling, and the stop rule depends on it (finding 1) | work defect | major | round 1, ChatGPT | fixed verified | Plan section 4, step C. The check covered the tightened wording, see B43. r2 wording found in version 2 (ChatGPT). Rewritten shorter in version 3 | third fresh reader, independent |
| B10 | W3 | The stop rule leaves out disagreements (finding 2) | work defect | major | round 1, ChatGPT | fixed verified | Plan sections 4 and 5. r2 wording found in version 2 (ChatGPT). Rewritten shorter in version 3 | third fresh reader, independent |
| B11 | W3 | A match outside the 15 closest makes a point look new (finding 3) | work defect | major | round 1, ChatGPT | fixed unverified | Plan section 4, step A. Changed again for B33 after the check. r2 search changed again, see B33 | none since the last change |
| B12 | W4 | The two-reader check compares counts, not points (finding 4) | work defect | major | round 1, ChatGPT | fixed verified | Checks 8 and 9. r2 wording found in version 2 (ChatGPT). Rewritten shorter in version 3 | third fresh reader, independent |
| B13 | W4 | No rule for passing files between vicky and the cloud (finding 5) | work defect | major | round 1, ChatGPT | fixed verified | Plan section 7, "Passing files". r2 wording found in version 2 (ChatGPT). Rewritten shorter in version 3 | third fresh reader, independent |
| B14 | W2 | The guest rule shuts out useful guests (finding 6) | work defect | minor | round 1, ChatGPT | fixed verified | Plan section 3, podcast row. r2 wording found in version 2 (ChatGPT). Rewritten shorter in version 3 | third fresh reader, independent |
| B15 | W2 | Random draws cannot be repeated (finding 7) | work defect | minor | round 1, ChatGPT | fixed verified | Plan sections 3 and 4. r2 wording found in version 2 (ChatGPT). Rewritten shorter in version 3 | third fresh reader, independent |
| B16 | W4 | The first audit did not answer the ten questions one by one | process defect | major | round 1, coordinator | fixed verified | They stand at the top of section 1 now. r2 `reply-01.md` answers the eight open questions | Claude, against the question list |
| B17 | W4 | `NOW.md` does not mention this work | process defect | minor | round 1, ChatGPT | open | Left for the merge. Another open pull request changes the same file and would conflict. r2 still open (ChatGPT) | none |
| B18 | W4 | Captions after the test had no yes from Rahul, against R7 | work defect | critical | round 1, first fresh reader | fixed unverified | Step 4 and question 4: his yes before every round. r2 wording found in version 2 (ChatGPT). Rewritten shorter in version 3 | none |
| B19 | W4 | "Quote" meant Claude's words in one place and spoken words in another, so check 4 could not be measured | work defect | critical | round 1, first fresh reader | fixed unverified | Section 4: condensed first, no spoken words copied. Check 4 compares the point with the caption. r2 wording found in version 2 (ChatGPT). Rewritten shorter in version 3 | none |
| B20 | W3 | The stop rule used a figure that depends on reading order | work defect | critical | round 1, first fresh reader | fixed unverified | "New this round" is counted against the bank as it was before the round, and shared (B36). r2 wording found in version 2 (ChatGPT). Rewritten shorter in version 3 | none |
| B21 | W4 | Step 2 needed dates and descriptions that nobody had collected | work defect | critical | round 1, first fresh reader | fixed unverified | New step 1b on vicky. r2 wording found in version 2 (ChatGPT). Rewritten shorter in version 3 | none |
| B22 | W3 | Not said how "adds detail" and "disagrees" are grouped, and one example was wrong | work defect | major | round 1, first fresh reader | fixed unverified | Section 4, step B and the label table. Both readers had labeled point 58 by the wrong example. r2 wording found in version 2 (ChatGPT). Rewritten shorter in version 3 | none |
| B23 | W4 | Checks 5 and 9 could not be measured: labels change with the order | work defect | major | round 1, first fresh reader | fixed unverified | Check 5 compares pairs, check 9 uses the same order. r2 wording found in version 2 (ChatGPT). Rewritten shorter in version 3 | none |
| B24 | W4 | No action for some failed checks | work defect | major | round 1, first fresh reader | fixed unverified | "What happens on a fail". r2 wording found in version 2 (ChatGPT). Rewritten shorter in version 3 | none |
| B25 | W3 | No job for RevOps, so RevOps channels could never score | work defect | major | round 1, first fresh reader | fixed unverified | Ten jobs, RevOps added. r2 wording found in version 2 (ChatGPT). Rewritten shorter in version 3 | none |
| B26 | W2 | Videos per channel was stated in ways that conflict, and option C was built in | work defect | major | round 1, first fresh reader | fixed unverified | Sections 1, 5 and 7 follow the option Rahul picks. r2 wording found in version 2 (ChatGPT). Rewritten shorter in version 3 | none |
| B27 | W3 | The topic stop rule rested on very few points and dropped repeats | work defect | major | round 1, first fresh reader | fixed unverified | At least 20 points, and repeats are still counted. r2 wording found in version 2 (ChatGPT). Rewritten shorter in version 3 | none |
| B28 | W2 | "Usable" was not defined, and a channel with no standout had no rule | work defect | major | round 1, first fresh reader | fixed unverified | Section 3. r2 wording found in version 2 (ChatGPT). Rewritten shorter in version 3 | none |
| B29 | W3 | "Voice" was not defined | work defect | major | round 1, first fresh reader | fixed unverified | Section 2. Refined for B41. r2 wording found in version 2 (ChatGPT). Rewritten shorter in version 3 | none |
| B30 | W4 | Not said which file is the bank or what happens to the test points | work defect | major | round 1, first fresh reader | fixed unverified | Section 7, under the step table. r2 wording found in version 2 (ChatGPT). Rewritten shorter in version 3 | none |
| B31 | W4 | Points per video in section 5 did not fit section 6, and two multiples were off by one | work defect | minor | round 1, first fresh reader | fixed verified | About 55 and 140 points; 200 and 320 times | third fresh reader, independent |
| B32 | W4 | Some promised work had no step or field | work defect | minor | round 1, first fresh reader | fixed unverified | Steps 2 and 3c, and the build list. r2 wording found in version 2 (ChatGPT). Rewritten shorter in version 3 | none |
| B33 | W3 | The topic search read almost the whole bank, and the use check did not see that cost grow | work defect | major | round 1, third fresh reader | fixed unverified | Narrower search, and check 7 scales matching with the bank. r2 not fixed: no limit on groups per topic or linked topics (ChatGPT). Now at most 45 groups per point, 37 of 37 known matches found | none |
| B34 | W4 | Step 3b waited for picks that did not exist yet | work defect | major | round 1, third fresh reader | fixed unverified | Moved to step 4. r2 wording found in version 2 (ChatGPT). Rewritten shorter in version 3 | none |
| B35 | W3 | The topic stop rule had no effect, and gap picks could run out | work defect | major | round 1, third fresh reader | fixed unverified | Gap picks now follow the topic stop. r2 not complete: no rule when no topic is left (ChatGPT). The place now stays empty, with the reason | none |
| B36 | W3 | Check 6 could hardly fail, and one new point was credited in full to several channels | work defect | major | round 1, third fresh reader | fixed unverified | Only the last 10 test videos count, and credit is shared. r2 wording found in version 2 (ChatGPT). Rewritten shorter in version 3 | none |
| B37 | W4 | The use check left out the emotional analysis, which R12 requires | work defect | major | round 1, third fresh reader | fixed unverified | Measured on 2 scripts in step 3a, shown apart in check 7. r2 wording found in version 2 (ChatGPT). Rewritten shorter in version 3 | none |
| B38 | W3 | The channel stop rule said two things for a result of 8% | work defect | major | round 1, third fresh reader | fixed unverified | Section 5, one rule in the table. r2 wording found in version 2 (ChatGPT). Rewritten shorter in version 3 | none |
| B39 | W2 | A special case could take videos older than a year, against R5 | work defect | minor | round 1, third fresh reader | fixed unverified | Section 3, "past-year videos". r2 wording found in version 2 (ChatGPT). Rewritten shorter in version 3 | none |
| B40 | W4 | The retest rule contradicted itself | work defect | minor | round 1, third fresh reader | fixed unverified | "What happens on a fail". r2 wording found in version 2 (ChatGPT). Rewritten shorter in version 3 | none |
| B41 | W3 | The voice rule gave two answers for guests from Clay | work defect | minor | round 1, third fresh reader | fixed unverified | Section 2. r2 wording found in version 2 (ChatGPT). Rewritten shorter in version 3 | none |
| B42 | W4 | `condense` was missing from the build list | work defect | minor | round 1, third fresh reader | fixed unverified | Section 8. r2 wording found in version 2 (ChatGPT). Rewritten shorter in version 3 | none |
| B43 | W3 | "Adds detail", "shown" and "measured" left room for different readings: 12 of 112 points went "new" for one reader and "adds detail" for the other | work defect | minor | round 1, second fresh reader | fixed unverified | Stricter wording in section 4. Not tested. r2 still not tested (ChatGPT) | none |
| B44 | W1 | The four channel types mix format with who earns from the claims | work defect | minor | round 2, ChatGPT | fixed unverified | Format and role are two fields in the plan and `creators.csv` | none |
| B45 | W3 | A sample of 40 could let 10% wrongly new points through, too much for a stop rule of 5% to 15% | work defect | major | round 2, ChatGPT | fixed unverified | Every new group is checked in the test | none |
| B46 | W4 | The cost was written as a pass or fail check, and the test read as proof for all 67 channels | work defect | minor | round 2, ChatGPT | fixed unverified | Plan section 6, "The checks" | none |
| B47 | W4 | The reply says reader 2 marked point 21 important without backing. The file says not important | out of scope | minor | round 2, Claude | won't fix | An error in the audit, not in the work. Checked in `repeat-test.csv` | Claude |

## 14. Dropped-rules check
| Rule | Where it appears |
|---|---|
| R1 | Plan section 2: they stay in his table and are not used |
| R2 | Plan section 2 and `creators.csv`: 67 channels |
| R3 | Plan section 2: three formats, with role, pace, size and catalog |
| R4 | Plan section 3 |
| R5 | Plan section 3, the first two filters |
| R6 | Plan section 4 |
| R7 | Still holds for captions, scripts and videos. Plan section 6, last column |
| R8 | 67 channels, without those two |
| R9 | Answered by R16 |
| R10 | The branch is public |
| R11 | Not met today: B7 |
| R12 | Plan section 6, "Emotional analysis" |
| R13 | Reports are in git. Transcripts are not: B8 |
| R14 | Not fully met: B8 |
| R15 | Plan FIXED section and section 6, step 1 |
| R16 | Plan FIXED section and section 5 |

## 15. Round result and next step
- Result: both gaps are closed and the plan is ready for the list step.
- Next: the list on vicky, then real counts per channel, then a proposal of the 30 test videos for Rahul.
- After the list, close B1 and B2 with real figures, and put real lengths into the size in section 5 of the plan.
- No captions, scripts or videos until Rahul says so. No merge until he says so.

## 16. For the owner
Nothing is needed for the list. Before captions are pulled:
1. **Where scripts and the bank live.** As today: scripts on vicky, bank public. Or both in a second, private repo connected to ChatGPT.
2. **The 30 test videos,** and whether their descriptions may be read.

After the test: the stop numbers, full or sample checks, 3 to 8 minute videos, standouts, emotional analysis on all or some scripts, and any exception to the past-year rule.

Answered on Dec 23: start with 2 videos per channel and stop at 5 (R16), and pull the list (R15).
