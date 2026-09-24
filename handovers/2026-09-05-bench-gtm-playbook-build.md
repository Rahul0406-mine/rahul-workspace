# BENCH GTM Playbook Build (Phase 2, Phase 3, Miro boards)
Session ended 05/09/2026.

## Where it got to

Continues `handovers/2026-08-31-bench-job-application-research.md`. Scope changed mid-session: no longer just researching BENCH from outside, now building BENCH's actual GTM foundation as if hired (JD wants a from-scratch builder), toward two deliverables — a real playbook for Maveen/Theo, and a reusable meta-playbook for future Dream 100 targets. Neither final playbook is assembled yet.

- Phase 1 (repo `gtm-foundations` tasks) fully done: `Second Brain/raw/dream100/bench-job-application/Phase 1/` — docs 01-20 (SWOT through Phase 1 Summary + quality audit). All completable tasks built; insider-only ones marked `[INSIDER-REQUIRED]`.
- Phase 2 (`collecting-intelligence`) done: `.../Phase 2/` — docs 21-27. Biggest find: doc 24, adapted from a broken "ad monitoring" task into funding intelligence — 4 of 5 direct competitors now raised $70-125M in the last 12-18 months (Langfuse acquired by ClickHouse Jan 2026; LangChain $1.25B valuation; Arize $741M; Braintrust $800M). Not yet folded back into Phase 1's SWOT Threats section (deliberately, since Phase 1 already passed its own audit).
- Phase 3 (`validating-customers`, buildable part) done: `.../Phase 3/` — docs 28-30 (Assumption Map, MVI Design, audit). Customer Archetype + DMU (repo's real Phase 3 tasks) were already done back in Phase 1's folder.
- New Miro board created: `https://miro.com/app/board/uXjVHsH_BHQ=/`. Real OPE canvas frame built with actual Miro sticky/panel widgets (not the Obsidian attempt below), color-coded pink/white/yellow by confidence.

## What I tried and ruled out

- Obsidian Canvas (`Boards/BENCH/01-one-page-endgame.canvas` in this workspace vault) — structurally fine, but Obsidian Canvas has no sticky-note/color-palette primitives, can't resemble Miro visually. Kept the file, not the visual answer.
- First Miro OPE build used the repo's prose paraphrase of the template (Endgame/Why-it-matters/Strengths/etc.) — wrong. Rahul supplied a screenshot of the real Wes Bush OPE template. Confirmed the real one also exists on the *original* Miro board's "OPE" frame, but as an uploaded **image**, not editable widgets — explains why my earlier `context_get` on that frame never surfaced the real fields (image reads return an AI paraphrase only).
- Deleting the wrong OPE frame (19 items, `data-deleted="true"`) failed twice — API returned "did not confirm whether deletion succeeded," items still present. Stopped retrying; built the correct frame at a new position instead.

## What is still open

- **Manually delete the wrong "BENCH - One-Page Endgame" frame** on `uXjVHsH_BHQ=` — API deletion failed, needs a UI click from Rahul.
- Next Miro frame queued: SWOT, same new board — not started.
- Phase 3's insider-required tasks and the actual outreach artifact (mini-project + Loom + DM to Theo Preiswerk) still not started — same wall as before, scheduled in `Phase 1/16-90-day-gtm-plan.md`.
- Fold doc 24's funding finding into Phase 1's SWOT Threats section whenever it's next revisited.
