# Content Pillar Research — Skill + Signal Bank

## Context

Automations Pal has 5 locked content pillars (`CONTENT/References/content-pillars.md`) and one rigorously-evidenced ICP pain point (`IDENTITY/ICP/ICP.md`, evidence-tagged Validated/Market-researched/Assumption). What's missing is the layer Rahul just pasted the methodology for: a bank of 20+ scene-specific **pain signals** and 20+ scene-specific **dream signals**, pulled from where real people in this buyer's orbit actually talk (LinkedIn, blogs, Substack) — not generic category-level pain ("too many tabs open") but real scenes ("Wednesday afternoon, nobody needed you all day"). Each signal becomes hook/post/subject-line fodder. Rahul wants this made repeatable as a skill, not a one-off, and wants the output held to real-evidence discipline (no sugarcoating, no invented quotes) with a de-slop pass before delivery.

This is a research-methodology + skill-creation task, not a code task — "explore" here meant reading the existing ICP/content/de-slop scaffolding to avoid re-deriving or contradicting what's already locked.

## What already exists (don't duplicate)

- `IDENTITY/ICP/ICP.md` — one formally researched pain point (productivity-without-ROI gap), Market-researched severity 8/10, plus goals/JTBD. Stays as-is; it's the rigorous single-pain-point doc, not the signal bank.
- `CONTENT/References/content-pillars.md` — 5 locked pillars (ROI Gap, Workflow Redesign, Taste Is the New Skill, Building in Public, Chasing Shiny vs Impact), each with sourced stats and bucket assignments. The new signal bank feeds these pillars; it doesn't replace or re-derive them.
- `.claude/skills/icp-research/SKILL.md` — the evidence-tagging discipline (Validated / Market-researched / Assumption, 2+ sources or explicit single-source flag, never fabricate a quote) to reuse, not reinvent.
- `.claude/skills/de-slop/SKILL.md` — detects and suggests, never edits; grades in bundles of 3 via subagents; each check has its own standard file.
- `IDENTITY/ICP/Pain-Point-Callouts.md` — existing outreach one-liners built from the single ICP pain point; scene-signals are a different, larger layer feeding content specifically, not outreach copy.

## Tool reality check (important, changes the plan)

Neither `tavily` nor `exa` MCP tools are actually loaded in this session — `ToolSearch` returned nothing for both, even though `.mcp.json` has valid config for both (confirmed keys present). This matches the documented recurring issue in `CLAUDE.md`: adding an MCP server doesn't make it usable until a restart. Two options:

1. **Restart now** so the MCP tools register, then run the research with proper MCP calls.
2. **Use Tavily's REST API directly via Bash/curl** (the documented fallback verification method in `CLAUDE.md`) — this is also literally "using the Tavily API" as Rahul asked, so it satisfies the request without waiting on a restart.

Recommendation: go with (2) for this round so momentum doesn't stall on a restart, and register the MCP properly next natural restart. The skill itself should check for the MCP tool first and fall back to direct REST calls if not found, so it works either way in future sessions.

## The skill: `.claude/skills/content-pillar-research/SKILL.md`

Single-file skill (mirrors `icp-research`'s one-file discipline — no references/ subfolder needed at this size). Trigger phrases: "content pillar research", "find pain signals", "build the signal bank", "/content-pillar-research".

**Procedure:**

1. **Load context** — `Founder-Context.md`, `ICP.md`, `Vocabulary.md`, `content-pillars.md`. Never re-derive the 5 pillars or the locked ICP pain point; this skill produces the signal layer underneath them.
2. **Search real platforms** — Tavily REST (`api.tavily.com/search`) as primary, Exa as secondary/cross-check once its MCP is confirmed loaded. Targeted queries combining: CMO/marketing-ops AI-ROI frustration language, `site:substack.com` essays on AI adoption gaps, `site:reddit.com` marketing/CMO threads, MarTech/Gartner/Forbes commentary quoting real practitioners, and LinkedIn posts where the search snippet itself carries quotable, specific text (LinkedIn full posts are largely non-crawlable without login — flag this constraint rather than force a LinkedIn-only bank).
3. **Extract signals, never invent** — for each candidate, fetch the actual source (WebFetch), pull a direct quote or a tight, attributed paraphrase of a real scene. Reject anything that can't be traced to a real URL. Reject category-level phrasing ("too busy," "lots of tools") — keep only scene-specific detail (a moment, a day, a number, a feeling).
4. **Classify** — Pain vs Dream signal; tag which of the 5 existing pillars each one feeds; note source, platform, date, and (if public) the person/handle.
5. **Category-champion pass** — cross-reference the competitor landscape already logged in `content-pillars.md` (Nick Tabbal, Adam Robinson, etc.) plus 3-5 more real names actively posting in the "AI adoption / workflow ROI" lane, note what word/angle each already owns, and surface (not decide) which word Automations Pal could credibly claim given what's unclaimed. Evidence-tagged, framed as a candidate for Rahul's sign-off — not locked, matching how `Positioning-and-POV.md` already treats the mantra as unconfirmed.
6. **Output** — `CONTENT/Signal-Bank.md`: two lists (20+ pain, 20+ dream), each entry with its source citation and pillar tag. No entry ships without a real citation.
7. **De-slop gate before delivery** — this is a research artifact, not outward marketing copy, so the applicable checks are Factual accuracy, Consistency, AI-writing tells, and Completeness-against-the-ask (every signal traceable, 20+/20+ met, no generic slop language). Voice/company-fit/visual don't fire (internal doc, no brand voice at stake). Run per de-slop's own bundle-of-3-subagents procedure; log to `Intelligence/de-slop-log.md`.

## Execution order after this plan is approved

1. Relocate this plan file to `E:\Rahul Workspace\.claude\plans\content-pillar-research-skill.md` (first action, automatic, per the standing rule).
2. Write the skill file (Staging-stage write, needs Rahul's go-ahead per the project's 3-gate workflow — this plan approval covers the skill file specifically; running the actual research and writing `CONTENT/Signal-Bank.md` is a second, explicit go since it's a separate content deliverable).
3. Run the skill once: real Tavily/curl searches, produce `CONTENT/Signal-Bank.md`.
4. De-slop pass on the Signal Bank; fix anything flagged as a blocker (unsourced signal, invented quote, generic phrasing) before showing Rahul.
5. Present the Signal Bank + category-champion candidates to Rahul for review — nothing here becomes canon (pillars, positioning, word choice) without his explicit sign-off.

## Verification

No code to run. Verify by: spot-checking 3-5 signal citations actually resolve to the quoted content; confirming the pain/dream counts are each ≥20; confirming zero fabricated quotes (every entry has a real URL); confirming the de-slop pass ran and any blocker findings were resolved before delivery, not just noted.
