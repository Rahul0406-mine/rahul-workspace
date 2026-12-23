# Emotional patterns in three cold email videos

Jayden Leilua, three long videos, tagged line by line on 2026-12-22 with tag system version 1.
Viewer feelings are guesses about the script, not measured reactions. There is no watch-time data, so nothing here proves what kept people watching.

## FIXED (only Rahul changes this section)
- Every short AND every long script is analyzed line by line. No sampling. (Rahul, Dec 20)
- Agents and subagents doing this work run on Opus 5.5. (Rahul, Dec 20)
- Transcripts and reports go in git, videos and frames don't. (relayed in Rahul's brief, Dec 22)

## Counts
| Count | 62,000 emails in a week | 1,000 emails a day | Copy with Claude |
|---|---|---|---|
| Lines | 224 | 186 | 161 |
| Agreements | 2 | 2 | 2 |
| Disagree | 6 | 3 | 3 |
| Doubt | 1 | 0 | 0 |
| Reverse | 1 | 3 | 2 |
| Contradictions | 15 | 10 | 6 |
| Statements | 67 | 44 | 75 |
| Distinct stances | 9 | 9 | 8 |
| Distinct feelings | 13 | 11 | 12 |
| Emotion shifts | 157 | 101 | 90 |
| Lines tagged informed | 161 | 148 | 112 |
| Lines at intensity 1 | 167 | 155 | 113 |
| Lines at intensity 2 | 51 | 29 | 44 |
| Lines at intensity 3 | 6 | 2 | 4 |

## What the scripts do
1. **Strong opening, then mostly plain teaching.** Of 571 lines, 421 are tagged informed and 435 sit at the lowest intensity. All three open at the highest intensity in the first line.
2. **Each opening works differently.** The 62,000 video opens a question and a public test (00:00, 00:04). The 1,000 a day video calls out people who still cold call, then promises a system (00:00, 00:03). The copy video leads with a credential, then says a good setup fails without good copy (00:00, 00:09).
3. **The 62,000 video holds its answer to the end.** It asks if cold email is dead at 00:00 and 00:29, gives the numbers at 15:36 and answers at 16:03 and 16:20. Four of its six strongest lines come after 15:30. The other two videos have no such question to close.
4. **Myth-busting is the main turn.** He names a common practice and says it does not matter or does not work: sender names (04:35), one big campaign (05:50) and Clay tables (07:48) in the 62,000 video; the idea that 1,000 a day must land in spam (00:14) in the second.
5. **Old way against new way.** Scraping Apollo by hand against asking Claude, in the 62,000 video (06:33 to 06:39) and the 1,000 a day video (06:32 to 06:42).
6. **The pitch comes in the middle, between steps.** Offers start at 09:47 of 16:45, 08:41 of 14:42 and 05:51 of 12:21. All three open with nearly the same phrase.
7. **Relief comes from work being done for you.** Relief is the most common feeling after informed in the 1,000 a day video (8 lines).

## Where they go flat
These limits are Claude's defaults in the report script, not Rahul's rules.
- 62,000 video: no forward pull from 01:56 to 10:51, and nine flat lines during the domain purchase (03:15 to 03:37).
- 1,000 a day video: no forward pull from 00:21 to 05:17 or after 09:54; flat screen instructions from 12:57 to 13:15 and 13:26 to 13:53.
- Copy video: no forward pull after 05:40.

## What to try in Rahul's own scripts
These are ideas to test, not proven causes of views.
- Open with a test that has a real number, and hold the result to the end.
- Add a short pull forward at least every two minutes in long walkthroughs.
- Replace click-by-click screen narration with one line on why the step matters.

## How far to trust this
- A second tagger (Opus 5.6) tagged every line separately. Same main tag: move 86 percent, function 79, stance 73, feeling 81, intensity 90. No tag passed the skill's one-third disagreement limit; stance is the least certain, mostly calm teacher against matter-of-fact.
- Neither tagger needed `other`. One gap was noted: no call-to-action sub-tag covers joining a community (copy video, 10:11).
- Only one sequence of tags appeared three times, so there is no reliable cross-video sequence yet.
- Three videos from one creator, all picked for high views and with no average video beside them, cannot show what made them do better.
- Auto captions mishear names, and line splits are judgement calls.
- `tags/` holds the tags with line numbers and times, without the spoken text.

