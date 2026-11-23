---
name: draft-post
description: Turn one post angle into a LinkedIn and X post in two passes. Pass 1 builds a fact spine from the study note or work record and asks Rahul for a rough draft in his own words. Pass 2 adds sentences between his and saves the draft. It never runs anti-ai, de-slop or humanizer on its own. Use when Rahul says "draft this angle", "/draft-post", or picks an angle from Work/content-creation/angles.md. Never publishes.
---

# Draft Post

Objective 2 of the year-end goals: post consistently on LinkedIn and X. This skill takes an angle from `Work/content-creation/angles.md` (written by the `study` skill or the discover pipeline) and produces a checked draft. It never publishes. Rahul signs off first.

Why two passes: a post reads as human when a human wrote the base draft. Paraphrasing Rahul's sentences makes them read as AI. So Rahul supplies the raw sentences, Claude supplies the facts and the seams.

## Input

An angle from `Work/content-creation/angles.md` (by id), or an angle Rahul states. Its source is a study note in `Brain/MACHINE/knowledge/study/`, or, for a post about Rahul's own work, the record of that work (a chat folder under `.machine/chats/` or a built file). If the angle has no source, stop and ask for one. No post gets drafted from thin air. When the content pipelines run, the brief from `plan-content` sits next to the draft as `Work/content-creation/drafts/YYYY-MM-DD-<slug>-brief.md`.

## Pass 1: spine (Claude), then rough draft (Rahul)

1. Read the angle, its source (study note or work record) and the brief if there is one. Facts may only come from the source.
2. Load voice: `.claude/skills/de-slop/references/checks/voice.md` and `.claude/skills/de-slop/references/contexts/marketing.md`. One individual, first person, learning in public. Shape: blunt stated fact or belief, one specific personal receipt (what Rahul got wrong or did), close on the mechanism. No question hooks, no hype, no service-business register.
3. Write a **spine** into `Work/content-creation/drafts/YYYY-MM-DD-<slug>.md` with `status: awaiting-rough-draft`: 4 to 6 bullets, each a fact from the source (with the note section or file it came from), plus 2 or 3 prompts for the personal receipt ("what did you assume before reading it? what changed?"). Bullets only, no prose.
4. Ask Rahul for the rough draft: about 2 minutes of typing or a voice-note transcript from the spine, ugly is fine, his words. Stop here until it arrives, then copy it word for word under a `## Rough draft` heading at the end of the spine file. If he says he has no time, say plainly that a fully AI-written post will read as AI, and stop.

## Pass 2: interleave (after the rough draft arrives)

5. **Interleave**: keep his opening sentence verbatim, keep every one of his sentences verbatim (no grammar fixes, no smoothing), add Claude sentences only between his, never two Claude sentences in a row, Claude under about 40% of the words. Claude's sentences carry the spine facts and the mechanism.
6. Mark which sentences are his and which are Claude's (the label at the start of each sentence, as the platform template says), so later edits do not paraphrase his away.
7. Make two versions from the same material: LinkedIn (short stanzas, one beat per line or two, blank line between) and X (single post or short thread, cut from the LinkedIn version, his sentences still verbatim where they fit).
8. **No automatic checks.** Do not run anti-ai, de-slop or humanizer. Rahul runs them by name if he wants them.
9. **Save** one file per platform Rahul picked: `Work/content-creation/drafts/YYYY-MM-DD-<slug>-linkedin.md` from `.claude/templates/linkedin-post.template.md` and `Work/content-creation/drafts/YYYY-MM-DD-<slug>-x.md` from `.claude/templates/x-post.template.md`. Fill the template's frontmatter (`status: draft`, `angle`, `source`, `brief`, the share of words that are Claude's) and label each sentence as the template says. The spine file stays as the working record. Set the angle's status in `angles.md` to `drafted`.
10. **Present** the draft. Ask for sign-off. Nothing is posted by this skill.
11. **After Rahul posts it**, move each posted platform file to `Work/content-creation/shipped/` and add the date and URL. Set the angle status to `shipped` once every platform Rahul picked is posted.

## Rules

- Draft only. Never publish, never schedule.
- No em dashes anywhere.
- No numbers, results, clients, or outcomes that are not in the source. There are no clients. Say so plainly if it matters.
- Never write a sentence and present it as Rahul's. Every sentence in the draft is labeled his or Claude's.
