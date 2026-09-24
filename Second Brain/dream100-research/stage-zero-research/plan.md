# Stage Zero Research — 3 Tracks, 2-Round Query Expansion, Full Logging

## Context

Before picking any Dream 100 company, Rahul wants external, data-driven validation of the whole method. Three separate research tracks, run one at a time, each in two rounds (first-degree query set, then a second-degree set refined from what round one actually returned). Every tool call, every link, every output gets logged to disk as it happens, not just synthesized after the fact, so this is checkable and reusable at day 10 or day 20, not just today.

Tracks stay strictly separate, not merged, per explicit correction this session:
- **Track 1**: individual people, build-in-public GTM/outbound research and content. No agencies.
- **Track 2**: industry cold-email-friendliness data, which verticals respond, which don't.
- **Track 3**: live outbound/GTM/Clay agencies, their case studies and blogs.

Tools: native WebSearch and Exa (curl fallback against the REST API directly, key already in `.mcp.json`, confirmed usable without a session restart, no MCP registration needed) for blogs/YouTube/Substack. **`opencli twitter search`** (logged-in Chrome bridge, confirmed live) for every X-platform query — pilot-tested 2026-08-28, surfaces real individual posts (full text, engagement) that WebSearch/Exa cannot reach at all through X's login wall. **LinkedIn has no keyword/content search via any tool** (not WebSearch, Exa, Composio, or OpenCLI — LinkedIn's platform doesn't expose one); LinkedIn discovery is name-first, not query-first: use Step 0's known-precedent list plus names surfaced via X/blog/YouTube, then pull each person's post history with `opencli linkedin posts` once their handle is known. Composio (X/Instagram/LinkedIn connected) was evaluated and ruled out for this research thread — see pilot findings below.

## Folder structure (all under this same dated folder)

```
2026-08-28-stage-zero-research/
  README.md                  overview, status
  plan.md                    this file
  pilot/                     small 2-query validation pass, run first
  stage-1/
    track-1-links.md         every query run, every raw link returned, both engines, round 1
    track-2-links.md
    track-3-links.md
  stage-2/
    track-1-links.md         refined queries from round 1's gaps, round 2 raw links
    track-2-links.md
    track-3-links.md
  processed/
    track-1-findings.md      extracted content, synthesis, per track
    track-2-findings.md
    track-3-findings.md
```

Log entry format, same shape everywhere, one row per link:
`| Query | Engine (WebSearch/Exa) | Platform (LinkedIn/X/Substack/YouTube/Instagram/Blog/Other) | URL | Title | Snippet | Relevance (high/med/low/skip) | Status (new/seen-stage-1) |`

Processed files hold the actual extracted content per link worth keeping (blog post summaries, case study pulls, person/format characterization), not just the link table.

Once all three tracks' `processed/` files are done, mirror a distilled synthesis into `Second Brain/dream100-research/` (wiki layer collapsed into `dream100-research/` on 2026-09-24) — this dated folder is the full research log, the wiki page is the reusable synthesis, same relationship as `raw/inbox/processed/` → `wiki/concepts/` already works elsewhere in this Second Brain.

## Pilot first — validate the pipeline before running it at full scale

Before any track runs at full query-bank size, a small pilot tests the whole shape end to end: search, observe, derive round 2, extract, judge usefulness. Two fixed queries only:
1. "GTM agency case studies" (Track 3, agency/blog-style content)
2. "outbound consultant portfolio case study" (Track 1, individual/portfolio-style content)

Deliberately one from each track type, since agency blog pages and individual portfolio/social content likely need different extraction handling, better to find that out now than mid-scale.

Process:
1. Run both queries through WebSearch and Exa. Cap at 10 links total per query, split however between the two engines, not a fixed per-engine quota.
2. Log to `pilot/`, not `stage-1/`, so this throwaway test data never mixes with the real research corpus once query wording changes after this test.
3. Observe the raw links. Note failure patterns specifically, LinkedIn/X posts are likely to fail plain WebFetch (login wall) and may need the OpenCLI browser bridge (logged-in Chrome session, per the tool registry) rather than WebFetch-then-ScrapeGraph.
4. Derive round-2 queries from what round 1 actually showed, not guessed blind.
5. Run round 2, extract what's reachable (WebFetch, then ScrapeGraph, then flag OpenCLI if both fail on a social platform).
6. Report to Rahul: what came back, was it real signal or noise, does the planned log schema (Query, Engine, Platform, URL, Title, Snippet, Relevance, Status) survive contact with real output or need a field added (e.g. reachable yes/no, requires-auth).

Only after this pilot is reviewed and any schema fixes applied does the full 3-track, full-query-bank run below begin.

## Per-track query banks

### Track 1 — Individuals / build-in-public GTM creators

**Step 0, no search needed**, log known precedent already found in prior sessions first: Josh Braun (51 posts already in `Old/Old (24th September 2026)/Second Brain/raw/inbox/processed/` (archived)), Eric Nowoslawski, Jordan Crawford, Alex Vacca, Maja Voje, Elias Stråvik.

Not LinkedIn-only, deliberately spread across platforms since this is the backbone research for everything downstream, worth over-searching now rather than under-searching.

