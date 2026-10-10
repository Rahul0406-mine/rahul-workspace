# Backfill raw Tavily JSON for Signal-Bank.md

## Context

`CONTENT/Signal-Bank.md` and its de-slop pass (`Intelligence/de-slop-log.md`, 2026-07-22 entry) are already complete and good — 21 cited pain entries, 20 cited dream entries, category-champion findings, findings fixed. That work is not being redone.

What's missing: the skill (`.claude/skills/content-pillar-research/SKILL.md`, step 2) requires every raw search response to be saved to `Claude Outputs/Linekdin/Research/` as a permanent receipt trail for a future "dug through 50+ sources" build-in-public post. That folder is empty — the searches ran, but responses weren't persisted before this session got interrupted. Rahul confirmed via AskUserQuestion: backfill it now rather than skip.

## Plan

1. Re-run the Tavily REST queries (`api.tavily.com/search`, direct curl, same as the original run — MCP tavily/exa tools still aren't loaded this session) across the same three families already reflected in Signal-Bank.md's citations:
   - Pain: CMO/marketing AI-ROI frustration, board/CFO pressure, tool sprawl and shiny-object syndrome, workflow-adoption resistance, agentic-AI anxiety.
   - Dream: proved-ROI-to-board scenes, workflow-redesign field results, audit case studies, build-in-public trajectory posts.
   - Category-champion: fractional CAIO / AI-workflow-audit / Operator-to-Architect positioning landscape.
2. Save each response as raw JSON to `Claude Outputs/Linekdin/Research/`, one file per query, named `<family>-<short-topic>-2026-07-22.json` (matches the skill's naming convention).
3. No changes to `Signal-Bank.md` itself — this is purely archiving the evidence trail behind work already delivered.

## Verification

Confirm the folder has one JSON file per query run (roughly 12-15 files across the three families) and that a couple spot-checked files contain real Tavily response bodies matching the URLs already cited in `Signal-Bank.md`.
