# Session: B2B SaaS CMO Research Redo - Phase 1 and 2

**Date:** 2026-07-18
**Project:** Automations Pal

---

## What was done this session

1. **Ran `/init`** — rewrote `CLAUDE.md` to reflect the actual workspace (mostly-empty scaffolding, a handful of active docs), not a code project. Documented folder structure and pointers.
2. **First ICP rebuild attempt (superseded)** — built `.claude/skills/icp-research/SKILL.md` and rewrote `IDENTITY/ICP/` (replacing the old 6 tiny files from the prior session with `ICP.md` + `Vocabulary.md`) around a hypothesis-ranked model: agency vertical (from the live Polsia pipeline round) vs. the broad Founder-Context umbrella, scored 17/20 vs 9/20.
3. **Corrected — restructured to OpenClaudia's 8-section format** on Rahul's instruction (Executive Summary / Company-Customer Profile / Pain Points and Goals / Buyer Personas / Objection Handling / Channel Strategy / Research Templates / Validation Plan), still hypothesis-based at that point.
4. **Corrected again, harder** — Rahul: single offer only ("Building AI-Native Companies for CMOs," not training), the Polsia agency-vertical bet is **abandoned** (not just off-limits, dead), and the hypothesis-ranking itself was fake rigor with no real competitor research behind it. Rebuilt `ICP.md` a third time: ICP stated directly from `Founder-Context.md`, no ranking, backed by real WebSearch research (WRITER/Deloitte/PwC/Forbes-McKinsey/Fortune-NBER on the AI-productivity-vs-ROI gap) and real named competitors found on request (closest: Nick Tabbal/Agentic Consulting; noted enterprise-tier non-peers Paul Okhrem and John Byron Hanby IV; noted Adam Robinson/RB2B as a build-in-public distribution precedent, not a competitor).
5. **Filled `IDENTITY/Company-Context/Offer.md`** (was empty since last session) — single offer, audit-then-build mechanism, solo-operator pricing anchor ($1,500-3,000 audit entry, scaling to $15K-30K/mo retainer) sourced from real solo AI-consulting pricing data, not invented.
6. **Created `IDENTITY/ICP/Pain-Point-Callouts.md`** — direct-address, specificity-driven outreach templates (Rahul's own example: "I know you've given access to AI tools to all your 48 employees... What happened?") built from the one real documented pain point, bracketed variables for prospect-specific numbers.
7. **Rewrote `IDENTITY/ICP/Vocabulary.md`** — dropped agency-vertical terms, rebuilt use/avoid table against the single CMO/business-owner ICP from the same real research base.
8. **Established "Local environment boundaries" in `CLAUDE.md`** — global `E:\.claude\` context scoped to `SOUL.md`/`IDENTITY.md`/`USER.md` only (not `AGENTS.md`/`TOOLS.md`/`WORKSPACE.md`/`HANDOFF.md`/global auto-memory); memory now fully local; `E:\Obsidian\` added as fully off-limits (not just read-permission-gated like `Old/`).
9. **Enabled git** — `git init -b main`, no remote, local only. Established a custom three-stage workflow (Working: draft in chat only / Staging: Rahul approves, files get written / Committing: separate later approval) plus branch-per-task and a local `.claude/WORKFLOW-LOG.md` tracking the working/staging stages git itself doesn't capture. Documented in `CLAUDE.md` under "Git workflow." Explicitly decided not to use the global `git-commit` skill (auto-stages everything, auto-pushes to GitHub — wrong for this project).
10. **Created `E:\Rahul Workspace\HANDOFF.md`** (project-root, persistent) — replaces reliance on the global handoff doc, same spirit as this per-session file but for "current state," not a single conversation's record.
11. **Fixed a plan-storage rule violation** — a plan got saved to the global `E:\.claude\plans\` with the harness's random name; relocated to `E:\Rahul Workspace\.claude\plans\icp-research-skill-and-business-context.md`, and auto-relocation-on-approval is now standing practice.

**Status at end of session:** `ICP.md`, `Offer.md`, `Pain-Point-Callouts.md`, and `Vocabulary.md` are all staged (written to disk) but **not committed** to git — commit is a separate gate Rahul hasn't given yet.

---

## Key decisions (and why)

| Decision | Chose | Over | Why |
|---|---|---|---|
| Offer | Single offer, "Building AI-Native Companies for CMOs" | Two Polsia sub-offers (training + reporting) | The Polsia agency-vertical pipeline round is abandoned; the two-offer split never reflected Rahul's actual stated business |
| ICP structure | State the ICP directly from `Founder-Context.md`, no ranking | Hypothesis-scored options (H1/H2 model) | Rahul: hypothesizing without real competitor research is fake rigor, not honesty — better to state the known audience plainly |
| Research method | Real WebSearch, dated + sourced, including a dedicated named-competitor pass | Marking gaps "not yet researched" and moving on | Rahul explicitly asked for real research to be run, not flagged as open, and for named people/companies specifically, not category-level guesses |
| File shape | Consolidate into `ICP.md` + `Vocabulary.md` + `Pain-Point-Callouts.md` (3 files) | The prior session's 6 tiny files (or splitting further) | Established rule: one file per topic area, fork only past ~250-300 lines or genuinely different usage pattern |
| Global context | Scoped to `SOUL.md`/`IDENTITY.md`/`USER.md` only | Full global read order (`AGENTS`/`TOOLS`/`WORKSPACE`/`HANDOFF`/memory) | Global context reflects an older setup and was producing contradictions with this project's current reality |
| Git workflow | Custom 3-gate process (Working/Staging/Committing), local-only | The global `git-commit` skill (auto-stage + auto-push) | Explicit request for staged, reviewable control with no remote exposure |

---

## Learnings / corrections this session

- Cataloging a folder by filename alone isn't enough — the first CLAUDE.md pass described the ICP folder's contents without reading critically, and missed that it contradicted `Founder-Context.md`.
- Specificity (a real number, direct second-person address, ending on a plain question) is the actual mechanism Rahul wants in outreach copy — not generic JTBD bullets. His own words are the reference example to build from.
- When Rahul says he knows of real competitors, that's a signal to search specifically for named people/companies — a generic category search (company websites) isn't enough; a second, more targeted pass found the real names.
- Global workspace conventions (read order, auto-memory, default skills) can actively conflict with a project's current, evolved reality — worth checking explicitly rather than assuming global = correct default.
- This project's own file-splitting mistake (6 tiny files) was worth naming as a standing rule immediately, not just fixing once.

---

## What's next

- `Offer.md`'s pricing is a market-researched anchor, not a tested price — no real client conversations exist yet.
- Reachability check still open: can Rahul actually find CMO/business-owner contacts at 10+ employee B2B companies in volume (LinkedIn/Apollo)?
- Nothing from this session is committed to git yet — that's a separate approval.
- `de-slop/` skill's location (`E:\Rahul Workspace\de-slop\`, not under `.claude/skills/`) still isn't invokable — flagged twice this session, not yet resolved.
- Full plan detail (including the two superseded ICP structures and the complete research trail) lives at `E:\Rahul Workspace\.claude\plans\icp-research-skill-and-business-context.md` — not duplicated here.
