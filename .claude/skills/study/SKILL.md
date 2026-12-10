---
name: study
description: Turn one source (URL, repo, video, paste) into one study note plus 3 post angles. Use when Rahul says "study this", "/study <source>", or hands over a link or repo to learn from. Writes to Brain/MACHINE/knowledge/study/ and Work/content-creation/angles.md. Enforces "find who already did it, copy it, do it 1% better".
---

# Study

Objective 1 of the year-end goals: study GTM engineering in depth and turn the learning into public content. This skill is the loop that makes that happen. One source in, one note plus 3 post angles out.

## Input

- A source: URL, YouTube link, local repo path (repo snapshots are in `.machine/archive/repos/`, index in `repos.yaml` there), file, or pasted text.
- A raw capture already sitting in `Brain/MACHINE/knowledge/study/` (frontmatter `status: resource, studied when a task uses it`) counts as a source too. These are verbatim text pulled in for later use, not finished study notes. A resource sits in that state indefinitely until a task actually runs this skill against it; being unread is not a problem to flag or a backlog to clear. When this skill processes one, turn its `status` to `studied` and add `studied` (date) to the frontmatter, then continue at step 3.
- Optional lane: B2B cold-email/ops, or SaaS GTM. If not stated, infer it and print the guess.

## Steps

1. **Extract with configured tools first, not the Browser pane.**
   - Web page: WebFetch, or exa / tavily / sgai (see `.claude/tools/tools.yaml` if a tool is not loaded).
   - YouTube: `yt-dlp --write-auto-sub --skip-download` for the transcript. If no captions exist, ask Rahul for notes. Never guess at the content.
   - Repo or file: Read it directly. Read the parts that answer the note's questions, not the whole repo.
2. **Check for an existing note.** Read `Brain/MACHINE/knowledge/index.md`, grep `Brain/MACHINE/knowledge/study/` for the source or concept. If a note exists, update it and say what changed. Never write a second note for the same thing.
3. **Write the note** to `Brain/MACHINE/knowledge/study/<type>--<kebab-slug>.md` (types: `repo`, `video`, `article`, `person`, `concept`). Frontmatter: `source`, `type`, `lane`, `studied` (date), `last-verified` (date). Body sections, in this order:
   - **What it is**: 2 to 3 lines.
   - **Who already did it**: the person or team, what they actually did, the evidence (quote or file path with location).
   - **What to copy**: the specific moves worth taking as-is.
   - **The 1% better**: where Rahul can improve on it, one concrete change.
   - **Unsure / unverified**: claims not checked, labeled plainly.
4. **Write 3 post angles** by appending to `Work/content-creation/angles.md`. Each angle: one sentence, a link to the study note, a format guess (text, carousel, or video), status `idea`. Each angle must trace to something Rahul studied, learned, or got wrong. No manufactured content.
5. **Update the catalog.** One line under `study/` in `Brain/MACHINE/knowledge/index.md`. Append one line to `Brain/MACHINE/knowledge/log.md`.
6. **Report short**: note path, the 3 angles, anything unverified.

## Rules

- Never invent. Every claim traces to the source. Unknown stays labeled unknown.
- Inspiration comes from what successful people already did, not from thin air.
- No em dashes anywhere in the note or angles.
- This skill does not draft posts. Drafting is the `draft-post` skill.
