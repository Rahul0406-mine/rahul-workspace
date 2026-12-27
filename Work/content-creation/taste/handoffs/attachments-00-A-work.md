# Attachment A to taste handoff-00: the work under review

Verbatim copies of the files named below, made by script on 2026-12-20. Each file starts with a line `===== FILE: <path> (<branch or commit>) =====`. Nothing inside a file was changed unless a note says so.

===== FILE: Work/content-creation/taste/README.md (branch audit/handoffs-2026-12-20) =====

# Taste

Rahul's taste, starting with how he talks, so that scripts and copy written for him sound like him speaking, not like a script. Video presentation (motion vs static graphics, talking head layouts) comes later in this same folder.

Status: draft v1, Dec 20, 2026. Nothing here has been reviewed by Rahul yet.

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
All three end with the check pass in `check-pass.md`.

## How it fits the other content files

- `../voice-and-audience.md` (Nov 11) is the earlier version, from 22 Handy notes. Its "Who I write for", takeaway and topics sections are Rahul's and still stand. This folder goes deeper on how he sounds.
- `draft-post` (skill) still owns LinkedIn and X posts built from his rough draft. This folder tells it what his voice is.
- Other creators' analysis lives on branch `content/emotion-analysis-2026-12-20` and in Creator studio. It is used here only as contrast.

## Adding a source

Put new transcripts in `sources/` (one folder per kind), note the count here, and rerun the counts in `voice-profile.md`. Use only his own words; never Claude's replies.


===== FILE: Work/content-creation/taste/voice-profile.md (branch audit/handoffs-2026-12-20) =====

# Voice profile: how Rahul actually talks

Status: draft v1, Dec 20, 2026. Written by Claude from Rahul's own words only. Every trait below has quoted lines and where they came from. Read `writing-rules.md` for how to use this when writing a script.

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

## Sources

| Source | What it is | Size used |
|---|---|---|
| `sources/handy/handy-transcripts.md` | Handy speech-to-text, Nov 5 to Dec 19, 2026 | 65 entries (62 with text), 13,958 words |
| `sources/questionnaire/questionnaire-answers.md` | Raw questionnaire: Part I dictated, Parts II and III typed | about 6,500 words |
| Duet main chat | His messages only (author "user"), Dec 15 to Dec 20, 2026 | 135 messages, 11,298 words: 19 long dictated, 116 typed |
| Past session search | His messages in other sessions | 3 extra messages; the rest repeated the main chat |

Some long chat messages are the same dictations as Handy entries 52 to 66 (Dec 19), so counts below come from Handy alone unless marked. Handy punctuates on its own, so sentence lengths are rough.

Left out on purpose: one Handy entry about someone else's exam plans, personal details in the questionnaire beyond his content boundary, and the interior design chat (outside this work).

## Two registers

He has two ways of writing to me, and they are very different.

| | Spoken (Handy, dictated chat) | Typed (chat, questionnaire Parts II and III) |
|---|---|---|
| Length | Long. One Handy entry runs about 1,900 words with almost no full stops | Median 18 words per message |
| Case and spelling | Transcriber's | All lowercase, no apostrophes ("dont", "lets", "didnt"), fast typos ("questiosn", "thigns", "adn") |
| Starters | "So the next thing...", "So basically...", "Actually, before we start this thing..." | "so what...", "next is...", "now...", "and also...", "by the way..." |
| "actually" per 1,000 words | 14.5 | 3.6 |
| "okay" per 1,000 words | 10.7 | 2.1 ("ok" 1.5) |
| "also" per 1,000 words | 3.9 | 12.6 |
| "now" per 1,000 words | 3.4 | 9.9 |

Scripts for video come from the spoken register. Short X replies may sit closer to the typed one.

## Top 10 traits

### 1. He frames before he gets to the point
He opens by placing the listener in the conversation, then says the thing.
- "So the next thing that we will be doing is keep a hold on this floating window idea and let's focus on the setup of Colonate" (Handy, Nov 6)
- "Actually, before we start this thing, I'm just curious." (Handy, Nov 13)
- "So what happens is that I just want all these apps to work kind of like a single system, okay" (Handy, Nov 6, across two entries)
- "So basically, what is that we have planned?" (chat, Dec 18)

Most common three-word openers across Handy and dictated chat: "so the next" (4), "so can you" (2), "now i actually" (2). In typed chat: "so what" (7), "and also" (4), "next is" (3).

### 2. "Let's say", then a concrete case walked step by step
33 times in Handy (2.4 per 1,000 words). He almost never leaves an idea abstract.
- "Let's say I name a project as job hunt and it's only it is a project because I named it. No, that is not the case." (Handy, Nov 6)
- "let's say I went to an interview and he asks my expertise ... If let's say I am competing with another guy like a second guy, and both of us have the same knowledge" (Handy, Nov 6)
- "Okay, let's say he has the manpower, he has employees and he has a co-founder and he and the other employee is not as work efficient as the founder is" (Handy, Dec 10)

### 3. He defines things by what they are not
"It's not like..." or "it's not about..." shows up about 14 times across all sources (some dictations appear twice), plus "don't confuse", "that is not what I mean".
- "It's not like we will just shoot in the air and wish that it will land on the target." (Handy, Nov 6)
- "by job I don't mean the job like the company job that's not what I mean" (Handy, Nov 27)
- "the lead magnets should never be some kind of readiness scores, some randow information they can find online, but some kind of solution they can implement right after they complete reading" (chat, Dec 18)

His version is longer and plainer than the punchy "It's not X. It's Y." line that AI writing overuses. The "not" part is a real thing someone did or might do.

### 4. He defines his own words out loud
"By X, I mean Y" appears about 7 times across all sources, and he stops to define a term whenever it could be misread.
- "By tools, I mean free plans. Okay, if there is free tool, fine." (Handy, Nov 6)
- "in this context alpha means the most influential company in that particular space or in that particular industry" (Handy, Dec 19)
- "by the term no time limit, it does not mean we will do forever" (Handy, Nov 6)

### 5. He lands a section with a recap line
"That is the..." appears 33 times in Handy: "that is the whole idea", "that is the only thing", "that is the end goal".
- "That is the only idea, that is the only goal, and everything else comes to the script" (Handy, Nov 6)
- "that is the whole thing behind the first complete phase on researching and analyzing" (chat, Dec 19)
- "that is the end goal and now do you have any questions" (Handy, Nov 27)

### 6. He chains steps with "and then" and reasons with "so that means"
"and then" 131 times in Handy (9.4 per 1,000 words), "so that" 43, "so that means" 25 across sources. He narrates a process as a chain, A then B then C.
- "you have to start from A you have to get that job done and then B and you have to get that job done and then you have to go to C" (Handy, Nov 27)
- "So that means we can have more number of projects, okay?" (Handy, Nov 6)

### 7. He checks in with the listener
"right?" ends a point 14 times in Handy; "okay" 150 times (10.7 per 1,000 words), mostly as a full stop that says "got that?".
- "which is completely different when it comes to Windows, right?" (Handy, Nov 6)
- "Okay, point that, sorry, note that point, and the next thing is" (Handy, Nov 6)
- "you remember that, right?" (Handy, Nov 6)

### 8. He fixes his sentence while saying it
"I mean" 66 times in Handy (4.7 per 1,000 words), often as "I mean, like". He restarts instead of finishing a sentence that came out wrong.
- "Okay, I mean, like, don't okay, let me go back." (questionnaire, Part I answer 30)
- "the whole we will actually create a I mean I don't know how to say it" (chat, Dec 19)
- "I mean, mimic is not, I mean, not in a like we would not portray ourselves as portray the 20 as clay." (Handy, Nov 6)

