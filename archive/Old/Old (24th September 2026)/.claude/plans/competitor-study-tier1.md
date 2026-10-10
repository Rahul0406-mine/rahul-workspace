# Competitor Study: Offer, Blog, LinkedIn, Client Acquisition

## Context
Rahul wants to systematically rate Automations Pal's competitors on: what offer they run, whether they blog, whether/how they use LinkedIn, and how they acquire clients — to inform what Automations Pal should do differently. A full named competitor list already exists from research done yesterday (2026-07-18): [IDENTITY/Company-Context/Competitor-Research.md](../../../Rahul%20Workspace/IDENTITY/Company-Context/Competitor-Research.md), 28 competitors across 4 tiers (Direct fractional-CAIO/audit agencies ×17, Solo/personal-brand consultants ×6, Productized AI-OS platforms ×3, AI-native venture builders ×2). No need to re-discover who the competitors are — this task is studying the ones already found.

Tool priority per Rahul's instruction: Tavily first (1,000 calls/month budget, use it as primary search/extract tool), ScrapeGraph (`sgai`) as fallback specifically for anything Tavily can't do (e.g. crawling a site's full blog listing to judge posting cadence — Tavily has search+extract, not a multi-page crawl). Both `tavily` and `sgai` MCP tools are still not registered in this session (checked via ToolSearch, not found) — same restart issue as before. Fallback: hit their REST APIs directly via curl (proven to work earlier this session for `exa`/`sgai`).

## Proposed study framework (per competitor)

1. **Offer** — exact service sold, pricing if visible (posted vs. "contact us"), target company size/ICP if stated, the mechanism they use to frame it (audit-then-build? retainer? productized?)
2. **Blog** — present y/n, approximate posting cadence, topics covered
3. **LinkedIn** — company page vs. founder personal-brand posting, presence/absence, rough activity level (can't get hard engagement metrics without login-gated access — note as a limit)
4. **Client acquisition method** — inferred from site + LinkedIn signals: SEO/content-led, outbound/cold-outreach-led, LinkedIn build-in-public, paid ads, referral/community
5. **Proof shown** — case studies, testimonials, client logos (or none — "no proof yet" is itself a data point, same stage as Automations Pal)

Output: a comparison table, one row per competitor, saved to `IDENTITY/Company-Context/` (extending the existing file or a new `Competitor-Ratings.md` — Rahul to confirm which).

## Decided scope (confirmed with Rahul)
- **Pilot Tier 1 first**: the 17 Direct — Fractional CAIO / AI Workflow Audit Agencies (closest business-model match). Tiers 2-4 (solo consultants, AI-OS platforms, venture builders) deferred until Rahul reviews this batch and decides whether to expand.
- **Output**: extend the existing `IDENTITY/Company-Context/Competitor-Research.md` with a ratings table (offer / blog / LinkedIn / acquisition method / proof shown) rather than a new file or Artifact.

## Execution steps
1. Verify whether `tavily`/`sgai` MCP tools have registered yet (ToolSearch). If not, use raw REST via curl (Tavily: `POST api.tavily.com/search` + `/extract`, `Authorization: Bearer` header; ScrapeGraph: `POST v2-api.scrapegraphai.com/api/search` or crawl endpoint, `SGAI-APIKEY` header — same pattern proven earlier this session).
2. For each of the 17 Tier-1 competitors: Tavily search/extract for site + LinkedIn presence and offer details; fall back to ScrapeGraph only if a multi-page crawl is needed (e.g. blog listing to judge cadence) that Tavily's search/extract can't cover.
3. Fill one row per competitor into the framework's 5 columns (Offer / Blog / LinkedIn / Acquisition method / Proof shown).
4. Append the table to `Competitor-Research.md` under a new "Ratings" section, keep the existing discovery notes untouched above it.
5. Summarize headline patterns for Rahul (e.g. how many have blogs, how many use LinkedIn build-in-public, common acquisition method) so the next "what to do" discussion has a clear starting point.

## Verification
No code to run — this is a research/analysis deliverable. Output reviewed by Rahul in the resulting doc/table; accuracy checked by spot-verifying a couple of competitor sites/LinkedIn pages directly.
