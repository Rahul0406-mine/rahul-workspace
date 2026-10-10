# Session Handoff — User Research for Voice and Visual Taste

**Date:** 2026-07-23

## What this session covered

Started from "we have to do some user research for creating our visual taste for our business" and ran through five connected phases:

1. **Visual taste research** — since there are no clients/leads yet to interview, ran a competitor/inspiration audit instead (7 direct competitor sites, computed-style extraction) plus Pinterest/Instagram browsing for broader style patterns. Produced 5 named visual direction combos, then a deeper 9-style link catalog with real pin links and taglines. Verdict: the current site's direction (navy/blue, serif+sans+mono, sharp corners) already matches the strongest signals found in-category, no rebuild needed.

2. **Carousel-creator research** — 20 creators found across Instagram/LinkedIn, then self-audited for gaps. Biggest one: every creator found taught *designers* about design, not the actual CMO buyer. Ran a second pass specifically for CMO/AI-ROI audience creators and found the real hook pattern used across that audience: lead with a bare, unexplained number, not a story.

3. **Substack access + top-50 list** — tested whether Substack content is readable (yes, via browser and via Tavily's `/extract` API; ScrapeGraph's stored key turned out to be dead). Built a 50-name marketing/AI/B2B Substack list using Substack's own official leaderboards as the starting methodology, honestly split into 14 fully-verified names and 36 topically-matched-but-unverified names.

4. **CMO / fractional-CMO LinkedIn research** — first pass came back too thin on "established" names. Second pass cross-validated against an independent second source (the B2B CMO 100 List) and landed ~40 genuinely established, named CMOs at recognizable companies, several confirmed by two unrelated sources at once. Flagged an honest gap: this tier skews Fortune-500 scale, doesn't match Automations Pal's actual founder-led ICP, and the more strategically relevant tier (established *fractional* CMOs specifically) is still thin.

5. **De-slop pass on both lists** — ran the de-slop skill (3 parallel grading bundles) against the Substack and LinkedIn files. Came back "Not ready": both files used em dashes throughout, breaking a standing project rule. Fixed immediately (global replace, verified zero remaining). Rahul then hardened this into an absolute rule for all future responses and writing, not just these two files.

Closed with a direct answer on what Rahul should do manually going forward: practice writing demo posts against real reference structures (LinkedIn short-form and Substack long-form calibrated separately, timeboxed to about a week), and mocking up 2-3 visual style buckets max in Figma rather than trying all 9 found.

## Files created or updated this session

All under `IDENTITY/Company-Context/` unless noted:
- `Visual-Taste-Research.md` (new)
- `Visual-Direction-Options.md` (new)
- `Visual-Style-Links.md` (new)
- `Carousel-Creators.md` (new)
- `Visual-Research-Gaps.md` (new, later edited to note gap #1 addressed)
- `CMO-Audience-Creators-and-Hooks.md` (new)
- `CONTENT/References/Carousel-Production-Tools.md` (new)
- `Top-50-Substack-Creators.md` (new, later edited to strip em dashes)
- `CMO-and-Fractional-CMO-LinkedIn-Accounts.md` (new, edited twice: once to add the established tier, once to strip em dashes)
- `CONTENT/Content-Pipeline.md` (edited, added a short note on the reference-then-practice method)
- `E:\Rahul Workspace\HANDOFF.md` (overwritten, project-root current-state doc)

## Key decisions and why

- Competitor/inspiration audit over customer interviews for visual taste research, no clients yet to interview, matches the standing rule to study who's already succeeded rather than invent from scratch.
- CMO-audience research prioritized as the first gap to fix, Rahul's explicit pick, since it affects whether any of the visual work actually moves the needle.
- "Not enough" on the first CMO/fractional-CMO list treated as a real bar-raise (cross-validate against an independent source), not just padding with more small-operator names.
- De-slop run on internal research docs, not just customer-facing copy, proved worth doing, it caught the em-dash violation a casual read missed.
- Em dashes fixed via a global find-replace to plain hyphens rather than hand-rewritten per instance, the right speed/precision tradeoff for internal working docs specifically.

## Learnings / corrections (candidates for /reflect)

- **Used em dashes throughout two full research docs despite the standing rule already in `CLAUDE.md`.** Pure oversight, not intentional. Now hardened to an absolute rule for every future response and file, already captured by the reflect hook into `PREFERENCES.md`. Going forward: self-check against this while writing, don't rely on de-slop to catch it after the fact.
- Substack has no official public API, the `/api/v1/*` endpoints are undocumented internal ones the frontend itself calls, open but unsupported and could change without notice.
- Tavily's `/extract` endpoint is the reliable path for reading Substack content and images, confirmed live, cleaner than scraping raw HTML.
- ScrapeGraph's stored API key is dead (`"Invalid API key"` + v1 deprecation notice), needs Rahul to regenerate it before that integration works again.
- A stray ad-driven "download" tab popped open once during Pinterest browsing (a hover-overlay click, not something intentionally navigated to), closed without interacting. Worth being alert to that risk category on Pinterest specifically.
- Cross-validating a name against two independent, unrelated sources (Conga's post and the B2B CMO 100 List agreeing on the same people) was a genuinely useful technique for confirming "established" without just trusting one list, worth reusing.

## What's next

- Fix the Jamie Domenici discrepancy flagged by de-slop in `CMO-and-Fractional-CMO-LinkedIn-Accounts.md` (not yet resolved, Rahul hasn't answered whether to fix it).
- Rahul's manual practice loop: demo LinkedIn + Substack posts against real reference structures, plus 2-3 visual mockups in Figma, timeboxed to about a week rather than open-ended.
- Optional, not yet requested: resolve LinkedIn profile URLs for the ~40 established CMO names and ~35 CMO Alliance names (currently name+company only), verify Substack tiers 2-6 for actual posting activity, regenerate the dead ScrapeGraph key, add Pipenile to `Competitor-Research.md` as a possible new competitor.
