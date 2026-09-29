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
