# How Grok Bot runs my business

Greg Isenberg · short · `sQtye43eyTs` · [link](https://www.youtube.com/watch?v=sQtye43eyTs)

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
| 14 | 0 | 1 | 0 | 0 | 0 | 1 | 5 | 3 | 4 | 10 | 1.57 |

Contradictions = Disagree + Doubt + Reverse moves + Contrast lines. Statements = Claim + Proof + Payoff lines. Emotion shift = a line where creator stance or viewer feeling changes from the line before.

- Creator stances: matter-of-fact 7, confident 5, humble 2
- Viewer feelings (hypothesis): informed 7, impressed 5, curious 1, hopeful 1
- Moves: Continue 7, Escalate 3, Start 1, Disagree 1, Pivot 1, Callback 1
- Functions: Solution 4, Hook 3, Proof 3, Re-hook 1, Setup 1, Claim 1, Payoff 1

## Hook

- "This is what I've been working on." (00:00): Hook:curiosity gap; devices: open loop; creator matter-of-fact, viewer likely curious (intensity 2)
- "It's called agentusecases.ai, and everything on this website's automated, right?" (00:01): Hook:bold claim; devices: named person or brand; creator confident, viewer likely impressed (intensity 3)
- "It's also making money at the moment." (00:07): Hook:result first; creator confident, viewer likely impressed (intensity 2)

## Emotion curve (viewer feeling and intensity)

curious 2 → impressed 3 → impressed 2 → informed 1 → hopeful 2 → informed 1 → informed 1 → informed 1 → impressed 1 → informed 1 → impressed 2 → informed 1 → informed 1 → impressed 3

## Line table

| # | Time | Line | Move | Function | Retention devices | Creator stance | Viewer feeling | Int | Key words | Note |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 00:00 | This is what I've been working on. | Start | Hook:curiosity gap | open loop | matter-of-fact | curious | 2 | This is what I've been working on |  |
| 2 | 00:01 | It's called agentusecases.ai, and everything on this website's automated, right? | Continue:explain | Hook:bold claim | named person or brand | confident | impressed | 3 | everything on this website's automated |  |
| 3 | 00:07 | It's also making money at the moment. | Escalate:raise stakes | Hook:result first | - | confident | impressed | 2 | It's also making money |  |
| 4 | 00:08 | At the moment it's made $1,800 over the last month, which is not a lot, | Continue:explain | Proof:number | specific number | humble | informed | 1 | $1,800 over the last month |  |
| 5 | 00:12 | but we'll talk about taking lots of shots. | Disagree:rebut | Re-hook:tease ahead | open loop | humble | hopeful | 2 | we'll talk about taking lots of shots | Tease is never paid off within this short. |
| 6 | 00:14 | It's basically a directory for agent use cases. | Pivot:back to main topic | Setup:definition | - | matter-of-fact | informed | 1 | basically a directory for agent use cases |  |
| 7 | 00:17 | And every morning, GrokBot, the bot that's in charge of building this, goes, scrapes Reddit, Twitter, scrapes, tons and tons of different websites looking for how people are using AI, looking for use cases of how people use AI. | Continue:explain | Solution:how it works | named person or brand, rule of three or repetition | matter-of-fact | informed | 1 | GrokBot ... scrapes Reddit, Twitter |  |
| 8 | 00:35 | And then it's going, it's taking those use cases it finds, and it's putting it on this site every single morning. | Continue:add | Solution:how it works | - | matter-of-fact | informed | 1 | putting it on this site every single morning |  |
| 9 | 00:40 | And what it's doing is for every use case it finds, which I think there's like thousands of use cases on here, it's optimizing for SEO, it's optimizing for AEO so that other agents can find it. | Continue:add | Solution:feature | rule of three or repetition | matter-of-fact | impressed | 1 | optimizing for SEO, it's optimizing for AEO |  |
| 10 | 00:53 | And it's sending out a morning newsletter. | Continue:add | Solution:feature | - | matter-of-fact | informed | 1 | sending out a morning newsletter |  |
| 11 | 00:53 | So it's doing its own marketing as well, which I think there's like 6,000 subscribers now to this newsletter that it's completely autonomously built itself. | Escalate:bigger number | Proof:number | specific number | confident | impressed | 2 | 6,000 subscribers ... completely autonomously built |  |
| 12 | 01:04 | And now it's making money through this. | Callback:returns to the hook | Claim:assertion | - | confident | informed | 1 | now it's making money through this |  |
| 13 | 01:04 | It's making money through advertisers, people paying for advertisements at the bottom. | Continue:explain | Proof:example | rule of three or repetition | matter-of-fact | informed | 1 | people paying for advertisements |  |
| 14 | 01:14 | It's making money because it's driving people to my social media channels, to my other products I'm selling and it's become its own autonomous revenue generating business all through GrokBot managing it itself. | Escalate:sharper claim | Payoff:conclusion | rule of three or repetition, named person or brand | confident | impressed | 3 | its own autonomous revenue generating business |  |
