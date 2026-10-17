# GTM Repo Landscape — Full Study, Ranking & Synthesis

## Context

Rahul is studying every cloned repo under `Second Brain/repos/` to build a personal foundation in GTM engineering before running Automations Pal's own B2B outbound campaign (Objective #1 for 2026). Three repos were already deep-studied in prior turns this session (Eric's `coldoutboundskills`, Prospeda's `gtm-skills`, `swan-gtm/gtm-skills`). This turn, Rahul asked for the same depth on the remaining repos, plus two explicit rankings and a full cross-repo synthesis — and told me not to execute the deliverable until we've agreed on the approach.

Rahul's evaluation lens is explicit and specific: he defines B2B GTM prospecting as a three-step chain — **DATA** (sourcing) → **PERSONALIZATION** (real research on the industry/company/individual) → **COPYWRITING** (an email specific to that one person, not their niche/industry/company). Every repo gets judged primarily against that chain. General marketing content (blog, newsletter, SEO, ads) is explicitly secondary — still worth ranking, just not the priority.

To scope this properly I read `Second Brain/repos/README.md` (Rahul's own prior curation index, 14 "Use/Learn" repos with his own shallow verdicts, explicitly marked "not yet analyzed further") and ran 3 parallel Explore agents that read every substantive file (not just READMEs) in the 11 remaining repos. All 14 indexed repos are now covered at deep-read level. Two of Rahul's own prior verdicts turned out to be wrong or incomplete once actually read in full (`swan-gtm/gtm-skills` was dismissed as "no concrete scoring model visible in README" — it actually has the most rigorous judgment-density of any repo in this set; `getaero-io/gtm-eng-skills` and `deepline-gtm-agent` turned out to contain the single most rigorous data-integrity/quantification content found anywhere in the study).

## What execution will produce

### 1. Repo overviews (matching the depth already given for the first 3, in chat)

Present the 11 remaining repos, grouped sensibly rather than as 11 flat entries (some are thin link-list "meta" repos that don't warrant full individual treatment):

- **GTM-Strategist/gtm-strategist-skills** — Maja Voje's 100-task, 12-phase GTM methodology as a Claude Skills plugin. Zero code, pure advisory prose, ships no worked examples.
- **eliasstravik family** — `gtm-skills` (Git-backed ICP/persona workspace infra + generic workflow-automation framework, ships zero adapters/GTM logic) + `gtm-agent` (Slack wrapper for the same) as the substantive pair; `awesome-gtm-engineering`, `learn-gtm-engineering`, `open-source-gtm` bundled as one "curated link-list, no instructional content" footnote.
- **getaero-io / Deepline family** — `deepline-gtm-agent` (agent broker + vendored skill snapshot), `gtm-eng-skills` (the public canonical skill library — contains the standout `niche-signal-discovery` statistical scoring methodology and the warm-intro evidence-integrity spec), `gtm-outbound-calculator` (funnel-economics/cost calculator, sourced benchmarks), `gtm-signal-scoring` (a full deployable SaaS reference codebase — the only repo in the entire set that is real, working, production-pattern backend architecture).
- **gtmagents/gtm-agents** — 67-plugin Claude Code marketplace, mostly templated/generic (~75% general-marketing/vertical plugins), but with two genuinely excellent pockets (`cold-email-personalization` scoring rubric, `data-sourcing` waterfall model) that match Swan's best-in-class depth.

### 2. Two ranking tables

**Table A — B2B GTM prospecting-chain usefulness** (data → personalization → copywriting, Rahul's stated priority). All 7 substantive repos/families ranked top to bottom with the specific evidence driving each rank — e.g. `getaero-io/gtm-eng-skills` ranks at or near the top not for prose quality but because it has the only real statistical methodology (Laplace-lift signal scoring, evidence-gated warm-intro scoring) for answering "is this segment/contact actually worth pursuing, and why" — the exact quantification gate flagged as missing from Eric's repo three turns ago.

**Table B — General marketing / demand-gen usefulness** (blog, newsletter, SEO, ads, content). Same repo set, ranked separately and explicitly marked lower-priority per Rahul's own framing — `swan-gtm` and `gtmagents` will likely lead here (Newsletters/SEO/Reddit/AEO/Ads categories), `getaero-io` family will rank near the bottom (they have almost none of this).

### 3. Cross-repo synthesis — "what's working, what's wrong, what to change"

Not a repeat of the individual overviews — this section explicitly cross-references gaps already flagged against Eric's `campaign-strategy.md` in this session's earlier critique (no quantification gate, no asymmetric-info check, no per-contact justification test, scattered output-grading) and states, repo by repo, which of the newly-studied repos actually fill that gap and how:
- Quantification gate → filled by `getaero-io/niche-signal-discovery` (statistical) and `swan-gtm/account-tier-scoring` (rule-based) — two different, complementary approaches worth comparing directly.
- Per-contact justification / anti-fabrication → filled by `getaero-io/gtm-eng-skills`' warm-intro evidence-integrity spec (the most rigorous "don't fabricate personalization" content found in any repo).
- Output grading on copy substance (not just craft) → partially filled by `gtmagents/cold-email-personalization` rubric and Swan's "what good looks like" pattern.
- Architecture / "how does information flow A→B→outcome" → answered concretely by `getaero-io/gtm-signal-scoring`'s real pipeline (Deepline enrichment → Atlas scoring → Slack approval → QStash delayed send → CRM sync) — this is the piece that answers Rahul's stated need to understand the backend flow even without having the tool stack himself.

### 4. Direct answers to Rahul's strategic questions

Answered in the chat response (not deferred), covering: whether the repo set is sufficient to begin a campaign conceptually, what's right about the study approach so far, what's missing or should change, and how the tool-stack/data-access gap he named relates to what was actually found (specifically: `gtm-signal-scoring`'s codebase is the closest thing to a real architecture reference he asked for, even though he can't run it).

### 5. Persist synthesis to the wiki (per `Second Brain/wiki/CLAUDE.md`'s own ingest workflow)

- Write **one consolidated page**: `Second Brain/wiki/concepts/gtm-repo-landscape.md` — covers all 14 repos, both ranking tables, and the gap-filling synthesis. One page, not 14 fragments, since this is a single evaluation event, not 14 independent extractions.
- Update `Second Brain/wiki/index.md` with the new page.
- Append one line to `Second Brain/wiki/log.md` per the append-only convention.
- **Will NOT touch `Second Brain/repos/README.md`** — that file lives inside the protected `repos/` tree Rahul explicitly ruled off-limits to edits two turns ago. The wiki page will note where it refines or corrects that file's verdicts (e.g. `swan-gtm`), but the index itself stays untouched. Flagged as an open question below in case Rahul wants it refreshed too.

## Open question for Rahul (not blocking, will proceed with the default if no response)

`Second Brain/repos/README.md`'s verdict column is now stale in at least two places (swan-gtm undersold, getaero-io's real depth undersold). Default plan: leave it untouched, let the new wiki page be the corrected source of truth. If Rahul would rather the index itself get refreshed, that's a one-line ask for next time — not doing it unprompted since it sits inside the protected repos/ tree.

## Verification

No code changes involved — this is a research/synthesis deliverable. Verification is Rahul reading the chat response and the resulting `wiki/concepts/gtm-repo-landscape.md` page and confirming the rankings/analysis match his own read of the repos (spot-checkable against the file paths cited throughout, all of which are recorded in this session's agent reports).
