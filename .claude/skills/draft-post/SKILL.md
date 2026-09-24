---
name: draft-post
description: Turn one post angle into a LinkedIn and X post in two passes. Pass 1 builds a fact spine from the study note and asks Rahul for a rough draft in his own words. Pass 2 interleaves around his sentences, runs anti-ai and de-slop, and saves the draft. Use when Rahul says "draft this angle", "/draft-post", or picks an angle from Work/posts/angles.md. Never publishes.
---

# Draft Post

Objective 2 of the year-end goals: post consistently on LinkedIn and X. This skill takes an angle from the `study` skill and produces a checked draft. It never publishes. Rahul signs off first.

Why two passes: `anti-ai` only passes a post as human reliably when a human wrote the base draft (its Interleave Protocol). A post written entirely by Claude scores as AI no matter how well it reads, and paraphrasing Rahul's sentences turns them into AI tokens. So Rahul supplies the raw sentences, Claude supplies the facts and the seams.

## Input

An angle from `Work/posts/angles.md` (by id), or an angle Rahul states. If the angle has no linked study note, stop and ask for the source. No post gets drafted from thin air.

## Pass 1: spine (Claude), then rough draft (Rahul)

1. Read the angle and its linked study note in `Second Brain/study/`. Facts may only come from there.
2. Load voice: `.claude/skills/de-slop/references/checks/voice.md` and `.claude/skills/de-slop/references/contexts/marketing.md`. One individual, first person, learning in public. Shape: blunt stated fact or belief, one specific personal receipt (what Rahul got wrong or did), close on the mechanism. No question hooks, no hype, no service-business register.
3. Write a **spine** into `Work/posts/drafts/YYYY-MM-DD-<slug>.md` with `status: awaiting-rough-draft`: 4 to 6 bullets, each a fact from the note (with the note section it came from), plus 2 or 3 prompts for the personal receipt ("what did you assume before reading it? what changed?"). Bullets only, no prose.
4. Ask Rahul for the rough draft: about 2 minutes of typing or a voice-note transcript from the spine, ugly is fine, his words. Stop here until it arrives. If he says he has no time, say plainly that a fully AI-written post will score as AI on detectors, and only continue in `anti-ai` DETECTOR mode (discourse fracture) if he still wants it.

## Pass 2: interleave and check (after the rough draft arrives)

5. **Interleave** per `.claude/skills/anti-ai/SKILL.md` Recipe 1: keep his opening sentence verbatim, keep every one of his sentences verbatim (no grammar fixes, no smoothing), add Claude sentences only between his, never two Claude sentences in a row, Claude under about 40% of the words. Claude's sentences carry the spine facts and the mechanism. This skill counts as the explicit invocation the anti-ai skill requires.
6. Mark which sentences are his and which are Claude's (frontmatter or a comment block in the draft file), so later edits do not paraphrase his away.
7. Make two versions from the same material: LinkedIn (short stanzas, one beat per line or two, blank line between) and X (single post or short thread, cut from the LinkedIn version, his sentences still verbatim where they fit).
8. **Run `de-slop`** (`.claude/skills/de-slop/SKILL.md`) with these checks: AI writing tells, Voice, Readability, Consistency, Artifacts, plus Factual accuracy if the post makes claims. Company fit is retired and never fires. anti-ai and de-slop check different things, so both run, every time. If de-slop flags a sentence Rahul wrote, tell him and let him decide. Never rewrite his sentence yourself.
9. **Save** the draft in `Work/posts/drafts/` with frontmatter: `status: draft`, `angle`, `study-note`, the `anti-ai` mode and AI-word share, the `de-slop` verdict. Set the angle's status in `angles.md` to `drafted`.
10. **Present** the draft and the scorecard. Ask for sign-off. Nothing is posted by this skill.
11. **After Rahul posts it**, move the file to `Work/posts/shipped/`, add the date and URL, set the angle status to `shipped`.

## Rules

- Draft only. Never publish, never schedule.
- No em dashes anywhere.
- No numbers, results, clients, or outcomes that are not in the study note. There are no clients. Say so plainly if it matters.
- Never write a sentence and present it as Rahul's. Every sentence in the draft is labeled his or Claude's.
- Detectors retrain. Re-test important posts on a detector (Pangram) before relying on the score.