This is the habit to smooth in scripts, but the "I mean" that sharpens a point (not the false start) can stay.

### 9. "We" for the work, and an open door at the end
"we will" 65 times in Handy. He talks as a team (him and the AI), and about 25 of his messages (Handy and chat) end by asking for questions or suggestions.
- "I don't want mistakes from your side I don't want mistakes from my side so let's both correct each other and then go towards the end goal" (Handy, Nov 27)
- "now do you have any questions or suggestions that we can actually take this idea forward? And I'm just open to more ideas" (chat, Dec 18)
- "it's your mistake and then my mistake for not actually reading the document. So it's a give and take problem" (Handy, Nov 24)

### 10. Conviction, plus plain admissions when he is stuck
High stakes words ("very" 93 times in Handy, "completely", "no matter what", "100%", "huge blunder", "most important") sit next to honest "I'm not able to figure this out".
- "always aim for the most difficult thing that we can solve for that company" (Handy, Nov 13)
- "that is a huge blunder from both of like from both of our sides" (Handy, Nov 24)
- "I'm just not able to figure out in my head properly" (Handy, Dec 10)
- "I have knowledge but I'm just not sure how to like map out things" (Handy, Dec 19)

## More traits

### 11. Everyday pictures, not business metaphors
- "shoot in the air and wish that it will land on the target" (Handy, Nov 6)
- "the tool selection must like a spoon feeding to a child" (questionnaire, Part III answer 18)
- "do you see that I am moving towards a northern star ... I have a direction and I also have fuel and I also have an end goal" (Handy, Dec 10)
- "the next biggest problem or next biggest mountain that I need to figure out" (Handy, Dec 10)

### 12. Outcome first
- "Don't name a project based on its like just like identity ... each project should be focusing on the outcome." (Handy, Nov 6)
- "a successful post is one that brings in an oppurtunity like a job offer or a conversation" (questionnaire, Part II answer 47)

### 13. Indian English markers (no Hindi or Telugu words found)
- "what all": "what all particular jobs or what all particular chain of jobs" (Handy, Nov 27), 8 uses
- "doubt" for a question: "I just have another small doubt or question" (Handy, Dec 10)
- "prior": "as I answered in the prior questions" (questionnaire, Part I answer 5), 8 uses
- "the thing is", "kind of", "cause" for because (typed)
- Present continuous: "I am also having the free plan from the other providers", "We are having a free plan for clay" (Handy, Nov 6)
- "Only" at the end for emphasis: "Only that is important." (chat, Dec 19)

Keep "what all", "the thing is" and "kind of" in scripts; they are his. Fix "I am having" style grammar quietly, as his Nov 11 rule says.

### 14. Blunt when annoyed (private chat only so far)
- "Don't give me that shit. I only need this depth of analysis" (chat, Dec 19)
- "because of your dumbness that outbound and GTM are not different things" (questionnaire, Part I answer 7)

5 such words across all sources, all aimed at an AI that got something wrong. None in anything meant for the public. Whether any of this goes into scripts is his call.

### 15. Repeats a point to hammer it
- "my own thoughts, my own, like my own view and something that I built on my own" (Handy, Nov 6)
- "That is the only idea, that is the only goal" (Handy, Nov 6)
- "it would be very helpful" type closers repeat across entries ("very helpful" is one of his most common phrases)

## His word bank

Words and phrases he uses all the time (counts from Handy where given):
- Frames: "so the next thing", "so basically" (21), "the thing is", "let's say" (33), "by X I mean", "so that means", "and then" (131), "that is the whole idea", "that is the only thing", "end goal", "big picture", "foundation"
- Work words: outcome, pipeline, predictable (15), process, layer, foundation, source of truth, proof of work, gap, alpha, ICP, pains and gains, lead magnet, jobs to be done, free plan
- Intensity: "very" (93), "completely" (22), "no matter what", "100%", "extremely important", "most important", "huge"
- Check-ins: "okay" (150), "right?" (14), "you got it" (typed)

## Words he does not use

Searched across every source (about 26,000 words). Zero uses: delve, utilize, harness, foster, navigate, unlock, elevate, empower, streamline, showcase, underscore, landscape, realm, paradigm, synergy, game-changing, groundbreaking, seamless, robust, pivotal, crucial, cutting-edge, transformative, "here's", "let's dive in", moreover, furthermore, "in conclusion", secret, hack, 10x, insane, crazy, honestly, "trust me", "the truth is", "most people", "imagine", cool, awesome, amazing, love.

One use each, in a literal sense: "leverage" (the same functions), "ecosystem" (his apps), "journey" ("document this journey").

He also almost never sounds excited in words. Hype words are near zero; his energy comes from stakes ("this is really important", "the most difficult thing").

## Taste references he named

- "andres vidoza is like the best guy i really like to binge watch, i mean his quality of videos and also the way he talks like it is not scripted and will be very natural" (chat, Dec 19)
- "network chuck also the same, i like to watch him because of his energy and how he is excited and make me excited on how next thing unfolds" (chat, Dec 19)

Andres Vidoza's tagged scripts show the same kind of spoken markers Rahul has: "Listen, I've always thought...", "We all have our phones, right?", "when you think about it", "So you kind of know that..." (`emotion-analysis/scripts/long-form/andres-vidoza-AR3DJ_EniCk.md`, branch content/emotion-analysis-2026-12-20). So "right?" and "kind of" are not things to scrub; a creator he likes keeps them.

## Where he differs from the creators we analysed

From `emotion-analysis/short-vs-long.md` and `references/playbook.md` (branch content/emotion-analysis-2026-12-20). These are other people; use them as contrast, never as his voice.

| | The analysed creators | Rahul |
|---|---|---|
| First line | Carries the whole promise, no warm-up ("You can now run your entire business from one app.") | Warms up with a frame ("So the next thing...") before the point |
| Who the line is about | "You" in 25% of short-form lines | "We" and "I"; "you" mostly means me, the AI |
| Stance | "Confident" on 28% of short lines | Conviction about the method, open doubt about his own understanding |
| Numbers | A specific number in 14% of short lines | Numbers when he talks about his own plans ("2 to 10 GTM engineers", "238 tasks") but less often. Speech evidence only: GTM results in scripts come only from pipeline work (writing-rules rule 14) |
| Turn words | "Here's what you need to do instead", "But that isn't even the impressive part" | "And the next thing is", "and another thing to address is", "so that means" |
| Ending | Comment a keyword (13 of 36 shorts) | "Do you have any questions or suggestions?" |
| Hype | Superlatives in 3% of short lines | Near zero |


===== FILE: Work/content-creation/taste/writing-rules.md (branch audit/handoffs-2026-12-20) =====

# Writing rules: scripts that sound like Rahul talking

Status: draft v1, Dec 20, 2026. Each rule points to the evidence in `voice-profile.md` (trait numbers) or a source line. Rules are defaults to test against his real speech, not facts. When a rule and his FIXED section disagree, the FIXED section wins.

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

## The one test

Read the line out loud in Rahul's voice. Could he have said it in a Handy note to Claude? If it sounds like a YouTube creator, a LinkedIn post or a press release, rewrite it. If it sounds like his raw dictation with all the restarts, clean it.

Three levels, pick one per piece:

| Level | Use for | What changes from his raw speech |
|---|---|---|
| Raw | His own rough draft quoted inside a post (the `draft-post` rule) | Nothing. Every word kept. Never used for scripts. |
| Cleaned (always for scripts) | Video scripts, long LinkedIn posts | Restarts, false starts and grammar slips go. His words, phrases and rhythm stay. Settled Dec 20, see below. |
| Tight | Shorts under 60 seconds | Cleaned, then one idea per section and fewer check-ins. Still his words. |

