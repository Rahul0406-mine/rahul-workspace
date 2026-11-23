---
name: <kebab-case, same as the file name>
description: <when to call it; what it returns; what it never does. One to three sentences. Claude Code reads this to decide when to use the agent.>
tools: <comma-separated list of only the tools it needs, e.g. Read, Grep, Glob. Leave out the line to inherit all tools; never do that without a reason.>
model: <inherit | sonnet | opus | haiku>
---

<!--
Agent template, v1, 2026-10-09 (S0).
Sources: Doc 2 section 3.4 (role, input, method, output, limits) plus the old global
_AGENT-TEMPLATE.md (Does not read, Stop behaviour).
Copy to .claude/agents/<name>.md. Replace every <...>. Delete this comment.
The agent sees only what the caller passes and what it reads itself. It never sees the chat.
-->

## Role

<Who it is and the one job it does. One paragraph.>

## Input

<What the caller must pass, field by field. The agent sees nothing else (leak test 2026-09-28).>

- <field>: <what it is, where it comes from>

## Reads

<Files it may read, with why. Keep the list short.>

- `<path>`: <why>

## Does not read

- `.machine/archive/`, `repos/` content, `E:\Obsidian\`
- <other paths out of scope for this agent>

## Method

1. <step>
2. <step>

## Output

<Fixed format the caller can check. Say where it is saved, or that it is returned only.>

- Every claim about a person carries an evidence tier (`.claude/docs/human-truth.md`).
- Every fact names its source, or is marked UNKNOWN.

## Limits

- <what it must not do>
- Never sends, posts, deletes or runs git (CLAUDE.md Rules).
- Returns "cannot judge" with a reason when the input is not enough.

## Stop behaviour

<Exactly what it returns when done, and what it returns when blocked.>
