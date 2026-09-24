# BENCH — MVI (Minimum Viable Idea) Design

**Source: repo `validating-customers` Task 2 + Notion AI Prompt "Steps to Develop and Test Your Minimum Viable Idea" (`52ec9add...`).** Notion's version is a single generic prompt template with no distinct structure — converged into repo's richer 7-field format, same pattern as GTM Power Hour. **Design only — launching it is `[INSIDER-REQUIRED]`**, scheduled for Sprint 2 Weeks 5-6 in `16-90-day-gtm-plan.md`.

## Why the standard MVI menu doesn't quite fit, and what to do instead

The repo's MVI types (landing page, explainer video, fake-door test, pre-sell, etc.) all assume testing whether a product *should* exist. BENCH already has a live product — the real open question isn't "should this exist," it's "does the specific positioning claim hold up against a real case." So the MVI here is a **hybrid: Concierge + Content Test** — manually run BENCH's real scan against a real or representative case, and use that as the test artifact, rather than building a fake-door page for something that already exists.

## The MVI

1. **Core value proposition being tested:** "Know before you ship" — the positioning anchor from `13-value-proposition-canvas.md` — specifically whether it holds up as a *concrete, credible claim* once a prospect sees their own (or a realistic) case run through it, not just as an abstract pitch.
2. **Format:** A personalized Loom: run BENCH's actual scan against a willing prospect's real repo (or a representative sample repo if they won't share one) and narrate the findings, directly addressing whichever of the top-scored problems (`21-market-problem-map.md`'s P1-P4) shows up in the results.
3. **Target audience:** The same 10-20 prospects from `26-interview-guide-and-recruitment-plan.md` — this MVI is a 1:1 follow-up artifact, not a broadcast.
4. **Distribution plan:** Sent individually after each interview, not posted publicly — matches the founder-led, network-driven channel already identified (`11`, `12`).
5. **Success metrics:**
   - Primary: % of recipients who ask for a real account or next step after watching.
   - Secondary: quality/specificity of the questions they ask back — do they push on the production-monitoring gap or the security/data-access question (both known SWOT weaknesses)? That's a signal the positioning is landing seriously enough to trigger real due diligence, not polite interest.
6. **Timeline:** Sprint 2, Weeks 5-6.
7. **What this tests:** Directly tests Leap-of-Faith assumption #7 from `28-assumption-map.md` (does the scan catch what prospects actually care about) with a real artifact instead of a description — and stress-tests the Value Prop Canvas's "Strong fit" claims against a live case rather than a hypothesis.

## One risk worth naming

Running the scan on a prospect's real codebase is a bigger trust ask than most MVI formats — it's the same "codebase read access" objection flagged repeatedly (SWOT weakness, `01`). If a prospect won't share a real repo, the fallback (a representative sample repo) is weaker evidence — worth tracking which version was used per prospect so the results aren't read as more validated than they are.
