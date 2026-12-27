# YouTube analysis: token usage and plan to cut it

## FIXED (only Rahul changes this section)
None yet.

## 1. Exact usage so far (Dec 23, 16:40 to 17:33 IST)
Source: `Work/content-creation/idea-bank/queue/usage.csv` on branch `content/idea-bank-queue-140` (commit b533059). Claude's own counts, one row per call.

| Video | Length | Calls | Tokens in | Of it cached | Tokens out |
|---|---|---|---|---|---|
| Instantly | 14:41 | 11 | 201,465 | 2,309 | 93,107 |
| Hlib Storchak | 15:17 | 12 | 220,297 | 2,309 | 80,641 |
| Deepline | 12:46 | 11 | 214,074 | 2,309 | 88,966 |
| Taylor Haren | 17:28 | 12 | 292,114 | 4,618 | 112,900 |
| **4 finished videos** | 60:12 | 46 | 927,950 | 11,545 | 375,614 |
| GTMnow (half done) | 19:18 | 6 | 68,034 | 0 | 65,588 |
| **All** | | 52 | 995,984 | 11,545 | 441,202 |

Per step, all 52 calls (in = not cached):

| Step | Calls | Tokens in | Tokens out |
|---|---|---|---|
| Condense | 5 | 53,090 | 30,283 |
| Second check of the condensed file | 5 | 74,631 | 50,294 |
| Redo after that check | 1 | 18,706 | 4,313 |
| Names and numbers check | 5 | 63,396 | 27,408 |
| Redo after the names check | 3 | 42,633 | 8,535 |
| Write out every point | 5 | 45,617 | 131,421 |
| Topic names | 5 | 14,166 | 1,145 |
| Merge small points | 5 | 42,873 | 59,111 |
| New or repeated labels | 9 | 396,374 | 50,984 |
| Second read of the labels | 4 | 190,527 | 3,513 |
| Emotion tags | 5 | 42,426 | 74,195 |

Limits while it ran: 5-hour window 46% to 99%, week 42% to 46%. Both include the vicky chat, which was working at the same time.

The vicky chat itself, 16:24 to 17:27 IST, from its saved events: at least 60 replies, 15,998,386 tokens re-read from cache and 190,244 new tokens in. The largest single reply re-read 362,038. Its output tokens are not in those events. Cached tokens are cheaper than new ones, but this is still a real share.

Not counted yet: the first 10 test videos and the earlier vicky chat. Those numbers are only in vicky's own logs.

## 1a. Decision and state (Dec 23, evening)
- 18:30 IST, Rahul: "Yes, build and test it". 18:32: "for now only focus on adding them, we will filter them afterwards" and "No more comparing only focus on adding stuff", "For eachvideo".
- So the comparing step is off for each video (changes 1 and 2 below are not needed now). Points go into the bank marked "not yet" compared. New, repeated and important are worked out later for all videos at once, from the saved points, without reading the scripts again.
- Built: branch `content/idea-bank-queue-light`, commit 63e2bf6, not merged. Changes 3 to 6 are on in the light way, each can be dropped with `--without NAME`. Change 7 is `--effort STEP=low`, off. Without `--light` the queue works as before.
- Change 7: Claude Code's documentation has `--effort` with low, medium, high, xhigh and max. Opus 5.5 runs on medium when none is named, so low is the one step down.
- Next: vicky runs the Deepline test (section 4). The real queue changes to the light way only after Rahul has seen that result and says yes.

### Checked, with a stand-in for Claude (no tokens used)
- 17 tests pass: every switch alone, a rejected answer, a usage limit and a sudden stop at every single call, restart, the later comparing, and that the test command changes no real result.
- The old way sends exactly the same calls and writes the same results as before the change.
- The real Claude Code program was run against a pretend server: it goes on in the same conversation, uses the lower setting, and sends everything again when the conversation is gone.
- On the 18 condensed files of the topic map, no line was wrongly rejected by the new check of the points.

