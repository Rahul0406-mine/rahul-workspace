---
source: 14 repos (6 worth studying in repos/, all 14 cloned at E:\Reference\gtm-repos\)
type: repo
lane: B2B cold-email/ops
studied: 2026-08-27
last-verified: 2026-09-23
---

# GTM Repo Landscape

Full study of all 14 repos (the 6 worth studying are snapshotted in `repos/`, verdicts in `repos/README.md`, which overrides this page's rank for `gtm-strategist-skills` by Rahul's call; all 14 are cloned at `E:\Reference\gtm-repos\`), evaluated against one fixed lens: Rahul's B2B GTM prospecting chain (DATA sourcing, then PERSONALIZATION from real research, then COPYWRITING specific to one individual, not their niche/industry/company). General marketing content (blog, newsletter, SEO, ads) tracked separately as a lower priority.

Studied 2026-08-27. Three repos were deep-read first: `growthenginenowoslawski/coldoutboundskills`, `gtm-skills/gtm` (Prospeda), `swan-gtm/gtm-skills`. The remaining 11 were deep-read via three parallel Explore agents in the same session. All 14 indexed repos are now covered.

## Repo overview (the 11 read this pass)

| Repo | What it actually is | Chain relevance |
|---|---|---|
| `GTM-Strategist/gtm-strategist-skills` | Maja Voje's 100-task, 12-phase GTM methodology as a Claude Skills plugin. Zero code, pure advisory prose, ships no worked examples. | Weak. Only 6-8 of 100 tasks touch the chain; rest is 0-to-1 startup building (product, pricing, launch). |
| `eliasstravik/gtm-skills` + `gtm-agent` | Git-backed ICP/persona workspace schema plus a generic workflow-automation framework (cost caps, approval gates, provider caching). Ships zero adapters and zero GTM logic. `gtm-agent` is a Slack wrapper for the same. | None by design. `references/flows.md` explicitly excludes account research, scoring, and copywriting from scope. |
| `eliasstravik/awesome-gtm-engineering`, `learn-gtm-engineering`, `open-source-gtm` | Three curated link-list repos (tools, courses, other open-source GTM projects). No instructional content of their own. | N/A, bibliography only. |
| `getaero-io/deepline-gtm-agent` | Agent broker (Python FastAPI + TS) wrapping Deepline's hosted 441+ integration catalog. Vendors a snapshot of the public skill library plus one company's internal agent config. | Strong on DATA (tiered enrichment waterfall), largely redundant with `gtm-eng-skills` below. |
| `getaero-io/gtm-eng-skills` | The public, canonical version of the same skill library. Broadest provider coverage (~70 providers). Contains `niche-signal-discovery` (Laplace-lift statistical scoring against Closed-Won/Lost, with real documented failure cases) and a formally specified warm-intro evidence-integrity model (`examples/office-hours/`). | The single deepest DATA + anti-fabrication content found in the whole set. |
| `getaero-io/gtm-outbound-calculator` | Next.js funnel-economics calculator. Sourced conversion-rate benchmarks (reply rate, deliverability, email-find success) and 27-provider cost tables. | Supports the DATA step (cost/ROI planning) only. No personalization or copy content. |
| `getaero-io/gtm-signal-scoring` | A full, anonymized, deployable SaaS reference codebase (Next.js, Postgres, OpenAI, Slack, Trigger.dev, QStash). The only repo in the set that is real, working, production-pattern backend, not documentation. | Shows the entire pipeline end to end: enrichment, scoring (the "Atlas" algorithm), reply drafting, human approval, delayed send, CRM sync. |
| `gtmagents/gtm-agents` | 67-plugin Claude Code marketplace, 244 SKILL.md files. Mostly templated/AI-scaffolded, uneven quality; README overstates its own numbers. | Two standout pockets match Swan's best-in-class depth: `cold-email-personalization` (0-100 scoring rubric, hard ship gate) and `data-sourcing` (waterfall model, credit-cost tiers). Everything else in the 67 plugins is generic. |

## Table A — B2B GTM chain ranking (data → personalization → copywriting)

All 10 substantive repos, ranked. Meta/link-list repos and the pure-infra `eliasstravik` pair excluded from ranking (zero chain content by design or by nature).

| Rank | Repo | Why |
|---|---|---|
| 1 | `getaero-io/gtm-eng-skills` | Only repo with real statistical rigor: Laplace-lift signal scoring plus a formally evidence-gated warm-intro/identity-integrity spec. Answers "is this segment/contact actually worth pursuing, and why" with math, not vibes. |
| 2 | `swan-gtm/gtm-skills` | Broadest judgment-dense coverage of the chain (126 of 334 skills sit in Prospecting/Signals/Outreach/ABM). Every skill has a mandatory "what good looks like" gate. Real named practitioners, not templated content. |
| 3 | `getaero-io/gtm-signal-scoring` | Only real deployable production codebase in the set. Shows the full pipeline working: enrichment through scoring through reply drafting through human approval through send. Teaches architecture, not just judgment. |
| 4 | `growthenginenowoslawski/coldoutboundskills` (Eric) | Most complete end-to-end executable tactical system (list building through send). Weaker on the quantification gate than #1-3 (no explicit "is this segment worth it" test, flagged earlier this session). |
| 5 | `gtmagents/gtm-agents` | Two skills (`cold-email-personalization`, `data-sourcing`) are Swan-level. But they are exceptions inside 67 mostly-generic plugins, so trust is uneven repo-wide. |
| 6 | `getaero-io/deepline-gtm-agent` | Real tiered-waterfall system prompt content, but mostly a vendored subset of `gtm-eng-skills` plus one company's non-generalizable internal config. |
| 7 | `eliasstravik/gtm-skills` + `gtm-agent` | Genuinely useful engineering discipline (cost caps, approval gates, safe automation) but explicitly excludes scoring and copywriting from scope. Chassis, not content. |
| 8 | `getaero-io/gtm-outbound-calculator` | Useful supporting math (cost/ROI), zero personalization or copy content. A calculator, not a methodology. |
| 9 | `GTM-Strategist/gtm-strategist-skills` | Only 6-8% of its 100 tasks touch the chain at all, and even those are advisory prose, not executable methodology. Real value is elsewhere (CMO-advisory structure, not prospecting). |
| 10 | `gtm-skills/gtm` (Prospeda) | Mostly a programmatic-SEO marketing site for a paid product. Methodology content is generic textbook sales frameworks (MEDDPICC/SPIN/Challenger). Weakest chain depth of any repo studied, plus a README/reality mismatch (claimed folder structure doesn't exist on disk). |

## Table B — General marketing / demand-gen ranking

Lower priority per Rahul's own framing, ranked for completeness.

| Rank | Repo | Why |
|---|---|---|
| 1 | `swan-gtm/gtm-skills` | 102 of 334 skills sit in Ads/Influencers/Newsletters/SEO/Reddit/AEO, all with the same judgment-dense treatment as its prospecting skills. |
| 2 | `gtmagents/gtm-agents` | Roughly 50 of 67 plugins are general marketing/vertical content (content-marketing, SEO, social, email-marketing, video, webinar, PR, brand-strategy, community, product-launch, PLG, pricing, growth-experiments, paid-media). Broadest raw coverage, uneven quality. |
| 3 | `GTM-Strategist/gtm-strategist-skills` | Phase 11 "Running Marketing" (11 tasks) and Phase 8 "Communication Engine" (9 tasks), well-cited against real frameworks (April Dunford, *Traction* Bullseye, *Hacking Growth*). Generic but well-sourced. |
| 4 | `gtm-skills/gtm` (Prospeda) | Built as a marketing/SEO play itself (the site exists to rank long-tail queries). Content skews sales methodology more than demand-gen tactics though. |
| 5 | `growthenginenowoslawski/coldoutboundskills` (Eric) | Essentially none. Cold-email specific by design. |
| 6 | `getaero-io` family (all 4 repos) | Near-zero general marketing content across the board. Pure prospecting/enrichment/signal-scoring. |
| 7 | `eliasstravik` family (all 5 repos) | Zero instructional marketing content. Curated link lists only. |

## Cross-repo gap synthesis

Extends the critique already run against Eric's `campaign-strategy.md` earlier this session (missing quantification gate, no asymmetric-info check, no per-contact justification test, scattered output-grading). Checking the full 14-repo set against those same gaps:

- **Quantification gate (is this segment/account worth pursuing, and why)** — filled, two different ways. `getaero-io/niche-signal-discovery` does it statistically (Laplace-lift ratios against Closed-Won/Lost, documented confound war-stories). `swan-gtm/account-tier-scoring` does it with rule-based gates (self-serve floor, enterprise persona gate, never-demote rule). Worth comparing these two approaches directly rather than picking one, since they solve the same problem from different angles.
- **Per-contact justification / anti-fabrication** — filled, and filled better than expected. `getaero-io/gtm-eng-skills`' warm-intro scoring spec has a documented threat model (identity collision, fabricated relationship strength, forged path assertions) and explicitly forbids treating weak signals ("same company, no dates") as proof of a real relationship. This is the most rigorous "don't fabricate personalization" content found anywhere in the 14 repos.
- **Output grading on copy substance, not just craft** — partially filled. `gtmagents/cold-email-personalization`'s rubric (Situation Recognition 25pts, Value Clarity 25, Personalization Quality 20, CTA Effort 15, Punchiness 10, Subject Line 5, ship gate ≥80) and Swan's "what good looks like / what mediocre looks like" pattern both grade craft rigorously. None of the 14 repos grade the deeper Jordan Crawford test: "is this the message only I can send," i.e. genuine asymmetric information versus a commoditized signal every competitor is also scraping. That gap survives the full study, not just Eric's repo.
- **Architecture / how information flows point A to B to outcome** — answered concretely by `getaero-io/gtm-signal-scoring`'s real pipeline: Deepline enrichment writes to Postgres, the Atlas algorithm scores it, qualified leads route to reps, a Trigger.dev job polls for replies every 15 minutes, an LLM drafts a response from assembled persona/objection/proof-point context, a human approves in Slack, a 60-second QStash delayed queue allows an undo, then it sends and syncs back to CRM. This is the one place in the entire set that shows real production wiring, not just prompts.

## Corrections to the old `E:\Reference\gtm-repos\README.md` verdicts

That file's verdicts were written from README-level skims, by its own admission ("not yet analyzed further"). Two were materially wrong once actually read in full:

- `swan-gtm/gtm-skills` was marked "no concrete scoring model visible in README." It has `account-tier-scoring`, the most rigorous rule-based judgment gate found in the study, just not described in the README itself.
- `getaero-io/gtm-eng-skills` and `getaero-io/deepline-gtm-agent` were marked as adjacent/wrapper repos ("not scoring itself"). They contain the deepest statistical scoring and evidence-integrity content in the entire set.

That README itself was left untouched when this page was first written — fixed 2026-09-23, nearly a month later, after a harness pass caught that the "source of truth" file still disagreed with this corrected read. Both files now agree.

## Open problem this study did not close

No repo in the set, including the two strongest quantification finds above, tests whether a piece of personalization is genuinely asymmetric information (something a competitor doing the same research wouldn't also find) versus a now-commoditized signal (funding news, hiring posts, LinkedIn engagement) that every cold-email tool already scrapes by default. Worth treating as an open design problem for Rahul's own GTM-engineering study, not something the next repo will solve.

_Note (2026-09-23): this line originally referenced "Automations Pal's own method" — the dropped company/offer. Fixed; this doc was written 2026-08-28, one day after the pivot, and the old framing slipped through._