**Round 1 queries** (native WebSearch, platform-tagged):
- "cold email teardown" LinkedIn
- "campaign teardown" LinkedIn
- "here's the campaign I'd run for" LinkedIn
- "I researched this company" cold email LinkedIn
- GTM engineer publishes company research LinkedIn
- freelance outbound consultant portfolio case study
- cold email teardown thread X.com OR Twitter
- GTM engineer breaks down company research Twitter thread
- cold email teardown Substack newsletter
- GTM research newsletter build in public Substack
- cold email teardown YouTube video
- GTM engineer researches company YouTube breakdown video
- outbound campaign rebuild YouTube series
- build in public sales research Instagram carousel
- GTM engineer personal blog case study company research
- outbound research blog build in public mistakes learnings
- "spec campaign" cold email
- GTM engineer sharing mistakes publicly

**Round 1 queries** (Exa, natural-language, platform-agnostic since Exa searches across sources):
- who publicly shares cold email teardowns for specific companies, on any platform
- find individual creators who write spec cold email campaigns and post them publicly, LinkedIn, X, Substack, or YouTube
- GTM engineers who document their research process publicly
- newsletter writers who publish cold outreach teardowns or campaign rebuilds
- YouTube creators who break down or rebuild B2B outbound campaigns

### Track 2 — Industry cold-email-friendliness

**Round 1 queries** (native WebSearch):
- which industries respond best to cold email B2B
- cold email reply rate by industry benchmark
- industries hardest to cold email cybersecurity compliance
- B2B industries with low cold outreach response rate
- cold email deliverability by industry vertical
- which verticals ban or restrict cold email outreach
- cold email reply rate healthcare finance legal cybersecurity
- best performing industries for outbound sales 2026

**Round 1 queries** (Exa):
- which B2B industries are most receptive to cold email outreach
- why is cold email hard in regulated industries like cybersecurity and finance

### Track 3 — Outbound / GTM / Clay agencies

**Round 1 queries** (native WebSearch):
- GTM agency case studies
- Clay agency blog
- outbound agency portfolio case studies
- cold email agency case study results
- B2B appointment setting agency blog
- cold outbound agency client results published
- Clay table workflow case study agency
- B2B lead generation agency blog case studies
- cold email agency "before and after" campaign rewrite
- Clay agency YouTube case study walkthrough
- outbound agency founder X Twitter thread campaign results

**Round 1 queries** (Exa):
- which GTM or outbound agencies publish detailed case studies with real client results
- which Clay agencies blog about their workflows and client campaigns
- outbound or Clay agencies that post video breakdowns of client campaigns on YouTube

## Process, per track, in order

1. Run round-1 query bank through native WebSearch and Exa (or `opencli twitter search` for X-platform queries — see Tools note above) and log every link to `stage-1/track-N-links.md` with the format above, relevance flag applied at capture time.
2. Compare: link count per engine, overlap, what's unique to each, what's surprising-but-relevant. Note this comparison directly in the stage-1 file's closing section.
3. Write round-2 queries from what round 1 revealed, gaps, unexpected angles, terms that worked. Log to `stage-2/track-N-links.md`, same format, marking anything already seen in stage 1 as "seen" rather than re-logging fresh.
4. Extraction: for links worth pursuing (high/med relevance), WebFetch first. If it fails or returns junk, ScrapeGraph (sgai) next. For X-platform links, use `opencli twitter search`/`tweets`/`thread` directly instead — WebFetch/ScrapeGraph can't clear the login wall (confirmed in pilot). For LinkedIn, there is no keyword search anywhere — pull known handles' post history with `opencli linkedin posts`, don't attempt to WebFetch a LinkedIn search URL.
5. For any link that resolves to an agency site (Track 3 specifically): go into their blog and case studies. Pull case studies as their own entries (industry, result, approach).
6. **Write `processed/track-N-findings.md` using the fixed schema below, not free-text summary** — one row per finding worth keeping:

   `Name/Handle | Platform | Format | Proof of traction (real numbers, not vibes) | Pattern (why it works) | Validates/Contradicts/Neutral vs. Rahul's 5-stage pipeline (pick/research/angle/copy/post) | Source link`

   Apply the analytical lens matched to what this track's output actually decides (source: `stop-lazy-ai-answers.md` / the `sharp-analysis` skill — extraction lenses, not a generic summary):
   - **Track 1** → Reusable Model + Leverage Points: what repeatable format/cadence/platform choices did real creators use, which ones plausibly drove reach. This is the direct stress-test of the 5-stage pipeline's mechanics.
   - **Track 2** → Strategic Insights: the hardest data points on industry receptiveness, each one tagged with which candidate Dream-100 industries it rules in or out.
   - **Track 3** → Compare Opposing Views / Contrarian Takeaways: where real agency case studies contradict or undercut an assumption the 5-stage plan is making.

   Close every `processed/track-N-findings.md` with one explicit line: **does this track validate, contradict, or leave undecided the 5-stage pipeline — and what specifically would have to change if it's wrong.** This is the line Rahul actually needs; the rest of the file is the evidence for it.
7. Move to the next track. Same process.

## Note

Logged under `dream100-research/stage-zero-research/`, not per-company folders — this is stage-zero methodology validation, not per-company Dream 100 prospecting research. `dream100-research/<company>-<date>/` stays reserved for actual per-company research once companies are picked.

## Verification

Rahul reviews `README.md` plus the three `processed/` files, spot-checks against `stage-1/`/`stage-2/` logs that a given finding traces back to a real logged link, not an invented one.
