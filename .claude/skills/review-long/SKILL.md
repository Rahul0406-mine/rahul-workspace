---
name: review-long
description: Find what is wrong with a draft of a long article or video before Rahul reads it. A fresh reader first, then every fact against its source, and the wording last. Lists problems, biggest first, and rewrites nothing. Step 5 of the long pieces order. Use on a finished draft from write-long, when Rahul asks to check or review a long draft, or says "/review-long".
---

# Review a long piece

## FIXED (only Rahul changes this section)
None yet.

Read `Work/content-creation/long-form/README.md` first: folders, headers and rules are there.

## In
The newest `4b-draft-N.md`, `1-topic.md`, `2b-sources.md`, `3-plan.md`. Whoever wrote the draft doesn't grade it: parts 1 and 2 go to subagents that didn't write it.

## Part 1: a fresh reader
One subagent, on Sonnet where the session offers it. It gets only `reader-brief.md`, the title, the format and the clean text (`check_piece.py --clean`). It never sees the plan, the sources or this conversation. Then compare its answers yourself:
- A place Rahul still has to fill shows as a missing part. Leave it out of the verdict and say it wasn't judged.
- What it says it was promised, against the title and `1-topic.md`.
- What it says it got, against "the reader ends" in the plan.
- Where it got bored, lost or stopped believing.

## Part 2: facts
1. Run `check_piece.py` on the folder and fix the notes it names.
2. A second subagent, the same way, gets the draft and `2b-sources.md`, and nothing else. For every number, name, result and "I did" sentence it answers: is it in the source with that ID, does it say the same, does it go further, who did the work.
3. Check that quoted or cleaned lines still mean what he said.

## Part 3: wording
Only when parts 1 and 2 leave nothing big, since a sentence in a part that gets cut isn't worth fixing. Run `Work/content-creation/taste/check-pass.md`, steps 2 to 4, on the clean text. Lines on its clash list go to Rahul as questions. In `de-slop-log.md` write the piece name and the verdict only, no lines from the draft.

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
```
Big: a promise not kept, a claim without a source, a section to drop or move, a reader who stops. Everything else is small. Ten rows at most, biggest first.

## After
- Two rounds at most. Whatever is still open then goes to Rahul as it is, named.
- **Ready for Rahul:** give him the clean text to read out loud, the open points and the questions. Ask where he stumbled and which lines he'd never say. His changes go in as he says them. On his final yes, `write-long` saves `final.md`, and the card for a video.
- A fresh AI reader finds confusion and missing proof. It can't tell whether real people get bored. For the first piece, suggest that one GTM person reads it.
