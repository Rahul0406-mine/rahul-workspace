# Plan: Building Archive

This plan moves finished build folders out of `Building/` into `archive/Building Archive/`, so they can still be looked up but no longer get in the way.

## Context

`Building/` has 25 folders, and 6 of them are fully placed. They stayed because the Building workflow decision (decisions.jsonl, id DEC-043) says a staged copy is deleted only after Rahul says yes, and that yes was never asked for. Rahul wants placed work kept for reference and moved out of the way.

## Goal, output, done

- **Goal:** `Building/` holds only work that is open.
- **Output:** a new folder `archive/Building Archive/`, a new decision that replaces the Building workflow decision, an updated CLAUDE.md Execute rule, a new entry in `archive/archive.yaml`, and updated `workspace.yaml` entries.
- **Done:** the six fully placed folders sit in `archive/Building Archive/`, none of them is left in `Building/`, the rule is live in CLAUDE.md, and the access rules and workspace map point to the new paths.

## The new rule (one decision, replaces the Building workflow decision)

Same as today: new or changed files are built in `Building/<task>/` with a `placement.yaml`, they move to their live path when Rahul says "place them", and records are updated in place. What changes: once every file in a folder is placed, or is a record kept only for reference, the whole folder moves to `archive/Building Archive/<task>/` right after placing, with no extra yes needed. A folder that still has a staged file stays in `Building/`. A research or report folder that never gets placed moves when Rahul says it is done. Archived copies are snapshots, and the live file is always the real one.

## Folders that move now

daily-challenge, handy-pause-media, jev-plugins, model-role-router, parallel-wrap-up, work-report.

These stay in `Building/`: idle-wrap-up-fix (three files still staged), jev-tools-fix (the model id patch waits for Rahul's yes), jev-router-patch (live, but has to be applied again after every npm update), and every folder still in progress.

## Steps

1. **Records lock and new decision.** Run `scripts/records.ps1 lock`, get the new id from `records.ps1 add-decision`, and append the rule above with `supersedes` set to the Building workflow decision. Move the old line to `archive/records/decisions-archive.jsonl`. Append only; that file is not read.
2. **Stage the rule changes** in `Building/building-archive/` with a `placement.yaml`:
   - `CLAUDE.md`: the Execute bullet on Building gets one more sentence with the new rule.
   - `archive/archive.yaml`: a new folder entry `archive/Building Archive/` with access on request, purpose "placed build folders, kept as the record", useful for "checking how a placed file was built or tested".
3. **Rahul reviews and says "place them".** Copy the two files to their live paths.
4. **Move the six folders** with `Move-Item` to `archive/Building Archive/`. Check first that nothing is open or locked.
5. **Update `workspace.yaml`:** each `Building/<task>/` entry for the five listed folders changes its key to `archive/Building Archive/<task>/` (handy-pause-media has no entry, so add a short one), and the archive section gets the new folder.
6. **Follow the new rule on this task:** `Building/building-archive/` moves to the archive itself once it is placed.
7. **Record:** this chat's `state.yaml` (plan, checklist, decision id), and save this plan as `chats/2026-10-16-building-archive/plan-building-archive.md`. HANDOFF gets one line under Workspace, written at wrap-up.

## Files read

decisions.jsonl, workspace.yaml, archive/archive.yaml, CLAUDE.md, every `Building/*/placement.yaml` (already read).

## Known

- Each folder's placement status, from its `placement.yaml`.
- Live files (CLAUDE.md, commands, skills, `routing.yaml`, `settings.json`) do not point to the six folder paths. Only `workspace.yaml` and old chat records do, and old chat records stay as written.
- The CLAUDE.md Execute bullet is the only rule text that describes placing.

## Assumptions (shown in the side panel)

- Done research folders move only on Rahul's word, not automatically.
- The parallel-wrap-up sandbox test script goes into the archive with its folder.
- The CLAUDE.md and `archive.yaml` edits are staged first. The decision and `workspace.yaml` are records, so they are edited in place.

## Method source

This copies how the workspace already archives things: `archive/records/` for replaced decisions and `archive/chats-empty/` for blank chat folders, each with an entry in `archive.yaml`. Nothing here is built from scratch.

## Check

- `Get-ChildItem Building` shows none of the six folders.
- `Get-ChildItem "archive/Building Archive"` shows all six, each with its `placement.yaml`.
- Search `workspace.yaml` for `Building/<each of the six>` and get no hits.
- The `decisions.jsonl` line parses as JSON and its `supersedes` points to the Building workflow decision.
