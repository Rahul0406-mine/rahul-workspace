---
name: icp-research
description: PAUSED 2026-08-27 — built for Automations Pal's now-dropped CMO-audit offer. There is no offer or company right now, so there is no ICP to research. Do not invoke unless a real offer exists again to define an ICP for; check with Rahul first.
allowed-tools: Read, Grep, Glob, WebSearch, WebFetch, Write, Edit
---

**PAUSED 2026-08-27.** This skill defines an ICP for a paying offer. Automations Pal's offer is retired (see root `CLAUDE.md` "Pipeline / offers") — Rahul is currently an individual studying AI-native GTM in public, not selling anything. Nothing below is current; kept as reference for if/when a real offer exists again.

# ICP Research

Defines and keeps current Automations Pal's Ideal Customer Profile for its one offer:
Building AI-Native Companies for CMOs. Adapted from four reference methodologies
(Product Faculty's icp-definition, YALC's icp-definer, OpenClaudia's icp-builder,
Goose's icp-identification) for the stage this business is actually at: solo founder,
zero paying clients, one outbound channel, one offer. There is no hypothesis-ranking
step — the ICP is stated directly from `Founder-Context.md`'s own words, not scored
against alternatives. Interview-heavy and existing-customer-analysis steps from the
reference skills don't apply yet either — this skill substitutes real web market
research (run it, don't skip it) plus a manual reachability check.

## Output discipline (read this before writing anything)

The mistake that triggered this skill's creation was 6 files at 20-30 lines each
under `IDENTITY/ICP/`. A later mistake was hypothesizing a ranked sub-vertical (an
abandoned Polsia pipeline bet) as if it were researched. Do not repeat either.

- Default to **one file per topic area**. Only create a new file when the combined
  doc would clear roughly 250-300 lines, or when a piece is consumed in a genuinely
  different way than the rest (e.g. copy-pasted into live outreach constantly, vs. a
  strategy doc read occasionally).
- This skill's output is `IDENTITY/ICP/ICP.md` and `IDENTITY/ICP/Vocabulary.md`. Do
  not fork additional files without checking with Rahul first.
- Every substantive claim gets one of three evidence tags: **Validated** (from a real
  conversation or deal), **Market-researched** (2+ independent, dated sources, or a
  single named/credible source explicitly flagged as such), or **Assumption**. Where
  there's a real research gap, go research it (WebSearch) rather than leaving it as
  an unresearched guess — but never dress up a guess as researched.
- Never hypothesize or rank alternative verticals/sub-offers. There is one offer and
  one stated ICP. If Rahul wants to test a new vertical or offer, that's a new,
  explicit instruction from him, not something this skill invents.
- Do not reference the Polsia pipeline, `E:\Obsidian\`, or the abandoned
  agency-vertical bet (AI seat-adoption training, agency reporting automation) —
  that research is dead, not just off-limits to re-check (see `CLAUDE.md` "Local
  environment boundaries" and "Rule violations log").

## Procedure

### 1. Load context

Read, in order:
- `IDENTITY/Company-Context/Founder-Context.md` — Rahul's own stated audience and
  offer (source of truth)
- `IDENTITY/Company-Context/Offer.md` and `Positioning-and-POV.md`
- `IDENTITY/ICP/ICP.md` and `IDENTITY/ICP/Vocabulary.md` if they already exist (this
  is a refresh, not a blind restart)

### 2. Refresh the market research

Real WebSearch research on: the core pain (individual AI productivity vs. company-level
ROI/revenue), named competitors/comparables actually running a similar audit-then-build
motion (search for named people/companies, not just generic company pages — Rahul
wants real names, and to be told plainly if none are found rather than a guess), and
current pricing anchors for comparable solo/small-operator AI-consulting offers. Date
every source. 2+ independent sources for "Market-researched"; a single strong named
source (e.g. a specific survey or named practitioner) is fine if explicitly flagged as
single-source rather than silently treated as more solid than it is.

### 3. Fill the ICP directly — no ranking

Company/Customer Profile (firmographics, technographics, situational triggers,
qualifying criteria — including disqualifying, i.e. the old "Anti-ICP" concept, folded
in here) filled from `Founder-Context.md`'s stated audience (B2B, 10+ employees, CMO
or business owner buyer) plus the research from Step 2. No hypothesis table, no
scoring, no competing options — this is the stated ICP, not a candidate.

### 4. Pain Points and Goals

The real pain point(s) found in research, in the locked structure: Severity (1-10),
Frequency, Current workaround, Cost of inaction, Emotional impact, Quote (always
"Pending — no customer interviews conducted yet" until a real one exists — never
fabricate one), Category (Functional/Financial/Process/Social/Emotional). Plus Goals:
Primary/Secondary/Dream Outcome/JTBD.

### 5. Buyer Personas

1-2 cards for the CMO/business-owner buyer, explicitly marked as Assumption-tier
composites built from market research, not real interviewed people, until real
conversations exist.

### 6. Objection Handling

PRICE/TIMING/TRUST/INERTIA/AUTHORITY/TECHNICAL. Fill what the research actually
supports (e.g. PRICE can cite real market pricing bands); mark categories with no
evidence "no evidence yet" rather than inventing a response framework.

### 7. Channel Strategy / Research Templates / Validation Plan

Channel Strategy: only claim channels with real evidence (Rahul's own confirmed
LinkedIn presence counts; buyer-specific channel research only if actually run).
Research Templates: a short discovery-call question set for when real conversations
start. Validation Plan: reachability check (below) + real client conversations +
Rahul's explicit sign-off — no external pipeline/verdict gate to point to.

### 8. Reachability check — human-in-the-loop

No Apollo/LinkedIn Sales Navigator MCP is connected in this workspace. Do not
estimate or fabricate a contact count. Ask Rahul directly: "Can you find real
contacts matching [the ICP's title/seniority/company-size filters] on LinkedIn or
Apollo? Roughly how many?" Record his actual answer in `ICP.md` as Validated evidence
once given; leave the field open ("pending Rahul's check") until then.

### 9. Vocabulary

Regenerate the use/avoid table against the single stated ICP (CMO/business-owner
buyer), not any sub-vertical. Every row needs 2+ sources or an explicit
single-source/Assumption flag. Output to `Vocabulary.md`.

### 10. Write output

- `IDENTITY/ICP/ICP.md`, in the locked 8-section order: EXECUTIVE SUMMARY /
  COMPANY-CUSTOMER PROFILE / PAIN POINTS AND GOALS / BUYER PERSONAS / OBJECTION
  HANDLING / CHANNEL STRATEGY / RESEARCH TEMPLATES / VALIDATION PLAN.
- `IDENTITY/ICP/Vocabulary.md`: single two-column (Use / Avoid) table.
- Close `ICP.md` with a line stating this is a working draft pending Rahul's
  sign-off, per the Validation Plan section — never declare it settled.

## Hard rules

- No new files beyond `ICP.md` and `Vocabulary.md` without checking with Rahul first.
- No claim without an evidence tag.
- No reachability number without Rahul actually providing one.
- No hypothesis-ranking, no sub-vertical guessing — one offer, one stated ICP.
- No Polsia/Obsidian references, no fabricated quotes, no invented competitor names
  — if a real search turns up nothing, say so plainly.
