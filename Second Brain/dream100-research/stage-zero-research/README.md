# Stage Zero Research

Pre-research before picking any Dream 100 company. Rahul wants external, data-driven validation of the whole build-in-public method before committing to it. Three separate tracks, run one at a time:

1. **Track 1** — individual people doing build-in-public GTM/outbound research and content. No agencies.
2. **Track 2** — industry cold-email-friendliness data, which verticals respond, which don't.
3. **Track 3** — live outbound/GTM/Clay agencies, their case studies and blogs.

Full plan, including a pilot-first step and the complete per-track query banks, is in `plan.md` in this folder.

## Status as of 2026-08-28 (pilot run)

Pilot executed. Both fixed queries run through native WebSearch and Exa (REST, direct `curl` against `api.exa.ai/search` with the key from `.mcp.json` — no MCP registration needed, confirmed working). Raw links logged to `pilot/pilot-links.md`.

**Findings:**
- Query 1 ("GTM agency case studies", Track 3 type) worked cleanly — mostly real agency case-study pages, Exa outperformed WebSearch on hit quality (5 high-relevance vs 1). No social/video platforms surfaced at all; agency case studies live on owned blogs.
- Query 2 ("outbound consultant portfolio case study", Track 1 type) **failed to find any individual build-in-public creator** — every result was an agency publishing a case study about a client. Confirms the plan's actual Track 1 round-1 query bank (platform-tagged, first-person phrasing like "cold email teardown" LinkedIn) is necessary; generic "portfolio case study" phrasing collapses into Track 3-shaped results.
- Log schema (Query/Engine/Platform/URL/Title/Snippet/Relevance/Status) held up fine, no field needed changing. Reachability wasn't stress-tested since no LinkedIn/X links surfaced this round — still worth watching for a `reachable`/`requires-auth` field once Track 1's real queries pull in social platforms.

## Status as of 2026-08-28 (Track 1 complete, extraction-verified)

Track 1 (individuals / build-in-public GTM creators) run to completion: round 1 (23 queries, `stage-1/`) + round 2 (8 derived queries, `stage-2/`), then a full extraction pass on the highest-priority links (`opencli browser` for LinkedIn posts riding Rahul's live session, `WebFetch` for public blogs) before writing `processed/track-1-findings.md`. The extraction pass was a correction — the first version of the findings file was built from title/snippet screening only, with zero page content actually read; Rahul caught this and it was redone properly. `stage-1/track-1-links.md`'s "Extraction verification log" section documents what changed on re-check (one screened-high link turned out deleted, one 404s, two others turned out to be AI-slop-accused or admittedly-ChatGPT-written despite real engagement numbers).

**Headline result: Track 1 validates the pipeline's core premise on stronger footing than before** — real substance-driven creators exist and get real engagement without gimmicks (Shawn Tenam, Neeraj Kumar, Adil Aijaz, Wojciech Łuszczyński, Rakibul Sumon, Armand Farrokh/30mpc). **Stage 4's craft-vs-substance question now has a real answer**: both bait-driven engagement and real substance get rewarded, but at least twice in this small sample, thin/formulaic content was called out by name in its own comments as AI-generated — validating the substance gate as the right deliberate trade-off for Rahul's actual goal (credibility, not vanity metrics), not an unresolved question anymore. **New open item for Rahul**: several top-engagement examples use comment-bait CTAs ("drop X below") — the pipeline's Stage 5 rules don't yet say whether that's allowed. Full detail in `processed/track-1-findings.md`'s verdict section.

Also proven this run: `opencli twitter search` works well for exact niche terms ("cold email teardown") but fails on generic descriptive phrasing, which drowns in unrelated platform-wide volume — a real methodological finding for how Track 2/3's X-tagged queries should be worded. And the extraction-before-synthesis rule (never write a finding from an unread link) now applies from Track 2/3's first pass, not retrofitted after.

## Status as of 2026-08-28 — all 3 tracks complete

Track 2 (industry cold-email-friendliness) and Track 3 (outbound/GTM/Clay agencies) both run to completion, same extraction-before-synthesis discipline as Track 1's corrected process — no finding written into a processed file from an unread/unverified source.

**Track 2 headline**: there is no credible, industry-segmented cold-email benchmark anywhere in this space — the one source with real methodology (Instantly) gives no industry breakdown, and every source with an industry breakdown has weak-to-undisclosed methodology. The real, checkable finding was regulatory, not statistical: HIPAA/FINRA/ABA rules are all substantially more permissive for B2B-to-company outreach than the popular "compliance-blocked" narrative suggests — healthcare, finance, and legal shouldn't be ruled out on legal-risk assumptions alone. Full detail in `processed/track-2-findings.md`.

**Track 3 headline**: of roughly a dozen agency case studies checked, only one (COLDICP) was genuinely high-credibility — most were unverifiable, and one real number (Belkins' own 7.5M-email dataset) was found inflated to 16.5M by other blogs quoting it. Two different X accounts posted near-identical fabricated-sounding stats, confirmed as a real duplication, not a coincidence. This validates the pipeline's anti-fabrication rule as necessary, not a nice-to-have — the ambient standard in this content category is inflated or unverifiable numbers. Full detail in `processed/track-3-findings.md`.

**Cross-track finding, confirmed independently in both Track 1 and Track 3**: comment-bait CTAs ("drop X below," "comment 'COLD'") are a standard engagement-inflation tactic across individual creators and agency-adjacent accounts alike. This is now a real open decision for Rahul, not a hypothetical — the pipeline's Stage 5 (Post) rules need an explicit position on it before any real posting begins.

**Next action**: Rahul reviews all three `processed/` files and the pipeline decisions they surface (the comment-bait question above all), then decides whether to pick a first Dream 100 company or refine the pipeline further first.
