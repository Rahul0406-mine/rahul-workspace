# Session: B2B SaaS CMO Research - Phase 1 & 2

**Date:** 2026-07-17
**Project:** Automations Pal

---

## What was done this session

1. **Fixed `CLAUDE.md` and `About Me\about.me.md`** — cleared template placeholders, `&#x20;` copy-paste artifacts, typos. Resolved a real contradiction in About Me: it named "Local Businesses" as the content focus while the actual ICP is CMOs/business owners with 10+ employees — fixed to match the confirmed ICP.
2. **Investigated `E:\.claude\templates` data loss** — checked Recycle Bin (found only an unrelated partial `.claude` folder) and searched the drive for strays. No recovery needed — Rahul confirmed `E:\.claude\project\` already has the real templates.
3. **Audited `E:\Rahul Workspace\de-slop\`** — found 4 of 8 check files (`audience.md`, `company-fit.md`, `visual.md`, `voice.md`) are still placeholders. Found the actual ICP research scaffold at `IDENTITY\ICP\*.md` (7 empty files) and `IDENTITY\Company-Context\` (`Offer.md`, `Positioning-and-POV.md`, empty).
4. **Audited `OPERATIONS\Research\` and exa MCP** — the 4 reference docs there (`exa-search.md`, `market-research.md`, `deep-research.md` [empty], `Research-Ops.md`) are not real invokable skills (`.claude/skills/` is empty). Found and fixed a broken `E:\Rahul Workspace\.mcp.json` — the `exa` server entry was missing the required `mcpServers` wrapper key, which is why it never loaded. Fix needs a session restart to take effect.
5. **Vertical segmentation research** — web-researched marketing-niche segments (agency-side by client vertical: local/SMB, B2B, SaaS; plus in-house marketing depts) and ranked them, citing Gartner, Forrester, SparkToro, Focus Digital.
6. **Vertical decided: growing B2B SaaS-serving marketing agencies (5–25 people)** — chosen over splitting focus across SaaS + non-SaaS B2B agencies.
7. **Phase 1 & 2 deep ICP research** — web-researched and wrote all 7 `IDENTITY\ICP\*.md` files (Who They Are, What They Fear, What They Respect, Vocabulary To Use/Avoid, Four Layers of Trust, ICP Profile), every claim sourced with links.
8. **Wrote `Positioning-and-POV.md`** — synthesis of Rahul's own words from `Founder-Context.md`/`CLAUDE.md`, not new research. Flagged one open item (no confirmed company mantra yet).
9. **Deliberately skipped `Offer.md`** — the real offer is still mid-evaluation in the Polsia pipeline (`E:\Obsidian\Polsia Research\Pipeline\Evaluations\`); verdict-gate status is `pending` for both `30 Agency AI Training` and `04 Agency Reporting Automation`. Writing it now would mean inventing a settled offer.
10. **New standing rule established** — two-tier handoff system (this file is the first instance of the per-session tier). Global handoff (`E:\.claude\HANDOFF.md`) already updated with the Session 44 entry.

---

## Key decisions (and why)

| Decision | Chose | Over | Why |
|---|---|---|---|
| Vertical | B2B SaaS-serving agencies (5–25 people) | Splitting SaaS + non-SaaS B2B | Narrow vocabulary/specificity is the credibility signal at this stage (Layer-1 trust); also overlaps the live Polsia pipeline bet rather than contradicting it |
| Research method | Web search, sourced | From-memory drafting | Rahul explicitly asked for the same rigor as the `template.md` reference example |
| `Offer.md` | Skip, flag the gap | Fabricate a plausible offer | Offer isn't committed yet (Polsia verdict gate `pending`) — honesty over completeness |
| Exa MCP | Fixed config, didn't just report | Leave it broken and route around it | Low-risk, single-key JSON fix; user later confirmed by asking for the patch |
| Plan-mode ceremony | Kept lightweight, single-shot plans | Full formal phase-by-phase gate every time | Rahul twice rejected the ExitPlanMode ceremony mid-flow ("let's do it ourselves") — prefers direct iterative execution once a plan's shape is agreed |

---

## Learnings / corrections this session

- Rahul rejects the full plan-mode ceremony for exploratory/iterative work — he wants turn-by-turn execution once the overall direction is agreed, not a formal approval gate at every phase. Don't force it.
- Standing preference, reinforced multiple times: bullets only, no padding, never burn tokens on restating things already known.
- Standing preference: never fabricate business facts (pricing, offers, team) — stop and flag explicitly when the underlying decision hasn't actually been made yet, don't paper over the gap.
- New rule (now in `CLAUDE.md`): on "let's stop here" / "create a handoff doc," create a per-session handoff file in `E:\Rahul Workspace\Session Handoff\`, always ask Rahul to name it, never self-name.
- New rule (this turn): plans should be copied to `E:\Rahul Workspace\.claude\plans\` with descriptive task-based names, not the harness's randomly-generated ones.

---

## What's next

- Phase 3 of the ICP work (porting research into `de-slop/references/checks/audience.md` and `de-slop/references/contexts/marketing.md`) is planned but **not yet authorized** — needs its own separate go-ahead.
- `Offer.md` unblocks once the Polsia verdict gate resolves (COMMIT/PARK/KILL) for either `30 Agency AI Training` or `04 Agency Reporting Automation`.
- Exa MCP fix needs a session restart to actually connect.

---

## Archived plan (from `E:\.claude\plans\now-we-have-to-gleaming-fog.md`)

```markdown
# ICP Deep Research — Automations Pal

