---
name: plan-long
description: Turn a topic and its source sheet into a one page plan for a long article or video, with the order of sections, the proof in each, how one leads to the next, and what gets cut. Tries two orders before it shows one. Step 3 of the long pieces order. Use after the interview, when Rahul asks to plan, outline or structure a long piece, or says "/plan-long". Writes no sentences of the piece.
---

# Plan a long piece

## FIXED (only Rahul changes this section)
None yet.

Read `Work/content-creation/long-form/README.md` first: folders, headers and rules are there.

## In
`1-topic.md` (approved) and `2b-sources.md`. Nothing else is evidence. If the sheet has no real moment, or a section has no proof, go back to `interview-me` with that one question. If he can't answer it, cut the section. If what's missing is what the title promises, naming it as missing isn't enough. Ask him before you show the plan: a new title, or his decision today, saved as his view with an R ID. A new title, promise and his words go in `1-topic.md`; note in 2a and 2b that they were checked again.

## Steps
1. **Boil it down.** The whole piece in one paragraph of at most 80 words. If that takes three tries and still wanders, the topic is two pieces: say so.
2. **Set both ends.** What the reader believes or can do at the start, and at the end. Pick one reader at one level and skip what they already know. Then list what they need to do it tomorrow: the exact instruction, the setting, how to choose, what to do when it goes wrong. Each is in a section, or named as missing.
3. **List the points** the sources can carry, one line each with their IDs. Cut every point that is interesting but doesn't move the reader from start to end. Cuts go on the cut list with the reason.
4. **Try two orders** that really differ, such as as it happened, problem to answer, or result first. In a good order each section makes the reader ask what the next one answers. Join sections with "but" or "so"; where only "and also" fits, the order is weak or the section is spare. A numbered list of equal items is the exception. For links that GTM videos use:
   ```bash
   grep -v "^ *- In:\|^ *In:\|^- Pitch in:\|^- Next video in:" Work/content-creation/script-system/writing-study/writing-guide.md | sed -n '/^### How one section/,/^## Phrases/p'
   ```
5. **Decide early and late.** Say near the start what the piece will settle and roughly where it lands. Hold back one real thing, mostly the reason or the catch; the result itself may come early. The limit of a number is never held back; it stands beside the number.
6. **Give the opening its moment.** List three moments it could use. The one he picks later is told only there, and section 1 picks up after it; the other two go back into a section. What came before the opening's moment gets one line in section 1, without its number again.
7. **Tell it in a minute.** Write the argument in five short lines from the plan alone, for the plan's last part. Where it doesn't follow, fix the plan.
8. **Choose his section.** While no other piece folder has a `final.md`, mark one middle section "Rahul writes". Not the last one, since the ending is already his, and not the one that gives what was held back.
9. **Save `3-plan.md`** with `template.md`. Show him the paragraph, the sections in one line each, what was cut and why this order won. Stop until he approves or changes it.

## Rules
- Three to six sections. The piece is as long as the points need; give a rough length and never pad to reach one.
- A section that explains something shows a real case first.
- One honest part: where it fails, or who shouldn't do this.
- If writing or review turns up a better order later, change the plan and get his yes again. A plan is there to be changed.
