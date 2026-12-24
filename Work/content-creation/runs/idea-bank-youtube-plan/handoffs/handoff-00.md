# Handoff 00: plan for analyzing the YouTube creators

## 1. Header
- Task: a plan for choosing videos from 67 creators and counting what is new, repeated and important. Round 0, 2026-12-23 India time.
- Written by the Claude cloud session that wrote the plan. Sources: Rahul's table of creators, the creator search data on the branch of pull request 10, the first idea bank run and its audits, and the skills named in section 9. Not seen: any video, caption or YouTube page. Previous handoff: none.
- Version under review: branch `content/youtube-analysis-plan-2026-12-23`, not merged. A file cannot hold its own commit, so name the commit you inspected.
- Audit type: full context. The auditor is ChatGPT. It reads and reports. It never edits or pushes. Method: `.claude/skills/handoff-audit/SKILL.md` and `Work/meta/chatgpt/auditor-guide.md`.
- What to audit: the approach. Nothing has been run. The questions to attack are in section 11 of the plan.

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
| R7 | "dont pull any yt videos yet" | Reason not given | Rahul's words, FIXED sections of `pick-videos` and `topic-map` | Dec 22 | all |
| R8 | A blank in his table means yes. Jordan Crawford and Maja Voje stay out: "their long form are not importnat" | Given in the quote | Rahul's words, FIXED section of the plan | Dec 23 | W1 |
| R9 | The number of videos per channel is open: "i am not sure ... after i having conversation with chatgpt i will come to a cnclusion" | He wants the audit first | Rahul's words, FIXED section of the plan | Dec 23 | W2 |
| R10 | "keep it public, only that way chatgpt can view it" | ChatGPT must read the repo | Rahul's words, pilot `handoff-00.md` rule R4 | Dec 22 | all |
| R11 | The idea bank "will be backend, it will not be visible to anyone online" | For use in his own system only | Rahul's words, first message of the project. Older than R10, and the two conflict: section 16 | Dec 22 | W3 |
| R12 | Every short and every long script is analyzed line by line, no sampling, with locked tags, on Opus 5.5 | Reason not given | FIXED section of `sentiment-analysis`, not word for word | Dec 20 | W4 |
| R13 | Transcripts and reports go in git, videos and frames don't | Git is not a storage place | Pilot `handoff-00.md` rule R5, may not be his exact words | Dec 22 | W3 |
| R14 | vicky does only the bare minimum that needs vicky, then pushes | Cloud sessions can go on without it | FIXED section of `CLAUDE.md`, not word for word | Dec 20 | W4 |

## 4. Goal, done, and stopping rule
- End goal: Rahul becomes known in go-to-market (GTM) for his own work. The idea bank feeds his videos and articles on LinkedIn and X.
- Goal of this plan: find the videos worth reading, and know which information is foundation, which is new and which is only repeated, at a cost he can carry.
- Done: Rahul can decide yes or no on the plan and on the open questions, and a new session could run step 1 from the plan alone.
- Stopping rule (skill default): stop after one audit with no critical or major defect. Minor fixes get one targeted recheck. Then go to the real test in section 7 of the plan.

## 5. Work items and live state
| ID | Name | Round | Version | Status | Waits on |
|---|---|---|---|---|---|
| W1 | Creator list and types | 0 | this branch | done | audit |
| W2 | Rule for picking videos | 0 | this branch | done | audit, then Rahul (section 16) |
| W3 | Rule for new, repeated, important, and stopping | 0 | this branch | done | audit |
| W4 | Steps, test and running it | 0 | this branch | plan only, nothing run | audit, then Rahul (section 16) |

## 6. Background and terms
- Rahul: the owner. Claude builds, ChatGPT audits, Rahul decides.
- Idea bank: a map of topics and how they connect, not a list of ideas. Today it holds 18 topics and 124 points from three videos by one creator.
- vicky: Rahul's own Linux computer. It can reach YouTube, cloud sessions cannot.
- Point: one claim, example or tool from a script. The topic map calls it an item.
- Voice: a person or company that speaks, wherever they appear. Two channels of one person are one voice.
- Usual views: the median views of a channel's videos published around the same time.
- Standout, average and gap: the three kinds of picks, defined in section 3 of the plan.
- Captions: YouTube's automatic text of what is said.

