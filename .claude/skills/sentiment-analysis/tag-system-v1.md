# Line-by-line script analysis: tag system (v1, Dec 20)

## FIXED (only Rahul changes this)
- Every short AND every long script is analyzed line by line. No sampling. (Rahul, Dec 20)
- For each line: what the line does compared with the line before (continuing, judging, agreeing, disagreeing, disbelief, etc.), what the creator is saying and feeling, and what the viewer might feel hearing it. (Rahul, Dec 20)
- Per script: count how many different emotions, statements, contradictions and agreements it has. (Rahul, Dec 20)
- Also produce: a list of every short-form hook, and the patterns that keep viewers watching to the end, naming the words and sentences doing the job. (Rahul, Dec 20)
- Tags and sub-tags are locked by Rahul before any analysis runs. (Rahul, Dec 20)
- Agents and subagents doing this work run on Opus 5.5. (Rahul, Dec 20)

## 1. What counts as a line
- One spoken sentence. A sentence with a turn inside it ("X, but Y") is split at the turn, because the turn is the thing we want to see.
- Auto captions often have no punctuation (all Greg Isenberg shorts, some long form). Split by meaning: where a new subject and verb start, or where a "so / but / and then / because" opens a new thought. Fillers ("um", "you know") stay inside the line; a line made only of filler is not a line.
- On-screen text that is not spoken gets its own line, marked `[text]` (only where the transcript has it).
- Long form keeps a timestamp on each line: the caption timestamp where the line starts.
- `[music]`, `[laughter]` and similar markers are dropped from the line text.

## 2. The five tags every line gets
Each line gets exactly one value in A, B, D and E, and zero to two in C. Plus an intensity of 1 (mild) to 3 (strong). Write each as `Tag:sub-tag` (for example `Proof:number`).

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
| Pivot | new topic, zoom out, zoom in, digression, to offer or sponsor, to CTA, back to main topic | Changes subject on purpose |
| Answer | closes a question, delivers a promise, answers own question | Pays off something set up earlier |
| Callback | repeats a phrase, returns to the hook, returns to an earlier point, recap, to another video | Ties back to an earlier line, not the one before |
| Start | (first line only) | No previous line |

### B. Function: what the line is doing in the script
| Tag | Sub-tags |
|---|---|
| Hook | question, bold claim, contrarian, result first, call-out ("if you..."), curiosity gap, number promise, story drop-in, pattern interrupt, outcome promise ("by the end of this video"), cold open (clip from later in the video) |
| Re-hook | tease ahead ("I'll show you in a moment"), best part coming, outcome promise, mid-video call-out ("if you're not X, skip") |
| Setup | context, definition, scene, credential, rhetorical question (asks, then answers it) |
| Problem | pain, mistake, obstacle, status quo |
| Claim | assertion, rule, prediction, generalization, hypothetical ("what if") |
| Proof | number, example, personal story, case study, demo, authority or quote, analogy |
| Contrast | before/after, myth vs truth, old way vs new way, them vs us, expectation vs reality, reframe ("it's not X, it's Y") |
| Solution | reveal, how it works, feature, benefit, price or free or access, sponsor read |
| Stakes | cost of not acting, gain, fear, urgency, scarcity |
| Teach | step, tip, framework name, warning |
| Viewer voice | voices an objection ("you might think"), empathy, permission ("it's ok to"), reads a viewer question |
| Aside | joke, tangent, self-talk or meta ("I already said that"), demo reaction ("boom", "that worked") |
| Connect | greeting or series intro, personal backstory, gratitude, care or values, sign-off |
| Payoff | reveal, conclusion, lesson |
| CTA | follow, comment, comment keyword ("comment X and I'll send it"), share, save, link, subscribe, watch next video, soft CTA, loop back to start |

### C. Retention device (0 to 2 per line)
open loop, tease of what's coming, delayed reveal, unanswered question, list counter ("number 3"), pattern break (sudden change of tone or pace), specific number, named person or brand, direct "you", short punch line after a long one, cliffhanger before cut, superlative ("100%", "number one", "20 times faster"), topper ("but that isn't even the best part"), rule of three or repetition, series marker ("day 17 of"), signature phrase or ritual ("get your coffee ready"), participation ("do this with me").

### D. Creator stance (what the creator is feeling or projecting)
confident, excited, curious, calm teacher, frustrated, sarcastic, skeptical, empathetic, urgent, amused, vulnerable, defiant, matter-of-fact, awed, humble, sincere.

### E. Viewer feeling (hypothesis, never stated as fact)
curious, surprised, validated, called out, doubtful, anxious or FOMO, hopeful, amused, impressed, confused, relieved, motivated, defensive, informed, wanting, moved.

### Not covered by a tag
Use `other` with a one-line note. Agents never invent new tags mid-run; `other` notes are collected and you decide whether they become tags.

