---
name: dump-to-tasks
description: Turn one of Rahul's thought dumps in Super Productivity into a numbered tree of tasks and subtasks with tags, shown first and created on his yes. Use when Rahul says "/dump-to-tasks", "process my dump", "process my notes" or "go through the unread notes".
---

# Dump to tasks

Rahul writes a thought dump as a Super Productivity task tagged `notes` and `unread` (text in the title or the notes). This skill turns it into real tasks. Vocabulary is Super Productivity's: project, task, subtask, tag. Never "topic" or "category".

## Steps

1. Run `sp dump list`. It returns the dumps (tagged notes and unread), all project names and all tag names. If it says a tag is missing, tell Rahul which to create (`notes`, `unread`, `read`) and stop.
2. Read each dump fully. Find what he is asking for (the goal), then every action that moves toward it. Ask no questions unless the goal is unclear.
3. Build the tree: a numbered list of tasks, each with subtasks (one level only; a subtask that has its own subtasks becomes a main task, sp-dump does this by itself, and missing tags are created through the app window). Each item is one action starting with a verb ("Pick a company", "Find the founder and heads of department", "Find business context: audience, product, goal"). Order them by what blocks what.
4. Project: pick an existing project from the list. If none fits, propose a name and ask Rahul to create it.
5. Tags: reuse existing tags first. Propose a new tag only when it will map tasks across projects (a kind of work such as `research` or `outreach`, never a one-off). New tags are created by Rahul in the app; the API cannot create them. List them separately: "new tags to create".
6. Show Rahul the tree: number, title, project, tags, subtasks. Stop. Wait for his yes or edits.
7. On yes: write the tree to the scratchpad as JSON (format in the `sp help`), run `sp dump check <file>`, fix anything it reports, then `create <file>`. Create marks the dump `read` (removes `unread`) when everything was made.
8. Report: how many tasks and subtasks were created, and anything that failed.

## Rules
- Draft first, create after yes. Nothing is created before Rahul sees the tree.
- A subtask inherits the project of its parent. Subtask tags are set after creation by the script.
- Do not delete or rewrite the dump itself; it stays as the record.
- Do not read or touch other tasks.
