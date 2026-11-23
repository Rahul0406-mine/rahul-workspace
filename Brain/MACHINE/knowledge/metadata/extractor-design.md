# Extractor design

Goal: every item gets project, topic and subtags when it is made, so nothing is sorted afterward and an agent loads only what the job needs. Vocabulary lives in `metadata.yaml` at the workspace root. Built as `scripts/meta.py`.

## What it is
A small script. Rules decide first. When rules give nothing, the script returns `unfiled` with the vocabulary, and the main session hands that one item to the reader agent (Haiku), which must choose from the vocabulary. A script cannot call an agent itself.

## When it runs
1. **Chat start:** from Rahul's first message and the chat folder, propose project and topic for `session.yaml`; Rahul confirms in one line.
2. **Every record write:** `records.py add-decision` and `add-parked` fill project and topic through the extractor. A missing value does not block the write; the record is marked `unfiled` (Rahul's answer: not strict).
3. **New file** in `Brain/MACHINE/knowledge`, `Building/<task>/` or `Work/`: frontmatter or `placement.yaml` gets the fields.
4. **Wrap-up:** lists everything unfiled or proposed, for approval.

## How it decides
1. Rules first: the path (Work/job-hunt/job-radar means job-hunt, discovery-filtering), the chat's project, id prefixes, the plan the item serves, the overlap rule (machine itself is os, how the workspace works is workspace).
2. Reader agent fallback only when rules give nothing; it picks from the vocabulary or returns unfiled with a proposed new value.
3. It never invents a project or topic. New subtags are proposed, not saved, until approved.

## Links
`serves` holds the id of the plan or decision the item feeds. Walking `serves` up reaches a project and its outcome sentence.

## Loading context
`scripts/meta.py context <project> [topic]` returns only the matching items from a generated index, `metadata-index.jsonl`, instead of whole files.

## How tags reach other tools
- Obsidian: frontmatter properties project, topic, tags.
- Colanode and Twenty: views only until the write interface is tested (parked).
- Super Productivity: project name only.

## Settled by Rahul, 2026-11-06
Sixth job-hunt topic `screening`; fourth project named `os`; topic lists kept; subtag facets company, tool, skill, person, keyword; not strict; tag new work only (no back-fill); Haiku is the reader.
