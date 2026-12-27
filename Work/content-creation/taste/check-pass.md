# Check pass: anti-ai and de-slop on scripts in Rahul's voice

Status: draft v1, Dec 20, 2026. Both skills are Rahul's own, in `.claude/skills/anti-ai/` and `.claude/skills/de-slop/`. They are set to run only when named; his Dec 20 message names them for this work, so `write-short` and `write-long` run them on every script. This file says how, and where they clash with his voice. Where they clash, the check flags the line and Rahul decides. Neither tool rewrites his voice away.

## FIXED: Rahul's rules (only Rahul changes this section)

Quoted in his own words, typos kept. Claude never edits this section; only Rahul adds, removes or changes a line.

- "my copy writing with my voice (how i speak and when i write a script it should not feel like a script but like how naturally i speak)" (Dec 20, 2026, main chat)
- "first we will work on the taste for writing skills that actually sound like me, and then we will move forward to next part" (Dec 20, 2026, main chat)
- Sources of his voice: his Handy transcripts, the raw questionnaire doc, and "every prompt i gave you in this window also can be used for that cause they are transcripts of how i speak" (Dec 20, 2026, main chat)
- "this very huge note is the example of the voice cause i am dictating the whole thing, so you can observe the mistakes i do, the words and sentences i repeat all the time, the imperfect grammer but that is my real thoughts and my voice" (questionnaire, Part II answer 21, about Nov 6, 2026)
- "this document can be very unstructured and can be very raw ... that would actually serve as a stepping stone for you to understand the way I talk, the way I use the word, like my vocabulary, my habits of repeating the words, my habits of using particular set of words" (Handy, Nov 6, 2026)
- Rule for posts, as recorded in `voice-and-audience.md`: "keep the rhythm and the words, smooth the speech slips. Posts must sound interesting to read, with the same words." (Nov 11, 2026)
- "it should give a vibe where the reader thinks me as an equal expert, and share thoughts, questions" (questionnaire, Part II answer 8)
- "dont confuse expertise with experience i mean we have to share what we did rather than focusin on what i know" (questionnaire, Part II answer 6)
- "the review process should check if my own involvment is present or not, like my own thoughts are there ... it is not about right or wrong but whether it is mine" (questionnaire, Part II answer 41)
- "i only want to show people what they have to see while sharing my personal thoughts but they does not need to be my entire personal life" (questionnaire, Part III answer 1)
- Answers to the five voice questions (Dec 20, 2026, main chat), quoted as he wrote them:
  - Exact words or cleaned up: "i need a cleaned up version when we are writing a script"
  - How many "okay", "right?" and "actually" in a written script: "keep them low"
  - The short "It's not X. It's Y." line: "ban it"
  - How X posts look (lowercase and casual, but spelled right): "mix"
  - Strong words in public scripts: "only when i add them myself"
- "we will now write a new taste doc so that you can use that particular taste doc for writing long and short form content" (Dec 20, 2026, main chat)
- "i have in my vicky few skills like anti-ai, de-slop which would be helpful for us in avoiding some sentences that sound like ai, so include them also in this" (Dec 20, 2026, main chat)
- "no cause all those 120 compay docs didnt follow the new gtm pipeline we built, so first we have to work using the gtm pipeline only then we will write the script" (Dec 20, 2026, main chat, on using the company research as a script example)
- Every document Claude writes gets a fixed section like this one, which only Rahul changes. (Dec 19, 2026)

## Order

1. Write the script with `write-short` or `write-long`.
2. **anti-ai, reader mode, audit only.** Read `anti-ai/references/tells.md` and `anti-ai/references/wordbank.md`. Count every hit in the script: tier 1 words, tier 2 clusters, constructions, punctuation, structure, voice. Fix hits that are not on the clash list below. List clash-list hits for Rahul instead of fixing them.
3. **de-slop, as its SKILL.md says.** Scorecard only, it never edits. Fired checks for a script: AI writing tells, Factual accuracy, Consistency, Artifacts, Readability, Voice. Grade in bundles of three with subagents. Log the run in `Work/content-creation/de-slop-log.md`.
4. Fix what de-slop flags that is not on the clash list. Anything on the clash list goes to Rahul as a question.
5. Read the script out loud once more against `writing-rules.md`.

