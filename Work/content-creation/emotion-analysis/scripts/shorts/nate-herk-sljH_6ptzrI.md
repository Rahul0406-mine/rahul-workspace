# Hitting your Claude limit

Nate Herk · short · `sljH_6ptzrI` · [link](https://www.youtube.com/watch?v=sljH_6ptzrI)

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
| 17 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 3 | 5 | 15 | 1.59 |

Contradictions = Disagree + Doubt + Reverse moves + Contrast lines. Statements = Claim + Proof + Payoff lines. Emotion shift = a line where creator stance or viewer feeling changes from the line before.

- Creator stances: matter-of-fact 10, confident 5, calm teacher 2
- Viewer feelings (hypothesis): informed 8, curious 3, surprised 3, wanting 2, called out 1
- Moves: Continue 13, Pivot 2, Start 1, Answer 1
- Functions: Teach 10, Proof 3, Hook 2, Solution 1, CTA 1

## Hook

- "Unfortunately, never hitting your Claude limit is way too easy." (00:00): Hook:bold claim; devices: named person or brand; creator confident, viewer likely curious (intensity 3)
- "So here are five things that I do." (00:02): Hook:number promise; devices: specific number; creator matter-of-fact, viewer likely curious (intensity 2)

## Emotion curve (viewer feeling and intensity)

curious 3 → curious 2 → informed 1 → informed 1 → called out 2 → informed 1 → informed 1 → informed 1 → surprised 2 → informed 1 → surprised 2 → informed 1 → curious 2 → surprised 2 → informed 1 → wanting 2 → wanting 2

## Line table

| # | Time | Line | Move | Function | Retention devices | Creator stance | Viewer feeling | Int | Key words | Note |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 00:00 | Unfortunately, never hitting your Claude limit is way too easy. | Start | Hook:bold claim | named person or brand | confident | curious | 3 | never hitting your Claude limit is way too easy | "Unfortunately" does not fit the meaning; likely a slip for "Fortunately". |
| 2 | 00:02 | So here are five things that I do. | Continue:explain | Hook:number promise | specific number | matter-of-fact | curious | 2 | five things that I do |  |
| 3 | 00:04 | Number one, type slash usage into Claude Code. | Answer:delivers a promise | Teach:step | list counter | matter-of-fact | informed | 1 | type slash usage |  |
| 4 | 00:06 | It shows you what's eating your limit, and if it says press F to fix, then just press F. | Continue:explain | Teach:tip | direct you | calm teacher | informed | 1 | then just press F |  |
| 5 | 00:10 | Number two is stop running your biggest model on everything. | Continue:add | Teach:tip | list counter | matter-of-fact | called out | 2 | stop running your biggest model on everything |  |
| 6 | 00:12 | Use Sonnet for routine work because Opus is honestly overkill for a lot of our use cases. | Continue:explain | Teach:tip | named person or brand | confident | informed | 1 | Opus is honestly overkill |  |
| 7 | 00:16 | You can also type slash model Opus plan, which will use Opus for planning and then other models for execution. | Continue:add | Teach:tip | named person or brand | matter-of-fact | informed | 1 | slash model Opus plan |  |
| 8 | 00:21 | Number three is watch your subagents. | Continue:add | Teach:warning | list counter | matter-of-fact | informed | 1 | watch your subagents |  |
| 9 | 00:23 | Over the last 30 days, subagents were 47% of my usage, so I set the Claude Code subagent model to a cheaper model. | Continue:explain | Proof:personal story | specific number | matter-of-fact | surprised | 2 | subagents were 47% of my usage | Number plus what he changed; tagged the last part. |
| 10 | 00:28 | Number four, type slash autocompact 400k. | Continue:add | Teach:step | list counter | matter-of-fact | informed | 1 | type slash autocompact 400k |  |
| 11 | 00:28 | 946 bucks of my 1265 bucks in main chat usage came from after my chat's past 400k tokens. | Continue:explain | Proof:number | specific number | matter-of-fact | surprised | 2 | 946 bucks of my 1265 bucks |  |
| 12 | 00:35 | Especially if you're running long goals, avoid that context rot and avoid that more expensive window. | Continue:explain | Teach:warning | - | matter-of-fact | informed | 1 | avoid that context rot |  |
| 13 | 00:40 | And number five, skip the viral token savers. | Continue:add | Teach:warning | list counter | confident | curious | 2 | skip the viral token savers |  |
| 14 | 00:40 | One of the biggest ones got tested and made each task about 7% more expensive. | Continue:explain | Proof:number | specific number, superlative | confident | surprised | 2 | about 7% more expensive |  |
| 15 | 00:45 | If you want to use some sort of viral GitHub repo that makes Claude speak more concisely, then just say answer more concisely in your Claude.md instead. | Continue:explain | Teach:tip | direct you, named person or brand | calm teacher | informed | 1 | answer more concisely in your Claude.md |  |
| 16 | 00:53 | And if you're leaving big sessions open, then I built a free mod called Cash Keeper that keeps your cash warm so you're not paying more for the tokens you've already spent. | Pivot:to offer or sponsor | Solution:benefit | named person or brand | confident | wanting | 2 | a free mod called Cash Keeper | Offer of his own free mod, then its benefit; tagged the last part. "Cash" likely means cache. |
| 17 | 01:01 | So just comment mods and I'll send that over to you. | Pivot:to CTA | CTA:comment keyword | - | matter-of-fact | wanting | 2 | just comment mods |  |
