---
name: condense
description: Condense a large source (chat export, transcript, document, paste) into one Markdown file of direct single lines, tables and numbered lists, with filler and clutter removed and no information lost. Use when Rahul says "condense", "/condense" or asks to compress something into actionable information. Not for study notes (use study) or strategic reads (use sharp-analysis).
---

# Condense

Cut words, never items. A condensed file is the same knowledge in fewer words, not a summary.

## Input

- A file, a zip of a chat export, a link or pasted text.
- Check it is complete first: a web clipping that starts with "Loading older messages" or shows fewer messages than the export is partial. Ask only then; otherwise ask nothing and run.

## Steps

1. Read the whole source before writing. A long source is read in parts with nothing skipped.
2. List every topic, including where it comes back later.
3. Count what can be counted: tasks, steps, tools, items per section.
4. Settle each topic: where direction changed, keep the latest agreed position and name the replaced one in the left-out list. Merge repeats.
5. Write the file. For long lists and tables, extract them with a script from the source so no row is retyped or lost.
6. Check: counts match the source per section; every topic from step 2 is in the file, in side topics or in left out.

## Writing rules

- Direct single lines. No paragraphs of explanation.
- Tables for items with the same fields, numbered lists for order, bullets for the rest.
- A reason stays only when it changes how Rahul would act, in the same line.
- Keep every number, name, tool, decision, rule, example and open action.
- No added opinions, ratings or advice. A blank cell stays blank.
- Advice and figures stay marked as the speaker's or the assistant's, not as fact.
- Lengths follow the content. Never even out items across sections.
- Plain names for codes and short forms (a task is a number inside its section, not "S01"). No em dashes.

## Output shape

1. Title, source, one line on what the source is.
2. Decisions and current position.
3. Actions and next steps.
4. The body, in the order it would be used.
5. Side topics: useful things outside the main subject.
6. Left out: each dropped thing and why, one line each.

Skip a section that has nothing.

## Where it goes

`Work/condensed/<title>.md`
