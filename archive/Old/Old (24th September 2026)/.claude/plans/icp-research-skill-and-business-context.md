# Redo ICP research as a reusable skill

## Context

Rahul flagged that the current `IDENTITY/ICP/` research is bad and gave 4 reference GitHub skills (Product Faculty's icp-definition, YALC's icp-definer, OpenClaudia's icp-builder, Goose's icp-identification) as the methodology to follow instead.

Investigation found two concrete problems, not just "weak sourcing":

1. **Silent scope drift.** `Founder-Context.md` (Rahul's own words) states the ICP as broad: *"CMOs and business owners with 10+ employees... B2B businesses."* But `IDENTITY/ICP/ICP-Profile.md` narrowed to *"B2B SaaS-serving marketing agencies, 5-25 people, $500K-$3M revenue"* — sourced from the `agency-vertical-pipeline-round` memory, a real, deliberate offer-evaluation bet Rahul made on 2026-07-14 (two offers in the Polsia pipeline, buyer fixed to agencies, verdict still pending). That's a legitimate, live signal — but it got silently promoted to "the ICP" in `IDENTITY/`, while `Positioning-and-POV.md` still cites the broad audience. Two source-of-truth docs now disagree and nothing flags it.
2. **No real signal, no structure.** All 6 ICP files (Who-They-Are, Four-Layers-of-Trust, Vocabulary-To-Use/Avoid, What-They-Fear, What-They-Respect) are prose built from single-source blog citations (Focus Digital, one SparkToro-via-Vendasta post, one Deksia post, one Canesta post). No interviews (none possible — zero paying clients), no inclusion/exclusion table, no reachability check, no evidence-tier labeling. All 4 reference skills structure around firmographics/technographics tables, buyer persona cards, anti-ICP exclusion criteria, a scoring rubric, and (where no customers exist yet) a hypothesis-ranking step plus a reachability litmus test ("can you find 500+ matching contacts on Apollo/LinkedIn tomorrow").

Rahul confirmed the approach: keep the broad Founder-Context umbrella, rank "SaaS-serving marketing agencies" as one live hypothesis within it (not the committed answer), build this as a reusable skill (not a one-off rewrite), skip interview-based steps (no customers yet) in favor of hypothesis + web research + a manual reachability check, and restructure the ICP folder to match the reference-skill shape.

## Approach

### 1. New skill: `E:\Rahul Workspace\.claude\skills\icp-research\SKILL.md`

Placed under `.claude/skills/` (not top-level like `de-slop/`) so it's actually discoverable and invokable by Claude Code — `de-slop` currently sits at `E:\Rahul Workspace\de-slop\` and does **not** show up in this session's available-skills list, meaning it's likely not wired in from that location. Don't repeat that mistake for the new skill. (Flag the de-slop location as a separate fix Rahul can decide on later — not in scope here.)

Frontmatter follows the house pattern seen in `de-slop/SKILL.md` (`name`, `description` with trigger phrases, `allowed-tools`). Trigger phrases: "redo ICP research", "new ICP hypothesis", "update ICP", "/icp-research".

Adapted methodology (blending the 4 references for Rahul's actual stage — solo founder, zero paying clients, one outbound channel):

1. **Load context** — read `Founder-Context.md`, `Positioning-and-POV.md`, current `IDENTITY/ICP/*` (any vertical-bet verdict already folded into `ICP.md` carries forward from there — `E:\Obsidian\` is off-limits, don't read it directly; Rahul pastes in anything new from Polsia).
2. **Hypothesis generation** (YALC-style) — 2-4 ranked ICP hypotheses inside the broad CMO/business-owner/B2B/10+ employee umbrella. The agency vertical enters as an already-live, pipeline-tested hypothesis, not a fresh guess.
3. **Comparative scoring** — pain intensity, budget availability, reachability, timing urgency (YALC's rubric), scored from market research since there's no deal data yet.
4. **Deep profile the top hypothesis** (OpenClaudia-style card) — firmographics + technographics, buyer role/seniority, trigger events, pain in JTBD language, objections, messaging angle, vocabulary to use/avoid.
5. **Anti-ICP** — formal inclusion/exclusion table, starting from Founder-Context's stated exclusions (employees, local businesses).
6. **Reachability check** (Goose/YALC-style) — this is manual, not automated: no Apollo/LinkedIn MCP is connected in this workspace, so the skill prompts Rahul to check Sales Navigator/Apollo himself and report back a real contact count, rather than claiming to have verified it.
7. **Evidence labeling** (OpenClaudia convention) — every claim tagged **Validated** (real conversation/deal), **Market-researched** (2+ independent sources, dated), or **Assumption**. No more single-source claims presented as fact — a single source gets flagged as directional-only, same honesty the old `ICP-Profile.md` confidence note had, but applied per-claim instead of as one blanket disclaimer.
8. **Output** — write/replace the files below and stop; do not auto-declare the top hypothesis "the ICP" — that call is Rahul's, matching the existing standing rule that outward-facing claims need his sign-off.

### 2. Restructured `IDENTITY/ICP/` output — consolidated, not split

The old 6 files were the actual mistake to correct here too: each held 20-30 lines, way under what justifies its own file. New rule for this skill's output (and for file-splitting in this workspace generally, per Rahul): **default to one file per topic area; only fork a new file when the combined doc would clear roughly 250-300 lines, or when a piece is consumed in a genuinely different way** (e.g. copy-pasted into live outreach messages) **than the rest.**

Applying that here, the 6 files collapse to 2:

- `ICP.md` — replaces `ICP-Profile.md`, the old `Four-Layers-of-Trust.md`, `What-They-Fear.md`, `What-They-Respect.md`, plus the new hypothesis/scoring and anti-ICP material, under one set of `##` headers: Hypotheses & Scoring, Top Hypothesis Profile (firmographics/technographics/buyer persona/trigger events/pain), Anti-ICP, Objections & Trust. One doc, read top to bottom, updated as a unit.
- `Vocabulary.md` — replaces `Vocabulary-To-Use.md` + `Vocabulary-To-Avoid.md`, kept as its own file specifically because it's a copy-paste reference pulled into outreach/content writing constantly, not a strategy doc read occasionally — that's the "used differently" exception, not a default split. Two-column table (Use / Avoid) inside one file rather than two files.

If a future revision genuinely pushes `ICP.md` past ~300 lines (e.g. profiling 3+ hypotheses in full depth rather than just the top one), split by hypothesis at that point — not before.

### 3. Reconcile `Positioning-and-POV.md`

Update its audience line to point at `ICP.md`'s top-ranked hypothesis instead of independently asserting the broad audience — so the two docs read from one source instead of quietly disagreeing.

## Files touched

- New: `E:\Rahul Workspace\.claude\skills\icp-research\SKILL.md`
- Replaced: the 6 files in `E:\Rahul Workspace\IDENTITY\ICP\` → 2 files (`ICP.md`, `Vocabulary.md`)
- Edited: `E:\Rahul Workspace\IDENTITY\Company-Context\Positioning-and-POV.md` (one section)

## Verification

- Run the skill (`/icp-research` or by name) and confirm it actually produces `ICP.md` + `Vocabulary.md` without silently narrowing scope again — check the Hypotheses & Scoring section keeps the broad umbrella and shows the agency vertical as one ranked, evidence-tagged hypothesis, not a re-committed default.
- Spot-check 3-4 claims in `ICP.md` and `Vocabulary.md` for the Validated/Market-researched/Assumption tag and, for Market-researched claims, 2+ sources.
- Confirm `Positioning-and-POV.md` no longer independently restates the audience — it should reference `ICP.md`.
- Present the reachability-check prompt to Rahul and confirm the skill waits for his real Apollo/LinkedIn number rather than fabricating one.
- Per standing rules, nothing here becomes "the ICP" without Rahul's sign-off — the skill's last step should state that explicitly, not just imply it.

---

# Part 1B — SUPERSEDED, see Part 1C

Everything below this point in the original Part 1B assumed two things that are no longer true: (1) the agency vertical / two-offer Polsia bet is still live, and (2) hypothesis-ranking against it is the right frame. Both wrong — see Part 1C. Left struck through rather than deleted, so the plan stays an honest record of what changed and why.

~~Rahul pasted OpenClaudia's raw ICP-framework template... [8-section restructure built around H1 agency vertical, Polsia pricing/trigger data, EVAL 04/06 status]~~

---

# Part 1C — Rebuild `ICP.md` around the single real offer, no hypothesis, real research

## Context

Rahul corrected two things in one message:

1. **One offer, not two.** "Building AI-Native Companies for CMOs" — audit then build, not training. The Polsia agency-vertical round (two sub-offers: AI seat-adoption training, agency reporting automation) is **abandoned**. Not just off-limits to re-read (that was the earlier rule) — dead. Everything sourced from it (pricing bands, trigger events, EVAL 04/06 references, the `agency-vertical-pipeline-round` memory content) gets stripped from `ICP.md`, `icp-research/SKILL.md`, and this plan, not just flagged as unreachable.
2. **No hypothesis-ranking.** Rahul: "why are you hypothizing, you do not have information on any of competitors... why am I seeing things 'not researched'." Fair — H1/H2 scoring dressed up guesses about an abandoned vertical as if they were rigorous. Correct framing: state the ICP directly from `Founder-Context.md`'s own words (CMOs and business owners, 10+ employees, B2B) — no ranking, nothing to rank it against.

Rahul's third instruction: where there's a real research gap (competitors, pain-point evidence), go research it now rather than leaving it flagged open. Done — see Research below. This is real, dated, multi-source evidence, a clear step up from the single-blog-citation pattern in the original ICP files and from the abandoned Polsia desk research alike.

## Research (done — WebSearch, 2026-07-18)

**The core pain, validated:**
- WRITER 2026 adoption survey: individual AI users see ~5x productivity gains, but only 29% of orgs report significant GenAI ROI, 23% for AI agents — [writer.com/blog/ai-adoption-survey-2026](https://writer.com/blog/ai-adoption-survey-2026/)
- Deloitte State of AI in the Enterprise 2026: 66% report productivity/efficiency gains, but revenue growth stays elusive — 74% of orgs *hope* to grow revenue via AI vs. 20% actually doing so; 79% face adoption challenges (up double digits from 2025) — [deloitte.com](https://www.deloitte.com/us/en/what-we-do/capabilities/applied-artificial-intelligence/content/state-of-ai-in-the-enterprise.html)
- PwC 2026 AI Performance Study: 74% of AI's economic gains are captured by just 20% of companies; PwC's CEO Survey found only 12% of CEOs hit both revenue gain *and* cost reduction from AI — [pwc.com](https://www.pwc.com/gx/en/news-room/press-releases/2026/pwc-2026-ai-performance-study.html)
- Fortune, citing a Gartner study (2026-05-11): AI-driven layoffs are failing to generate the returns companies expected — [fortune.com](https://fortune.com/2026/05/11/ai-automation-layoffs-gartner-study-roi/)
- Forbes Council (2026-06-18), citing McKinsey: workflow redesign has the strongest measured association with bottom-line AI impact — yet only 21% of GenAI adopters have redesigned any workflow; most just bolted AI onto existing process. Also cites a Globalization Partners survey of 2,850 executives: 73% call AI returns "underwhelming," 70% want productivity gains this year or will cut AI spend — [forbes.com](https://www.forbes.com/councils/forbesbusinesscouncil/2026/06/18/the-ai-paradox-why-faster-employees-dont-equal-more-productive-organizations/)
- Fortune (2026-02-17) / NBER analysis of ~6,000 executives: most firms report little measured change to productivity or employment from AI; average AI use clocks in around 1.5 hours/week — [fortune.com](https://fortune.com/2026/02/17/ai-productivity-paradox-ceo-study-robert-solow-information-technology-age/)
- "Workslop" (Stanford/BetterUp research, surfaced via secondary aggregators in this search pass — pin down the primary paper before treating as more than directional): AI-generated output that's unhelpful/low-effort: 40% of workers received workslop in the past month, ~2 hours per incident spent fixing it.

This directly validates the "audit first, then build" mechanism: the McKinsey finding (workflow redesign, not tool deployment, drives bottom-line impact) *is* the thesis behind "Building AI-Native Companies for CMOs" — real, dated, multi-source, not an invented framing.

**Competitors — named people and companies (real, second research pass specifically for this):**
- **[Nick Tabbal, founder of Agentic Consulting](https://agenticconsulting.ai/)** — the closest real match found. Runs a fractional Chief AI Officer practice specifically for **founder-led companies between 20-500 employees**, installing "the operating layer between AI investment and daily workflow" and proving measurable productivity within 90 days. This is functionally the same playbook (audit the gap, build the operating layer, prove it at the company level) at a comparable buyer scale — the one name here that's a direct peer, not just an adjacent category player.
- **Paul Okhrem** (fractional CAIO, founder of Elogic Commerce / Uvik Software) — same category (fractional Chief AI Officer), but enterprise-tier: $1,000/hour, 100-hour minimum, $100K project floor. Not a peer at Rahul's stage — noted as the high end of the category, via [Jake Jorgovan's CAIO consultant roundup](https://jake-jorgovan.com/blog/chief-ai-officer-consulting-firms).
- **John Byron Hanby IV**, founder/CEO of [Iternal Technologies](https://iternal.ai/fractional-chief-ai-officer) — advises Fortune 500s and federal agencies. Same caveat: enterprise-tier, not a direct peer, but confirms the category is real and established at the top end.
- [Agentik {OS}](https://www.agentik-os.com/) — "Chief AI Officer as a Service" as a productized company (not a named individual): embedded AI operating system, orchestrated agents + a 14-audit "Quality Arsenal."
- [AI-Native Agency](https://ai-native-agency.com/) — production AI workflow builds from $15K, fixed scope/price, live by week 7.
- Adam Robinson (RB2B) — not a competitor (different product entirely), but a real, named precedent for the build-in-public-on-LinkedIn distribution model Rahul is already running: zero to $5.5M ARR in 40 weeks, LinkedIn-only.
- [Audity](https://auditynow.com/) and [ConsultancyOS](https://consultancyos.ai/) — adjacent category (B2B2B: they sell audit/delivery tooling *to* consulting firms, not directly to CMOs), not direct competitors, kept for category context only.
- Checked specifically and found nothing closer: no other named solo operator running the identical "audit AI usage, then rebuild the company's workflows for ROI" motion at Rahul's buyer scale (small/mid B2B, 10+ employees, solo delivery) turned up in this pass. Agentic Consulting/Nick Tabbal is the one to actually study — closest positioning and buyer-scale match found.

**Pricing anchors — including solo-operator-specific tiers found in this pass:**
- Solo AI-consulting pricing (2026, [Build to Thrive](https://www.buildtothrive.co/p/build-to-thrive-the-ai-blueprint-348)): three real rungs — Micro Consulting $750-3,000, productized audits $1,500-3,000, "Above the Platform" retainers $15,000-30,000/month. This tier is the closer match to Rahul's actual stage than the earlier generic enterprise-audit bands.
- Broader market bands (still relevant as ceiling/context): discovery/audit engagements $2K-5K (smaller scope) to $25K-60K (comprehensive/larger company); single-workflow MVP automation $5K-25K; AI-Native Agency's production builds from $15K.
- 2026 market trend: fixed-scope/fixed-price productized offers over hourly billing.

Revised anchor for solo stage: audit entry around $1,500-3,000 (productized-audit band), build/retainer scaling toward $15K+/month as proof accumulates — matches the solo-operator pricing tier found, not the enterprise bands.

## Approach

Rewrite `ICP.md` in the locked 8-section order (unchanged ask from the original Part 1B: Executive Summary / Company-Customer Profile / Pain Points and Goals / Buyer Personas / Objection Handling / Channel Strategy / Research Templates / Validation Plan) — but now:

1. **Executive Summary** — states the single offer plainly: Automations Pal audits how AI is actually used across a company, then rebuilds the workflows so gains show up at the company level, not just individually. ICP stated directly from `Founder-Context.md`: B2B companies, CMO or business owner buyer, 10+ employees. No hypothesis language, no ranking, no scoring table.

2. **Company/Customer Profile** — Firmographics/Technographics/Situational Triggers/Qualifying Criteria filled from `Founder-Context.md` directly (10+ employees, B2B, actively using AI but not seeing company-level ROI) plus the real research above (e.g. situational trigger: "adopted AI broadly, individual productivity is up, revenue/ROI hasn't moved" — Market-researched, multi-source). Disqualifying criteria carries forward from Founder-Context's stated exclusions (employees, local businesses) — nothing Polsia-specific (agency staff-count bands, GHL, etc.) survives.

3. **Pain Points and Goals** — one real, well-evidenced pain point (not two offer-specific ones): the productivity-without-ROI gap, using the per-pain-point template (Severity/Frequency/Current workaround/Cost of inaction/Emotional impact/Quote/Category), each line citing the actual research above rather than a Polsia stat. Quote field stays "Pending — no customer interviews conducted yet" — the research above is market data, not a customer quote, and shouldn't be dressed up as one.

4. **Buyer Personas** — built around the CMO / business-owner buyer per Founder-Context, not an agency-owner/ops-lead split (that was Polsia-specific). 1-2 cards, explicitly marked as composites, not interviewed people.

5. **Objection Handling** — PRICE/TIMING/TRUST/INERTIA/AUTHORITY/TECHNICAL, filled where the research above actually supports something (e.g. PRICE can now cite real market bands instead of "no evidence yet"), honestly marked "no evidence yet" everywhere it still doesn't.

6. **Channel Strategy** — no Polsia Stage 4-A reference at all now (dead source). State plainly this hasn't been researched yet rather than citing an abandoned pipeline stage.

7. **Research Templates** — same discovery-call starter questions concept, rewritten around the single offer's pain (AI adoption vs. ROI gap) instead of the two dead sub-offers.

8. **Validation Plan** — drop the EVAL 04/06 verdict-gate framing entirely (dead). Validation now just means: real client conversations, real reachability check (Rahul's Apollo/LinkedIn number, still open), and Rahul's own sign-off — no external pipeline gate to point to anymore.

## Also update

- `.claude/skills/icp-research/SKILL.md` — remove the hypothesis-generation/scoring steps (Steps 2-3 in the original procedure) entirely; the skill now documents the single stated ICP directly and re-researches/refreshes evidence on re-run, it doesn't rank alternatives. Remove any remaining Polsia/agency-vertical-memory references.
- Part 2, Step 2 (`Offer.md`) and Step 3 (`Pain-Point-Callouts.md`) — both still describe two offers; need rewriting to the single offer (see edits below).

## Verification

- `ICP.md` names one offer, one stated ICP (no hypothesis table, no scoring), and zero remaining references to Polsia, EVAL 04/06, agency staff-count bands, or GHL.
- Every claim in Pain Points/Objection Handling either cites one of the real sources above or says "no evidence yet" — nothing dressed up as researched that isn't.
- `icp-research/SKILL.md` no longer contains a hypothesis-ranking step.

---

# Part 2 — Plan-storage fix, business context, ICP pain-point callouts

## Context

This plan itself was saved wrong: the harness put it at `E:\.claude\plans\now-i-dont-like-mighty-sun.md` (global plans folder, random name) instead of `E:\Rahul Workspace\.claude\plans\`, named for the task — which is the project's own standing rule (`CLAUDE.md`: "Plans go in `E:\Rahul Workspace\.claude\plans\`, named for the task they plan — never the harness's random default name."). Rahul caught it and wants two things: this specific file relocated/renamed now, and this to happen automatically on every future accepted plan without being asked.

Separately, Rahul redirected priority: de-slop's location fix (flagged at the end of Part 1) waits. Business context needs refining first — specifically, `IDENTITY/Company-Context/Offer.md` is currently an empty file, which is a real gap other docs already lean on (`Positioning-and-POV.md`'s value proposition section references "the offer" without one existing to point to). Then, once that's solid, build ICP pain-point callouts: not another JTBD bullet list (already in `ICP.md`), but direct-address, hyper-specific statements in the register of Rahul's example —

> "I know you have given access to AI tools to all your 48 employees and they are very happy and are productive, but there is no growth in revenue. What happened?"

The mechanism: specificity (a real headcount, a named situation, a blunt direct question) is what triggers Layer 1 of the Four Layers of Trust ("do they know my world?") on first contact — it reads as "this person actually looked at my business," not as a template. Written as reusable templates with `[bracketed variables]` filled in per real prospect before sending — not one-off worked examples. (Originally scoped to two live offers; superseded — see Part 1C. Now: single offer, single pain point.)

Also mid-session, Rahul redefined the read/write boundary for this project entirely: global `E:\.claude\` context is now scoped to `SOUL.md`/`IDENTITY.md`/`USER.md` only (not `AGENTS.md`/`TOOLS.md`/`WORKSPACE.md`/`HANDOFF.md`/global memory), memory goes fully local, and `E:\Obsidian\` is now off-limits entirely, not just `Old/`. That's already written into `CLAUDE.md` ("Local environment boundaries" section) and into `icp-research/SKILL.md` (Obsidian reference removed) out of band, ahead of this plan's approval — noted here so the plan stays an accurate record rather than silently going stale.

## Approach

### 1. Fix plan storage (do this first, mechanically)

- Move this file from `E:\.claude\plans\now-i-dont-like-mighty-sun.md` to `E:\Rahul Workspace\.claude\plans\`, renamed to describe the task (e.g. `icp-research-skill-and-business-context.md`) — covers all three parts of this plan since they're one continuous approved session.
- ~~Log the miss in `CLAUDE.md`~~ — already done directly (out-of-band, alongside the local-environment-boundaries change), along with the "auto-relocate on approval" standing rule. Nothing left to do here except the file move itself.

### 2. Fill `Offer.md` — single offer

Source material: `Founder-Context.md` (the problem statement: individual AI productivity not becoming company ROI, audit-then-build), `Positioning-and-POV.md` (value proposition, category, arch enemy), and the real market research + pricing anchors gathered in Part 1C (WRITER/Deloitte/PwC/Forbes-McKinsey/Fortune-NBER on the ROI gap; Agentik OS / AI-Native Agency / audit-pricing bands on the competitive/pricing side). No Polsia content anywhere in this file.

Structure:
- **What we sell** — "Building AI-Native Companies for CMOs," one offer, drawn directly from `Positioning-and-POV.md` and Rahul's own naming (no new claims).
- **Mechanism** — audit first (how AI is actually used across the company today), then rebuild the workflows so gains compound at the company level — directly matches the McKinsey workflow-redesign finding from Part 1C's research, cited as the evidence for why this mechanism (not more tool rollout) is the right one.
- **Pricing** — anchored to the solo-operator bands from Part 1C research: audit entry around $1,500-3,000, build/retainer scaling toward $15K+/month as proof accumulates, tagged Market-researched with sources, explicitly marked as an anchor/starting point, not a tested price (no real deal data yet).
- **What this does NOT do** — explicit boundary, pulled from Founder-Context's exclusions (not a SaaS tool, not generic AI consulting, not per-employee training with no company-level ROI tie-back, not the abandoned agency-vertical sub-offers).

Keep this to one file — single topic area, nowhere near the 250-300 line threshold.

### 3. Build ICP pain-point callouts — single offer

New file: `IDENTITY/ICP/Pain-Point-Callouts.md` — separate from `ICP.md` for the same reason `Vocabulary.md` is separate: copy-paste material for live outreach, not a strategy doc read occasionally.

Pull the one real pain point from `ICP.md`'s Pain Points and Goals section (post Part 1C rebuild — the productivity-without-ROI gap) and write it as direct-address callouts in Rahul's register:
- Number-led: "I know you've rolled AI out to your team of [N] and everyone's genuinely more productive — but revenue hasn't moved. What happened?" (`[N]` = real headcount, filled per prospect)
- Question-led: "How many hours a week is your team actually spending on AI tools, and where's that showing up in the P&L?"
- Evidence-backed: a version citing the real stat directly — e.g. "Most companies that roll out AI never redesign the workflow around it — that's the ~80% of orgs seeing no revenue impact from AI right now. Is that where [Company] is?" (cites the Deloitte/Forbes-McKinsey research from `ICP.md`, not an invented number)

3-4 variants total, each citing which `ICP.md` Pain Points line it's built from. Bracketed variables (`[N]`, `[Company]`) filled per real prospect before sending — never fabricated.

## Files touched

- Moved: plan file → `E:\Rahul Workspace\.claude\plans\icp-research-skill-and-business-context.md`
- Edited: `E:\Rahul Workspace\CLAUDE.md` (rule-violation log entry)
- Edited: `E:\Rahul Workspace\IDENTITY\Company-Context\Offer.md` (filled in, was empty)
- New: `E:\Rahul Workspace\IDENTITY\ICP\Pain-Point-Callouts.md`

## Verification

- Confirm the plan file exists at the project path with a descriptive name and is gone from the global `E:\.claude\plans\` location.
- Read `Offer.md` back and confirm every claim traces to an existing source doc (Founder-Context, Positioning-and-POV, or the Polsia pricing stages already cited in `ICP.md`) — no new invented claims.
- Read `Pain-Point-Callouts.md` back and confirm each callout names which `ICP.md` trigger/pain it's built from, and that bracketed variables are used for anything prospect-specific rather than fabricated numbers.
- Sanity-check tone against Rahul's own example: direct second-person address, one concrete number or situation, ends on a plain question — not a pitch.