### Decision rules (so two taggers land on the same tag)
- **Hook vs Re-hook:** Hook only in the first 3 lines of a short or the first 60 seconds of a long video. Any later line that pulls the viewer forward is Re-hook.
- **Claim vs Proof:** Claim states something. Proof backs up a claim already made (a number, a case, a demo). A number stated with no claim before it is Claim with the `specific number` device.
- **Setup vs Problem:** Setup gives neutral background. Problem names something that hurts, fails or costs the viewer or the creator.
- **Solution vs Teach:** Solution presents a product, tool or idea and what it does. Teach tells the viewer what to do themselves.
- **Continue vs Escalate:** Escalate only when the line is clearly stronger than the one before (bigger number, higher stakes, sharper word). Otherwise Continue.
- **Pivot vs Continue:** Pivot when the subject changes. A list moving to its next item is Continue:add unless the item is a new subject.
- **Stance default:** matter-of-fact when the creator is plainly narrating. **Feeling default:** informed when the line only passes on information. Pick something stronger only when the words show it.
- **Intensity:** 1 = plain narration; 2 = a clear emotional or rhetorical push; 3 = the strongest lines of the script (hooks, big reveals, sharp turns). Most lines are 1 or 2.
- **Short praise lines** ("That's so cool", "It's pretty cool"): Move `Judge:praise`, Function `Aside:demo reaction` when they add no information.
- **Sponsor disclosure** ("This video is sponsored by X"): Function `Solution:sponsor read`, Move `Pivot:to offer or sponsor` (or `Start:-` on line 1).
- **Two things in one line** (two CTAs, praise plus caveat): tag the one that comes last in the line, because that is what the viewer is left with; name the other in the note.
- **Demo dialogue** (the creator talking to a device or another person inside a demo): `Proof:demo`, with the speaker in the note.
- **A line repeated word for word:** `Continue:add` with the `rule of three or repetition` device.
- **Hook window:** "first 60 seconds" means the line starts before 01:00.
- **Aside vs Connect:** Aside is a throwaway that adds no information. Connect builds the relationship (greeting, backstory, thanks, care).

## 3. What each script produces
- The line table: line, timestamp, A, B, C, D, E, intensity, the key words doing the work.
- Counts: lines; agree vs disagree vs doubt vs reverse; contradictions (Disagree + Doubt + Reverse + Contrast); agreements (Agree); statements (Claim + Proof + Payoff); distinct creator stances; distinct viewer feelings; number of emotion shifts (line where D or E changes).
- An "emotion curve": viewer feeling and intensity line by line.
- The hook: first 1 to 3 lines with B sub-tag and why it works.

## 4. Across all scripts
- Hook list (every short), grouped by hook sub-tag.
- Retention patterns: recurring sequences of A and B tags (for example Hook:contrarian → Doubt → Proof:number → Reverse → Payoff), with how often each appears and which creators use it.
- Words and phrases that recur at turns and loops ("but here's the thing", "most people", "the real reason").
- Short vs long form comparison.

## 5. Changes from v0 to v1, with the line behind each
Cross-check read: 10 shorts (Greg Isenberg 0uwWzdWdaWg, bjdJ51vWMR0, sQtye43eyTs; Nate Herk AWKnQEPqkmk, hB5sq4QV6NA, zmVtWmWrfFY; Harry Long BmHPUJnQmi0, zVlFrK1WRL8; Nick Saraev DhFPY3lA3Xq, DhIsxr5hCrX) and 2 long videos (NetworkChuck 9_FzA-J9S2E, Jordan Pulmano 7LLNao54H9Y), line by line.