## Context

`E:\Rahul Workspace\IDENTITY\ICP\` has 7 empty scaffold files (ICP-Profile, Four-Layers-of-Trust, Vocabulary-To-Use, Vocabulary-To-Avoid, What-They-Fear, What-They-Respect, Who-They-Are). `de-slop/references/checks/audience.md` and `company-fit.md` are still placeholders waiting on this research. `template.md` (PipelineForge/marketing-agency example) is the **shape** to follow — structure only, none of its facts/vocabulary carry over.

**Vertical decided:** Growing-stage B2B SaaS-serving marketing agencies (5–25 people). Chosen over splitting focus across SaaS + non-SaaS B2B agencies — narrow beats generalist at this stage (Layer-1 trust is won on vocabulary specificity), and it's already the live bet behind the active pipeline round ([[agency-vertical-pipeline-round]]). Full segmentation research and reasoning already delivered in chat (not repeated here).

**Standing rule for this whole task:** no file writes without explicit sign-off, phase by phase. Each phase below is approved **individually** — approving one phase is not approval for the next. I will stop and re-enter plan mode (or otherwise wait for explicit go-ahead) before starting each subsequent phase, rather than chaining all phases off one approval.

## This approval covers ONLY Phase 1 below. Phases 2–3 are listed for visibility but are NOT authorized by approving this plan — each needs its own separate go-ahead when we get there.

### Phase 1 — Deep ICP research for B2B SaaS agencies (research only, bullets only, no file writes)

Web-research, same rigor as `template.md`, specifically for growing-stage (5–25 people) B2B SaaS-serving agencies:
- Who They Are (mental model, structure, how they think of themselves)
- What They Fear
- What They Respect
- Vocabulary To Use / Vocabulary To Avoid
- Four Layers of Trust (do they know my world / have they done this before for people like me / actual risk / do I like this person)

Output: bullet-point summary per section, posted in chat. **No writes to any file in this phase** — the 7 `IDENTITY\ICP\*.md` files stay untouched until a separate, later approval to write them.

### Phase 2 (not yet authorized) — Write approved research into the 7 `IDENTITY\ICP\*.md` files

Only after Rahul reviews and explicitly approves the Phase 1 bullets, file by file if needed.

### Phase 3 (not yet authorized) — Port into `de-slop/references/checks/audience.md` and `de-slop/references/contexts/marketing.md`

Only after Phase 2 files are written and approved.

**Still explicitly out of scope:** `company-fit.md`'s facts canon (pricing, offers, team, metrics, domains) — no paying client/formalized offer exists yet, so those fields would be invented, not researched.

## Files touched (none in Phase 1 — this list is for later phases)

- `E:\Rahul Workspace\IDENTITY\ICP\ICP-Profile.md`
- `E:\Rahul Workspace\IDENTITY\ICP\Who They Are.md`
- `E:\Rahul Workspace\IDENTITY\ICP\What They Fear.md`
- `E:\Rahul Workspace\IDENTITY\ICP\What-They-Respect.md`
- `E:\Rahul Workspace\IDENTITY\ICP\Vocabulary-To-use.md`
- `E:\Rahul Workspace\IDENTITY\ICP\Vocabulary-To-Avoid.md`
- `E:\Rahul Workspace\IDENTITY\ICP\The-Four-Layers-of-Trust.md`
- `E:\Rahul Workspace\de-slop\references\checks\audience.md`
- `E:\Rahul Workspace\de-slop\references\contexts\marketing.md`

## Verification

- Phase 1 output is bullets in chat, reviewed by Rahul, nothing written to disk.
- Each later phase gets its own explicit go-ahead before any tool call that writes a file.
- After eventual writes: re-open each filled file, confirm no bracketed/placeholder text remains and `status:` frontmatter updated from `template` to `active`.
- Cross-check final ICP content against `CLAUDE.md`, `Founder-Context.md`, and the active pipeline-round memory for contradictions before considering any phase done.
```
