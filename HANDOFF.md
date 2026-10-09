---
created: 2026-08-02T17:11
updated: 2026-10-06T19:30
---
# HANDOFF

Local, project-scoped handoff doc. Read this at the start of a session. Current state only, overwritten each time. Session detail lives in `handovers/`.

## What Was Just Done (2026-10-08, harness gates + tools)

- **Harness made checkable.** New `.claude/harness/`: `gates.yaml` (G0 to G5, single source for gates), `contract.schema.json` + `output.schema.json`, `validate_run.py` (blocks on empty fields, PASS without evidence, missing HANDOFF update, em dashes), `flow.md` (block diagram). Records go in `.claude/harness/runs/<id>/`. Hooks NOT wired yet: Rahul reviews first.
- **Format split agreed:** Markdown for instructions I read, YAML for config Rahul edits, JSON for machine records (schema-checked), Python/JS for pipelines and validators. Gates run per task, not per message.
- **Audit of this session:** brief, task loop, HANDOFF close, and "deletes are Rahul's" were all skipped. Cause: gates were prose with nothing checking them.
- **ACE Music API** (AI music for Remotion videos): key in `.env`, script `Video Editor/scripts/acemusic.py`, notes in `.claude/TOOLS-REGISTRY.md` item 10. Test track `Video Editor/remotion-app/public/music/test-60s.mp3`, not yet listened to.
- **MCP pruned.** Workspace `.mcp.json` keeps sequential-thinking, context7, exa, sgai, tavily, composio. Removed miro-mcp, google-workspace, notion-raw. Global `settings.json`: unused servers removed, 3 local plugins disabled. Backup: `E:\.claude\backups\mcp-prune-2026-10-08\`.
- **STE draft** of the study skill: `.claude/skills/study/SKILL.ste.md` (not live).
- **Review document** for Rahul to print: `Work/reviews/2026-10-08-workspace-harness-review.docx` (24 pages). Covers file types, target layout, prompt-to-reply flow, merged gate set G0 to G7, 7 task types, code pseudo code, 21 gaps, 15 decisions (D1 to D15). **Building is paused until Rahul returns the marked copy.**
- **Review document 2** (2026-10-09): `Work/reviews/2026-10-09-templates-and-toolkit.docx` + `.pdf` (15 pages). Structure-only templates for every file type, agent format (Markdown + frontmatter), task memory design (`tasks/<id>/`, state.md, compaction hooks), workspace-local session-save + backfill, code pseudo code, full inventory, tool control layer (tools.yaml), decisions D16 to D26.
- Chat log retention set to 99999 days in `E:\.claude\settings.json` and `C:\Users\DELL\.claude\settings.json` (backups in `E:\.claude\backups\`). 108 logs kept, oldest 2026-07-14.
- Found: the 10-06 evening session (a112fba2) designed G0 to G7 and 6 task types in chat only. The 10-08 gates.yaml reused the IDs with different meanings. The doc proposes the merge.

## Earlier (2026-10-06, job radar)

Full detail: `handovers/2026-10-06-job-radar.md`. Runbook: `Work/job-radar/README.md`.

- Explained `repos/marketinguys/awesome-gtm-engineering`. It covers marketing measurement (tracking, attribution, data stack), not the outbound GTM Engineer role.
- Studied the Exa GTM Toolkit and confirmed our Exa key works. Note: `Second Brain/study/article--exa-gtm-toolkit.md`, angles A4 to A6.
- Built `Work/job-radar/`, a daily digest of GTM roles plus freshly funded startups:
  - **Funding news:** Exa (1 call), RSS (TechCrunch, Crunchbase News, Tech.eu, Sifted), and gated browser pages (EU-Startups, FinSMEs, YC Launches)
  - **Jobs:** Exa (4 calls), X and Reddit through opencli, GTM Pulse feed
  - **Real dates and remote flags** from the ATS APIs (Ashby, Greenhouse, Lever)
  - **Watchlist:** 69 companies, re-polled each run for new GTM roles
- Hard gates in `gates.py`: read-only whitelist, daily caps, random waits, one tab, 09:00 to 22:00, 24h lockout on any block signal.
- Exa cost about $0.10 per run, down from about $0.20.
- Drew the full funnel. It ends at the digest today. Nothing after it is built.

**Goal contribution:** engine step 2. Leads now arrive daily; none turned into a playbook or application yet.

## Key Decisions

- **LinkedIn is searched by hand.** The radar does not touch it. Why: account-ban risk, and LinkedIn's user agreement bans scraping extensions whatever the pacing.
- **Onsite and hybrid roles stay in the digest, tagged.** Why: Rahul's call; the target is remote, but visibility is kept.
- **Newsletters dropped.** Why: signups were blocked (business email or account required), and their content mostly overlaps feeds we already read.
- **Exa only finds companies; free APIs watch them.** Why: Exa has no dates for ATS and LinkedIn pages and no X or Reddit coverage, while the ATS APIs are free and are ground truth.
- **Schedule deferred.** Rahul decides later.

## Learnings

- Ashby `isRemote` is true for hybrid roles. Use `workplaceType`. Vocca looked remote and is 3 to 4 days in a Paris office.
- Ashby's API returns 403 to the default Python User-Agent.
- opencli prints an update notice after its JSON. Parse with `raw_decode`, or a site gets falsely locked out.
- Reddit `.json` endpoints have been blocked since 2026-05-30.
- Never send Rahul's email in request headers. I did it once, to 12 sites, and flagged it.

## What's Next

1. Rahul reviews the funnel diagram and answers the post-digest questions:
   - qualify rules
   - tracker location
   - playbooks per week
   - who to contact
   - outreach channel
   - follow-up rules
2. Then build: qualify, then tracker, then pick, then reuse the dream100 pipeline for the playbook.
3. Run `python -I Work/job-radar/radar.py` daily, between 09:00 and 22:00.

## Open Items

- Harness: wire hooks (task detect on prompt, `validate_run.py` on stop) after Rahul approves `gates.yaml` and schemas. Then pilot on the first post-BENCH company.
- Harness: task types were defined on 10-06 (chat only). The review doc proposes 7 types. `task_type` is free text until Rahul decides (D2).
- Assivo pilot (sessions 24868c95 on 10-06, 542fed91 on 10-07; files in `Work/playbooks/assivo/`) was never logged here. Status unknown. Rahul to say where it stands (D7).
- Harness: decide if `.claude/harness/runs/` is committed or gitignored.
- Rahul to disable unused claude.ai connectors and synced plugins in claude.ai settings (they cannot be removed locally).
- ACE test track: Rahul to listen and confirm no vocals.
- STE study skill: keep as draft, make live, or hybrid. Rahul's call.

- Google search through opencli: "Navigation rejected", not diagnosed.
- EU-Startups gave 0 rounds on the first read. Check the next digest.
- Chrome extension update (v1.0.21 to v1.0.24) is Rahul's manual step.
- VC job boards (Sequoia, GTMfund, a16z) need the browser. Not wired in.
- JobsPipe key needs rotating. JobSpy (in `.venv-jobtools/`) is not wired into the radar.
- `digest.yaml` at the workspace root: origin not checked this session.
- Git: this session's files are uncommitted. Committing is Rahul's.

Pointer: `handovers/2026-10-06-job-radar.md`
