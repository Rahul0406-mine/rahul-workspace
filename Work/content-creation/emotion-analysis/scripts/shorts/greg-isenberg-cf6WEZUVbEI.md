# Claude Code for Facebook ads

Greg Isenberg · short · `cf6WEZUVbEI` · [link](https://www.youtube.com/watch?v=cf6WEZUVbEI)

## FIXED (only Rahul changes this)
- Every short AND every long script is analyzed line by line. No sampling. (Rahul, Dec 20)
- For each line: what the line does compared with the line before (continuing, judging, agreeing, disagreeing, disbelief, etc.), what the creator is saying and feeling, and what the viewer might feel hearing it. (Rahul, Dec 20)
- Per script: count how many different emotions, statements, contradictions and agreements it has. (Rahul, Dec 20)
- Also produce: a list of every short-form hook, and the patterns that keep viewers watching to the end, naming the words and sentences doing the job. (Rahul, Dec 20)
- Tags and sub-tags are locked by Rahul before any analysis runs. (Rahul, Dec 20)
- Agents and subagents doing this work run on Opus 5.5. (Rahul, Dec 20)

## Counts

| Lines | Agree | Disagree | Doubt | Reverse | Contrast lines | Contradictions | Statements | Creator stances | Viewer feelings | Emotion shifts | Mean intensity |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 3 | 4 | 1.57 |

Contradictions = Disagree + Doubt + Reverse moves + Contrast lines. Statements = Claim + Proof + Payoff lines. Emotion shift = a line where creator stance or viewer feeling changes from the line before.

- Creator stances: calm teacher 4, confident 3
- Viewer feelings (hypothesis): informed 4, wanting 2, impressed 1
- Moves: Continue 5, Start 1, Answer 1
- Functions: Teach 5, Hook 1, Solution 1

## Hook

- "You can use Cloud Code to launch 100 Facebook ads in under 30 minutes." (00:00): Hook:bold claim; devices: specific number, named person or brand; creator confident, viewer likely impressed (intensity 3)

## Emotion curve (viewer feeling and intensity)

impressed 3 → informed 1 → wanting 2 → informed 1 → informed 1 → informed 1 → wanting 2

## Line table

| # | Time | Line | Move | Function | Retention devices | Creator stance | Viewer feeling | Int | Key words | Note |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 00:00 | You can use Cloud Code to launch 100 Facebook ads in under 30 minutes. | Start | Hook:bold claim | specific number, named person or brand | confident | impressed | 3 | 100 Facebook ads in under 30 minutes |  |
| 2 | 00:04 | First, build a React-based ad generator that turns raw data into perfectly formatted Facebook ad creatives. | Answer:delivers a promise | Teach:step | list counter, named person or brand | calm teacher | informed | 1 | build a React-based ad generator |  |
| 3 | 00:11 | Then generate an infinite number of variations to find the one ad that actually converts. | Continue:add | Teach:step | list counter, superlative | confident | wanting | 2 | the one ad that actually converts |  |
| 4 | 00:17 | Next, use the Perplexity API to scan Reddit and YouTube for the exact pain points and outcomes your target audience is obsessing over right now. | Continue:add | Teach:step | list counter, named person or brand | calm teacher | informed | 1 | use the Perplexity API |  |
| 5 | 00:25 | Then feed those insights directly into your agent to bulk generate headlines and body copy that actually resonates. | Continue:add | Teach:step | list counter, direct you | calm teacher | informed | 1 | bulk generate headlines and body copy |  |
| 6 | 00:32 | Finally, use the Facebook Ads API to push all 100 variations into your ad set as drafts, and then simply deploy a tracking dashboard using Railway to monitor the winners. | Continue:add | Teach:step | list counter, named person or brand | calm teacher | informed | 1 | push all 100 variations |  |
| 7 | 00:43 | From here, the agent will handle the scraping, the formatting, and the uploading, leaving you to simply polish the end product. | Continue:add | Solution:benefit | rule of three or repetition, direct you | confident | wanting | 2 | leaving you to simply polish |  |
