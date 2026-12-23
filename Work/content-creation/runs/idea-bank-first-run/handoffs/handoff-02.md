# Handoff 02: topic links and claims in the first idea bank

## 1. Header
- Task: apply two approved audit suggestions to the topic map. Round 2, 2026-12-22.
- Written by the Claude session on vicky that made the change. Previous handoff: `handoff-01.md`.
- Version under review: branch `content/topic-map-links-claims-2026-12-22`, open pull request, not merged.
- Audit type: full context.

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
| ID | Rule | Reason | Source and where recorded | Date |
|---|---|---|---|---|
| R1 | "next is we will try to first build an idea bank from these videos before we launch it one all the videos" | Test small first | Rahul's words, task brief | Dec 22 |
| R2 | "run the emotional analyssi, condense the scripts, topic map. and after completing that, you have to merge the results with the git" | Reason not given | Rahul's words, task brief | Dec 22 |
| R3 | "ask it to audit what we did, out approach, out whole idea and end goal on what we are doing and then ask it to find mistakes and what changes we can make to better this end result" | Improve the result | Rahul's words, task brief | Dec 22 |
| R4 | The repo stays public: "keep it public, only that way chatgpt can view it" | ChatGPT must read it | Rahul's words, task brief | Dec 22 |
| R5 | Transcripts and reports go in git, videos and frames don't | Reason not given | Task brief, may not be his exact words | Dec 22 |
| R6 | ChatGPT's suggestions are listed for Rahul, not applied | He decides | Task brief, may not be his exact words | Dec 22 |
| R7 | "dont pull any yt videos yet" holds for everything except captions for these three videos | Reason not given | FIXED sections of `topic-map` and `pick-videos`, and the task brief | Dec 22 |
| R8 | Every script is analyzed line by line, no sampling, with locked tags | Reason not given | FIXED section of `sentiment-analysis` | Dec 20 |
| R9 | Agents doing the analysis run on Opus 5.5 | Reason not given | FIXED section of `sentiment-analysis` | Dec 20 |
| R10 | "Apply the first two", then "Topic links and claims" | Reason not given | Rahul's words, passed on from his other session with the server's copy of his messages | Dec 22 |

## 4. Goal, done, and stopping rule
- End goal: Rahul's name becomes known in the go-to-market (GTM) space for work he has done, and he earns from it through a job and a few freelance lead-generation clients.
- Idea bank: a topic map with relations between topics, not a list of ideas. It is to be built from full transcripts of GTM creators' YouTube videos, Instagram reels, and X posts and articles. LinkedIn is left out as too shallow. A generator later picks ideas from it for Rahul's LinkedIn and X posts, videos and articles. A public content library in Notion comes on top.
- Done for this run: three transcripts tagged, condensed and mapped, merged to `main`, and audited.
- This audit covers four things (R3): the work itself, the approach, the whole idea, and whether it leads to the end goal. Return mistakes, and separately the changes that would most improve the end result, in order of importance.
- Stopping rule (skill default): stop after one audit with no critical or major defect; minor fixes get one targeted recheck.

## 5. Work items and live state
| ID | Name | Round | Version | Status | Waits on |
|---|---|---|---|---|---|
| W1 | Video picks | 0 | Picks table in section 6 | done | none |
| W2 | Emotional analysis | 0 | this merge | done | audit |
| W3 | Condensed scripts | 0 | this merge | done | audit |
| W4 | Topic map | 0 | this merge | done | audit |
| W5 | Idea generator and Notion library | 0 | none | not started | Rahul |

## 6. Background and terms
- Approach so far: find active creators, pick each one's videos that beat their own usual views, get captions, emotional analysis, condense, topic map.
- Creator: Jayden Leilua, who runs Velocityflow, a cold email agency. All three are long YouTube videos.
- Score: views divided by the usual views (median) of the creator's other videos, as of 2026-12-22.

