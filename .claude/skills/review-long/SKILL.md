---
name: review-long
description: Find what is wrong with a draft of a long article or video before Rahul reads it. A fresh reader first, then every fact against its source, and the wording last. Lists problems, biggest first, and rewrites nothing. Step 5 of the long pieces order. Use on a finished draft from write-long, when Rahul asks to check or review a long draft, or says "/review-long".
---

# Review a long piece

## FIXED (only Rahul changes this section)
None yet.

Read `Work/content-creation/long-form/README.md` first: folders, headers and rules are there.

## In
The newest `4b-draft-N.md`, `1-topic.md`, `2b-sources.md`, `3-plan.md`. Whoever wrote the draft doesn't grade it: all three parts go to subagents that didn't write it. If this session can't start any, save the draft, tell Rahul, and run the review in a new session. If he wants it now anyway, do it here, write "not independent" in the verdict line and don't call the piece checked.

## Part 1: a fresh reader
One subagent, on Sonnet where the session offers it. It gets only `reader-brief.md`, the title, the format and the clean text (`check_piece.py --clean`). It never sees the plan, the sources or this conversation. Then compare its answers yourself:
- A place Rahul still has to fill shows as a missing part. Leave it out of the verdict and say it wasn't judged.
- What it says it was promised, against the title and `1-topic.md`.
- What it says it got, against "the reader ends" in the plan.
- Where it got bored, lost or stopped believing.

## Part 2: facts
1. Run `check_piece.py` on the folder and fix the notes it names.
2. A second subagent, the same way, gets the draft and `2b-sources.md`, and nothing else. For every number, name, result, "I did" sentence and general claim about other people ("everybody does X") it answers, title and headings included: is it in the source with that ID, does it say the same, does it go further, who did the work.
3. Check that quoted or cleaned lines still mean what he said.

## Part 3: wording
Only when parts 1 and 2 leave nothing big, since a sentence in a part that gets cut isn't worth fixing. One subagent gets the clean text, his lines (R) from the sheet, and this. Its rules win where `check-pass.md` or de-slop says something else:
- Read `Work/content-creation/taste/check-pass.md` (from "Where the checks clash" to the end), `.claude/skills/anti-ai/references/tells.md` and `.claude/skills/anti-ai/references/wordbank.md`, `Work/content-creation/taste/writing-rules.md` and `Work/content-creation/taste/voice-profile.md`. Audit only: where a file says fix, list the hit.
- From de-slop run only Consistency, Artifacts, Readability and Voice. AI tells are covered here and facts in part 2. Grade Voice against the two taste files, not de-slop's own voice check file, and load no context profile.
- **Fix:** exact words and the rule, for every hit that isn't on the clash list. "X is not the problem, the problem is Y" counts as his banned couplet even with a comma; only his longer "it's not like ..." stays.
- **Question for Rahul:** every clash list hit, every strong word ("huge", "crazy") that isn't in one of his lines, every fix that needs an answer only he has, and every hit inside a line he gave word for word.
- One hit goes on one list. Where a fix with a clear answer removes the words anyway, it goes on the fix list.
- In `Work/content-creation/de-slop-log.md` add one line, `- <date>, <piece folder>, draft <N>. Wording: <de-slop's verdict>.`, with no findings and no lines from the draft, because the repo is public.

## Out: `5-review.md`
Add a part per round:
```
---
step: 5 review-long
piece: <folder name>
made-from: 4b-draft-<N>.md, 2b-sources.md, 3-plan.md
status: draft
---
## Round 1, draft 1
Verdict: ready for Rahul | back to interview-me | back to plan-long | back to write-long
| # | Size | Where | Problem | Goes back to |
|---|---|---|---|---|
Fresh reader: promised, got, would stop at, in its own words
Not checked:
Wording, fix: "exact words" (rule)
Wording, ask Rahul: "exact words" (why)
De-slop: one line for the four checks, and its verdict (about wording only, not the round's verdict)
```
Big: a promise not kept, a claim without a source, a section to drop or move, a reader who stops. Everything else is small. Ten rows at most, biggest first; wording has its own two lists under the table.

Nothing big left means "ready for Rahul", even with small rows or wording open. `write-long` first makes the small fixes that have one clear answer, in the next `4b-draft-N.md`. The others go to him as questions.

## After
- After any fix, his changes too, check only the changed sentences against their IDs and add the new draft to `made-from` with one line under the round. That isn't a new round.
- Two rounds at most. Whatever is still open then goes to Rahul as it is, named.
- **Ready for Rahul:** give him the clean text to read out loud, the open points and the questions. Ask where he stumbled and which lines he'd never say. His changes go in as he says them. Note under the round which open points he answered; the rest stand there as open at his yes. On his final yes, `write-long` saves `final.md`, and the card for a video.
- A fresh AI reader finds confusion and missing proof. It can't tell whether real people get bored. For the first piece, suggest that one GTM person reads it.