| Change | Line that fit no v0 tag | Why |
|---|---|---|
| Function **Problem** (pain, mistake, obstacle, status quo) | "The first thing that I gave it was my biggest headache as we've grown, which is that our content now goes through multiple layers of review" (Nate, AWKnQEPqkmk) | Not Setup (it hurts), not Stakes (no future cost). Problem-then-solution is the spine of most Nate and Nick shorts. |
| Function **Solution** (reveal, how it works, feature, benefit, price/free/access, sponsor read) | "As soon as there's a new draft in our shared drive, the agent automatically routes it to the appropriate stakeholder." (AWKnQEPqkmk); "So you can run dozens of agents at once, and your PC won't even slow down." (Nick, DhIsxr5hCrX); "And that's exactly where Vanta comes in." (zmVtWmWrfFY); "all new users get seven full days of free usage" (DhFPY3lA3Xq) | Describes what a product does. Not Teach (the viewer isn't told to do it) and not Proof. Most product shorts would otherwise collapse into Claim. |
| Function **Re-hook** | "But, this is my favorite thing right here." / "I'll show you that here in a moment." / "If you're not a network engineer, move on." (NetworkChuck) | v0 Hook is opening-only; long form needs a tag for mid-video pulls. |
| Function **Aside** (joke, tangent, self-talk/meta, demo reaction) | "It's like I'm doing a Bluey episode." / "Is that a word? I don't know." / "That totally worked." (NetworkChuck) | Adds no information and makes no claim; frequent in long form. |
| Function **Connect** (greeting/series intro, backstory, gratitude, care/values, sign-off) | "Hey guys, welcome back to the LinkedIn Growth Advent Calendar" (Harry, BmHPUJnQmi0); "my dad's from Tuscaloosa" (Jordan); "I want you to know that I care for you" / "I'm going to pray for you." (NetworkChuck); "Thanks for watching. Catch me tomorrow on day 19" (Harry) | Relationship-building lines; v0 forced them into Setup or CTA. |
| Hook + **outcome promise**, **cold open** | "you will be a Herder expert by the end of this video" (NetworkChuck); Jordan opens on "The only way you are ever going to post for someone is if you first post for no one", a line from minute 4 | Two common long-form openings with no v0 sub-tag. |
| Setup + **rhetorical question** | "What do I mean by this?" (Greg, bjdJ51vWMR0); "How many of you right now are drowning in extra time?" (NetworkChuck) | Creator asks and answers; not a Hook and not Viewer voice. |
| Viewer voice + **reads a viewer question** | "What camera do you use in the truck and in stores?" (Jordan Q&A) | Q&A format. |
| Claim + **hypothetical** | "what if AI is able to make 150 years of progress on AI, and nobody even knows how it works?" (Nate, hB5sq4QV6NA) | Not a prediction; a what-if that leaves the viewer thinking. |
| Contrast + **reframe** | "It's not a video generator. It's a director." (DhFPY3lA3Xq) | Not myth vs truth; renames the thing. |
| CTA + **comment keyword**, **share**, **save**, **watch next video** | "just comment Agents and I'll send you the link" (AWKnQEPqkmk); "send this to someone who keeps hearing the word singularity" (hB5sq4QV6NA); "I kind of touched on this on the video where I did the uncut video" (Jordan) | Comment-keyword is the main CTA in Nate and Nick shorts; share had no sub-tag. |
| Move: Pivot + **digression, to offer/sponsor, to CTA, back to main topic**; Callback + **recap, to another video**; Answer + **answers own question** | "Now back to Hurder." (NetworkChuck); "So your main takeaway here is to spend time on your hook." (Harry, zVlFrK1WRL8) | Common turns with no v0 sub-tag. |
| Retention: **superlative, topper, rule of three/repetition, series marker, signature phrase/ritual, participation** | "100% indistinguishable from reality", "But the realism isn't even the impressive part" (DhFPY3lA3Xq); "20 times faster than CloudCode" (DhIsxr5hCrX); "day 17 of the linkedin growth advent calendar" (zVlFrK1WRL8); "Get your coffee ready." / "Do this with me." (NetworkChuck); "different times of the day different kinds of customers" (bjdJ51vWMR0) | Devices seen repeatedly that v0's list missed. |
| Stance: **matter-of-fact, awed, humble, sincere** | "It's basically a directory for agent use cases." (Greg, sQtye43eyTs); "Nobody filmed any of this, which is insane." (DhFPY3lA3Xq); "which is not a lot, but we'll talk about taking lots of shots" (sQtye43eyTs); the prayer close (NetworkChuck) | Most narration lines had no honest v0 stance; "calm teacher" overstated them. |
| Feeling: **informed, wanting, moved** | Plain information lines (most of every script); "comment fast below and I'll send it to you" (DhIsxr5hCrX); "Reveal to them that they're valuable and amazing" (NetworkChuck) | Without "informed", taggers invent feelings for neutral lines; "wanting" is the target feeling of every product short. |
| Section 1: unpunctuated captions and markers | Every Greg Isenberg short (no punctuation) | Line splitting needed a rule. |
| Decision rules added | n/a | To keep two taggers consistent; tested in the pilot. |
| Counts: statements and agreements defined | n/a | The FIXED section asks for counts of statements and agreements; v0 did not define them. |

Pilot results and any tightening are recorded in section 6.

## 6. Pilot (Dec 20)
Two Opus 5.5 agents tagged the same 190 lines separately: 3 shorts (Greg Isenberg sQtye43eyTs, Nate Herk hB5sq4QV6NA, Nick Saraev DhFPY3lA3Xq) and 1 long video (Andres Vidoza AR3DJ_EniCk, 140 lines). Neither needed `other`.

| Tag | Same main tag | Same tag and sub-tag | Most common split |
|---|---|---|---|
| Move | 87% | 82% | Continue vs Pivot (6 lines) |
| Function | 88% | 83% | Claim vs Proof (4), Proof vs Aside (2), Setup vs Connect (2) |
| Creator stance | 86% | 86% | matter-of-fact vs confident (7) |
| Viewer feeling | 85% | 85% | impressed vs informed (8), curious vs informed (4), informed vs wanting (4) |
| Intensity | 93% | 93% | 1 vs 2 (12) |
| Retention devices | 81% average overlap | | |

No tag was split on more than a third of lines, so no tag was redefined. Tightened from the taggers' flagged lines (added to the Decision rules): short praise lines, sponsor disclosure, two things in one line, demo dialogue, repeated lines, the hook window edge, and the Callback sub-tag "returns to an earlier point" (from "going back to the display", AR3DJ_EniCk). Line splitting now also splits at ", although" and ", though" (two pilot lines held such a turn).

v1 is locked for the full run.
