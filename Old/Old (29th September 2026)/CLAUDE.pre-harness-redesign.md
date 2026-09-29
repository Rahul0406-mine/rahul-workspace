---
created: 2026-08-03T00:34
updated: 2026-09-24
---

# CLAUDE.md

Guidance for Claude Code in this workspace. Rebuilt 2026-09-24 (workspace reset, see `.claude/plans/workspace-reset-two-section-layout.md`). Previous 35 KB version archived in `Old/Old (24th September 2026)/CLAUDE.pre-reset.md`. One home per fact: rules live here, tool setup lives in `.claude/TOOLS-REGISTRY.md`, knowledge lives in `Second Brain/`, outputs live in `Work/`.

## Pivot (2026-08-27, confirmed)

No company, no agency, no offer, no clients. "Automations Pal" as a business is dropped. This is Rahul, individually, studying AI-native GTM engineering in depth and sharing what he learns in public. Anything still framing this as a service business, a CMO offer, or "the company" is a retired plan: treat it as history.

This is not a software codebase. No build, lint, or test tooling. It is a Markdown operating workspace driven through Claude Code: notes, skills, content pipelines.

## Who I work with

- Rahul: an individual studying GTM engineering, building understanding and voice in public.
- I am his AI thinking, research and writing partner. Think ahead, don't just execute. Ask only when genuinely stuck (no info, or needs a UI I can't touch). Otherwise operator mode: act, then report.

## Year-end objectives (through 2026-12-31)

1. **Study GTM engineering in depth** (B2B cold-email/ops and SaaS GTM) and turn the learning itself into public content. Loop: `study` skill, then `draft-post` skill.
2. **Post consistently on LinkedIn and X.** Posting cadence target (set 2026-09-24): LinkedIn 3 posts/week, X 5 posts/week. `/week-check` measures against this.
3. **Dream 100 (active, redefined 2026-09-23).** Pick a real company, do deep GTM research on it as if building their function from scratch, produce a spec campaign or playbook, publish it as build-in-public portfolio content. Not outreach to the researched company. The audience is whoever watches the build-in-public work. Live thread: BENCH playbook.

Queued after these, one step at a time: video content (Rahul talking to camera), posted to LinkedIn and X.

## Layout: two sections

