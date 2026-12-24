# How we compare the two results

For Claude, not for ChatGPT. ChatGPT gets HANDOFF.md and one script, nothing else.

## FIXED (only Rahul changes this section)
None yet.

## State
Written 2026-12-24, before any ChatGPT result was opened. The pass mark below is a proposal until Rahul approves it. It is not changed after a result has been seen.

## What is compared
| Video | Script lines | Our points |
|---|---|---|
| `BUG4J-NFA9A` (Aaron Shepherd) | 124 | 36 |
| `CdHBkAhQHNc` (Remo Duzkale) | 173 | 53 |
| `-dwof7n7ELE` (RevOps Co-op podcast) | 419 | 74 |

- **Our side:** `queue/points-bank.json` on branch `content/idea-bank-queue-140`, commit fc44a0e, made with Sonnet. It has no workflow records, no backing and no conditions, so those parts are checked against the script only.
- **ChatGPT's side:** its file per video, saved untouched as `results/VIDEO-ID.md` before anyone corrects it.
- **The judge:** the script. Neither result is taken as the right one.

## Steps
1. **Form.** `python3 check.py SCRIPT RESULT` checks headings, allowed words, line numbers, times, figures, copied wording, and that every script line is accounted for. It decides nothing about meaning.
2. **Main points from the script.** A fresh session reads the whole script and lists the main points before it sees either result.
3. **Matching.** Both results are cut down to text and times, mixed, and named A and B by chance. The same session matches them by meaning and moment, not by wording. A point can match several, since the two readers merge differently.
4. **Completing the list.** A point that only A or only B has, and that is true and main, is added to the list. So a good find by one side counts as a miss for the other.
5. **Settling.** Each difference gets one verdict from the table below, with the script line that settles it. Unclear audio counts for nobody.
6. **Names opened.** Only now is it said which side was A.
7. **Rahul's sample.** Ten verdicts picked by chance, each with its video time, so he can check the judge himself.

Claude judges here and is also one of the two sides. The mixing, the line number behind each verdict and Rahul's sample are there because of that.

## Words used
**Main point:** two times yes.
1. It is about one of the ten jobs in `queue/label-rules.md` (choosing the market, building lists, finding signals, offer, sending setup, writing messages, handling replies, automating, CRM and sales data, testing).
2. It says what to do, choose, expect or avoid in that job, or gives a counted result.

Speaker background, sales pitches and remarks about the video are never main.

| Verdict | Meaning | Counts as |
|---|---|---|
| Same | same point, other words, or merged differently | nothing |
| Missed | a main point that is nowhere in the result | a miss |
| Detail lost | the main point is there, but a number, name or condition from its lines is gone | a lost detail |
| Wrong | the script says something else, or nothing of the kind: wrong figure, wrong speaker, turned round, made up | an error |
| Not main | true, but not a main point | nothing, only listed |
| Not to settle | the script is too unclear | nothing, only listed |

A name that only the video description settles does not count against ChatGPT, because it does not get the description.

## Workflow records
The full processes in each script are listed before the results are opened. For each record:
- **Found:** is each full process of the script there?
- **True:** does each step stand in the lines it names, and is the order right?
- **Whole:** is a step, tool, decision or failure missing that the script gives?
- **Honest:** are open fields marked `not stated`, and is anything filled in that the speaker did not say?

## Backing and conditions
For each main point: is the backing word right, and is the condition really said? Then: does it tell us something our own point text does not already say? Only true and new ones count as useful.

## Proposed pass mark
Rahul approves or changes this.

**A. The points are good enough**, all three together unless it says otherwise:
1. It read all of every script: all lines accounted for, and the first, middle and last line are right.
2. It has at least 9 of 10 main points, in each of the 3 videos.
3. At most 3 wrong points in total, and none that would make him do the wrong thing.
4. At most 5 lost details in total.

**B. The workflow records are worth it:**
1. Every full process on the list is found.
2. No step is made up, and at most 1 real step per record is missing.

**C. Backing and conditions are worth it:**
1. At least 95 of 100 are true.
2. At least 1 in 5 main points gains something true that our own text does not say.

Our own result is counted the same way for A2 to A4. For comparison: the check of 8 earlier videos found 14 lost details and 5 small errors in 680 points. If our own result also fails, the mark or our own way of reading needs a look before ChatGPT is judged.

| Result | What we suggest then |
|---|---|
| A, B and C pass | ChatGPT does the 30 with this handoff, and the new fields go into the bank |
| A passes, B or C fails | ChatGPT does the 30, and the failed part is fixed or dropped first |
| A fails in one place that the handoff caused | fix the handoff and test one other video |
| A fails otherwise | ChatGPT only audits, and Claude reads the 30 |

Three videos are a small test. It shows whether something is clearly wrong, not an exact error rate. So the first batch of the 30 gets a spot check too.

## What the report shows
Per video and side: main points, missed, lost details, wrong. Then the list of every miss and error with its script line, the workflow records one by one, and three examples of the most useful new fields. Nobody's points are changed or added to the bank before Rahul has seen it.

## Rules
- No script text in this repo: only line numbers, times and own words.
- Nothing here changes a skill, the bank, the map or the queue script.
