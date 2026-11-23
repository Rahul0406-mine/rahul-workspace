---
name: study
description: Turn one source (URL, repo, video, paste) into one study note and 3 post angles. Use when Rahul says "study this" or "/study <source>", or gives a link or repo to learn from. Writes to brain/MACHINE/knowledge/study/ and Work/content-creation/angles.md.
---

# Study

Purpose: Study GTM engineering. Make public content from what you learn. One source goes in. One note and 3 post angles come out.

## Warnings

- Do not invent facts. Each claim must come from the source.
- If you do not know a fact, write "unknown".
- Do not use em dashes.
- Do not write posts. The `draft-post` skill writes posts.
- Do not use the Browser pane to extract content. Use the tools in step 1.

## Input

- One source. Accepted types: URL, YouTube link, file, pasted text, local repo path. Repos to study are in `repos/`. Verdicts are in `repos/README.md`.
- A raw capture in `brain/MACHINE/knowledge/study/` is also a source. A raw capture has this frontmatter: `status: resource, studied when a task uses it`.
  - Do not report unread raw captures as a problem.
  - When you process a raw capture, set `status` to `studied`. Add `studied: <date>` to the frontmatter. Then go to step 3.
- Lane (optional). Values: "B2B cold-email/ops" or "SaaS GTM". If Rahul does not give the lane, select one. Show your selection in the report.

## Steps

1. Extract the content.
   - Web page: use WebFetch, exa, tavily, or sgai. If a tool is not loaded, read `.claude/TOOLS-REGISTRY.md`.
   - YouTube video: run `yt-dlp --write-auto-sub --skip-download` to get the transcript. If the video has no captions, ask Rahul for notes. Do not guess the content.
   - Repo or file: read it. Read only the parts that answer the note sections in step 3.
2. Find existing notes.
   - Read `brain/MACHINE/knowledge/index.md`.
   - Search `brain/MACHINE/knowledge/study/` for the source name and the concept name.
   - If a note exists, update that note. Tell Rahul what you changed. Do not write a second note.
3. Write the note.
   - Path: `brain/MACHINE/knowledge/study/<type>--<kebab-slug>.md`.
   - Type values: `repo`, `video`, `article`, `person`, `concept`.
   - Frontmatter fields: `source`, `type`, `lane`, `studied` (date), `last-verified` (date).
   - Write these sections in this sequence:
     1. **What it is**: 2 or 3 lines.
     2. **Who already did it**: the person or team. What they did. The evidence: a quote, or a file path and location.
     3. **What to copy**: the specific actions to use without change.
     4. **The 1% better**: one specific change that makes it better for Rahul.
     5. **Unsure / unverified**: each claim you did not verify. Label each one.
4. Write 3 post angles.
   - Add them to the end of `Work/content-creation/angles.md`.
   - Each angle has 4 parts: one sentence, a link to the note, a format (text, carousel, or video), and status `idea`.
   - Each angle must come from something Rahul studied, learned, or did wrong. Do not make up angles.
5. Update the catalog.
   - Add one line under `study/` in `brain/MACHINE/knowledge/index.md`.
   - Add one line to the end of `brain/MACHINE/knowledge/log.md`.
6. Report. Give 3 items:
   - The note path.
   - The 3 angles.
   - The claims you did not verify.
