# Personal-brand set: line-by-line emotion and rhetoric analysis (Dec 20)

## FIXED (only Rahul changes this)
- Every short AND every long script is analyzed line by line. No sampling. (Rahul, Dec 20)
- For each line: what the line does compared with the line before (continuing, judging, agreeing, disagreeing, disbelief, etc.), what the creator is saying and feeling, and what the viewer might feel hearing it. (Rahul, Dec 20)
- Per script: count how many different emotions, statements, contradictions and agreements it has. (Rahul, Dec 20)
- Also produce: a list of every short-form hook, and the patterns that keep viewers watching to the end, naming the words and sentences doing the job. (Rahul, Dec 20)
- Tags and sub-tags are locked by Rahul before any analysis runs. (Rahul, Dec 20)
- Agents and subagents doing this work run on Opus 5.5. (Rahul, Dec 20)

## What this set is
11 YouTube videos on personal branding from 8 creators (Work/content-creation/brand-library/ on main), kept separate from the 63 creator reference scripts. None of the 11 had been tagged before (checked by video id).

## Coverage
- 11 of 11 videos tagged, 12,093 lines (11,803 input lines; taggers split some run-on captions into a/b parts).
- Lines were built from the raw caption files (brand-library/raw/*.json3) so each line has its own timestamp. `[>>]` marks a speaker change in the captions; in the two interviews (Chris Do on The Nathan Barry Show, Matt Gray) the note column names the speaker.
- Every tagged file was checked by script against its input lines: every line present, text unchanged. 46 lines use `other` (see other-notes.md).
- Tag list: the locked v1 (../tag-system-v1.md), unchanged.
- Models: chunks 1 to 20 (Alex Hormozi, Diandra Escobar profile video, Caleb Ralston parts 1 to 17) ran on Opus 5.5 at normal effort. Chunks 21 to 51 ran on Opus 5.5 at medium effort, after Rahul asked for Sonnet 5.5 at medium effort; Sonnet was not offered for subagents in this session.
- Agree counts in the two interviews are inflated by listener backchannels ("Yeah", "Mhm"), which have no tag of their own.

## Files
- `scripts/long-form/`: one file per video (counts, opening, emotion curve, full line table).
- `openings.md`, `retention-patterns.md`, `personal-brand-vs-creator-long.md`, `other-notes.md`.
- `raw/`: tagged TSV chunks as written by the taggers. `lines/`: the input lines.

## All videos
| Creator | Video | Lines | Agree | Contradictions | Statements | Stances | Feelings | Emotion shifts |
|---|---|---|---|---|---|---|---|---|
| Albert Olgaard | [How to Build a Personal Brand with AI (Full Course)](scripts/long-form/albert-olgaard-rEE6zz0BfI8.md) | 3144 | 46 | 192 | 1362 | 16 | 15 | 1863 |
| Alex Hormozi | [How I Would Build a Personal Brand in 2027](scripts/long-form/alex-hormozi-5rOIS7GHD5Y.md) | 239 | 8 | 23 | 121 | 12 | 12 | 187 |
| Caleb Ralston | [How to Build a Personal Brand (Full Course)](scripts/long-form/caleb-ralston-Ch4Sl0POBhU.md) | 4749 | 136 | 489 | 1923 | 16 | 14 | 3341 |
| Chris Do (The Nathan Barry Show) | [How to Build an Unforgettable Personal Brand](scripts/long-form/chris-do-the-nathan-barry-show-uAsAs8MoW9U.md) | 1237 | 193 | 139 | 452 | 16 | 15 | 967 |
| Dan Koe | [How To Build A Better Personal Brand Than 99% Of People](scripts/long-form/dan-koe-HA6XxtGNOm0.md) | 318 | 4 | 40 | 106 | 14 | 14 | 224 |
| Diandra Escobar | [Optimize your LinkedIn profile](scripts/long-form/diandra-escobar-Bkx6G_4zX6M.md) | 372 | 3 | 37 | 137 | 9 | 12 | 266 |
| Diandra Escobar | [131 viral LinkedIn hooks](scripts/long-form/diandra-escobar-Zc4E_K48v48.md) | 278 | 4 | 25 | 98 | 11 | 13 | 220 |
| Diandra Escobar | [Growing on LinkedIn fast in 2026](scripts/long-form/diandra-escobar-_ZFncQNrOhw.md) | 294 | 3 | 27 | 102 | 14 | 14 | 229 |
| Diandra Escobar | [Growing on LinkedIn really is this simple](scripts/long-form/diandra-escobar-vXNrzWe5cNI.md) | 306 | 0 | 39 | 153 | 12 | 13 | 247 |
| Joanna Wiebe | [The Psychology of Building a Personal Brand People Beg To Buy From](scripts/long-form/joanna-wiebe-G4jMW7zapoQ.md) | 180 | 1 | 23 | 87 | 9 | 13 | 143 |
| Matt Gray | [If You Only Watch One Personal Brand Video Before 2027](scripts/long-form/matt-gray-j_WEwjmzCIU.md) | 976 | 183 | 92 | 385 | 14 | 13 | 729 |
