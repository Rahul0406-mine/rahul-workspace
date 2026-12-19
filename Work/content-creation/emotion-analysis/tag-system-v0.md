# Line-by-line script analysis: tag system (draft v0, Dec 20)

## FIXED (only Rahul changes this)
- Every short AND every long script is analyzed line by line. No sampling. (Rahul, Dec 20)
- For each line: what the line does compared with the line before (continuing, judging, agreeing, disagreeing, disbelief, etc.), what the creator is saying and feeling, and what the viewer might feel hearing it. (Rahul, Dec 20)
- Per script: count how many different emotions, statements, contradictions and agreements it has. (Rahul, Dec 20)
- Also produce: a list of every short-form hook, and the patterns that keep viewers watching to the end, naming the words and sentences doing the job. (Rahul, Dec 20)
- Tags and sub-tags are locked by Rahul before any analysis runs. (Rahul, Dec 20)
- Agents and subagents doing this work run on Opus 5.5. (Rahul, Dec 20)

## 1. What counts as a line
- One spoken sentence. A sentence with a turn inside it ("X, but Y") is split at the turn, because the turn is the thing we want to see.
- On-screen text that is not spoken gets its own line, marked `[text]`.
- Long form keeps a timestamp on each line.

## 2. The five tags every line gets
Each line gets exactly one value in A, B, D and E, and zero to two in C. Plus an intensity of 1 (mild) to 3 (strong).

### A. Move: how this line relates to the line before
This is the "continuing / judging / agreeing / disagreeing" axis.
| Tag | Sub-tags | Meaning |
|---|---|---|
| Continue | add, explain, example-of | Same direction, more of it |
| Escalate | raise stakes, bigger number, sharper claim | Same direction, turned up |
| Agree | confirm, concede, yes-and | Sides with the previous line or with the viewer |
| Disagree | rebut, correct, myth-bust | Pushes against the previous line |
| Doubt | disbelief, sarcasm, rhetorical "really?" | Signals the previous claim can't be trusted |
| Judge | praise, criticize, verdict | Puts a value on what came before |
| Reverse | twist, reveal, plot turn | Flips the meaning of what came before |
| Pivot | new topic, zoom out, zoom in | Changes subject on purpose |
| Answer | closes a question, delivers a promise | Pays off something set up earlier |
| Callback | repeats a phrase, returns to the hook | Ties back to an earlier line, not the one before |
| Start | (first line only) | No previous line |

### B. Function: what the line is doing in the script
| Tag | Sub-tags |
|---|---|
| Hook | question, bold claim, contrarian, result first, call-out ("if you..."), curiosity gap, number promise, story drop-in, pattern interrupt |
| Setup | context, definition, scene, credential |
| Claim | assertion, rule, prediction, generalization |
| Proof | number, example, personal story, case study, demo, authority or quote, analogy |
| Contrast | before/after, myth vs truth, old way vs new way, them vs us, expectation vs reality |
| Stakes | cost of not acting, gain, fear, urgency, scarcity |
| Teach | step, tip, framework name, warning |
| Viewer voice | voices an objection ("you might think"), empathy, permission ("it's ok to") |
| Payoff | reveal, conclusion, lesson |
| CTA | follow, comment, link, subscribe, soft CTA, loop back to start |

### C. Retention device (0 to 2 per line)
open loop, tease of what's coming, delayed reveal, unanswered question, list counter ("number 3"), pattern break (sudden change of tone or pace), specific number, named person or brand, direct "you", short punch line after a long one, cliffhanger before cut.

### D. Creator stance (what the creator is feeling or projecting)
confident, excited, curious, calm teacher, frustrated, sarcastic, skeptical, empathetic, urgent, amused, vulnerable, defiant.

### E. Viewer feeling (hypothesis, never stated as fact)
curious, surprised, validated, called out, doubtful, anxious or FOMO, hopeful, amused, impressed, confused, relieved, motivated, defensive.

### Not covered by a tag
Use `other` with a one-line note. Agents never invent new tags mid-run; `other` notes are collected and you decide whether they become tags.

## 3. What each script produces
- The line table: line, timestamp, A, B, C, D, E, intensity, the key words doing the work.
- Counts: lines; agree vs disagree vs doubt vs reverse; contradictions (Disagree + Doubt + Reverse + Contrast); distinct creator stances; distinct viewer feelings; number of emotion shifts (line where D or E changes).
- An "emotion curve": viewer feeling and intensity line by line.
- The hook: first 1 to 3 lines with B sub-tag and why it works.

## 4. Across all scripts
- Hook list (every short), grouped by hook sub-tag.
- Retention patterns: recurring sequences of A and B tags (for example Hook:contrarian → Doubt → Proof:number → Reverse → Payoff), with how often each appears and which creators use it.
- Words and phrases that recur at turns and loops ("but here's the thing", "most people", "the real reason").
- Short vs long form comparison.

## 5. Before the full run (suggested)
1. You lock sections 1 and 2.
2. Pilot: 3 shorts + 1 long form, each tagged by two agents separately. Where they disagree a lot, the tag is unclear and gets fixed.
3. Then the full run, 3 to 4 agents at a time, data to the repo, summary in Creator studio.
