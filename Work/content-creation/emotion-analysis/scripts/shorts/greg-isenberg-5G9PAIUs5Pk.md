# Claude Code clearly explained

Greg Isenberg · short · `5G9PAIUs5Pk` · [link](https://www.youtube.com/watch?v=5G9PAIUs5Pk)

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
| 12 | 0 | 1 | 0 | 1 | 1 | 3 | 0 | 5 | 6 | 9 | 1.75 |

Contradictions = Disagree + Doubt + Reverse moves + Contrast lines. Statements = Claim + Proof + Payoff lines. Emotion shift = a line where creator stance or viewer feeling changes from the line before.

- Creator stances: calm teacher 6, confident 3, skeptical 1, sarcastic 1, matter-of-fact 1
- Viewer feelings (hypothesis): informed 5, called out 3, curious 1, impressed 1, surprised 1, hopeful 1
- Moves: Continue 8, Start 1, Disagree 1, Answer 1, Reverse 1
- Functions: Teach 6, Hook 2, Problem 1, Solution 1, Setup 1, Contrast 1

## Hook

- "Everyone's using Claude code like it's a magic wand." (00:00): Hook:contrarian; devices: named person or brand; creator skeptical, viewer likely called out (intensity 3)
- "Here's what you need to do instead." (00:05): Hook:curiosity gap; devices: tease of what's coming, direct you; creator confident, viewer likely curious (intensity 3)

## Emotion curve (viewer feeling and intensity)

called out 3 → called out 2 → curious 3 → informed 1 → impressed 2 → called out 2 → informed 1 → informed 1 → informed 1 → informed 1 → surprised 2 → hopeful 2

## Line table

| # | Time | Line | Move | Function | Retention devices | Creator stance | Viewer feeling | Int | Key words | Note |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 00:00 | Everyone's using Claude code like it's a magic wand. | Start | Hook:contrarian | named person or brand | skeptical | called out | 3 | like it's a magic wand |  |
| 2 | 00:00 | They say make me a meditation app and wonder why the output still feels like slop. | Continue:example-of | Problem:mistake | - | sarcastic | called out | 2 | output still feels like slop |  |
| 3 | 00:05 | Here's what you need to do instead. | Disagree:correct | Hook:curiosity gap | tease of what's coming, direct you | confident | curious | 3 | what you need to do instead |  |
| 4 | 00:05 | First, use the ask user question tool by copy pasting this prompt. | Answer:delivers a promise | Teach:step | list counter, direct you | calm teacher | informed | 1 | First, use the ask user question tool |  |
| 5 | 00:11 | This will force Claude to interrogate you about every single technical detail, trade-off and edge case before writing a single piece of code. | Continue:explain | Solution:how it works | rule of three or repetition, direct you | confident | impressed | 2 | interrogate you about every single technical detail |  |
| 6 | 00:16 | Now that Claude knows what you want, don't simply say build me an app. | Continue:add | Teach:warning | list counter, direct you | calm teacher | called out | 2 | don't simply say build me an app | Echoes the 'make me a meditation app' mistake from line 2. |
| 7a | 00:22 | Instead, break it into feature A, B, and c | Continue:explain | Teach:step | rule of three or repetition | calm teacher | informed | 1 | break it into feature A, B, and c | Split from unpunctuated caption line 7. |
| 7b | 00:22 | build and test each feature independently before moving on to the next | Continue:add | Teach:step | - | calm teacher | informed | 1 | test each feature independently |  |
| 7c | 00:22 | finally watch your context window | Continue:add | Teach:step | list counter, direct you | calm teacher | informed | 1 | finally watch your context window |  |
| 7d | 00:22 | even if the model allows 200 000 tokens | Continue:explain | Setup:context | specific number | matter-of-fact | informed | 1 | the model allows 200 000 tokens | Concession half of an 'even if' turn, split as a turn. |
| 7e | 00:22 | ai starts for getting your instructions at around 50 | Reverse:twist | Contrast:expectation vs reality | specific number | confident | surprised | 2 | starts for getting your instructions | 'for getting' is a caption error for 'forgetting'. |
| 7f | 00:22 | so whenever you hit the 40 to 50 mark start a new session and continue building feature by feature until you have a final product. | Continue:add | Teach:step | specific number, direct you | calm teacher | hopeful | 2 | start a new session |  |
