# Stage Zero Research (Pilot + Track 1/2/3) and Sources Catalog

Session ended 28/08/2026.

## Where it got to

Full Stage Zero validation research complete: pilot + Track 1 (individuals) + Track 2 (industry cold-email-friendliness) + Track 3 (agencies), all extraction-verified (pages actually read, not just title/snippet). Files:

- `Second Brain/raw/research/2026-08-28-stage-zero-research/` — `pilot/`, `stage-1/track-{1,2,3}-links.md`, `stage-2/track-{1,2,3}-links.md`, `processed/track-{1,2,3}-findings.md`, `README.md` (status: all 3 tracks complete).
- `Second Brain/wiki/concepts/dream100-pipeline.md` — the 5-stage method (pick/research/angle/copy/post), saved from prior session's chat-only state.
- `Second Brain/wiki/concepts/stage-zero-findings.md` — cross-track synthesis, linked from `wiki/index.md`, logged in `wiki/log.md`.
- `Second Brain/sources/README.md` — new standing resource catalog (personal sites, X accounts, agency case studies, flagged vendor content), same role as `Second Brain/repos/README.md` for code.

Tools confirmed working this session: Exa REST via direct `curl` (no MCP restart needed, key in `.mcp.json`); `opencli browser <session> open/extract` for reading specific gated LinkedIn post URLs; `opencli twitter search` works well on exact niche terms, fails on generic phrasing.

## What I tried and ruled out

- **Composio for X/LinkedIn/Instagram research** — ruled out. LinkedIn's OAuth scope is post-only, no read access exists via its API regardless of connection. X is connected but scoped to an orphaned `user_id`, and `opencli` already covers X better anyway.
- **Generic descriptive search phrasing** ("GTM engineer" + verb, "portfolio case study," "campaign I'd run for") — collapses into vendor/role-explainer noise every time, confirmed 7+ times across tracks. Exa's natural-language "who does X publicly" framing and exact niche terms work instead.
- **Plain WebFetch on YouTube** — fails, returns only nav footer. The "Cold Email Teardown™" series creator is still unidentified.
- **Screening-only findings (no pages read)** — my first pass at `processed/track-1-findings.md` did this; Rahul caught it and it was rebuilt from real extraction. Every track after that used extraction-before-synthesis from the start.
- **`/save-session`** — conflicts with this project's local-only boundary (writes to `E:/Obsidian/`, rewrites global `E:\.claude\HANDOFF.md`). Same conflict as last session; this time Rahul chose the local `handover` skill instead, explicitly.

## What is still open

1. **Comment-bait CTA decision** (pipeline Stage 5) — found independently in Track 1 and Track 3, including the single highest-engagement post in the study. Needs Rahul's explicit call, not more research.
2. **Stage 3 (one deep angle vs. breadth)** — never tested by any pass, fully open.
3. **Actual Dream 100 company sourcing hasn't started** — `raw/dream100/` is still empty. Offered to start via OpenWebNinja/JSearch/Exa signal-based sourcing plus a new screening rule (skip companies with an existing public agency case study) — not yet actioned, Rahul's call.
4. **5 concrete research-extension leads given, none started**: Reddit (r/sales etc.), audio/podcasts (30mpc, Tyler Meckes' show), a real primary/academic benchmark source, VukConfidential's full linked report, Clay's YouTube/community content.
