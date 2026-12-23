# How to prompt GPT-6.3 Astra

Greg Isenberg · short · `XJZS1CBMNjE` · [link](https://www.youtube.com/watch?v=XJZS1CBMNjE)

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
| 20 | 0 | 0 | 0 | 0 | 2 | 2 | 13 | 4 | 7 | 13 | 1.65 |

Contradictions = Disagree + Doubt + Reverse moves + Contrast lines. Statements = Claim + Proof + Payoff lines. Emotion shift = a line where creator stance or viewer feeling changes from the line before.

- Creator stances: calm teacher 10, confident 6, amused 2, awed 2
- Viewer feelings (hypothesis): informed 8, called out 3, curious 3, amused 2, impressed 2, validated 1, motivated 1
- Moves: Continue 15, Start 1, Answer 1, Callback 1, Pivot 1, Escalate 1
- Functions: Proof 8, Claim 4, Teach 3, Contrast 2, Hook 1, Setup 1, Payoff 1

## Hook

- "You should be asking this model significantly more questions and kind of prompts you give." (00:00): Hook:bold claim; devices: direct you; creator confident, viewer likely called out (intensity 3)

## Emotion curve (viewer feeling and intensity)

called out 3 → curious 2 → curious 2 → curious 2 → amused 1 → amused 1 → informed 2 → informed 1 → informed 1 → informed 1 → validated 2 → informed 2 → impressed 2 → impressed 2 → called out 2 → informed 2 → informed 1 → informed 1 → called out 1 → motivated 2

## Line table

| # | Time | Line | Move | Function | Retention devices | Creator stance | Viewer feeling | Int | Key words | Note |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 00:00 | You should be asking this model significantly more questions and kind of prompts you give. | Start | Hook:bold claim | direct you | confident | called out | 3 | asking this model significantly more questions | Caption garbled ("and kind of prompts you give", likely "than prompts"). |
| 2 | 00:04 | You should be leaning on it to have the taste now and to have the ideas and to do the brainstorming itself. | Continue:explain | Claim:rule | direct you, rule of three or repetition | confident | curious | 2 | to have the taste now |  |
| 3 | 00:10 | Say you're a basketball player and you get a day to spend with Michael Jordan. | Continue:example-of | Proof:analogy | direct you, named person or brand | calm teacher | curious | 2 | a day to spend with Michael Jordan |  |
| 4 | 00:16 | Do you go there and just like tell Michael Jordan what to do, how to teach you things? | Continue:add | Setup:rhetorical question | named person or brand | calm teacher | curious | 2 | just like tell Michael Jordan what to do |  |
| 5 | 00:20 | You go, hey, MJ, show me how to shoot. | Continue:example-of | Proof:analogy | named person or brand | amused | amused | 1 | hey, MJ, show me how to shoot | Acts out the wrong approach. |
| 6 | 00:20 | Okay, MJ, show me how to dribble. | Continue:add | Proof:analogy | rule of three or repetition | amused | amused | 1 | MJ, show me how to dribble |  |
| 7 | 00:20 | You go there and you ask Michael Jordan, what should I be learning? | Answer:answers own question | Contrast:old way vs new way | named person or brand | confident | informed | 2 | what should I be learning? |  |
| 8 | 00:25 | What's the best way for me to learn this? | Continue:example-of | Proof:analogy | rule of three or repetition | calm teacher | informed | 1 | What's the best way for me to learn this? |  |
| 9 | 00:25 | How do I get better at this? | Continue:add | Proof:analogy | rule of three or repetition | calm teacher | informed | 1 | How do I get better at this? |  |
| 10 | 00:30 | If I want to dominate my team, what should I be doing? | Continue:add | Proof:analogy | - | calm teacher | informed | 1 | If I want to dominate my team |  |
| 11 | 00:30 | And you ask him more questions than like commands you give him, right? | Callback:returns to the hook | Payoff:lesson | - | calm teacher | validated | 2 | more questions than like commands |  |
| 12 | 00:35 | And it's the same way with Asterix 6-3. | Pivot:back to main topic | Claim:assertion | named person or brand | confident | informed | 2 | it's the same way with Asterix 6-3 | Model name is garbled in the captions ("Asterix 6-3"). |
| 13 | 00:35 | You're now dealing with an intelligence, which I think is now above everything else, right? | Escalate:sharper claim | Claim:assertion | superlative | awed | impressed | 2 | above everything else |  |
| 14 | 00:42 | Genius level stuff. | Continue:add | Claim:assertion | short punch line after a long one | awed | impressed | 2 | Genius level stuff |  |
| 15 | 00:47 | You don't go and you just kind of prompt it like you normally do. | Continue:explain | Teach:warning | direct you | calm teacher | called out | 2 | prompt it like you normally do |  |
| 16a | 00:47 | You go, you ask way more questions | Continue:explain | Contrast:old way vs new way | direct you | confident | informed | 2 | you ask way more questions |  |
| 16b | 00:47 | you say hey if i want to build this game what's the best way for me to make it triple a | Continue:example-of | Proof:example | - | calm teacher | informed | 1 | what's the best way for me to make it triple a |  |
| 16c | 00:47 | what's the best way for me to make the gameplay engaging | Continue:add | Proof:example | rule of three or repetition | calm teacher | informed | 1 | make the gameplay engaging |  |
| 16d | 00:47 | if you're building a sas you don't go hey build an engaging onboarding where the user can get through quickly and they learn everything you don't know | Continue:example-of | Teach:warning | direct you | calm teacher | called out | 1 | you don't go hey build an engaging onboarding | "you don't know" at the end is a caption stutter, kept in the line. |
| 16e | 00:47 | you go what's the best way to build an onboarding that will keep the user engaged 10 years from now. | Continue:explain | Teach:tip | specific number | confident | motivated | 2 | keep the user engaged 10 years from now | Script ends here with no CTA. |
