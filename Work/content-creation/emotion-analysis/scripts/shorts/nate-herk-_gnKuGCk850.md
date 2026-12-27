# I built my own scheduling tool

Nate Herk · short · `_gnKuGCk850` · [link](https://www.youtube.com/watch?v=_gnKuGCk850)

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
| 17 | 0 | 0 | 0 | 1 | 1 | 2 | 6 | 5 | 8 | 15 | 1.76 |

Contradictions = Disagree + Doubt + Reverse moves + Contrast lines. Statements = Claim + Proof + Payoff lines. Emotion shift = a line where creator stance or viewer feeling changes from the line before.

- Creator stances: confident 8, matter-of-fact 6, frustrated 1, defiant 1, sincere 1
- Viewer feelings (hypothesis): informed 5, motivated 3, wanting 2, surprised 2, relieved 2, curious 1, validated 1, impressed 1
- Moves: Continue 10, Pivot 3, Start 1, Escalate 1, Reverse 1, Answer 1
- Functions: Solution 5, Proof 5, Hook 2, Problem 2, Payoff 1, Contrast 1, CTA 1

## Hook

- "Well, I built the scheduling tool that my business actually needed with Codex running on GPT-6-2 Astra." (00:00): Hook:result first; devices: named person or brand; creator confident, viewer likely curious (intensity 3)
- "So for me and for everyone who books with me, and I didn't write the code at all." (00:07): Hook:bold claim; devices: short punch line after a long one; creator confident, viewer likely surprised (intensity 3)

## Emotion curve (viewer feeling and intensity)

curious 3 → wanting 2 → surprised 3 → validated 2 → motivated 2 → informed 1 → impressed 1 → informed 1 → surprised 2 → informed 1 → informed 1 → relieved 2 → motivated 2 → wanting 2 → informed 1 → relieved 2 → motivated 2

## Line table

| # | Time | Line | Move | Function | Retention devices | Creator stance | Viewer feeling | Int | Key words | Note |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 00:00 | Well, I built the scheduling tool that my business actually needed with Codex running on GPT-6-2 Astra. | Start | Hook:result first | named person or brand | confident | curious | 3 | the scheduling tool that my business actually needed |  |
| 2 | 00:04 | It has my branding, my booking flow, full control on both sides. | Continue:add | Solution:feature | rule of three or repetition | confident | wanting | 2 | my branding, my booking flow, full control |  |
| 3 | 00:07 | So for me and for everyone who books with me, and I didn't write the code at all. | Escalate:sharper claim | Hook:bold claim | short punch line after a long one | confident | surprised | 3 | I didn't write the code at all | Starts with a fragment finishing line 2; tagged the last part. |
| 4 | 00:11 | I tried every scheduling tool that I could find and none of them worked the way that I needed. | Pivot:zoom out | Problem:pain | - | frustrated | validated | 2 | none of them worked the way that I needed |  |
| 5 | 00:15 | So I basically just stopped looking and I started building myself. | Continue:add | Proof:personal story | - | defiant | motivated | 2 | started building myself |  |
| 6 | 00:17 | And I just gave Codex one goal, which was to research the best scheduling tools out there, put together a plan, build it, and then test it on its own. | Continue:explain | Solution:how it works | named person or brand | matter-of-fact | informed | 1 | gave Codex one goal |  |
| 7 | 00:23 | So the agents tested everything like the signup flow, the event creation, and the booking links. | Continue:add | Proof:demo | rule of three or repetition | matter-of-fact | impressed | 1 | the agents tested everything |  |
| 8a | 00:27 | And once it passed all those checks, I just tried the flow myself | Continue:add | Proof:personal story | - | matter-of-fact | informed | 1 | I just tried the flow myself |  |
| 8b | 00:27 | and the booking page was a little bit laggy still and the progress steps at the top weren't even clickable | Reverse:twist | Problem:obstacle | - | sincere | surprised | 2 | weren't even clickable |  |
| 8c | 00:27 | So I just went back and gave my own human feedback into Codex about what felt wrong | Continue:add | Proof:personal story | named person or brand | matter-of-fact | informed | 1 | gave my own human feedback |  |
| 8d | 00:27 | I reviewed the changes that it made | Continue:add | Proof:personal story | - | matter-of-fact | informed | 1 | reviewed the changes |  |
| 8e | 00:27 | and then when I ran it again The buttons were actually clickable and the page felt way more responsive | Answer:closes a question | Payoff:reveal | - | confident | relieved | 2 | buttons were actually clickable | Pays off the problem in 8b. |
| 8f | 00:27 | So instead of adapting to someone else's tools, you can just describe the one that you need | Pivot:zoom out | Contrast:old way vs new way | direct you | confident | motivated | 2 | instead of adapting to someone else's tools |  |
| 8g | 00:27 | Plus you can fully own it | Continue:add | Solution:benefit | direct you | confident | wanting | 2 | you can fully own it |  |
| 8h | 00:27 | and Codex is built right into the chat gbt desktop app | Continue:add | Solution:price or free or access | named person or brand | matter-of-fact | informed | 1 | built right into the chat gbt desktop app |  |
| 8i | 00:27 | So there's no terminal and there's no code necessary. | Continue:explain | Solution:benefit | rule of three or repetition | confident | relieved | 2 | no terminal and there's no code |  |
| 9 | 00:51 | So just download it and build the software that your business actually needs | Pivot:to CTA | CTA:soft CTA | direct you | confident | motivated | 2 | just download it and build |  |
