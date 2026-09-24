# GTM Repo Study and Stage Zero Research Planning
Session ended 28/08/2026.

## Where it got to

- All 14 repos in `Second Brain/repos/` (per `Second Brain/repos/README.md`'s own index) deep-read and ranked. Synthesis at `Second Brain/wiki/concepts/gtm-repo-landscape.md`: repo overview table, B2B data-to-personalization-to-copywriting chain ranking, general-marketing ranking, cross-repo gap analysis, and corrections to two of `repos/README.md`'s own prior verdicts (swan-gtm, getaero-io were undersold on a README-only skim).
- Jordan Crawford's GTM framework (asymmetric information, quantification gate, customer-backward method) saved to `Second Brain/raw/inbox/processed/jordan-crawford-thoughts.md`.
- Domain registrar / inbox provider research done and delivered in chat only, not saved to a file: Porkbun recommended for domains (full registrar API, no spend-gate, has MCP servers), Maildoso recommended for mailboxes (ships an actual MCP server, cheapest per-mailbox). Over Dynadot/Zapmail. Worth writing up if still relevant next session.
- Notion page published: "notes/Cold Outbound Skills by Eric Study Plan" — https://app.notion.com/p/3c9c9add1f9681aa81aaf169c2b8392d
- Dream 100 reframed via `simulate-perspectives` skill: not a sales pipeline, a build-in-public portfolio play. Audience is outbound agencies who might notice/hire Rahul, not the tagged company. 5-stage pipeline worked out: pick (2-min filter, hard gates = signal freshness + public data depth) → research (Eric's deep-research protocol + Jordan Crawford's tension heuristic) → angle (one campaign, not fifteen) → copy (Eric's copywriting rules + QA gate) → post (appreciation-framed, never a roast, never fabricated). Not saved to a file yet, only in this conversation.
- Recovered a prior session's Exa vs native WebSearch vs ScrapeGraph verdict (source: session `bd179be9-8830-495e-bdda-fc9d1b2fe7d1.jsonl`, line 97): Exa wins for deep/competitive research, native WebSearch is the free default for quick fact-checks, ScrapeGraph's `/search` endpoint is weak, its real strength is `smartscraper` on a known URL. Confirmed Exa MCP tools still aren't registered this session either, curl fallback against the REST API works without a restart (key already in `.mcp.json`).
- Designed and iteratively refined (through several rounds of user correction) a 3-track Stage Zero research plan. Saved at `Second Brain/raw/research/2026-08-28-stage-zero-research/plan.md` (plus a `README.md` in the same folder).

## What I tried and ruled out

- Merging Track 1 (individual build-in-public creators) with Track 3 (agencies) — Rahul rejected this explicitly, kept strictly separate even though broadened queries make some overlap likely in practice.
- Storing the Stage Zero plan under `raw/dream100/` — rejected, moved to `raw/research/`. `raw/dream100/` is reserved for actual per-company research once companies are picked, this is pre-pick methodology validation.
- A 4-query Track 1 search bank — rejected as too shallow, missing agency-adjacent and platform-specific terms entirely. Expanded to ~18 queries per track across LinkedIn, X, Substack, YouTube, Instagram, and blogs.
- Running the full 3-track query bank straight away — Rahul wants a 2-query pilot first ("GTM agency case studies" + "outbound consultant portfolio case study", 10 links total per query, split however between engines) to validate the extraction/logging pipeline before scaling. The pilot itself never ran, every attempt to exit plan mode got interrupted for another refinement round.
- Running `/save-session` and `/update-memory` as-given this turn — both write outside this project's local-only boundary (`/save-session`'s script writes to `E:/Obsidian/Rahul's Brain/` and rewrites global `E:\.claude\HANDOFF.md`; `/update-memory` writes to the global auto-memory store). Flagged to Rahul instead of run blind, per this project's own "local process over global skill defaults" rule. Unresolved, his call next session.

## What is still open

1. **Run the Stage Zero pilot** — two fixed queries, both engines, 10 links total each, per the "Pilot first" section of `Second Brain/raw/research/2026-08-28-stage-zero-research/plan.md`. This is the immediate next action, everything else in that plan waits on it.
2. Decide whether to run `/save-session` (writes to Obsidian + global HANDOFF) and `/update-memory` (writes to global auto-memory) for this project despite its own stated local-only boundary, or skip them permanently. Not decided this session.
3. Write up the domain-registrar/inbox-provider research (Porkbun + Maildoso) into a real file, currently chat-only.
4. Save the 5-stage Dream 100 pipeline (pick/research/angle/copy/post) to a real file, currently chat-only.
5. **Important flag for whoever picks this up**: per this project's own `HANDOFF.md`, Automations Pal (the company/offer) is confirmed fully dead as of 2026-08-27, not paused — Rahul is an individual studying and sharing GTM engineering, no agency, no clients. Some of this session's own writing (`Second Brain/wiki/concepts/gtm-repo-landscape.md`) still references "Automations Pal's own operating playbook" in a couple spots — read that as stale framing, not current positioning, don't propagate it further.