## Emotion curve by minute
Peak is the highest intensity in that minute, from 1 to 3.

### 62,000 emails in a week (xmaYkKmE0aM)

| Minute | Lines | Peak | Feelings other than informed |
|---|---|---|---|
| 0 | 12 | 3 | curious 5, wanting 1, validated 1 |
| 1 | 14 | 2 | impressed 2, anxious or FOMO 1, motivated 1, curious 1 |
| 2 | 15 | 2 | wanting 1 |
| 3 | 15 | 1 | relieved 1 |
| 4 | 13 | 2 | surprised 1 |
| 5 | 18 | 2 | called out 2, impressed 1, relieved 1 |
| 6 | 15 | 2 | impressed 1, validated 1, hopeful 1, wanting 1, relieved 1 |
| 7 | 13 | 2 | validated 1, surprised 1, wanting 1 |
| 8 | 11 | 2 | impressed 1, curious 1 |
| 9 | 10 | 2 | validated 1, amused 1, impressed 1, wanting 1 |
| 10 | 9 | 2 | surprised 1, hopeful 1, curious 1 |
| 11 | 14 | 2 | curious 2, impressed 1, wanting 1, amused 1, relieved 1 |
| 12 | 15 | 2 | validated 3 |
| 13 | 13 | 2 | validated 1 |
| 14 | 16 | 3 | curious 1, surprised 1 |
| 15 | 9 | 3 | impressed 3, confused 1, curious 1 |
| 16 | 12 | 3 | validated 3, impressed 2, hopeful 2, motivated 2, curious 1 |

### 1,000 emails a day (xLgUmmygR2I)

| Minute | Lines | Peak | Feelings other than informed |
|---|---|---|---|
| 0 | 13 | 3 | wanting 2, curious 2, anxious or FOMO 2, called out 1, validated 1, hopeful 1, impressed 1 |
| 1 | 16 | 2 | relieved 2, impressed 1 |
| 2 | 15 | 2 | relieved 1 |
| 3 | 11 | 2 | anxious or FOMO 1 |
| 4 | 15 | 2 | relieved 1, anxious or FOMO 1 |
| 5 | 10 | 1 | curious 1, amused 1 |
| 6 | 12 | 2 | validated 4, impressed 1, wanting 1 |
| 7 | 8 | 1 | relieved 1 |
| 8 | 11 | 2 | wanting 2 |
| 9 | 11 | 1 | amused 1, relieved 1, curious 1 |
| 10 | 10 | 2 | surprised 1, hopeful 1 |
| 11 | 11 | 1 | none |
| 12 | 16 | 2 | relieved 2, validated 1 |
| 13 | 19 | 1 | none |
| 14 | 8 | 2 | hopeful 1, wanting 1 |

### Copy with Claude (t2G1N1pS_dY)

| Minute | Lines | Peak | Feelings other than informed |
|---|---|---|---|
| 0 | 13 | 3 | curious 3, wanting 2, hopeful 2, called out 1 |
| 1 | 11 | 2 | called out 1, validated 1, relieved 1, curious 1 |
| 2 | 18 | 1 | curious 2, amused 1, confused 1 |
| 3 | 10 | 2 | amused 4, curious 1, relieved 1 |
| 4 | 8 | 2 | curious 1 |
| 5 | 8 | 2 | wanting 2, curious 1 |
| 6 | 18 | 2 | amused 1, curious 1 |
| 7 | 11 | 1 | none |
| 8 | 15 | 2 | none |
| 9 | 15 | 3 | curious 2, surprised 2, wanting 1, impressed 1 |
| 10 | 15 | 2 | wanting 1, curious 1, amused 1, impressed 1 |
| 11 | 14 | 3 | impressed 5, hopeful 2, validated 1 |
| 12 | 5 | 2 | motivated 2, wanting 1 |
