---
name: content-pillar-research
description: PAUSED 2026-08-27 — built for Automations Pal's now-dropped CMO-audit offer and its 5 old pillars, and its file paths (CONTENT/References/content-pillars.md, CONTENT/Signal-Bank.md, Claude Outputs/Linekdin/) predate the Second Brain restructure and no longer exist. Needs a full rebuild around Rahul's new no-company, AI-native-GTM-learning positioning before use.
allowed-tools: Read, Grep, Glob, Bash, Write, Edit, Agent
---

**PAUSED 2026-08-27.** Built for the retired CMO-audit offer's 5 pillars (see root `CLAUDE.md` "Pipeline / offers") and pre-Second-Brain file paths that no longer exist. Both the audience (was CMOs, now open/undefined) and the storage locations changed. Don't invoke until this skill is rewritten for the new positioning — the procedure below is historical reference, not current instructions.

# Content Pillar Research

Produces the layer underneath `CONTENT/References/content-pillars.md`'s 5 locked pillars: a bank of real, scene-specific pain and dream signals pulled from where the ICP (CMOs and B2B business owners wrestling with AI-adoption-without-ROI) and adjacent practitioners actually talk in public: LinkedIn, Substack, industry blogs, Reddit. Every signal traces to a real, cited source. Nothing here is invented, composited, or softened. Rahul's own words: don't sugar coat it.

This is not the ICP methodology (`icp-research` skill owns that: one rigorously-evidenced pain point in `IDENTITY/ICP/ICP.md`, Validated/Market-researched/Assumption tags). This skill produces a wider, rawer layer: pain and dream signals, each a real scene, quote, or number from a real source, that become hooks, post openers, or subject lines. Category-champion research (which word Automations Pal could credibly own) rides along as a secondary output.

## Why this exists

Generic pain points ("too many tabs open") don't land. Resonant copy is specific: a scene, a number, a moment someone actually lived through. The only way to get real scenes without fabricating them is to go find where real people already described them, then cite the source. This skill is that search-and-extract process, made repeatable instead of re-derived each time.

## Procedure

### 1. Load context

Read first, don't re-derive:
- `IDENTITY/Company-Context/Founder-Context.md`: ICP definition, Rahul's own stated topics
- `IDENTITY/ICP/ICP.md` and `Vocabulary.md`
- `CONTENT/References/content-pillars.md`: the 5 locked pillars signals must map to

### 2. Check tool availability, then search

Check whether `tavily` or `exa` MCP tools are actually loaded this session (`ToolSearch` for `mcp__tavily__*` / `mcp__exa__*`); they're configured in `.mcp.json` but registering them requires a session restart, a known recurring gap in this workspace. If loaded, use the MCP tools directly. If not, call Tavily's REST API directly via Bash/curl (`https://api.tavily.com/search`, POST, JSON body `{api_key, query, search_depth: "advanced", max_results}`, key lives in `.mcp.json`). This is still "using the Tavily API," just not through the MCP wrapper.

Run searches in batches (write query lists to files in the scratchpad, loop a small Python/curl script over them) rather than one call at a time: cheaper and easier to review.

**Save every raw response.** Each search call's raw JSON (Tavily response, Exa response, or a fetched page's raw extract) gets written to `Claude Outputs/Linekdin/Research/` (folder name matches the existing typo already in use under `Claude Outputs/Linekdin/Posts/` — don't "fix" it, it's the real path). One file per query or per batch, named for the query family and date (e.g. `pain-cmo-roi-2026-07-22.json`). This is not scratch data: it's the receipt trail for a future "here's what I found after digging through 50+ sources" build-in-public post, so it survives past this session, unlike the scratchpad.

Target three query families:
- **Pain**: CMO/business-owner AI-ROI frustration, board/CFO pressure, tool sprawl, burnout, "adopted AI but revenue flat" language, shiny-object-syndrome, agentic-AI job anxiety.
- **Dream**: proved ROI to the board, workflow redesign results (real studies, e.g. INSEAD/Harvard field experiments), solo/lean-team wins, consultant audit case studies, "for the first time it paid for itself" moments.
- **Category-champion**: who else is publicly writing in this exact lane (fractional CAIO, AI-workflow-audit consultants, "operator to architect" framing) and what word/angle they already occupy.

Note: full LinkedIn post text is largely non-crawlable without login. Search snippets often carry enough (many Tavily results return substantial excerpts), but don't force a LinkedIn-only bank. Substack, blogs, Reddit, and named-author industry pieces are equally valid and often richer.

### 3. Extract signals, never invent

For each candidate: pull a direct quote or a tight, attributed paraphrase of a real scene, number, or moment. Reject anything that can't be traced to a real URL. Reject category-level phrasing ("too busy," "lots of tools"): keep only scene-specific detail such as a boardroom exchange, a specific dollar figure, a named person's own words, a described moment.

### 4. Classify and tag

For each signal: Pain or Dream; which of the 5 `content-pillars.md` pillars it feeds (The ROI Gap / Workflow Redesign / Taste Is the New Skill / Building in Public / Chasing Shiny vs Impact); source URL, publication/platform, author name if public, date if available.

**Separate scene-specific signals from supporting stats.** A named person's own words about a specific moment ("my CFO pulled me into his office") is a scene-specific signal, hook-ready as-is. An aggregate survey stat ("86% of CMOs report X") is real and citable but not a lived scene; it belongs in a separate supporting-stats list, useful for Authority-bucket posts but not to be counted toward the scene-specific quota. Keep the two lists visually distinct in the output so nobody mistakes a statistic for a hook.

### 5. Category-champion pass

Cross-reference the competitor landscape already logged in `content-pillars.md` (Nick Tabbal, Adam Robinson) plus whatever the search turns up. Flag words or framings that are already occupied. For example, "Operator to Architect" is not open: Ash Khalek / Matt Gray and Jamal Khan's "Architect-Operator" both already use it, and it traces to the Founder OS content system, not to Rahul originally. Surface candidates with evidence; never lock a decision. Positioning changes need Rahul's explicit sign-off, same discipline as `Positioning-and-POV.md`'s unconfirmed mantra.

### 6. Write output

`CONTENT/Signal-Bank.md`: scene-specific pain signals, scene-specific dream signals, supporting stats (pain and dream), and a category-champion findings section. Each entry carries its citation and pillar tag. Single file: no new files without checking with Rahul first, matching this workspace's file-sprawl discipline.

### 7. De-slop gate before delivery

This is a research artifact, not outward marketing copy: Voice and Visual don't fire. Run the applicable de-slop checks (Factual accuracy, Consistency, AI-writing tells, Readability, Completeness-against-the-ask) via the de-slop skill's own bundle-of-subagents procedure before showing Rahul. A signal with no real citation, an invented quote, or an em dash is a blocker: fix before delivery, not after.

## Hard rules

- No signal ships without a real, checkable source URL.
- No invented quotes, no composited "typical" scenes.
- No category-level pain phrasing counted as a scene-specific signal; aggregate stats go in their own list.
- No positioning/word decision gets locked here: surface candidates, Rahul decides.
- No new files beyond `CONTENT/Signal-Bank.md` without checking first.
- No em dashes anywhere this skill writes, per the project's standing rule.