### Not checked yet
- Whether Opus 5.5 really loses nothing with the new instructions. Only the Deepline run shows that.
- Real token numbers of the light way.
- Weak spots to read closely in the result: the second check now reads its own file instead of another agent's; the number script sees the figure, unit and a nearby word, not a swapped order such as "from 9 to 3 percent".

### Deepline: measured before, estimated after
| Step | In, measured | In, estimate | Out, measured | Out, estimate |
|---|---|---|---|---|
| Condense | 9,101 | 9,100 | 4,427 | 4,400 |
| Second check | 13,143 | 4,600 (and 9,100 read from the cache) | 11,073 | 11,100 |
| Names and numbers | 23,543 | 8,000 | 5,377 | 3,500 |
| Points and topics | 19,870 | 12,000 | 37,479 | 15,000 |
| Comparing | 136,965 | 0 | 12,441 | 0 |
| Emotion tags | 9,143 | 9,100 | 18,169 | 18,200 |
| **All** | **211,765** | **about 43,000** | **88,966** | **about 52,000** |

"Measured" is from usage.csv, without 2,309 tokens read from the cache. "Estimate" is worked out from the sizes of the old calls and is not measured. Comparing alone was 65% of the input and 14% of the output. It is put off, not saved for good: comparing all videos later will cost tokens again.

## 2. Changes that should keep the output the same
Same files, same fields, every line still read, still Opus 5.5.

| # | Change | Why the output should stay | Hits |
|---|---|---|---|
| 1 | Send each point with its 12 to 15 closest matches instead of up to 45. Pick them with a small free model that runs on vicky | Claude still decides; only unlikely matches go | 40% of all input |
| 2 | Second read of labels: only new groups, each against its closest few | Same question, less unrelated text | 19% of input |
| 3 | Write merged points directly, instead of listing small points and merging after | Same merge rules; a script checks that no number, name or time is lost | 43% of all output |
| 4 | A script checks numbers against the transcript; Claude gets only names and mismatches | Exact matching is a script's job | names step |
| 5 | On a redo, send only the faulty rows | The good rows are already right | 61,339 in, 12,848 out |
| 6 | Keep condense and its check in one conversation, so the transcript is not sent as new text twice | Same check | check step |
| 7 | Try a lower thinking setting on tags, topic names and the second read | Only kept where the test shows the same result | output |
| 8 | Run the queue without a chat open. Start a fresh short chat only for browser steps | No effect on the analysis | the chat's 16 million re-read tokens |

## 3. Expected result of the first plan, with comparing (estimate, not measured)
| | Now, per 15-minute video | After |
|---|---|---|
| Tokens in | 232,000 | about 105,000 |
| Tokens out | 94,000 | about 66,000 |
| All 69 hours | about 3 weeks of the full plan | under 2 weeks |

## 4. Test before switching
1. Rerun one finished video (Deepline, 68 points) the new way, in a separate copy that is not pushed.
   On vicky, in one go (the last part alone starts it again after a stop):
   ```bash
   git -C ~/Work/idea-bank-queue fetch -q origin content/idea-bank-queue-light && git -C ~/Work/idea-bank-queue worktree add --detach ~/Work/idea-bank-queue-light FETCH_HEAD && python3 ~/Work/idea-bank-queue-light/scripts/idea-bank-queue.py test dvSdi86fa9A
   ```
2. Compare with the saved result: every number and timestamp kept, every old point found in the new list, emotion tags compared line by line (labels are off now). The command writes this comparison to compare.md in the test folder.
3. Two full runs never match 100% either, so read each difference and sort it: lost, wrong, or just worded differently. Lost or wrong means that change is dropped.
4. Report real tokens before and after. Switch only after Rahul says yes.

## 5. Other ways, which do change the output or the order
- Emotion tags only for the top 20 videos: saves about 17% of the output.
- Analyze the most viewed videos first and stop when new points dry up (under 10% new).
- Cap long podcasts at the parts about GTM.
- Not tried, output would stay the same: a single call on a plan writes its text to a one-hour cache that nobody reads again. Claude Code can use a shorter cache or none. Its documentation gives a higher price for one-hour writes, but does not say how that counts against the plan, so it needs a small measured test.