## 7. How the work was done
1. Read Rahul's table on Dec 22 at 18:50 UTC and kept every channel without an "n": 88 rows, 21 "n", 67 blank.
2. Joined the 67 with the creator search data. 64 had a row. Three did not, and got the little that the search notes held.
3. Gave each channel a type from its recorded type, formats and notes. Podcast wins where most videos are interviews, even when an agency owner hosts.
4. Wrote the picking rules on top of the existing `pick-videos` skill, and the counting rules on top of `topic-map`.
5. Tried the counting rule on the 124 points already in the bank.
6. Worked out the reading load from the first run: 44 minutes of video, 124 points, 571 lines.

## 8. Where the work lives
- Repository `Rahul0406-mine/rahul-workspace` (public), branch `content/youtube-analysis-plan-2026-12-23`, pushed, pull request open, not merged.
- The creator search data is not on `main`. It is on branch `content/idea-bank-youtube-creators-2026-12-22` (pull request 10), file `Work/content-creation/idea-bank/creators/youtube-creators-2026-12-22.json`.
- Out of the auditor's reach: Rahul's table (a private document) and the search notes behind the three channels with no row. The 21 channels he left out are not named here, because he asked for the selected ones only.
- Attachments if the repo cannot be read: the three files marked "new" in section 9.
- ChatGPT project Sources: not compared with the repo before this audit. Use the repo files.
- Side effects: none. No skill, script or existing file was changed.

## 9. The work under review
| File | What it is | Changed |
|---|---|---|
| `Work/content-creation/idea-bank/youtube-analysis/plan.md` | The plan. Read this first | new |
| `Work/content-creation/idea-bank/youtube-analysis/creators.csv` | The 67 creators with type, pace, size, catalog and unknowns | new |
| `Work/content-creation/idea-bank/youtube-analysis/repeat-test.csv` | The 124 points with a label and a group each | new |
| `.claude/skills/pick-videos/SKILL.md` and `scripts/pick_videos.py` | The picking method the plan builds on | no |
| `.claude/skills/topic-map/SKILL.md` and `scripts/merge_map.py` | The map method the plan builds on | no |
| `Work/content-creation/idea-bank/topic-map.md` | The bank as it stands | no |
| `Work/content-creation/runs/idea-bank-first-run/handoffs/` | The first run and its audits | no |

## 10. Changes this round
None, original work.

## 11. Decisions and assumptions
| Decision | Why | Confirmed by Rahul |
|---|---|---|
| Four types, with agency owner apart from single creator | Same picking rule, but one earns from what is taught | no |
| Views choose only some of the videos | High views show interest in a title, not good information | no |
| "New" is counted by groups and by what only one voice gives | Reading order changed the share of new points from 50% to 93% for one video | no |
| Repeats are kept and counted by separate voices | They show the foundation of GTM, which is the goal of the bank | no |
| Start with 2 videos per channel and continue where it pays | The stop rule sets the number | no, R9 is open |
| Emotional analysis runs as its own job after the test | It is the largest amount of reading. Nothing is sampled, so R12 stands | no |
| 10% stop, 3 separate voices, 1.5 times usual, and every pass mark | Starting numbers. Only 1.5 and the average range come from the existing skill | no |
| Long form starts above 3 minutes | The limit already in `pick-videos` | no |

Assumptions: 20 minutes for a normal video and 50 for a podcast episode; other creators give about as many points per minute as the first three videos.

## 12. Verification and known limits
- By script: the 67 names and links in the plan, the 67 rows in `creators.csv` and the 67 rows without an "n" in Rahul's table are the same, each once. None of the 21 "n" channels is in either file.
- By script: every figure in `creators.csv` equals the source row for the 64 channels that have one.
- By script: the counts in the repeat test table, and the sizes in section 6 of the plan, were computed, not typed from memory.
- yt-dlp's documentation confirms that a channel can be listed without opening each video and that dates are then approximate. It was not tried on YouTube.
- Not verified: the source figures themselves. They were read on YouTube on Dec 22 by another session, and views and GTM share are estimates.
- Not verified: the repeat labels. One reader made them and no one has checked them.
- Roll back: close the pull request. Nothing else depends on it.