X posts (settled Dec 20, "mix"): his typed look, lowercase and casual, but spelled right with apostrophes. Example: "every new ai I gave my pipeline to found new mistakes. so I built a handoff doc."

## Do

1. **Open with his frame words, then the point in the same breath.** "So the thing is...", "So what happened is...", "So basically...". The point must land inside the first sentence or the second, because the analysed shorts show the first line carries the promise (playbook, section 1). His frame plus their speed: "So what happened is, every new AI I gave my pipeline to found new mistakes." Evidence: trait 1.

2. **Follow every abstract claim with "let's say" and a real case.** Walk it step by step with "and then". If there is no real case, the claim is not ready. Evidence: traits 2 and 6.

3. **Define by negation his long way, never the short couplet.** "It's not like we just shoot in the air and hope it lands. We..." The "not" half names a real thing people do. The short "It's not X. It's Y." line is banned (Rahul, Dec 20: "ban it"). Evidence: trait 3.

4. **Define any word a viewer could misread, out loud.** "By alpha, I mean the biggest player in the space, like Clay in GTM tools." Evidence: trait 4.

5. **Land each section with one recap line.** "That's the whole idea." "That's the only thing that matters here." "That's the end goal." One per section, not every paragraph. Evidence: trait 5.

6. **Keep check-ins low** (Rahul, Dec 20: "keep them low"). His raw rate: "actually" 14.5, "okay" 10.7, "right?" about 1 per 1,000 words. In a script: at most one "right?", "okay" or "actually" per 100 spoken words, and "actually" only where it means "in fact". Andres Vidoza, whose not-scripted feel he likes, keeps "right?" and "kind of" too. Evidence: trait 7, taste references.

7. **Sentence length: mixed, mostly medium.** Median spoken sentence in Handy is about 21 words. Aim for 8 to 25, with an occasional long chain joined by "and then" or "so that means". Never chop into three-word fragments: the blind copy tests scored chopped "plain voice" 60 against 83 (`references/copywriting-learnings.md`). Evidence: trait 6.

8. **"I" for what he decided, did or got wrong; say when AI did the doing.** In private he says "we" (him and Claude). On camera "we" is unclear, so use "I" and name the AI: "I had Claude do the research, and then I...". This is his own framing: "I may not be the executor, but I can understand, I can strategize around my understanding ... AI will be the executor" (Handy, Nov 6). Evidence: trait 9, `.claude/docs/content-creation.md` honesty rules.

9. **Admit the gap in his plain words.** One honest line per script: "I'm still not sure this is the right way", "I don't know yet if this works for every company". It matches the creators' "one honest limit" habit (playbook, section 5) and his own speech. Evidence: trait 10.

10. **Use his stakes words, not hype words.** "very", "completely", "the most important thing", "no matter what", "huge mistake". Not "insane", "game-changing", "crazy". Evidence: trait 10, words he does not use.

11. **Use his everyday pictures.** Shooting in the air, spoon feeding, a north star with direction and fuel, the next mountain. Invent new ones only in the same plain style. Evidence: trait 11.

12. **Talk to an equal.** He wants "a vibe where the reader thinks me as an equal expert" (FIXED). Share what he did and ask what they would do; do not teach down or say "you need to". Evidence: FIXED, trait 9.

13. **End with a real question or the next step, his way.** His natural close is an open door: "If you have done this differently, I would really like to know." A comment-keyword ask is not his. Evidence: trait 9.

14. **GTM results only from GTM pipeline work, numbers exact.** A claim or number about GTM results must come from work done through the GTM pipeline (v2.1). The older company research did not follow the pipeline and is never used as an example (Rahul, Dec 20). If no pipeline work exists for the topic yet, stop and ask; never invent or borrow an example. Never round up. Evidence: CLAUDE.md "never even out counts", honesty rules.

15. **Keep his Indian English words.** "What all", "the thing is", "kind of" stay. Grammar slips like "I am having the plan" get fixed. Evidence: trait 13.

## Don't

1. **Don't copy the slips.** Restarts ("I mean, like, don't okay, let me go back"), a 500-word sentence, repeated "the the", "have gave". Fixed quietly (Nov 11 rule, `about-rahul.md`).
2. **Don't use the creator hook formulas as written.** "You can now...", "This new repo just killed...", "Here's what you need to do instead". Their job (promise in the first line) stays; their words go. He has said "here's" zero times.
3. **Don't use the words on the "does not use" list** in `voice-profile.md`. Also no "let's dive in", "in today's world", "the truth is", "most people".
4. **Don't fake excitement.** Hype words are near zero in his speech. Energy comes from stakes and from what happens next, which is what he likes in NetworkChuck ("how next thing unfolds").
5. **Don't use profanity or "dumbness"-type lines.** Only when he adds them himself (Rahul, Dec 20: "only when i add them myself"). Plain blunt lines like "that is less than a beginner thing" are fine.
6. **Don't bring in his personal life.** Professional only (FIXED).
7. **Don't write a sentence and present it as his.** Mark Claude's sentences the way `draft-post` does when a script mixes his raw lines with Claude's.
8. **No em dashes** (workspace rule).

## Borrow from the creators (structure only)

These come from other people's scripts. Take the structure, write it in his words.

| Borrow | From | In his words |
|---|---|---|
| Promise in the first line or two | Shorts playbook, section 1 | "So the thing is, [the point]." |
| Open inside a moment, then the stakes | Long-form learnings: moment openings scored 84 against 63 for a list of rules | "So what happened is..." is already his way of starting a story |
| Payoff early, steps in order | Short-form learnings: reordered scripts lost | "First... and then... and then..." |
| One honest limit | Playbook, section 5 | "I'm still not sure..." |
| A number pair | Playbook, section 3 | His own counts, before and after |
| Re-hook in long form every couple of minutes | Retention patterns, video checklist | "And the next thing is, this is where it got interesting for me" |

## Checklist before a script goes to Rahul

- [ ] First or second sentence says the point.
- [ ] Every claim has a "let's say" case or a real example.
- [ ] One recap line per section, no more.
- [ ] At most one check-in ("right?", "okay?") per 100 words.
- [ ] No word from the "does not use" list.
- [ ] One honest limit.
- [ ] Every number is from his work and exact.
- [ ] Says plainly what AI did and what he did.
- [ ] Read out loud: nothing he would trip on.
- [ ] Claude's sentences are marked if the script mixes in his raw lines.

## Settled with Rahul (Dec 20, 2026)

| Question | His answer | What it means |
|---|---|---|
| His exact words or cleaned up | "i need a cleaned up version when we are writing a script" | Scripts are always at the Cleaned level. Raw stays only for his own rough draft quoted in a post. |
| Fillers ("okay", "right?", "actually") | "keep them low" | At most one per 100 spoken words. |
| Short "It's not X. It's Y." line | "ban it" | Never. His longer "It's not like..." form stays. |
| X posts | "mix" | Lowercase and casual, spelled right. |
| Strong words | "only when i add them myself" | Claude never adds them. |

AI checks: every script also goes through anti-ai and de-slop (his Dec 20 ask). How, and where they clash with his voice: `check-pass.md`.


===== FILE: Work/content-creation/taste/examples.md (branch audit/handoffs-2026-12-20) =====

# Before and after: generic creator line vs Rahul's voice

Status: draft v1, Dec 20, 2026. "Before" is the kind of line the analysed creators or AI writers produce. "After" is the same idea at the Cleaned level from `writing-rules.md`, built from his own phrasing. Under each, the source lines it rests on. These are examples for tuning, not finished posts, and nothing here has been checked by Rahul yet.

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

## 1. Lead magnets