## Why reader mode, not detector mode

anti-ai's default is detector mode, which "fractures" text (visible self-corrections, run-ons, doubled punctuation) to fool AI detectors. That is the opposite of his settled rule for scripts: "i need a cleaned up version when we are writing a script" (Dec 20). A script is spoken on camera, so no detector scores it. Detector mode stays available for a text post if Rahul asks for it by name; it works best with his rough draft through the interleave protocol in anti-ai's SKILL.md.

## Where the checks clash with his voice

These are things the checks flag as AI that Rahul actually says. Flag them, never auto-fix them, and let him pick per script. Each has the evidence from `voice-profile.md`.

| Check flags | Source rule | But Rahul says it | Evidence |
|---|---|---|---|
| "when it comes to" | wordbank tier 1 stock phrase | 15 times in Handy, 1.1 per 1,000 words | "which is completely different when it comes to Windows, right?" (Handy, Nov 6) |
| Recap lines ("that is the whole idea") | tells.md: fractal summaries, one-point dilution | His trait 5, 33 "that is the..." in Handy | "That is the only idea, that is the only goal" (Handy, Nov 6) |
| Saying a point twice | tells.md: one-point dilution | His trait 15 | "my own thoughts, my own, like my own view" (Handy, Nov 6) |
| Rule of three | tells.md: rule of three | He lists in threes when walking a process | "the entire onboarding entire service delivery and the entire post service service delivery these three steps" (Handy, Dec 10) |
| Everyday pictures | tells.md: analogy reflex | His trait 11 | "shoot in the air and wish that it will land on the target" (Handy, Nov 6) |
| "The thing is" | wordbank: "here's the thing" | He says "the thing is", never "here's" | "the thing is I install colonate" (Handy, Nov 6) |
| "framework", "approach", "strategy", "impact" in clusters | wordbank tier 2 cluster rule | His work words | "I need the exact framework word to word and step to step" (Handy, Nov 24) |
| "Literally", "basically", "actually" | readability or tells, depending on grader | Spoken check-ins, already capped by his "keep them low" | trait 7 |
| Voice check graded against `de-slop/references/checks/voice.md` | de-slop Voice | That file is a July 2026 voice model (blunt-fact, self-aware, systems modes) built from an interview and his first LinkedIn draft. The taste folder is newer (Dec 20) and built from 26,000 words of his speech. They mostly agree. Where they differ, flag it. | `voice.md` vs `voice-profile.md` |

## Where the checks and his voice agree

Use these freely. They make a script both less AI and more him.
- Zero tier 1 words. He uses none of them already, except "when it comes to".
- No "It's not X. It's Y." couplet (wordbank and his Dec 20 "ban it").
- No false suspense ("here's the kicker"); he never says "here's".
- No em dashes (workspace rule and tells.md).
- Concrete names and numbers in the first three sentences (tells.md picture test and his rule 14).
- Let something be unresolved (tells.md "uniform positivity" and his honest limit line).
- Don't make every sentence short: tells.md says "Short punchy fragments are not a safe default", and his median sentence is about 21 words.

## Where they pull different ways and the skill decides

| Check says | His voice says | Skill rule |
|---|---|---|
| anti-ai reader mode: "at least one 6-word-or-shorter sentence", "a fragment where it punches" | He says short sentences ("Only that is important.", "Check it first.") but never one-word fragments | Short sentences of 3 to 6 words are fine. One-word fragments ("Again.") are not. |
| anti-ai: "honestly" as a human marker | Zero uses of "honestly" in his speech | Don't add it. Use "I think" (24 uses) instead. |
| tells.md: rhetorical Q&A is a tell | He asks the listener "right?" and ends with "do you have any questions" | A question at the viewer is allowed only if it is one he would really ask, at the end. No "The result? Devastating." style. |