Pre-audit check output:

```
== pre-audit check 2026-12-22 for Work/content-creation/runs/idea-bank-youtube-plan/handoffs/handoff-00.md ==
bug rows: 8
RESULT: pass
```

## 13. Bug log
| ID | Item | What is wrong | Kind | Severity | Found | Status | Fix or note | Checked by |
|---|---|---|---|---|---|---|---|---|
| B1 | W1 | Six channels have almost no figures, three more have few, and the type of all nine is a guess | work defect | minor | round 0, worker | open | Step 1 of the plan fills them. It needs the video list, which R7 blocks | none |
| B2 | W1 | "Past year, rough" multiplies one month by 12 and may count Shorts | work defect | minor | round 0, worker | open | Marked rough. Replaced by real counts after step 1 | none |
| B3 | W3 | The repeat test covers one creator and one reader | work defect | major | round 0, worker | open | Shows how the method behaves, not what the 67 channels hold. The test in section 7 is the fix | none |
| B4 | W4 | The reading load rests on assumed video lengths and one creator's points per minute | work defect | major | round 0, worker | open | Real lengths come with step 1, real use with step 3a | none |
| B5 | W2 | Topic is read from titles, so good videos with vague titles can be missed | work defect | minor | round 0, worker | open | Unclear list, and 20 rejected titles are checked in the test | none |
| B6 | W4 | The captions-only option and the new rules for `pick-videos` and `topic-map` are not built | work defect | minor | round 0, worker | open | Listed in section 8 of the plan. Built after the plan is agreed | none |
| B7 | W3 | The bank is meant to be private (R11), but the repo is public (R10) and holds it | process defect | major | round 0, worker | awaiting owner | Section 16, question 2 | none |
| B8 | W4 | With scripts only on vicky, cloud sessions cannot read them, which works against R13 and R14 | process defect | major | round 0, worker | awaiting owner | Same decision as B7. First logged as B7 in the first run | none |

## 14. Dropped-rules check
| Rule | Where it appears |
|---|---|
| R1 | Plan section 2: they stay in his table and are not used |
| R2 | Plan section 2 and `creators.csv`: 67 channels |
| R3 | Plan section 2: four types, with pace, size and catalog |
| R4 | Plan section 3 |
| R5 | Plan section 3, the first two filters |
| R6 | Plan section 4 |
| R7 | Nothing pulled. Plan section 7: he lifts it for the list, then for captions |
| R8 | 67 channels, without those two |
| R9 | Plan section 6 and question 1 |
| R10 | The branch is public |
| R11 | Not met today: B7 |
| R12 | Plan section 7, "The emotional analysis" |
| R13 | Reports are in git. Transcripts are not: B8 |
| R14 | Not fully met: B8 |

## 15. Round result and next step
- Result: a plan ready for its first audit. Another round is worth running, because no one but the writer has checked it.
- Next for the auditor: follow section 2, then answer the ten questions in section 11 of the plan. Give exact before and after text for each change, and say which three changes matter most.
- Next for Claude: check each finding against its file, apply what holds, and write `handoff-01.md`.
- Nobody pulls a list, caption or video until Rahul says so.

## 16. For the owner
Not for the auditor to decide.
1. **Videos per channel.** Options A to D in section 6 of the plan. Not decided; Rahul wants the audit first.
2. **Where scripts and the bank live.** As today: scripts on vicky, bank public. Or both in a second, private repo connected to ChatGPT, which keeps the bank private and lets cloud sessions do the reading.
3. **Emotional analysis.** Every script, as the rule says now, or only videos he may learn style from.
4. **When pulling may start.** First the list, later the captions for 30 test videos.
5. **Past-year rule.** No exception by default. Nathan Lippi and two or three focal episodes would be the only strong cases.
