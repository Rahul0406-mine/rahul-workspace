# Handoff: copywriting knowledge base, stopped 2026-12-19

**Finished 2026-12-20.** All three parts are published on the Creator studio page (version 1797711952-b66a). Current rules: `copywriting-learnings.md`. The "Left to do" list and round-one learnings below are history; round two reversed the list-against-decision rule.

Stopped at about 174K context, after long-form testing. Nothing on the Creator studio page was changed.

## Left to do
1. Add "Copywriting learnings" under Long-form on the artifact (slug cfd7b531-1b99-49f6-88c8-a0f4348c9eac). Source: this file. Read the latest version right before publishing.
2. Short-form: pass 1 per creator, inversion, three single-change iterations, blind score, "Short-form copywriting" section. 29 of 37 transcripts existed at stop time and were still arriving. Do not change the shorts session's files.
3. "Mistakes, never repeat" section (list below).
4. Still open in long-form: second round on the unclear results below; a test-to-pass opening for the go-to-market topic was never written as a variant (it is the base there); Rahul's voice needs a real sample of his speech.

## Test setup (long-form/tests/)
Matched-length openings, five creator topics, one change each, shuffled, two separate judges (two different models) who saw only the rubric and the anonymised text. Plans for the two list videos: one judge.
Rubric for openings, 100: pull 25, clarity 10, voice 25, rhythm 20, word choice 20.
Rubric for full plans, 100: opening 20, tension 25, voice 20, rhythm 15, word choice 15, ending 5.
Versions: O original, A base rewrite, F finished result, T test to pass, W worth-it sort, V verdict first with catch held, R plain voice.
Table numbers come from scores1.json and scores2.json joined to names by key-openings.json.

| Version | Mean of 100 | Voice (25) | Rhythm (20) |
|---|---|---|---|
| A base | 83.5 | 19.7 | 17.6 |
| F finished result | 78.9 | 17.6 | 16.5 |
| V verdict first, catch held | 75.9 | 17.6 | 16.0 |
| W worth-it sort | 71.1 | 15.9 | 15.5 |
| T test to pass | 63.0 | 13.5 | 13.0 |
| R plain voice | 60.3 | 13.2 | 11.0 |
| O original | 47.1 | 16.0 | 9.0 |

Plans: decision framing 81 and 83, numbered list 38 and 39.

## Learnings so far
Confidence is about model judges, not viewers. No audience data.

| Rule | Evidence | Confidence |
|---|---|---|
| Open inside a moment: something visible or odd happening, then the stakes | A first in 4 of 5 topics for both judges, fifth topic first or second | Medium. A differs from the others only in its first lines, but A was also written first and polished more |
| Finished result is the second best opening | F second or third almost everywhere | Medium |
| Do not open on a list of tests or rules | T lowest of the structured openings in 3 of 4 topics, for both judges | Medium |
| Verdict first works only if the held-back catch is concrete | V second for one judge on 4 topics; low on the agents topic where the catch was abstract | Low to medium, rerun |
| Turn a list video into a decision the viewer is making | 81 and 83 against 38 and 39 | Low: one judge, and the list plan was written flatter |
| Plain words are not a voice. Chopping into short flat sentences loses voice and rhythm | R near bottom in 4 of 5 (agents topic was mid) | Medium for this imitation; says nothing about Rahul's real speech |

## Patterns that failed
Rule or test lists as the first line; worth-it sort on an abstract topic; voice swap done by simplifying sentences; numbered list with "next up" transitions.

## Picking a structure for a topic
You have something visible going wrong or working: open on it. You have only a finished thing: show it, then the cost of getting it. You have a verdict: give it only with a concrete catch still to come. You have a list: regroup it around the viewer's decision.

## What blind scoring changed
Voice and rhythm now move the score (A against R: 23 points, same facts). The old result "hook and structure wins because the checklist favours it" is replaced: A still wins blind, but the originals score lowest, which is partly judge bias toward clean written text over captions of speech.

## Mistakes, never repeat
- Scoring rewrites with a checklist drawn from the same videos.
- Grading my own writing.
- Whole-video cut averages hide the edit style; read by section.
- Counting questions from auto captions without punctuation.
- Passing on source video claims unverified.
- Calling a source wrong from model memory: Addy Osmani did join Anthropic (September 2026). Search before correcting. Lauren Tan at Grok is still unverified.
- Opening with credentials.
- New: comparing raw caption transcripts (fillers, subscribe asks) against clean rewrites; model judges punish the transcript. Clean the original the same way, or use a human judge.
- New: testing "Rahul's voice" without a sample of Rahul.
- New: one variant written much flatter than the other (list against decision) proves little.
