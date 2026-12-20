# Taste

Rahul's taste, starting with how he talks, so that scripts and copy written for him sound like him speaking, not like a script. Video presentation (motion vs static graphics, talking head layouts) comes later in this same folder.

Status: draft v1, Dec 20, 2026. Rahul has answered the five voice questions and supplied the anti-ai/de-slop and GTM-pipeline requirements recorded below. The taste rules and example scripts have not yet been reviewed or approved as a whole, and no script has been read aloud by Rahul.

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

## Files

| File | What it holds |
|---|---|
| `voice-profile.md` | How he talks: two registers, top 10 traits with quoted lines and sources, his word bank, words he never uses, his taste references, and how he differs from the creators we analysed |
| `writing-rules.md` | Do and don't rules for scripts, each tied to evidence, the three levels (raw, cleaned, tight), what to borrow from other creators, a checklist, and open questions |
| `examples.md` | 5 before and after rewrites: a generic creator line vs the same idea in his voice |
| `tests/2026-12-20-script-test.md` | Two test scripts (a short and a long-form intro) checked line by line against his real speech, with what still sounds scripted |
| `short-form.md` | Format rules for shorts from the creator analysis, each with its source, and the clashes with his voice flagged for him |
| `long-form.md` | Format rules for long videos, the same way, plus the script and beat card output |
| `check-pass.md` | How anti-ai (reader-mode audit) and de-slop run on every script, and where they clash with his voice |
| `tests/2026-12-20-skill-test.md` | One script from each skill with the full check pass, and what still reads as AI |
| `sources/` | His raw voice samples: Handy transcripts and the questionnaire (pushed from vicky, commit 60d50743) |

Skills (drafts), in layers:
1. `.claude/skills/write-like-rahul/`: the shared voice. Both script skills load it first.
2. `.claude/skills/write-short/`: shorts, adds `short-form.md`.
3. `.claude/skills/write-long/`: long videos, adds `long-form.md`.
Scripts from `write-short` and `write-long` end with the check pass in `check-pass.md`; posts follow `draft-post` and skip it unless Rahul asks.

## How it fits the other content files

- `../voice-and-audience.md` (Nov 11) is the earlier version, from 22 Handy notes. Its "Who I write for", takeaway and topics sections are Rahul's and still stand. This folder goes deeper on how he sounds.
- `draft-post` (skill) still owns LinkedIn and X posts built from his rough draft. This folder tells it what his voice is.
- Other creators' analysis lives on branch `content/emotion-analysis-2026-12-20` and in Creator studio. It is used here only as contrast.

## Adding a source

Put new transcripts in `sources/` (one folder per kind), note the count here, and rerun the counts in `voice-profile.md`. Use only his own words; never Claude's replies.
