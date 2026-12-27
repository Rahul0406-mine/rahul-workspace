# Agents that work on their own

Nate Herk · short · `AWKnQEPqkmk` · [link](https://www.youtube.com/watch?v=AWKnQEPqkmk)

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
| 18 | 0 | 0 | 0 | 0 | 1 | 1 | 1 | 4 | 6 | 12 | 1.56 |

Contradictions = Disagree + Doubt + Reverse moves + Contrast lines. Statements = Claim + Proof + Payoff lines. Emotion shift = a line where creator stance or viewer feeling changes from the line before.

- Creator stances: matter-of-fact 9, confident 5, frustrated 3, sincere 1
- Viewer feelings (hypothesis): informed 6, validated 4, wanting 3, impressed 2, relieved 2, curious 1
- Moves: Continue 11, Pivot 3, Callback 2, Start 1, Escalate 1
- Functions: Solution 8, Problem 5, Hook 2, Contrast 1, Payoff 1, CTA 1

## Hook

- "I built an agent that works without prompting." (00:00): Hook:result first; devices: open loop; creator confident, viewer likely curious (intensity 3)
- "It takes action by itself to own entire processes in my business." (00:00): Hook:bold claim; creator confident, viewer likely impressed (intensity 2)

## Emotion curve (viewer feeling and intensity)

curious 3 → impressed 2 → validated 2 → informed 1 → validated 2 → validated 1 → validated 2 → relieved 2 → informed 1 → informed 1 → informed 1 → informed 1 → impressed 1 → informed 1 → relieved 2 → wanting 1 → wanting 2 → wanting 2

## Line table

| # | Time | Line | Move | Function | Retention devices | Creator stance | Viewer feeling | Int | Key words | Note |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 00:00 | I built an agent that works without prompting. | Start | Hook:result first | open loop | confident | curious | 3 | agent that works without prompting |  |
| 2 | 00:00 | It takes action by itself to own entire processes in my business. | Continue:explain | Hook:bold claim | - | confident | impressed | 2 | own entire processes in my business |  |
| 3 | 00:04 | The first thing that I gave it was my biggest headache as we've grown, which is that our content now goes through multiple layers of review and approval. | Pivot:zoom in | Problem:pain | superlative | sincere | validated | 2 | my biggest headache |  |
| 4 | 00:08 | There's different teams, different partners, and then legal and compliance. | Continue:add | Problem:obstacle | rule of three or repetition | matter-of-fact | informed | 1 | different teams, different partners |  |
| 5 | 00:13 | Every day, there's a situation where someone forgets to review it, or it's approved, | Continue:example-of | Problem:pain | - | frustrated | validated | 2 | someone forgets to review it |  |
| 6 | 00:17 | but then the next person didn't get that message. | Continue:add | Problem:mistake | - | frustrated | validated | 1 | next person didn't get that message |  |
| 7 | 00:21 | And that means I was stuck chasing people down to manage the process, and it's super exhausting. | Escalate:raise stakes | Problem:pain | - | frustrated | validated | 2 | it's super exhausting |  |
| 8 | 00:25 | So I just built an agent in Microsoft Copilot Studio that does this for me. | Callback:returns to the hook | Solution:reveal | named person or brand | confident | relieved | 2 | built an agent in Microsoft Copilot Studio | Also answers the problem in lines 3-7 (Answer:closes a question would fit too). |
| 9 | 00:29 | As soon as there's a new draft in our shared drive, the agent automatically routes it to the appropriate stakeholder. | Continue:explain | Solution:how it works | - | matter-of-fact | informed | 1 | automatically routes it |  |
| 10 | 00:33 | And it'll even send them a note in Teams with the context. | Continue:add | Solution:feature | named person or brand | matter-of-fact | informed | 1 | even send them a note in Teams |  |
| 11 | 00:36 | And then when they approve, it moves it to the next person in the sequence. | Continue:add | Solution:how it works | - | matter-of-fact | informed | 1 | moves it to the next person |  |
| 12 | 00:39 | If anyone doesn't respond the day before their deadline, it sends them a reminder to keep them on track. | Continue:add | Solution:feature | - | matter-of-fact | informed | 1 | sends them a reminder |  |
| 13 | 00:44 | And if they're out of office, it escalates the task to their backup. | Continue:add | Solution:feature | - | matter-of-fact | impressed | 1 | escalates the task to their backup |  |
| 14 | 00:46 | And the whole time, it's updating a tracking doc that everyone can see to understand where everything actually lives. | Continue:add | Solution:feature | - | matter-of-fact | informed | 1 | updating a tracking doc that everyone can see |  |
| 15 | 00:51 | So what used to take days of babysitting now just happens pretty much automatically. | Callback:returns to an earlier point | Contrast:before/after | - | confident | relieved | 2 | days of babysitting now just happens | Returns to the chasing-people pain of line 7. |
| 16 | 00:55 | I just get pinged when it's done or if someone actually needs my support. | Continue:add | Solution:benefit | - | matter-of-fact | wanting | 1 | I just get pinged when it's done |  |
| 17 | 00:59 | And this is what Autonomous Agents and Copilot Studio can actually do for you. | Pivot:zoom out | Payoff:conclusion | named person or brand, direct you | confident | wanting | 2 | can actually do for you |  |
| 18 | 01:02 | So if you want to create your own custom Autonomous Agents, just comment Agents and I'll send you the link. | Pivot:to CTA | CTA:comment keyword | direct you | matter-of-fact | wanting | 2 | just comment Agents |  |
