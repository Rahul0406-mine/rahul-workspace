# Workspace Reset: Knowledge section + Execution section, one home per fact

## Context

Rahul asked for a judgment of the workspace against HARNESS.md. Audit result: 0 of 6 pillars clean (5 FAIL, provenance UNKNOWN). Second Brain is a 1 GB reading library with no loop feeding or draining it, and nothing is built for the two objectives that matter most (study to content, posting). Rahul confirmed the direction via questions; this plan encodes his answers. Nothing has been changed yet.

## Decisions confirmed by Rahul
- Layout: **Second Brain (knowledge only, 3 folders) + new top-level `Work/` (execution outputs)**. Skills/agents stay in `.claude/`.
- Live threads: **Carousel Creator, Video Editor (Remotion), BENCH playbook**. Apify sourcing pipeline is archived.
- Bulk: repos move outside the workspace (re-clonable), web-articles archived.
- Scope: **workspace only**. Global `E:\.claude\` untouched; conflicts are listed at the end for Rahul.
- Dead files go to `Old/` (never deleted, never read).

## Harness baseline (before)

| Pillar | Score | Main cause |
|---|---|---|
| 1 Signal-to-noise | FAIL | 1 GB repos, 373 scraped pages, 35 KB CLAUDE.md, ~9/12 dead plans |
| 2 Freshness vs cadence | FAIL | wiki stale since 08-28, no posts logged |
| 3 Single source of truth | FAIL | de-slop x2, 3 carousel files x2, HARNESS says Dream 100 on hold, CLAUDE.md says wiki empty and Session Handoff/ exists |
| 4 Retrieval | FAIL | anti-ai not in `/` list, index says 14 repos, 7 exist |
| 5 Provenance | UNKNOWN | log.md exists; one page reconstructed from an unsaved session |
| 6 Goal-alignment | FAIL | objectives 1 and 2 have almost no artifacts |

## Target structure

```
E:\Rahul Workspace\
  CLAUDE.md                  ~5 KB: pivot, 3 objectives, standing rules, git flow, pointers
  HANDOFF.md                 current state only (fixed stale claims)
  handovers\                 unchanged
  Second Brain\              KNOWLEDGE (read, learn, reference; nothing ships from here)
    index.md                 one catalog for all 3 folders (replaces wiki/index.md + log.md + wiki/CLAUDE.md)
    study\                   objective 1: one note per source/concept studied
    dream100-research\       objective 3 inputs: BENCH Phase 1 research, Posting Machine AI, scoring framework, job-source stack, stage-zero findings
    reference\               external/static: ask-ai-what-do-you-think, repo landscape index, saved technique notes
  Work\                      EXECUTION (things that ship)
    posts\                   objective 2: angles.md, drafts\, shipped\
    playbooks\               objective 3 outputs: BENCH playbook, outreach artifact, Boards\BENCH canvas
  Carousel Creator\          execution tool, stays in place (own CLAUDE.md/TASTE.md)
  Video Editor\              execution tool, stays in place (path is a standing rule)
  .claude\
    HARNESS.md               pillar 6 wording fixed
    TOOLS-REGISTRY.md        MCP/API setup lore moved out of CLAUDE.md, read on demand
    skills\                  anti-ai (flattened), de-slop (minus company-fit), simulate-perspectives, sharp-analysis, + new: study, draft-post
    commands\week-check.md       project override: runs the 6-pillar check + reports sources studied / posts drafted / posts shipped
    plans\                   only live plans