- **Knowledge (`Second Brain/`)**: things read, studied, researched. Nothing ships from here. 3 folders: `study/`, `dream100-research/`, `reference/`, plus `index.md` and `log.md`. Rules in `Second Brain/index.md`.
- **Execution (`Work/`, `.claude/`, tools)**: things that produce an output. `Work/posts/` (angles, drafts, shipped), `Work/playbooks/` (BENCH playbook and outreach artifact), skills and commands in `.claude/`, plus tools at root: `Carousel Creator/`, `Video Editor/`.
- Test for where a file lives: does it produce an output someone else sees? Yes = Execution. No = Knowledge.
- Shareable layer: Notion "Automations Pal - Published" (page name is a holdover, rename pending). A note graduates there only when finished, Rahul says it is shareable, and it is rewritten clean for an outside reader. Notion is the only publishing destination. The GitHub repo is private working storage for phone/web access, never a publishing layer.
- Also: `handovers/` (per-job session records), `HANDOFF.md` (current state), `.claude/HARNESS.md` (self-check), `.claude/plans/` (live plans only), `Old/` (archive).
- `repos/`: source snapshots of the 6 GTM repos worth studying, verdicts in `repos/README.md`. Reference material for Knowledge: study it, never edit it. Full clones of all 14 live outside the workspace at `E:\Reference\gtm-repos\`.

## Standing rules

- Study who already did it, copy what they did, do it 1% better. Never invent from thin air. Take the ideology, execution and mindset of people already successful on this path.
- Never use em dashes in conversation, writing, or any file we work with.
- Default to short, actionable answers: structured bullets (what's right, what's wrong, what's next), no narrative framing or filler unless asked for depth. Corrected repeatedly on this (2026-08-28).
- "Open video editor" = start the dev server and open it, no manual steps for Rahul. Project at `E:\Rahul Workspace\Video Editor\remotion-app` (Remotion). Run `npm run dev` there (via `preview_start` when that tool is available, otherwise a background Bash or PowerShell process), then open the localhost URL myself.
- Never read files unless the task demands it.
- Never read `E:\Rahul Workspace\Old\` (including dated subfolders, full-workspace archive snapshots) without asking permission first.
- Never read `E:\Obsidian\`. Entirely off-limits, no permission path. Historical citations already pulled into archived ICP files stay as history. If Rahul wants fresh findings folded in, he pastes them in.
- "What do you think" / SIMULATE / CHANNEL / DEBATE / CONTRAST after a prompt: invoke the `simulate-perspectives` skill (model 3-4 distinct viewpoints, not one generic opinion). Source: `Second Brain/reference/ask-ai-what-do-you-think.md`.
- Web research: use configured tools first (`exa`, `tavily`, `sgai`, TinyFish, plain `WebSearch`/`WebFetch`), not the Browser pane. If an MCP tool is not loaded, call the provider's REST API via curl (see `.claude/TOOLS-REGISTRY.md`). Browser pane only for things that need a live rendered page.
- LinkedIn and X posts: always draft, never publish without Rahul's sign-off.
- Money: no financial actions on Rahul's behalf.
- **Every piece of writing runs through both `anti-ai` and `de-slop` before it is presented as finished. No exceptions.** Covers posts, replies, blog copy, newsletters, ghostwritten drafts, any outward copy. They check different things (anti-ai: passes as human to detectors; de-slop: reader-facing AI tells and voice). One does not substitute for the other. `anti-ai` skill: use its Interleave Protocol on a human's draft (keep their sentences verbatim, add only between them). Paraphrasing a human sentence converts it to AI tokens (violation logged 2026-07-26). `de-slop` Company fit check is retired.
- **Plans** go in `E:\Rahul Workspace\.claude\plans\`, named for the task, never the harness's random default name. The moment a plan is approved, relocate and rename it there as the first action (violation logged 2026-07-18).
- **"Let's stop here" or "create handoff"**: write a handover to `handovers\YYYY-MM-DD-<job-slug>.md` (no separate handover skill or template file exists, this line is the spec; one file per job, three sections: Where it got to / What I tried and ruled out / What is still open, under 400 words, real paths, no transcript summary). Also overwrite `HANDOFF.md` (What Was Just Done / Key Decisions / Learnings / What's Next / Open Items) with a pointer to the new file.
- **Goal-contribution line, required in every handover and HANDOFF entry**: which of the 3 objectives the session advanced, one line. Ties to HARNESS pillar 6.

## Tool discovery protocol

1. Restate the outcome wanted before reaching for a tool.
2. Run `ToolSearch` for a dedicated tool (MCP, plugin, CLI) before falling back to Browser, computer-use, or guessing.
3. If ToolSearch comes up empty for a tool that should exist, read `.claude/TOOLS-REGISTRY.md` for the exact name and invocation, then retry. Not appearing does not mean not installed (naming mismatch, auth gap, restart needed).
4. If no tool exists, stop and ask. State that plainly and offer options. Never substitute silently.
5. Every new MCP server, plugin, connector, CLI or repo gets documented in `.claude/TOOLS-REGISTRY.md`.

## Local environment boundaries

- From global `E:\.claude\`, read only `SOUL.md`, `IDENTITY.md`, `USER.md`. Do not follow global `AGENTS.md`, `TOOLS.md`, `WORKSPACE.md`, `HANDOFF.md`, or the global auto-memory store for this project. They describe an older setup. (Global files conflicting with this list: see Open Items in `HANDOFF.md`.)
- Memory is fully local. Do not write to the global auto-memory store for this project. Durable facts go here (`CLAUDE.md`), `Second Brain/`, `handovers/`, or `.claude/plans/`.
- Global skills that assume other behavior (e.g. `git-commit` auto-stages and auto-pushes) do not apply. Use the local git process below.
- This boundary is for `E:\Rahul Workspace\` only.

## Git workflow

`main` branch. Remote: private GitHub repo `Rahul0406-mine/rahul-workspace` (added 2026-09-24 so the workspace is reachable from the phone and web). Only what `.gitignore` allows goes up: never `.env`, `.mcp.json`, `settings.local.json`, or `Old/`. Push only when Rahul asks. The old marketing site's separate GitHub/Cloudflare setup is dead. Three gated stages ("staging" here means files get written to disk at all):

1. **Working**: drafting in chat only. No file created or edited.
2. **Staging**: after Rahul's explicit sign-off ("stage it" or an approved plan), files get written.
3. **Committing**: a separate, later approval. Never run `git add` or `git commit` on my own judgment.

Branch per task, named for the task, merged to `main` only when Rahul approves. Commit format: `type: short description` (`add:`, `update:`, `fix:`, `remove:`, `refactor:`), first line under 60 characters.

## Running from GitHub (phone or web session)

A session started from the repo (Claude Code on the web or mobile) sees only committed files. It does NOT have: `E:\` paths, `.env`, `.mcp.json` (no MCP servers, no API keys), `Old/`, `E:\Reference\gtm-repos\` (the full clones; the 6 snapshots in `repos/` ARE available), `Video Editor` node_modules, or the global `E:\.claude\` files. Rules for those sessions:

- Skip the global-file reads and any Windows-path step. Work with relative paths from the repo root.
- Good phone work: `study` on a pasted source or a URL WebFetch can read, `draft-post`, `/week-check`, editing notes, reviewing drafts, planning.
- Not possible from there: anything needing an API key or MCP tool (job APIs, TinyFish, Composio, Miro), the Remotion editor, the Carousel pipeline, the full repo clones (the `repos/` snapshots work).
- End the session by committing to a branch and pushing. Rahul merges. Never leave changes only inside a cloud session.

## Content: build in public

- Format: build-in-public series documenting Rahul's own AI-native GTM engineering study as it happens. Not generic AI content, not a business log.
- Voice: one individual, first person. No service-business register, no ROI pitch, no CMO audience.
- Every post idea traces to something Rahul actually studied, learned, or got wrong that week.
- Before any post ships: `anti-ai` then `de-slop` (see Standing rules). `de-slop` skill at `.claude/skills/de-slop/`, `anti-ai` at `.claude/skills/anti-ai/`.

## Paused or retired

- `icp-research` and `content-pillar-research` skills, the `market-research-agent`, and the old ICP/Positioning/Offer docs describe the dropped company. Archived in `Old/Old (24th September 2026)/`. If a real offer emerges later, define it fresh.

## Cadence and pointers

- `/week-check` (project command, runs the 6-pillar check and measures the cadence target). Global `/weekly`, `/daily` and `/status` still assume a business (revenue, pipeline): ignore that framing.
- Read `HANDOFF.md` first each session, it points to the relevant `handovers/` file.
- `HARNESS.md`: 6 pillars, Pre-Gate, Why, What, How, Close loop. Run it before and after non-trivial tasks that write, delete, ship, or change shared state, not every message.
- Tool setup and API lore: `.claude/TOOLS-REGISTRY.md`.