**Before:** "Stop sending readiness scores. Here's the lead magnet framework that actually converts in 2027."

**After:** "So the thing is, when I asked AI for a lead magnet, the first idea was a readiness score. And that is not a lead magnet. A lead magnet should never be some score or some random information they can find online. It should be a solution they can actually use right after they finish reading it, and the only thing left for them is to apply it. That's the whole idea."

**Rests on:** "its not score ... the lead magnets should never be some kind of readiness scores, some randow information they can find online, but some kind of solution they can implement right after they complete reading the lead magnet ... only thing the company will do is application" (chat, Dec 18). Traits 1, 3, 5. Fact to confirm with Rahul: that the AI's first idea was a score.

## 2. Why every new auditor found new mistakes

**Before:** "I ran my pipeline through 3 AI auditors. Every single one found new bugs. Here's the insane reason why."

**After:** "So what happened is, every time I gave my GTM pipeline to a new AI to audit it, it found new mistakes. Every single time. And the conversation would end with, okay, the pipeline is fine. Then a fresh agent comes in with no context and finds more. So that means the problem was not the pipeline. It was the way I was giving the context."

**Rests on:** "why every new agent is actually finding mistakes and why the conversation is actually ending with, okay, the pipeline is fine" and "Okay, that means the context we are giving, like the structure of the context that we are giving is wrong." (chat, Dec 19). Traits 1, 6, 9.

## 3. Free plans only

**Before:** "You don't need a $500/month tool stack to do GTM. Here are 5 free tools that replace Clay."

**After:** "I don't have a Clay subscription. I'm on the free plan, and I have zero subscriptions to any data source. When I say free tools, I mean free plans. Let's say a tool has a free plan, then I use the free plan. That is the only rule."

**Rests on:** "I don't have a subscription for clay. We are having a free plan for clay, and we don't have any subscription to any database sources, and we have like zero subscriptions ... By tools, I mean free plans. Okay, if there is free tool, fine. If there is a tool, and if that tool has a free plan, then I will use the free plan" (Handy, Nov 6). Traits 2, 4, 5. Note: "replace Clay" is dropped on purpose; he said "we would not portray ... the 20 as clay" (Handy, Nov 6).

## 4. Predictable research

**Before:** "Most GTM research is guesswork. The secret? A repeatable framework."

**After:** "The whole idea is that every step has to be predictable. Not like I just search something and hope I get the information. I fixed the queries for every kind of information, and then backup queries for when the first one comes back empty. Because if you can't point to where exactly you did right and where exactly you did wrong, that is a really big failure."

**Rests on:** "it's not completely predictable ... we would actually write queries on which query you have to launch for which kind of information" (Handy, Nov 24); "we need to have a backup options for these queries if like in order if like they fail" (Handy, Nov 24); "if we cannot actually pinpoint where exactly we did right or where exactly we did wrong and that will be a really big failure" (Handy, Nov 24). Traits 3, 5, 10.

## 5. One person, a whole GTM team

**Before:** "I'm building a 1-person GTM machine that outperforms a 10-person team. Here's how."

**After:** "So basically, I'm trying to figure out one thing. Can a single person run the GTM work that a team of two to ten GTM engineers would do? And AI is not the bottleneck. A beginner with AI has the skills. What is missing is the experience, the mistakes a professional has already made. So I'm documenting every mistake I make while I try to close that gap. I don't know yet if it works."

**Rests on:** "I have to figure out a system where ... a single person can do the GTM can execute the GTM workflows of what a ... team of two to ten GTM engineers would do" (chat, Dec 15); "It's not AI is not the bottleneck" (chat, Dec 18); "the only thing that the combination of a beginner with AI is missing is actually not the skills but the experience ... we would actually document this journey" (chat, Dec 18). Traits 1, 3, 10. The "Before" claims it already works; his positioning says never claim it as achieved (`about-rahul.md`).


===== FILE: Work/content-creation/taste/short-form.md (branch audit/handoffs-2026-12-20) =====

# Short-form rules: format on top of Rahul's voice

Status: draft v1, Dec 20, 2026. Used by `.claude/skills/write-short/`. Voice comes first from `voice-profile.md` and `writing-rules.md`; this file only adds what a short needs. Every rule says where it came from. The creators are other people: take their structure, never their words. Where a creator habit clashes with his voice, it is marked **Clash** and Rahul decides; the skill does not pick for him.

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

## Sources

On branch `content/emotion-analysis-2026-12-20`: `emotion-analysis/short-vs-long.md`, `hooks.md`, `retention-patterns.md` (36 shorts, 501 tagged lines, from Greg Isenberg 16, Nate Herk 13, Nick Saraev 5, Harry Long 2). On branch `content/shorts-library-2026-12-20`: `references/playbook.md`, `references/copywriting-learnings.md`. All scores in those files are AI judges, not viewers.

## What a short is, in numbers

| Measure | Shorts | Long form, for contrast |
|---|---|---|
| Lines per script | 13.9 | 339.5 |
| Mean intensity (1 to 3) | 1.69 | 1.30 |
| Agree moves per 100 lines | 0.8 (4 lines in all 36) | 1.9 |
| Contradictions per 100 lines | 11.0 (55 lines) | 7.9 |
| "Confident" creator stance | 28% of lines | 12% |
| Hook lines | 8.8% | 1.4% |
| Asides | 1% | 10.4% |
| Words a minute | 149 (Greg) to 296 (Nick) | 165 to 232 |
| Length | 31 to 154 seconds | 12 to 58 minutes |

Target for Rahul: 12 to 16 lines, 110 to 160 words, 40 to 60 seconds.

## Rules

1. **The point is in the first sentence.** 33 of 36 shorts open on a hook line; the only warm-up is Harry Long's series greeting. Top hook types: bold claim 14, call-out 4, curiosity gap 4, contrarian 3, result first 3, story drop-in 3, question 2.
   **Clash:** his natural opener is a frame ("So the next thing...", "So basically..."). Default in the skill: his frame word glued to the point in one sentence ("So I built a handoff doc because every new AI kept finding new bugs."). If he wants the bare creator opening, he says so.

2. **Best hook types for him: result first, story drop-in, contrarian.** They need something he did ("I built...", "So what happened is...") or something he thinks people get wrong (his trait 3). Bold claims with superlatives ("killed the need", "100% indistinguishable") are on the playbook's do-not-copy list and he uses no hype words.

3. **Order: payoff early, steps in sequence.** Reordered scripts lost in the blind tests (hold score 15.2 to 12.5). Common runs: Solution, Solution, Proof (7 shorts); Proof, Proof, Payoff (6); Problem, Solution, Solution (5). No two shorts share the same full skeleton, so there is no single template.
   Fits him: he chains steps with "and then" (trait 6).

4. **Run hotter than long form, and push against something.** Shorts almost never agree (4 lines in 36 shorts) and contradict 11 times per 100 lines. His way of pushing is his long negation: "It's not like we just shoot in the air and hope it lands." The short "It's not X. It's Y." couplet is banned (Dec 20).

5. **One number, only from GTM pipeline work.** A specific number sits in 13.8% of short lines. For a GTM result, the number must come from work done through the GTM pipeline (v2.1) and be quoted exactly as recorded. The older company research (the 120 company docs) did not follow the pipeline and is not used (Rahul, Dec 20). If there is no pipeline number yet, use none. Never invent one.

6. **Name the tool.** A named person or brand sits in 22% of short lines. His: Clay, Twenty, Claude, ChatGPT, Handy, Orca.

7. **One honest limit line.** Every creator in the playbook has one ("which is not a lot", "nobody has shown that publicly yet"). His: "I'm still not sure if this works for every company."