```

Test for where a file lives: does it produce an output someone else sees? Yes = `Work/`. No = `Second Brain/`.

## Steps (order matters, each reversible)

Branch first: `refactor-workspace-two-section-layout`. Per project git rules: files may be written on plan approval, **nothing committed until Rahul says so**. First action after approval: move this plan to `E:\Rahul Workspace\.claude\plans\workspace-reset-two-section-layout.md`.

**1. Weight (no judgment calls)**
- `Second Brain\repos\` -> `E:\Reference\gtm-repos\` (outside workspace). `.gitignore` entry for `Second Brain/repos/` removed.
- `Second Brain\web-articles\`, `raw\inbox\processed\` (81 files), `raw\research\IDENTITY\` (retired company), `sources\` -> `Old\Old (2026-09-24)\`.
- Dead skills/agent/plans: `.claude\templates\`, `skills\icp-research\`, `skills\content-pillar-research\`, `skills\Research\`, `skills\de-slop\references\checks\company-fit.md`, `agents\market-research-agent.md`, ~9 dead plans, `.claude\WORKFLOW-LOG.md` -> `Old\Old (2026-09-24)\`. Keep `board-of-advisers` for now, flag as unused.
- Root clutter: `TaskNotes\`, `.wrangler\`, `.obsidian\` -> `Old\Old (2026-09-24)\`. Apify handover + related wiki pages tagged archived (handover file itself stays in `handovers\` for history).

**2. Collapse Second Brain to 3 folders**
- `raw\dream100\` + `wiki\concepts\{dream100-pipeline,dream100-scoring-framework,gtm-job-source-stack,stage-zero-findings}.md` + `wiki\companies\posting-machine-ai.md` + `raw\research\2026-08-28-stage-zero-research\` -> `dream100-research\`.
- `wiki\concepts\gtm-repo-landscape.md` -> `study\` (fix its "14 repos" claim to match the 7 kept externally). `raw\research\ask-ai-what-do-you-think.md`, `raw\thoughts\jordan-crowford.md` -> `reference\`.
- `wiki\index.md`, `wiki\log.md` merged into one `Second Brain\index.md`. Drop `wiki\CLAUDE.md` rulebook (ingest/lint overhead with no loop).
- Empty folders (`raw\content`, `raw\learning`, `wiki\content-pipeline`, `wiki\sources`) removed.
- `Boards\BENCH\01-one-page-endgame.canvas` -> `Work\playbooks\`.

**3. Build the missing execution layer (2 skills + 1 command, nothing more)**
- `study` skill: source in (URL/repo/video) -> one note in `study\` (what it is, who did it before us, what to copy, the 1% improvement) -> appends 3 post angles to `Work\posts\angles.md`. Enforces the standing rules "study who already did it" and "never invent from thin air".
- `draft-post` skill: pick an angle -> LinkedIn draft + X version in Rahul's voice -> runs `anti-ai` then `de-slop` (ai-writing, voice, readability, consistency, artifacts) -> saves to `Work\posts\drafts\`, status = draft. Never publishes.
- `.claude\commands\week-check.md`: reads `study\` and `Work\posts\`, reports sources studied / drafted / shipped vs cadence, and re-scores the 6 pillars (PASS/FAIL/UNKNOWN). Global `/daily` and `/status` are still business-pulse-flavored (revenue, pipeline) and untouched by this plan; flagged below.
- Flatten `anti-ai` to `.claude\skills\anti-ai\SKILL.md` so it shows in the `/` list.

**4. Context layer**
- Slim `CLAUDE.md` 35 KB -> ~5 KB. Standing rules preserved verbatim (only re-ordered and deduped). All MCP/API setup content moves 1:1 to `.claude\TOOLS-REGISTRY.md`, referenced by one pointer line (keeps the "Tool Registry requirement" intact).
- Fix stale claims: `Session Handoff/`, "wiki empty", `Second Brain/` layout section, `Workspace layout` section, `Local environment boundaries` paths.
- `HARNESS.md` pillar 6: replace "Dream 100: on hold" with the active 2026-09-23 definition.
- `HANDOFF.md`: fix wiki claim, update Next.
- Where two files disagree, the one closest to the source wins; the other becomes a pointer, not a copy.

## Critical files
- `E:\Rahul Workspace\CLAUDE.md`, `HANDOFF.md`, `.claude\HARNESS.md`
- `E:\Rahul Workspace\Second Brain\` (restructure), new `Work\`
- `E:\Rahul Workspace\.claude\skills\` (add `study`, `draft-post`; flatten `anti-ai`)
- Reuse unchanged: `de-slop` core checks, `anti-ai`, `simulate-perspectives`, `sharp-analysis`

## Verification
- File count: workspace (excluding Old, node_modules, .git) drops from ~4.5k to under 400. `Second Brain\` has exactly 3 subfolders plus `index.md`.
- No dead pointers: grep `CLAUDE.md`, `HANDOFF.md`, `HARNESS.md`, `Second Brain\index.md` for `Session Handoff/`, `IDENTITY/`, `raw/`, `wiki/`, `repos/` and confirm zero broken references.
- Duplicate scan: re-run the MD5 duplicate check, expect zero duplicate groups.
- End-to-end test with one real source (suggest `gtm-skills` repo): `study` produces 1 note + 3 angles, `draft-post` produces one draft with both anti-ai and de-slop reports attached. This single pass proves the system runs.
- Re-score the 6 pillars and record the after-score in `HANDOFF.md`. Target: pillars 1, 3, 4, 6 PASS; 2 and 5 PASS or honest UNKNOWN until real cadence exists.
- Video Editor still opens via the "open video editor" rule (path unchanged).

## Left for Rahul (out of scope, global layer)
- `E:\.claude\CLAUDE.md` read-order (7 files) conflicts with this project's narrowed 3-file rule.
- `E:\.claude\MEMORY.md` still describes Carousel and Agency-vertical work.
- `E:\.claude\context-inject.md` is 55 KB.
- Global `/daily`, `/status` skills assume revenue/pipeline for a business that no longer exists.
