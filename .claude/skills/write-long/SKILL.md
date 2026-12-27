---
name: write-long
description: DRAFT. Write a full long article or long video script (5 to 30 minutes, YouTube) in Rahul's own voice from an approved plan and his interview, section by section, with three openings to choose from; for a video also the beat card. Step 4 of the long pieces order. Use when Rahul asks for a long video, a YouTube script, a long article, an intro or a beat card, or after plan-long. Never publishes.
---

# Write a long piece (draft)

Status: draft, first version Dec 20, 2026, changed Dec 25 for full scripts and articles. Not yet tested by Rahul reading it out loud.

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

## Read first
`Work/content-creation/long-form/README.md`: folders, headers, IDs and what is always left out.

## Layers, in this order
1. **Voice (always first):** `.claude/skills/write-like-rahul/SKILL.md`. Skip its steps 1, 4 and 6: here his lines come only from the source sheet, and `review-long` runs the checks, so don't load `check-pass.md`. Read, one file at a time: `Work/content-creation/taste/voice-profile.md` (traits, word bank, words he doesn't use), `writing-rules.md`, `examples.md`, and `Work/content-creation/voice-and-audience.md`. Voice wins over format.
2. **Format:** video `Work/content-creation/taste/long-form.md`; article `Work/content-creation/taste/long-form-article.md`. Load only the one you need. The steps below replace the output part at the end of `long-form.md`.
3. **Writing guide,** for a video: how 56 GTM videos are written. Its counts say what creators do, not what works. Take how they build, never their words or its sample phrases; voice and format win over it.
   ```bash
   grep -v "^ *- In:\|^ *In:\|^- Pitch in:\|^- Next video in:" Work/content-creation/script-system/writing-study/writing-guide.md | sed -n '/^### Opening/,/^### Across/p; /^## Weak spots/,$p'
   ```

## In
`3-plan.md` with status `approved` and `2b-sources.md`. No approved plan: go back to `plan-long`. If Rahul asks only for an intro or a beat card, do that part and say which step is missing. File formats are in `template.md`.

## Steps
1. **Three openings** in `4a-openings.md`, each on a different real moment or fact from the plan's opening material: a video 45 to 60 seconds (130 to 180 words), an article up to 150 words, and never more than a fifth of the piece. Each keeps the title's promise and says early what the piece will settle. None gives away what the plan holds back. Say which one you'd take. He picks; note his words in the header.
2. **Section by section** in `4b-draft-1.md`, starting after the opening's moment without telling it again. For each: take his sentences (R) for that section and clean them, put the facts (F) between them, then write only the links that are missing. End on the turn the plan gives. What goes on screen stays in the plan and the card, not in the text.
3. **Source note** at the end of every paragraph: `<!-- R2, F1 -->`. A paragraph that only connects gets `<!-- link -->` and holds no claim, number or result. A thing without an ID doesn't go in, except something the piece names as missing: `<!-- missing: what -->`, taken from "Still missing" in the sheet. Something only he says, with no F behind it, is written as his memory or view ("as far as I saw"), not as a fact. A hope isn't a result: no "better", "more accurate" or "more replies" unless an F says so.
4. **His section** is the one the plan marks "Rahul writes". Leave its place as `[Rahul: what this section has to do, and the facts it needs]` with `<!-- slot: R3, F2 -->`. When he has given it, compare both ways of working with him.
5. **The ending is his.** Leave the same kind of place with what the ending has to do, and offer his own lines (R) that could close it. Write one only if he asks.
6. **Check:** `python3 -I Work/content-creation/long-form/scripts/check_piece.py FOLDER`. It also gives the middle sentence length beside that of his own lines in the sheet (about 21 words in his long recordings). Much lower than his lines means they were chopped; close to them is fine, so don't pad. Then show him the clean text and ask him to say out loud what feels wrong.
7. **Redraft at most twice** on his comments; fixes from `review-long` don't count. Save each as the next `4b-draft-N.md` and change only what he named; if you can't tell which part he means, or his words aren't in the draft, show the nearest line and ask. No answer: leave it and list it as open. If he adds something new, save his words in `2a-talk.md`, give them an ID in the sheet (no record: his memory), add the ID to the plan's section, then redraft. The plan needs a new yes only if the order, a section or a cut changes. If it's still wrong after two, the problem is in the plan or the material: go back there.
8. **Fill in his parts.** When he has given his section and the ending, put them in the next draft as he said them, cleaned like the rest. Save his words in `2a-talk.md` first and give them R IDs, in the sheet and in the plan's section, so the paragraph has a normal source note. Note in the plan and the openings that they were checked again. If they say something the draft already says, cut the draft's line, never his. If they miss something the plan asks of that part, tell him in one line and don't fill it in. If his section stays too thin, ask whether you add the planned facts under his lines or join it to the section beside it (joining changes the plan). If a line of his breaks one of his own rules, keep it and ask. This doesn't count as a redraft.
9. **Next is `review-long`.** He gives the final yes to the full text, with nothing missing. Then copy it to `final.md` with his words in the header. For a video, make the beat card from it in `6-card.md`: 6 to 8 beats, each with the point, what to show, one line of his to hit if he has one, and the turn into the next.

## Don't
- Don't publish, post or schedule.
- Don't open with a greeting, subscribe ask, credentials list or "in this video".
- Don't use hype reactions ("Boom", "insane"), jokes or profanity unless Rahul adds them.
- Don't write the short "It's not X. It's Y." line, one-word fragments or em dashes.
- Don't bring in his personal life.
- Don't add a side story or a joke that doesn't serve the section's point.