| Video | Date | Views | Score |
|---|---|---|---|
| [62,000 cold emails in a week](https://www.youtube.com/watch?v=xmaYkKmE0aM) | 2026-10-11 | 6,475 | 14.2 times |
| [1,000 cold emails a day](https://www.youtube.com/watch?v=xLgUmmygR2I) | 2026-10-16 | 2,181 | 4.8 times |
| [Copy with Claude Code](https://www.youtube.com/watch?v=t2G1N1pS_dY) | 2026-10-06 | 1,029 | 2.3 times |

- Topic map item: a claim, example or tool, with its source and its place in the condensed script. A claim is what the speaker says, not a fact.
- Tag: one label from the locked tag system for what a line does, how the speaker sounds and what a viewer might feel.

## 7. How the work was done
1. Downloaded YouTube's original English auto captions for the three videos as text. No video files, cookies or login.
2. Split each transcript into lines with `segment.py`, with two bad splits fixed by hand: 224, 186 and 161 lines.
3. Tagged every line on Opus 5.5. A separate Opus 5.6 run tagged every line again as a second opinion.
4. Condensed each transcript by reading all of it. Each point carries its video time.
5. Wrote one extraction per script and merged them with `merge_map.py`.
6. Counted with `report.py` and `agree.py`, then wrote the report.

## 8. Where the work lives
- Repository `Rahul0406-mine/rahul-workspace` (public), branch `main` after the merge. The work commits are on `content/idea-bank-first-run-2026-12-22`. A file cannot hold its own commit hash, so name the commit you inspected on `main`.
- Links start with `https://github.com/Rahul0406-mine/rahul-workspace/blob/main/`. The files are in section 9.
- Not in the repo: the full transcripts and the spoken text of each line. They are another creator's copyrighted words and the repo is public, so Claude kept them on vicky in the git-ignored `references/long-form/media/` folder. See B7. To check a point, open the video at its time.
- ChatGPT project Sources: not compared with the repo before this audit. Use the repo files, not uploaded copies.
- Side effects: none. Uncommitted work in Rahul's main checkout was left alone.

## 9. The work under review
| File | What it is |
|---|---|
| `Work/content-creation/idea-bank/topic-map.md` | The idea bank: 18 topics, 124 items, 25 links |
| `Work/content-creation/idea-bank/topic-map.json` | The same data |
| `Work/condensed/cold-email-62000-in-a-week.md` | Condensed script 1 |
| `Work/condensed/cold-email-1000-a-day.md` | Condensed script 2 |
| `Work/condensed/cold-email-copy-with-claude.md` | Condensed script 3 |
| `Work/content-creation/emotion-analysis/reports/three-cold-email-videos.md` | Emotional patterns report |
| `Work/content-creation/emotion-analysis/tags/` | Tags per line, no spoken text |
| `.claude/skills/topic-map/SKILL.md` and `scripts/merge_map.py` | Topic map method, new in this merge |
| `.claude/skills/pick-videos/SKILL.md` and `scripts/pick_videos.py` | Video picking method, new in this merge |
| `.claude/skills/sentiment-analysis/` and `.claude/skills/condense/` | Existing methods used |

## 10. Changes this round
- Closes B9: every link now has a type, a direction, a reason and a place in the condensed script. The types are defined in `.claude/skills/topic-map/SKILL.md`.
- Closes B12: every claim has a kind, and every item has a commercial interest or `unknown`.
- `merge_map.py` refuses a type or kind outside the lists, and a reason whose quote is not in the script. Banks in the old format still load, with their links read as `unknown`.
- Not changed: topics, item texts, quotes, sources and the FIXED sections.

| Links by source | Count | | Claims | Count | | Interest | Items |
|---|---|---|---|---|---|---|---|
| shapes | 20 | | advice | 20 | | his cold email service | 13 |
| tool-for | 9 | | opinion | 12 | | Peeker AI, discount code | 7 |
| step-before | 6 | | method | 10 | | Outbound Room community | 5 |
| part-of | 4 | | result | 6 | | unknown | 99 |
| supports | 2 | | product | 6 | | | |
| contrasts-with | 0 | | explanation | 4 | | | |
| unknown | 7 | | prediction | 1 | | | |

The 25 topic pairs give 48 links, because each video can explain a pair in its own way.

## 11. Decisions and assumptions
- Videos came only from the top long picks of the past three months. Rahul's brief names the three.
- The pain research prompts were shown on screen, not spoken, so their text is missing. No frames were pulled.
- Relations between topics were chosen by Claude from how the scripts connect them.
- Points that conflict inside a video were kept and marked, not corrected.
- The tag files leave out the spoken words on purpose (B7).

## 12. Verification and known limits
- Tag check by script: 571 of 571 lines present, every tag valid, key words found in their lines. This was run on the local files that hold the text.
- Two-tagger agreement on the main tag: move 86 percent, function 79, stance 73, feeling 81, intensity 90.
- `merge_map.py` accepted all 124 quotes, which proves they are in the condensed files, not that the condensed files match the videos.
- Ten condensed lines with a time are not in the topic map. They are minor or repeat another line.
- The worker compared the condensed files with the transcripts while writing them. No independent check was done.
- There is no watch-time data. Roll back by reverting the merge commit.

- ChatGPT opened the files: it named the exact merge commit, which was not in the prompt or the handoff, and cited details from the files.
- ChatGPT did not check the transcripts, the videos, the 571 tag rows or run any script. It looked for the tag system in the wrong folder; it is at `.claude/skills/sentiment-analysis/tag-system-v1.md`.

Round 2 checks:
- Before and after: 18 topics, 25 pairs, 48 pair and source links and 124 items, with every old item field identical.
- A rerun of all three videos gave byte-identical files. Every item and link reason on the page matches the data.
- Bad link type, missing quote, bad claim kind and unlisted interest were each refused.
- Types, kinds and interests are Claude's reading of the condensed scripts. No second reader checked them.

Pre-audit check output:

```
== pre-audit check 2026-12-22 for Work/content-creation/runs/idea-bank-first-run/handoffs/handoff-02.md ==
bug rows: 18
RESULT: pass
```

## 13. Bug log
| ID | Item | What is wrong | Kind | Severity | Found | Status | Fix or note | Checked by |
|---|---|---|---|---|---|---|---|---|
| B1 | W1 | With only 11 videos, picks are not adjusted for age, so older videos may score higher | work defect | minor | round 0, worker | open | `pick-videos` says so in its output | none |
| B2 | W1 | The third pick is weak: 1,029 views, 2.3 times usual | work defect | minor | round 0, worker | open | Kept because the brief names it | none |
| B3 | W4 | The topic map's place field is a line in the condensed script, not a video time | work defect | minor | round 0, worker | open | Eased: each item's text now ends with its video time, but there is no time field in the data | none |
| B4 | W4 | Three videos from one creator is a small sample; the map shows one person's view | work defect | major | round 0, worker | open | Known limit of a first test | none |
| B5 | W2 | The first tagging ran on Opus 5.6, against R9 | process defect | minor | round 0, taggers | fixed unverified | All lines tagged again on Opus 5.5; that set is the one published | worker, not independent |
| B6 | W2 | Claude asked YouTube for an unneeded second caption track and was refused with error 429 | process defect | minor | round 0, worker | fixed unverified | Later requests asked for the original track only and worked | worker, not independent |
| B7 | W2 | Full transcripts are not in git, against R5 | process defect | major | round 0, worker | awaiting owner | Publishing another creator's full script in a public repo is a copyright problem; see section 16 | none |
| B8 | W1 | No average video was analyzed beside the three high-view ones, so patterns cannot be tied to views | work defect | major | round 0, worker | open | One average pick exists in the pick list | none |
| B9 | W4 | Links between topics have no type or reason, only that they are related | work defect | major | round 0, worker | fixed unverified | Round 2: types, direction and reason added to all 48 links. 7 are unknown; two pairs have no explained link in any video | worker, not independent |
| B10 | W3 | The speaker's own numbers conflict: 150 inboxes against 3 times 99, and calls from one week projected as deals per month | out of scope | minor | round 0, worker | open | The inbox conflict is marked in the condensed file; the month figure is given as he stated it | none |
| B11 | W4 | Topics mix processes, tools, results and business models with no kind field (N2) | work defect | minor | round 1, ChatGPT | awaiting owner | ChatGPT rated it major | Claude checked the list |
| B12 | W4 | Items do not show the kind of claim or the speaker's commercial interest (N3) | work defect | major | round 1, ChatGPT | fixed unverified | Round 2: kind on 59 claims, interest on 124 items | worker, not independent |
| B13 | W4 | `merge_map.py` keeps a source record when a rerun has no items or topics (N4) | work defect | minor | round 1, ChatGPT | awaiting owner | Reproduced on a copy of the bank; ChatGPT rated it major | Claude tested |
| B14 | W2 | Two report headings read firmer than the evidence (N6) | work defect | minor | round 1, ChatGPT | awaiting owner | Points 3 and 7 of the report; ChatGPT rated it major | Claude checked the text |
| B15 | W5 | No layer links the bank to Rahul's own projects, experiments and posts (N7) | work defect | major | round 1, ChatGPT | awaiting owner | Not designed yet | Claude checked the data |
| B16 | W4 | The skill has no test that the page matches the data (N8) | work defect | minor | round 1, ChatGPT | awaiting owner | One manual test passed | Claude tested |
| B17 | W1 | The picker does not say that views are not expertise (N9) | work defect | minor | round 1, ChatGPT | awaiting owner | Wording only | Claude checked the text |
| B18 | W4 | ChatGPT listed B9 and B1 again as new findings N1 and N5, against section 2 | process defect | minor | round 1, Claude | open | It also said they were already logged; kept under the old IDs | none |

## 14. Dropped-rules check
| Rule | Where it appears |
|---|---|
| R1 | Only the three named videos were used |
| R2 | Tags and report, three condensed files, topic map, then the merge |
| R3 | Section 4 |
| R4 | Repository visibility is public |
| R5 | Reports are in git. Transcripts are not: B7 |
| R6 | Section 15 |
| R7 | Captions only; both FIXED sections unchanged |
| R8 | 571 of 571 lines tagged |
| R9 | Published tags are from Opus 5.5: B5 |
| R10 | B9 and B12 in section 13; section 10 |

## 15. Round result and next step
- Fixed this round, not independently checked: B9 and B12.
- Next for an auditor: check the link types and claim kinds against the condensed scripts.
- Next for Claude: merge only when Rahul says so.

## 16. For the owner
1. Merge this pull request, or have it checked first.
2. Transcripts (B7): keep them on vicky only, as now, or put them in a private repo.
3. The remaining findings: B11 and B13 to B17.
