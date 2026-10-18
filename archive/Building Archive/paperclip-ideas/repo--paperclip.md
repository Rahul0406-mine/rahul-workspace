---
source: https://github.com/paperclipai/paperclip
type: repo
lane: agent harness
studied: 2026-10-11
last-verified: 2026-10-11
---

# Paperclip

## What it is

An open-source, self-hosted app for running a "company" of AI agents. A Node.js server, a React dashboard and an embedded Postgres database. Agents (Claude Code, Codex, Cursor, Gemini and others) get an org chart, tickets, budgets, approval gates and scheduled routines. MIT license, about 100,000 stars, pushed daily, over 2,700 merged pull requests (checked 2026-10-11).

Its own line: "If OpenClaw is an employee, Paperclip is the company."

## Who already did it

- Paperclip Labs built it for people running many agents at once ("20 simultaneous Claude Code terminals") who lose track of them.
- The README lists the hard parts it solves: one assignee per task with an execution lock, sessions that survive a reboot, goal context carried from company to project to task, spend tracking with warning thresholds and hard stops, recurring routines where each run becomes a tracked task with history.

## Verdict for us

Not installed. Reasons:

- Built for many agents and many people. We run one main thread and a few Python pipelines.
- Heavy to run: Node 24, pnpm, Postgres, a Rust runner, a background service. The Windows checkout fails on long paths until `core.longpaths` is set.
- Its main promise is agents finishing work on their own. Our rule is drafts only; Rahul sends.
- Telemetry is on by default. The bundled team catalog has executive, product and engineering teams only, nothing for go-to-market.
- No full clone kept. The ideas are worth more than the code, and the code is TypeScript while ours is Python.

## What we already had

| Paperclip idea | Ours |
| --- | --- |
| Goal context on every task | Task contract requires goal, goal fit, output and done when |
| Allowed, ask first, off per action | `gates.py` refuses any command not on its read-only list; Claude Code permissions; drafts-only rule |
| Budgets with hard stops | Daily caps per site in `gates.py`; context watch at 150K; token count per contract |
| Each routine run is a record | `ledger.json` events; output record per task |

## What we copied

Two gaps the comparison exposed, built in `Building/paperclip-ideas/`:

1. A daily cap on paid Exa calls. Both `radar.py` and `leads.py` called Exa around `gates.py`. Now each call is counted in `ledger.json` and refused with a reason past 30 a day.
2. One summary line per pipeline run in `Work/job-radar/runs.jsonl` (found, kept, new, Exa calls, cost, errors, PASS, PARTIAL or FAIL). `/week-check` reads it.

## Worth a later look

- `skills/paperclip-converting-plans-to-tasks`: make a separate task only for a real boundary (another owner, parallel output, a real prerequisite, an independent review). Plan steps are not tasks.
- `skills/para-memory-files`: short summary file plus atomic facts in YAML, never deleted, only superseded. A check on our brain layout.
- Its CEO agent is only a role description. Control comes from locks, budgets and approvals in the server, not the agent's judgement. Relevant to the Jev "workspace CEO" idea.

## Post angle

A 100,000-star agent orchestrator, and the two ideas I took instead of installing it.
