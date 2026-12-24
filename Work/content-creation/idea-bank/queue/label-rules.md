# Rules for new, repeated or important

Copied from section 4 of the channel plan, 2026-12-23. The queue script reads this file.

## FIXED (only Rahul changes this section)
None yet.

## The rules

**What gets counted.** Each script is condensed into short lines in Claude's own words, as in the first test. The points come from those lines. One point is a claim, an example or a tool that could be true, false or useful by itself. It keeps its speaker and the minute in the video. Spoken words are not copied. Matching and labeling run on Opus 5.5, the model Rahul fixed for script analysis.

**A. Find possible matches.** For each point, a script brings up at most 45 groups from the bank:
- the 15 closest by words in the whole bank, rare words weighing more
- the 15 closest under the same topic
- the 5 closest under each of the 3 nearest linked topics

The limit stays 45 however big the bank gets. I tried it on the 37 known matches between different videos in the bank (search-test.py):

| Search | Found | Groups read per point |
|---|---|---|
| 15 closest by words only | 33 of 37 | 15 |
| This search | 37 of 37 | 24 on average, 34 at most |
| This search, with 325 other notes mixed into the bank | 37 of 37 | 26 on average, 35 at most |

This is an easy case. Today no topic holds more than 17 points, so the search sees almost the whole topic. When a topic holds hundreds, matches in different words will be missed. That is what check 3 in the test measures.

**B. Choose a label.** Claude compares meaning and situation, and writes down the group and the reason.

| Label | Meaning | Example from the bank |
|---|---|---|
| Repeat | Same point. You would do nothing differently after hearing it again | "Warm every inbox for 2 weeks", in two videos |
| Adds detail | Same point, plus a number, step, example, limit or condition that helps you do it. A step of a method already in the bank is always this. A reason that changes nothing you would do is a repeat | "Send 1,000 emails a day per offer" becomes "an offer needs at least 1,000 sends to be judged" |
| Disagrees | Different answer to the same decision, in a similar situation. If the situation explains it, it is "adds detail" with the condition written down | "This process gives winning copy every time" against "nobody knows in advance what works" |
| New | Nothing in the bank says it. Unconfirmed until the end of the round | "1,000 emails a day needs about 5,000 prospects a week" |

**C. Group it.** Repeats share a group. "Adds detail" and "disagrees" open a new group, linked to the old one, and also count as a voice for the old one if they agree with it. At the end of a round each topic is read once from top to bottom and doubles are merged. Then two figures are counted:
- **New this round:** groups that were not in the bank when the round began, including those that add detail or disagree. A group that several channels bring counts once, shared between them. This decides whether a channel goes on.
- **Only this voice:** groups no other voice gives. This says in the final report what a channel is worth.

**D. Is it important?** Only when all three answers are yes. Important means useful and backed up in the source. It does not mean true.

1. **Task.** Is it about one of these ten jobs? Write down which: choosing the market and buyers, building and checking lists, finding signals or pains, offer and positioning, setting up sending and tools, writing messages, handling replies and calls, automating with AI or code, running the CRM and sales data (RevOps), testing and measuring results.
2. **Use.** Does it say what to do, choose, expect or avoid in that job?
3. **Backing.** Does it have at least one of these?
   - Shown: the steps, text, prompt, settings or worked example someone needs to repeat it. One bare instruction is not enough
   - Measured: a number the speaker counted or worked out, with what it counts, such as per inbox, per week or out of how many. Forecasts and figures of speech do not count
   - Said by 3 or more separate voices
   - Disagrees, with a reason, with something 3 or more separate voices say

Naming a tool, a credential, a sales pitch or a remark about the video is never enough. If the speaker earns money from it, only "shown" or "measured" counts.

| Point from the first three videos | Important? | Why |
|---|---|---|
| Test 500 emails a day per offer for two days, because an offer needs at least 1,000 sends to be judged | Yes | Testing. Shown |
| 1,000 a day over five sending days needs about 5,000 prospects a week | Yes | Building lists. Measured |
| Answer within 3 to 5 minutes, qualify, then book the call | Yes | Handling replies. Shown |
| Replying within 1 to 5 minutes raises the booking rate by 80 percent. No source given | No | A number, but not of what or against what |
| Only the market decides which script is good, so test scripts | Not yet | Nothing backs it until 3 voices say it |
| Over 2 million emails sent and thousands of sales calls booked | No | A credential |
