# Apify sourcing pipeline for Dream 100 (Posting Machine AI)
Session ended 28/08/2026.

## Where it got to

Built and tested a full Apify-actor-based sourcing pipeline for Posting Machine AI's persona 2 (freshly-funded founder). Real `APIFY_API_TOKEN` found in `.env` (was already there, just undocumented — added to CLAUDE.md's integrations table if not done yet, worth doing next session).

Pivoted from person-first to **company-first** sourcing mid-session (Rahul's call): score/research the company first, find the contact person only after a company qualifies — this also sidesteps the LinkedIn person-URL collision problem found in the person-first attempt.

Landed on `unseenuser/linkedin-company-scraper` as the primary actor (3 modes: `search_companies`, `get_company`, `company_posts`; no cookies/account risk; $0.004/result). Ran `search_companies` twice:
- Run 1 (industryIds `4`/`6`/`96` + keywords SaaS/platform/API/fintech/infrastructure): 50 real companies, saved to `Second Brain/raw/dream100/posting-machine-ai-2026-08-28/company_search_persona2.json`.
- Run 2 (keywords-only, no industryIds, per Rahul's instruction): 5 diagnostic sub-queries run at low cap to isolate keyword-phrase sensitivity (see below).

Ran `get_company` mode on all 50 to pull real websites — 50/50 success. Free Apify plan blocks funding/org-tree data behind a paid-plan upgrade (`_upgrade` field in response) — unresolved, not just an actor limitation.

Manually researched ~21 of the 50 companies (website reads via `opencli web read`), building `Second Brain/raw/dream100/posting-machine-ai-2026-08-28/company_master_table.csv` — real per-company findings in populated columns, blank cells left honest where nothing was found, 3 columns (pain_point, unique_angle, usable) deliberately left for Rahul's own judgment per his instruction.

**Real disqualification rate found: ~50%** of companies that passed every filter turned out to be wrong on manual read — acquired companies still showing as independent, a rebrand not reflected (Expedite Commerce → Genesis, actually an 18-year-old enterprise company), a false keyword match (SaaStr — Jason Lemkin's media company, not a SaaS product), a parked domain for sale, a domain hijacked by an unrelated Chinese content site, and agencies passing under "IT Services and IT Consulting."

Root-caused this via real external research (not guessing): B2B data decays ~2.1%/month (~22.5%/yr avg, up to 70.3%/yr in high-churn segments — and early-stage startups are named explicitly as the worst case). Also found a practitioner framework (r/Data_Enrichment) naming "identity resolution" and "validation" as the two pipeline steps cheap actors skip — exactly the two failure modes hit here. Sources in the chat transcript, not yet filed into `Second Brain/wiki/`.

## What I tried and ruled out

- **`pipelinelabs/lead-scraper-apollo-zoominfo-lusha`** — richest schema found (64 fields, real funding-stage taxonomy), but is `$29/mo FLAT_PRICE_PER_MONTH`, not pay-per-lead. Ruled out for a quick test; still viable if the subscription cost becomes acceptable later.
- **`x_guru/leads-scraper-apollo-zoominfo`** — fired once for persona 2, 50/50 real leads, but manual LinkedIn verification found real identity-resolution failures: one confirmed wrong-person match (LinkedIn URL guessed via plain `firstlast` slug, collided with an unrelated real person), one confirmed stale-but-real match. Built a data-only heuristic (bio self-consistency + "plain username" pattern) that flagged 14/50 as high collision-risk without needing to re-hit LinkedIn.
- **`opencli linkedin profile-read`/`posts` for person-level enrichment** — works, and is free, but tripped LinkedIn's own "approached your search limit" warning on Rahul's real account after only 4 sequential profile views. Real risk, not hypothetical — this is why the pivot to company-first (using `unseenuser`, no-cookie) happened.
- **`harvestapi` LinkedIn profile/posts actors** — ruled out as redundant once `opencli linkedin` was confirmed to cover the same ground for free.
- **Company search with `industryIds` set** (`4`=Software Development, `6`=Tech/Info/Internet, `96`=IT Services) — too broad; caught RoundTechSquare (a web design agency) under "IT Services and IT Consulting."
- **Keyword `"B2B SaaS platform"`** (exact 3-word phrase) — only 2 results, too strict.
- **Keyword `"B2B SaaS"`** (2 words, no industryIds) — 10/10 results were agencies/consultancies whose own tagline targets B2B SaaS as a client niche (e.g. "B2B SaaS Growth, LLC," "Aimers — B2B SaaS Marketing Agency") — worse than the industry-ID approach, not better.
- **Keyword `"SaaS platform"`** — best of the keyword variants tested, roughly 50% precision (5/10 plausible), but still needs the same manual-verification pass as everything else. This was mid-verification (2 of 5 remaining companies unresearched: SaaS Markets, Magneto/Magento SaaS Platform, eSwap, Qubrid AI, MergerWare) when the session ended.
- **LinkedIn "Specialties: B2B SaaS" tag** (a structured field embedded in the actor's `summary` text) — real positive signal (only 1/8 disqualified companies had it) but low recall (only 10/50 companies have it at all, and plenty of good companies lack it) — not usable as a standalone filter.

## What is still open

- **The actual unresolved question, asked right as the session ended**: does this campaign need the actor/data-layer pipeline at all, or is the already-researched real example (Dylan Pak, OpenTrade CMO — a real, named, already-verified customer of Posting Machine, sitting in `founders-and-company.md` and `angle-and-copy-v1.md` since earlier this session-chain) already enough to write the next real spec-campaign post? My answer, given live in chat, not yet written to a file: **don't fake data** (direct conflict with this whole project's anti-fabrication standard, and this is heading toward public/real-person content) — but also, the 50-company actor pipeline may be solving a bigger problem (a reusable sourcing system for *future* Dream 100 picks) than what's actually needed for the *next* deliverable (one real post, for which real data may already exist). Worth deciding explicitly next session: ship the next post off what's already researched, or keep building the sourcing pipeline first.
- **5 companies from the "SaaS platform" keyword run un-researched**: SaaS Markets, Magneto/Magento SaaS Platform, eSwap, Qubrid AI, MergerWare.
- **29 of the original 50** (from the industryIds run) never got a manual website read.
- **Apify free-tier funding-data block** — unresolved; would need a paid Apify plan to get Crunchbase funding data through `get_company`'s enrichment.
- **`.mcp.json`/CLAUDE.md doesn't document `APIFY_API_TOKEN`** — it's real and working, just missing from the documented integrations table.