8. **Short sentences are fine, one-word fragments are not.** The creators use "short punch line after a long one" on 3.4% of lines. His shortest real sentences are 3 to 6 words ("Only that is important.", "Check it first."). He never says a one-word sentence. See `check-pass.md`.

9. **Check-ins: one at most in a whole short.** A 130-word short gets at most one "right?", "okay" or "actually" (his "keep them low").

10. **End on one thing.** 17 of 36 shorts end on a call to action, 12 of them "comment a keyword"; 8 end on the payoff with no ask (mostly Greg).
    **Clash:** the comment keyword is not his. His natural close is an open door ("do you have any questions or suggestions", about 25 of his messages). Default in the skill: end on the payoff or a real question he would ask a peer. Comment keyword only if he asks.

11. **"You" vs "I".** "Direct you" is the most used device in shorts (25% of lines).
    **Clash:** he talks in "we" and "I"; his "you" means the person he is working with. Default: "I" for what he did, "you" only in a call-out hook ("If you audit your work with AI...") or the last line.

## Frame

From the playbook's frame for Rahul, with his words:

| Beat | Seconds | In his words |
|---|---|---|
| Hook: what he did or what goes wrong | 0 to 3 | "So I built..." / "So what happened is..." / "Everyone does X, and it's not like that works." |
| Pain: one real moment, one number | 3 to 10 | "Let's say..." with a real case |
| Steps: what he did, in order | 10 to 35 | "First... and then... and then..." |
| Proof: real output | 35 to 45 | What came out, with the number |
| Limit | one line | "I'm still not sure..." |
| End | one line | Payoff, or a question he would really ask |

Closest creator model for GTM work: Nate Herk `jkyNtE7BXlc` (result, what most people do, one real email, reuse).


===== FILE: Work/content-creation/taste/long-form.md (branch audit/handoffs-2026-12-20) =====

# Long-form rules: format on top of Rahul's voice

Status: draft v1, Dec 20, 2026. Used by `.claude/skills/write-long/`. Voice comes first from `voice-profile.md` and `writing-rules.md`; this file only adds what a long video needs. Every rule says where it came from. The creators are other people: take their structure, never their words. Where a creator habit clashes with his voice, it is marked **Clash** and Rahul decides; the skill does not pick for him.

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

## Sources

On branch `content/emotion-analysis-2026-12-20`: `emotion-analysis/short-vs-long.md`, `hooks.md`, `retention-patterns.md` (27 long videos, 9,166 tagged lines, from AI LABS 7, NetworkChuck 7, Andres Vidoza 5, Jordan Pulmano 4, Tim Yakubson 4). On branch `content/shorts-library-2026-12-20`: `references/long-form/creators/*.md`, `references/long-form/iterations/README.md`, `references/copywriting-learnings.md`, `references/handoff-copywriting-2026-12-19.md`. All scores are AI judges, not viewers.

## What a long video is, in numbers

| Measure | Long form |
|---|---|
| Lines per script | 339.5 |
| Mean intensity | 1.30 (shorts 1.69) |
| Asides | 10.4% of lines (shorts 1%) |
| Re-hooks | 3.7% of lines |
| Connect lines (talking to the viewer as a person) | 4% |
| Viewer mostly "informed" | 55% of lines |
| Words a minute | 165 (Andres) to 232 (NetworkChuck) |

## Opening (first 45 to 60 seconds)

1. **Open inside a moment, then the stakes.** Blind test of openings: moment 84, finished result 79, verdict with a concrete catch 76, list of rules 63, chopped "plain voice" 60, raw originals 47.
   Fits him: "So what happened is..." is how he already starts a story.

2. **The cold open does four jobs inside 45 seconds:** what is wrong or possible, why the viewer, proof, what they get by the end (iterations checklist). NetworkChuck's "contract" line is the model for the last job: "by the end of this video, you'll know Git better than your AI agent."

3. **Never open on:** a greeting, a subscribe ask, credentials, "in this video", or a list of rules (copywriting learnings). A credential told as a cost or a failure is fine in the first minute ("Every new AI I gave my pipeline to found new mistakes").

4. **One spine question, asked early and answered late.** Andres Vidoza does one per video ("maybe switch to Mac completely?" at 00:56, answered at 15:38). The verdict can come early if a concrete catch comes late.
   Fits him: his own work is full of open questions ("I'm just not sure if that is the right way to do").

## Middle

5. **Loose sentences, tight order.** From Andres Vidoza, the creator Rahul named for sounding "not scripted": sentences ramble, but the order is fixed: problem, get the thing, set it up, hit a snag, verdict. His Handy notes already have loose sentences; the script supplies the tight order.

6. **Show, then react.** The most common long-form run is Proof, Proof, Aside: 108 times across 17 videos (mostly NetworkChuck and Andres). A demo, then a human reaction.
   **Clash:** their reactions are hype or jokes ("Bam.", "Boom.", dad jokes). His are stakes and plain verdicts ("that is a huge blunder", "that is less than a beginner thing", "that is the whole idea"). Default: his kind of reaction. Jokes only if he adds them.

7. **A small loop every 1 to 3 minutes, and pay every loop.** Re-hooks are 3.7% of lines. Turn words the creators share: "but I", "but the", "and that's", "so if", "by the way", "now let's", "let me".
   Fits him: "And the next thing is", "and another thing to address", "by the way", "so that means" are his own turn words. Use his, not "but where it gets crazy".

8. **The viewer's question in his mouth.** NetworkChuck asks 1.3 to 2.7 questions a minute in the viewer's voice ("What's the difference? Why should we care?").
   **Clash:** Rahul asks the person he is working with ("do you have any questions", "right?"), not an imagined viewer. Default: at most one viewer question per section, worded as he would ask a colleague ("So you might ask, why not just use Clay?").

9. **Teach by a real case.** Tim Yakubson, the closest creator to his field, holds viewers with structure (numbered tips) more than tension, and plays the client's questions. The gap he leaves: "Make the same tutorial with one real account problem as the thread."
   Fits him: "let's say" (trait 2).

10. **Turn a list into a decision.** A decision frame scored 81 and 83 against a flat numbered list's 38 and 39 (one judge, list written flatter; low confidence).

## Honest turn and ending

