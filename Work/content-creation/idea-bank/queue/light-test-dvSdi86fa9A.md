# Light queue test: the Deepline video (dvSdi86fa9A)

2026-12-23. One 13-minute video, run once the old way and once the light way. Claude read all 68 old and 50 new points, and went back to the script for the doubtful ones.

## FIXED (only Rahul changes this section)
None yet.

## Result
No main point is missing. The light way read about 71 percent fewer tokens and wrote 49 percent fewer. Without the comparing step, which now comes later for all videos at once, it wrote 40 percent fewer. The later comparing will cost tokens too, and that cost is not in these figures.

## Differences in the points
The script flagged 8 old points and 1 name without a clear match. All 9 are in the new list in other words, apart from the small losses below.

| Kind | What |
|---|---|
| Lost, small | The signal evaluation is only for teams with historical data (old point 9). The new one drops that condition. |
| Lost, small | The role gets more relevant to operations, not only more technical (old point 36). |
| Lost, small | The change is called good news (old point 3). |
| Wrong, small | New point 45 puts the value in the fuzzy parts. The speaker puts it in turning judgment into rules and checks (old point 64 had it right). |
| Odd wording | New point 40 says "data finding 1", "2" and "3". The speaker only counts his findings; the labels are Claude's. |
| Better | The new list keeps a term the old one missed ("zero evals", marked as not checked) and that the three HIPAA figures were "much" worse. |
| Coarser | 50 points instead of 68, because more claims are joined in one point. Filtering later works on bigger pieces. |

Names and numbers: 30 rows both times. Not settled fell from 6 to 3, corrected stayed 0.

Emotion tags: 116 of 167 lines differ in at least one column. Per column 78 to 95 percent are the same. An earlier repeat on another video matched 79 to 90 percent, so this is about the normal spread between two runs. The lists were compared by script, not judged line by line.

## Tokens, old against new
New input includes what was written to the cache.

| Step |  | Calls | New input | Of it written to the cache | Read from the cache | Output |
|---|---|---|---|---|---|---|
| Condense | old | 1 | 9,101 | not recorded | 0 | 4,427 |
| Condense | new | 1 | 9,351 | 9,349 | 0 | 4,315 |
| Second check of the condensed file | old | 1 | 13,143 | not recorded | 0 | 11,073 |
| Second check of the condensed file | new | 2 | 5,679 | 5,673 | 9,349 | 6,508 |
| Names and numbers | old | 2 | 23,543 | not recorded | 0 | 5,377 |
| Names and numbers | new | 1 | 10,852 | 10,850 | 0 | 1,983 |
| Points and topics | old | 3 | 19,870 | not recorded | 0 | 37,479 |
| Points and topics | new | 3 | 14,344 | 14,338 | 0 | 14,028 |
| Comparing with the bank | old | 3 | 136,965 | not recorded | 0 | 12,441 |
| Comparing with the bank | new | 0 | 0 | 0 | 0 | 0 |
| Emotion tags | old | 1 | 9,143 | not recorded | 2,309 | 18,169 |
| Emotion tags | new | 1 | 9,393 | 9,391 | 2,309 | 18,839 |
| All without comparing | old | 8 | 74,800 | not recorded | 2,309 | 76,525 |
| All without comparing | new | 8 | 49,619 | 49,601 | 11,658 | 45,673 |
| All | old | 11 | 211,765 | not recorded | 2,309 | 88,966 |
| All | new | 8 | 49,619 | 49,601 | 11,658 | 45,673 |

## Tokens of the first 10 videos
Calls to Claude for the analysis, 170 in all, from the log of each call:

| Part | Calls | New input | Read from the cache | Written to the cache | Output |
|---|---|---|---|---|---|
| Caption and audio checks | 25 | 132 | 1,551,965 | 1,057,378 | 303,710 |
| All other steps | 145 | not split: 4,268,228 together | | | 1,537,407 |
| All | 170 | 6,877,703 together | | | 1,841,117 |

The log of the other steps kept one input total per call, and those calls saved no conversation, so the split cannot be recovered.

The two Claude chats that ran them, from Claude Code's own logs:

| Chat | Replies | New input | Read from the cache | Written to the cache | Output |
|---|---|---|---|---|---|
| Pulling the captions and the first half | 92 | 182 | 20,723,454 | 333,486 | 102,189 |
| Finishing the 10, until the queue script was committed at 16:35 | 59 | 118 | 12,916,769 | 312,820 | 73,205 |
| Both | 151 | 300 | 33,640,223 | 646,306 | 175,394 |

The second chat also built the queue script in that time, so its row is a little too high for the 10 videos alone.
