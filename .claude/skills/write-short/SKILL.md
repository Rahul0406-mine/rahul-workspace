---
name: write-short
description: DRAFT. Write a short-form video script (40 to 60 seconds, YouTube Shorts, Reels, LinkedIn or X video) in Rahul's own voice, using the short-form rules from the creator analysis, then run the anti-ai and de-slop check pass. Use when Rahul asks for a short, a reel script or a 1-minute script. Never publishes.
---

# Write a short (draft)

Status: draft, Dec 20, 2026. Not yet tested by Rahul reading it out loud.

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

## GTM results rule (Rahul, Dec 20)
A script about GTM results only uses work done through the GTM pipeline (v2.1, `Work/gtm/`). The older company research (the 120 company docs) did not follow the pipeline and is never used as an example. If no pipeline work exists for the topic yet, stop and ask Rahul; never invent an example or borrow one from older work. A "let's say" hypothetical is allowed only to explain an idea, never presented as a result.

## Layers, in this order
1. **Voice (always first):** `.claude/skills/write-like-rahul/SKILL.md` and the files it loads (`Work/content-creation/taste/voice-profile.md`, `writing-rules.md`, `examples.md`). Voice wins over format.
2. **Format:** `Work/content-creation/taste/short-form.md`.
3. **Check pass:** `Work/content-creation/taste/check-pass.md` (anti-ai reader-mode audit, then de-slop).

## Steps
1. **Facts.** Get them from a real source: his work record, a repo file, his own message. No source, no script. Never invent results, clients or numbers. Say plainly what AI did and what he did.
2. **His lines first.** Search `Work/content-creation/taste/sources/` and his chat messages for what he already said on the topic. Build from those and trim (Dec 20 test: lines built from his sentences sounded like him; fresh lines sounded scripted).
3. **Pick the hook type** from short-form.md rule 2 (result first, story drop-in or contrarian), glued to his frame word.
4. **Write 12 to 16 lines, 110 to 160 words,** on the frame in short-form.md. Cleaned level, as for every video script (his Dec 20 answer). "Short" is the video format, not a different writing level.
5. **Writing checklist** in `writing-rules.md`.
6. **Check pass** in `check-pass.md`. Fix hits that are not on its clash list.
7. **Hand over as a table:** line, whose words it rests on (quote and source, or "Claude"), and any clash flag. Then the flags as questions for Rahul, at most three.

## Output
- The script as plain spoken lines.
- The line table.
- The anti-ai tally (before and after) and the de-slop scorecard verdict.
- Clash flags for Rahul to decide.

## Don't
- Don't publish, post or schedule.
- Don't use comment-keyword asks, superlative hooks or hype words unless Rahul adds them.
- Don't write one-word fragments, the short "It's not X. It's Y." line, profanity or em dashes.
- Don't bring in his personal life.