11. **One honest turn:** where it fails or who should not use it (iterations checklist, NetworkChuck's "Am I going to use this? No."). His: "I'm not saying this works yet."

12. **The ending answers the opening, makes one ask, points to the next video.**
    **Clash:** creator endings ask for comments or subscribes. His natural close is an open door: "If you have done this differently, I would really like to know." Default: his close plus the next step.

## Output: script and beat card

Andres Vidoza's lesson for Rahul in the study was "Speak from a card of 6 to 8 beats, not a written script", and NetworkChuck says "I can't work off a script... there are bullet points that I need to hit." Rahul wants scripts that do not feel like scripts. So `write-long` gives two things:
- **Scripted:** the first 45 to 60 seconds word for word, and any line that must be exact (a number, a claim).
- **Beat card:** 6 to 8 beats for the rest, each with the point, the proof to show, and one anchor line in his words. He talks the rest.

**Clash:** whether he records from the full script or the beat card is his choice. The skill writes both until he picks.


===== FILE: Work/content-creation/taste/check-pass.md (branch audit/handoffs-2026-12-20) =====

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


===== FILE: Work/content-creation/taste/tests/2026-12-20-script-test.md (branch audit/handoffs-2026-12-20) =====

# Test: two scripts written with the rules, checked against his real speech

Status: test run, Dec 20, 2026, by Claude. Topics are ones Rahul has talked about himself. Facts come only from his messages; anything to confirm is marked. Neither script is approved or ready to record.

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

## How the check works

Each line is held against the closest thing he actually said (Handy, questionnaire or chat), with where it came from. Verdicts:
- **His:** he has said this almost word for word.
- **Close:** his words and rhythm, reworded or cleaned.
- **Scripted:** sounds written. A creator move or a Claude habit, not his speech.

Claude wrote both scripts and also did this check, so it is not a blind test. `copywriting-learnings.md` lists grading your own writing as a known mistake. The real test is Rahul reading them out loud.

## Script 1: short, about 45 seconds

Topic: why every new AI auditor kept finding new mistakes in his GTM pipeline. 147 words, about 55 seconds at 160 words a minute. Cutting the two fragments in lines 2 and 3 and folding line 7 into line 8 brings it near 45 seconds.

| # | Line | Closest real line | Verdict |
|---|---|---|---|
| 1 | So what happened is, I gave my GTM pipeline to an AI to audit it, and it found mistakes. | "So what happens is that I just want all these apps to work" (Handy, Nov 6); "ask it to audit the system" (chat, Dec 19) | Close |
| 2 | Fine. I fixed them, and then I gave it to a fresh agent. | "Apply the fixes" (chat, Dec 19); "go to another new chatgpt agent and this time only give it the final pipeline" (chat, Dec 19) | Scripted: the one-word "Fine." is a creator beat. He uses "fine" only mid-sentence ("If there is free tool, fine."). |
| 3 | And it found new mistakes. Again. | "why every new agent is actually finding mistakes" (chat, Dec 19) | Scripted: "Again." as its own sentence is a punch fragment he never uses. |
| 4 | So that means the pipeline was not the real problem, right? | "Okay, that means the context we are giving ... is wrong" (chat, Dec 19); "so that means" 25 times | His |
| 5 | The problem was the way I was giving it the context. | "the structure of the context that we are giving is wrong" (chat, Dec 19) | His |
| 6 | Every new agent had no idea what was already found, or why, so it started from zero. | "a new agent with no context on what changes or what and how that particular conclusion has come to" (chat, Dec 19) | Close |
| 7 | So now every audit gets a handoff doc. | "we will use only when we are actually giving that to another agent" (chat, Dec 19) | Close, but tighter than he talks. He would add "okay" or "basically". |
| 8 | What we tried, how we tried it, and the mistakes we already found. | "what the attempted way, how it attempted to accomplish the task. And then what mistakes it has already found" (chat, Dec 19) | Close |
| 9 | The next auditor fixes those first, and only then it looks for new ones. | "first it has to fix the old bugs, and then only after that it has to audit the system and then find the next bugs" (chat, Dec 19) | His |
| 10 | I'm still not sure if this stops the loop completely. | "I'm just not sure if that is the right way to do" (chat, Dec 19) | Close |
| 11 | But that's the whole idea. | "that is the whole idea" (Handy, Nov 27, and others) | His |
| 12 | If you audit your work with AI, how do you pass the context on? I would really like to know. | "do you have any questions or suggestions" (25 messages); "And I'm just open to more ideas" (chat, Dec 18) | Close: the question is aimed at the viewer, which he has not done in public yet. |

Facts to confirm: that the fixes were applied between audits (memory says yes, Dec 19), and that "every" new auditor found new mistakes (two or three audits so far).

## Script 2: long-form intro, about 90 seconds

Topic: can one person run the GTM work of a 2 to 10 person team. 225 words, about 85 seconds at 160 words a minute.

| # | Line | Closest real line | Verdict |
|---|---|---|---|
| 1 | So basically, I'm trying to figure out one thing. | "So basically" 21 times; "I have to figure out a system where..." (chat, Dec 15) | His |
| 2 | Can one person run the GTM work that a team of two to ten GTM engineers would do? | "a single person can ... execute the GTM workflows of what a two to ten G, uh, a team of two to ten GTM engineers would do" (chat, Dec 15) | Close, but asking the viewer a question as the hook is a creator move. He states it: "that is what I want to do". |
| 3 | And by GTM work, I mean everything from finding the right companies to getting them something they can actually use. | "By tools, I mean free plans." (Handy, Nov 6); lead magnet "solution they can implement right after" (chat, Dec 18) | Close |
| 4 | Now, I'm a beginner in this space. | "And for now, since I'm a beginner" (questionnaire, Part I answer 7) | His |
| 5 | I have AI, I'm on free plans, and that's it. | "By tools, I mean free plans"; "we have like zero subscriptions" (Handy, Nov 6) | Close. "and that's it" is his ("That's it that is what clay is", Handy, Nov 6). |
| 6 | And the thing is, the skills are not the problem. | "the only thing that the combination of a beginner with AI is missing is actually not the skills but the experience" (chat, Dec 18) | Close |
| 7 | AI can execute almost anything you can think of. | "AI ... which can actually execute almost anything, that it can think of" (chat, Dec 18) | His |
| 8 | What is missing is the experience. | same line as 6 | His |
| 9 | Let's say a professional has five to ten years in GTM. | "other professionals who have like 5 to 10 years of experience" (chat, Dec 18) | Close |
| 10 | He has made a lot of mistakes, and he has written down what not to do. | "a professional who has done many mistakes, and then who have learned from those mistakes and then have documented the things that he should not do" (chat, Dec 18) | His |
| 11 | I don't have that. So that is the gap I'm trying to close. | "we have to cover that gap. And that is the main goal." (chat, Dec 18) | Close |
| 12 | So what I'm doing is, I pick one company and run the whole pipeline on it. | "if we take that as the primary company that we have to work for" (chat, Dec 19) | Close |
| 13 | First the research: who their customers are, what jobs they are trying to get done, their pains and their gains. | "We have to find the ICP ... what are their pain points? What are the pain relievers?" (Handy, Dec 19) | Close. The colon list is tidier than he talks. |
| 14 | And then I group them, and then one lead magnet for each group. | "the final output of the phase one is to get a lead magnet for each segment" (chat, Dec 19) | His |
| 15 | Every step is fixed, so if something goes wrong, I can point to exactly where it went wrong. | "we cannot actually pinpoint where exactly we did right or where exactly we did wrong" (Handy, Nov 24) | His |
| 16 | I'm not saying this works yet. I don't know that yet. | "I'm just not sure if that is the right way to do" (chat, Dec 19) | Close. The repeat is his habit (trait 15). |
| 17 | But that is the whole experiment. | "that is the whole idea" | Close |
| 18 | So let's actually see how far one guy can go with this. | "a guy who does not wait for permissions" (questionnaire, Part I answer 1); "let's actually work this out" (Handy, Nov 27) | Close, with a slight creator ending feel. |

Fact to confirm: whether to say on camera that he is a student, or stay with "a beginner in this space".

## What still sounds scripted

1. **Punch fragments.** "Fine." and "Again." in script 1 are creator beats. He never speaks in one-word sentences in any source. Cut them or fold them into the line before.
2. **Questions at the viewer.** Both scripts open or close with a question to the audience. His questions go to the listener he is working with ("do you have any questions or suggestions"). A spoken version may need to be "So the thing I want to figure out is..." instead of "Can one person...?"
3. **Too clean.** Every line is shorter and tidier than his speech. Handy's median sentence is about 21 words; both scripts average about 12 words a line. It reads well, but it may sound read when he says it. The next draft should let two or three lines run long with "and then".
4. **Too few check-ins.** Script 1 has one "right?", script 2 has none, and no "okay" in either. His raw rate is about 11 "okay" per 1,000 words. Somewhere between zero and his raw rate is right; only his read-through can set it.
5. **Neat lists.** Script 2 line 13 is a tidy colon list. He lists by chaining ("and then the gains, and then...").

## What worked

- Lines built straight from his own sentences (script 1 lines 4, 5, 9; script 2 lines 7, 8, 10, 14, 15) sound like him. The best method so far is to start from his quotes and trim, not to write fresh and "add his flavour".
- Frame openers ("So what happened is", "So basically") carry his sound without slowing the point.
- The honest limit line fits him naturally; he already says it about himself.

## Next test

Rahul reads both scripts out loud, or records himself saying the same idea with no script, and we compare the two transcripts line by line.


===== FILE: Work/content-creation/taste/tests/2026-12-20-skill-test.md (branch audit/handoffs-2026-12-20) =====

# Test: write-short and write-long, one script each, with the check pass

Status: test run, Dec 20, 2026, by Claude, revised the same day. Both scripts follow the skills as written: voice first, then format rules, then the anti-ai audit and de-slop. Not approved or ready to record.

Revision (Dec 20): the first long script used the older 120-company research as its real example. Rahul said that research did not follow the GTM pipeline, so it is not used (FIXED section). The long script now uses the handoff-audit doc, which is real finished work. The short stays as a format test only.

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

## Short: lead magnets (write-short), format test only

This tests the short format and his voice, not a result. It states his belief about lead magnets and explains it with a "let's say" example that Claude made up. No GTM pipeline work backs it yet, so under the GTM results rule it is not for recording until a pipeline run gives a real example.

Hook type: contrarian, glued to his frame word. 10 lines, 139 words, about 50 seconds.

> So the thing is, a lead magnet should never be some readiness score or some random information they can find online, but a solution they can implement right after they finish reading it.
> A score only tells them where they stand, and it doesn't give them anything to do.
> With the solution, the only thing left for them is to apply it.
> Let's say a company sells security compliance to startups.
> A score would tell a founder they are not audit ready.
> The solution version gives them the answers for the security questionnaire their biggest customer just sent.
> So they use it, and they remember who gave it to them.
> I'm still figuring out which kind of solution works at which stage.
> But that's the whole idea.
> What's the best lead magnet you have actually used, not just downloaded?

| # | Rests on | Whose |
|---|---|---|
| 1 | "the lead magnets should never be some kind of readiness scores, some randow information they can find online, but some kind of solution they can implement right after they complete reading" (chat, Dec 18) | His, cleaned |
| 2 | "think of lead magents that does not define whether the icp knows the problem" (chat, Dec 18) | Claude, from his idea |
| 3 | "only thing the company will do is application" (chat, Dec 18) | His, cleaned |
| 4 to 6 | A made-up "let's say" example | Claude |
| 7 | None | Claude |
| 8 | "this lead magnet can be of different stages of information" (chat, Dec 18) | Close |
| 9 | "that is the whole idea" (trait 5) | His |
| 10 | His open-door close (trait 9), aimed at viewers | Claude, in his shape |

## Long: the handoff doc for AI audits (write-long)

Real finished work: the handoff template (Dec 19 to 20) and the handoffs in `Work/gtm/runs/pipeline/handoffs/`. Spine question: how do you hand an audit to a new AI so it doesn't start from zero? Opening 142 words (about 55 seconds), ending 76 words.

**Opening, word for word**

> So what happened is, every time I gave my GTM pipeline to a new AI to audit it, it found new mistakes.
> And the conversation would end with, okay, the pipeline is fine, and then the next agent comes in with no context and finds more.
> So that means a big part of the problem was the way I was giving the context, right?
> A new agent had no idea what had already changed, or why the earlier fixes were made, so it started from zero every time.
> And I think anyone who uses AI to review their own work runs into this sooner or later.
> So the question I had was, how do you hand an audit to a new AI so it doesn't start from zero?
> By the end, you'll have the handoff doc I use now, section by section.

**Beat card for the middle** (anchor lines are his, from the main chat, Dec 19)

| # | Point | Show on screen | Anchor line (his words) | Turn into next |
|---|---|---|---|---|
| 1 | The loop: each audit ends "fine", the next one finds more | Two audit results side by side | "why every new agent is actually finding mistakes and why the conversation is actually ending with, okay, the pipeline is fine" | "So I asked, are the errors actually going down?" |
| 2 | The audits agreed on most of the doc and argued about a small part | The two audits' overlap | "the second audit have agreed with the 70% or 80% of the document, but just found a few other mistakes" | "So that means it's the context" |
| 3 | The fix: pass what was found, and how | The handoff template's sections | "you have to migrate the information, migrate the context, migrate the things that you have already found" | "But the order matters" |
| 4 | Fix old bugs first, then audit, then write the next handoff | The protocol section | "first it has to fix the old bugs, and then only after that it has to audit the system and then find the next bugs" | "And some things the AI should never touch" |
| 5 | Fixed sections: his rules, changed only when he asks | A FIXED section in a real doc | "that fixed section should not be changed. For any reason, unless I ask you to change" | "And it has to work with one simple prompt" |
| 6 | One doc, one prompt | Handing the doc to ChatGPT with "audit this" | "a single prompt that you will give it, like, or just audit this thing that I have uploaded you, that simple prompt would be enough" | "So I tested where it breaks" |
| 7 | Stress test on past chats | The test handoffs | "see what are the different situations or like what are the different ways or places or kind of tasks where the template will break" | Into the ending |

**Ending, word for word**

> So does the handoff doc stop the loop?
> I don't know that yet.
> What I know is that every auditor now starts from what the last one found, and it has to fix those first before it looks for anything new.
> And the handoff has fixed sections with my rules, and the AI can't change them unless I ask.
> If you have a better way to pass context between agents, I would really like to know.

Facts to show on screen only as recorded: the template's version and section count, and the round 2 handoffs. Round 2 still left open bugs, which is why the ending says "I don't know that yet".

## Check pass results

### anti-ai, reader-mode audit

| Script | Before | Fixed | Left for Rahul (clash list) |
|---|---|---|---|
| Short | 5 hits: "Not X. Not Y. Just Z." split over three lines; a rule of three; a rhetorical question at the end; a recap line; "So the thing is" | Merged the negation back into his one-sentence form; cut the triad to two | Recap line, "the thing is", the end question, his own negation sentence |
| Long | 3 hits: the banned "not X. It's Y." shape ("the problem was not only the pipeline... The problem was the way..."); spine question; Q and A at the start of the ending | Rewrote the first one as one sentence | Spine question and its answer (allowed by long-form rule 4) |

Tier 1 words: zero in both, before and after. Em dashes: zero.

### de-slop scorecards (graded by subagents, 3 checks each)

**Short: Good to go, with a few things you might want to fix**

| Check | Status | What's off | Done |
|---|---|---|---|
| AI writing tells | Aligned | None | |
| Factual accuracy | Aligned | Core claims match his Dec 18 message; the example is marked as made up | |
| Consistency | Drift, polish | "the company" meant the buyer, then the seller | Fixed: "for them" |
| Artifacts | Drift, polish | The review label at the top of the file | Not part of the script |
| Readability | Drift, polish | "which kind" unclear | Fixed: "which kind of solution" |
| Voice (`de-slop/voice.md`) | Drift, should-fix | The "never" claim rests on a made-up example, not something he did | **Open: needs real pipeline work** |

**Long (handoff doc): Good to go, with a few things you might want to fix**

| Check | Status | What's off | Done |
|---|---|---|---|
| AI writing tells | Aligned | None | |
| Factual accuracy | Drift, polish | "every doc has one fixed section that no AI is allowed to change, only me": the handoff has two fixed sections, and his rule lets the AI change them when he asks | Fixed: "fixed sections with my rules, and the AI can't change them unless I ask" |
| Consistency | Aligned | Opening question and ending answer match | |
| Artifacts | Aligned | None | |
| Readability | Drift, polish | "that conclusion" had nothing to point to | Fixed: "or why the earlier fixes were made" |
| Voice (`de-slop/voice.md`) | Aligned | Flat first-person opener, admits it is unproven, ends on the mechanism | |

Both logged in `Work/content-creation/de-slop-log.md`. The earlier long script (120-company research) was graded too and is dropped.

## What still reads as AI

1. **Made-up middles.** The short's lines 4 to 7 are a Claude example. Both AI-tell checks passed it; only de-slop's voice check caught it. This is why the skills now stop and ask when no pipeline work exists.
2. **Tidy payoff line.** "So they use it, and they remember who gave it to them." has no source in his speech.
3. **The contract line.** "By the end, you'll have the handoff doc I use now, section by section." is a NetworkChuck move he has never said.
4. **A Claude generalization.** "I think anyone who uses AI to review their own work runs into this sooner or later." is not his line. It is a guess about other people.
5. **Still tidy.** The long opening averages about 18 words a line against his 21-word median; the short about 14.
6. **Clean checks are not proof.** AI-tell checks passed every version. The real test is still Rahul reading them out loud.

## What worked

- The long script now rests on real work: of its 12 word-for-word lines, 7 trace to his own Dec 19 messages and one more is close.
- The checks caught real factual slips in both long versions: a wrong company count in the first, and a wrong "one fixed section" in the second.
- The beat card carries his exact words for the middle without a script to read.


===== FILE: .claude/skills/write-like-rahul/SKILL.md (branch audit/handoffs-2026-12-20) =====

---
name: write-like-rahul
description: DRAFT. The shared voice layer. Write or rewrite a line, post or caption so it sounds like Rahul talking naturally, not like a script. Loads his voice profile, writing rules and examples from Work/content-creation/taste/. For a full short-form script use write-short, for long form use write-long; both load this first. Use when Rahul asks for a rewrite "in my voice", a post, a hook, or when draft-post needs his voice. Never publishes.
---

# Write like Rahul (draft)

Status: draft, Dec 20, 2026. Not tested by Rahul yet. Use it, but say in the output that it is a draft voice.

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
- Every document Claude writes gets a fixed section like this one, which only Rahul changes. (Dec 19, 2026)

## Load first
1. `Work/content-creation/taste/voice-profile.md`: traits, word bank, words he does not use.
2. `Work/content-creation/taste/writing-rules.md`: levels, do and don't, checklist.
3. `Work/content-creation/taste/examples.md`: before and after pairs.
4. `Work/content-creation/voice-and-audience.md`: who he writes for and topics he avoids.
5. `Work/content-creation/taste/check-pass.md`: the anti-ai and de-slop pass every piece goes through, and where they clash with his voice.

## Steps
1. Get the facts from a real source (his work record, a study note, his own message). No source, no script. Never invent results, clients or numbers.
2. Pick the level: raw, cleaned (default for scripts) or tight (shorts, X).
3. Find his own sentences on the topic first (search `sources/` and his chat messages). Build from his lines and trim. Writing fresh and "adding his flavour" sounds scripted (test of Dec 20).
4. Write, following the do and don't rules.
5. Run the checklist in `writing-rules.md`, then the check pass in `check-pass.md` (anti-ai reader-mode audit, then de-slop).
6. Mark which sentences are his (quoted or cleaned from his words) and which are Claude's, as `draft-post` does.
7. Hand it to Rahul as a draft. He reads it out loud; his changes go back into this folder as new evidence, never into the FIXED section unless he says so.

## Don't
- Don't publish, post or schedule anything.
- Don't use the creator hook formulas as written, hype words or em dashes.
- Don't bring in his personal life.


===== FILE: .claude/skills/write-short/SKILL.md (branch audit/handoffs-2026-12-20) =====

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
4. **Write 12 to 16 lines, 110 to 160 words,** on the frame in short-form.md. Cleaned level.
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


===== FILE: .claude/skills/write-long/SKILL.md (branch audit/handoffs-2026-12-20) =====

---
name: write-long
description: DRAFT. Write a long-form video script (5 to 30 minutes, YouTube) in Rahul's own voice: the opening word for word plus a beat card for the rest, using the long-form rules from the creator analysis, then run the anti-ai and de-slop check pass. Use when Rahul asks for a long video, a YouTube script, an intro or a beat card. Never publishes.
---

# Write a long video (draft)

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
2. **Format:** `Work/content-creation/taste/long-form.md`.
3. **Check pass:** `Work/content-creation/taste/check-pass.md` (anti-ai reader-mode audit, then de-slop).

## Steps
1. **Facts.** Get them from a real source: his work record, a repo file, his own message. No source, no script. Never invent results, clients or numbers. Say plainly what AI did, what he did, and what is synthetic or hypothetical.
2. **His lines first.** Search `Work/content-creation/taste/sources/` and his chat messages for what he already said on the topic. Build from those and trim.
3. **Spine question.** One question the video answers, asked in the first minute, answered near the end (long-form.md rule 4).
4. **Opening, word for word, 45 to 60 seconds** (130 to 180 words): a moment, the stakes, why the viewer, proof, what they get by the end (rules 1 to 3).
5. **Beat card, 6 to 8 beats** in a tight order: for each, the point, the proof to show on screen, one anchor line in his words, and the turn into the next beat in his turn words (rules 5 to 9).
6. **Honest turn and ending** (rules 11 and 12), written word for word.
7. **Writing checklist** in `writing-rules.md`.
8. **Check pass** in `check-pass.md` on every word-for-word part. Fix hits that are not on its clash list.
9. **Hand over:** the opening and ending with a line table (line, whose words it rests on, clash flag), the beat card, the check results, and at most three clash flags as questions.

## Output
- Opening and ending, word for word.
- Beat card for the middle.
- If Rahul asks for it: the full middle written out too, at the Cleaned level.
- The anti-ai tally and the de-slop scorecard verdict.
- Clash flags for Rahul to decide.

## Don't
- Don't publish, post or schedule.
- Don't open with a greeting, subscribe ask, credentials list or "in this video".
- Don't use hype reactions ("Boom", "insane"), jokes or profanity unless Rahul adds them.
- Don't write the short "It's not X. It's Y." line, one-word fragments or em dashes.
- Don't bring in his personal life.


===== FILE: Work/content-creation/de-slop-log.md (branch audit/handoffs-2026-12-20) =====

# de-slop log

- 2026-12-20, Rahul (run by Claude for the write-short test). Output: short-form script on lead magnets, `taste/tests/2026-12-20-skill-test.md`. Verdict: Good to go, with a few things you might want to fix. Findings: Consistency (consistency.md, polish); Artifacts (artifacts.md, polish, review label only); Readability (readability.md, polish); Voice (voice.md, should-fix: claim rests on a made-up example, no personal receipt; two polish).
- 2026-12-20, Rahul (run by Claude for the write-long test). Output: long-form opening and ending on fixed research queries, same file. Verdict: Good to go, with a few things you might want to fix. Findings: Factual accuracy (factual-accuracy.md, should-fix: "the first company" not in the record; two polish); Readability (readability.md, polish); Voice (voice.md, polish).
- 2026-12-20, Rahul (run by Claude for the revised write-long test). Output: long-form opening and ending on the handoff doc for AI audits, `taste/tests/2026-12-20-skill-test.md`. Verdict: Good to go, with a few things you might want to fix. Findings: Factual accuracy (factual-accuracy.md, polish: "one fixed section, no AI can change" vs two fixed sections and his "unless I ask"); Readability (readability.md, polish: "that conclusion" unclear). The earlier long test on the 120-company research is dropped (Rahul, Dec 20: that research did not follow the GTM pipeline).

