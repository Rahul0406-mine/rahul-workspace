# Submission for Ishan Sharma

Session goal: research Ishan Sharma (creator, MarkitUp co-founder) deeply enough to build a real LinkedIn-strategist job-application assignment — 5 post ideas, one full post, video topics, plus research shown in place of a portfolio Rahul doesn't have yet. Ended up going far deeper than the original assignment scope.

## What Was Done

**Deep research on Ishan Sharma**, cross-referencing web research, his own LinkedIn/YouTube data, and his two websites:
- Full biography/timeline (BITS Pilani dropout → MarkitUp → the current "Enterprise AI Trainings" pivot).
- Scraped 300 LinkedIn posts via Apify (`harvestapi/linkedin-profile-posts`, ~$0.72 of a $5 budget, hard-capped with `maxTotalChargeUsd` every run), saved raw + monthly-batched + ranked-and-filterable in `Claude Outputs/linkedin-research/`.
- Found and read both his sites in full: `markitup.in` (the actual agency — generic content/SMM shop, no AI positioning, startup-scale clients) and `helloishan.com` (personal brand, domain registered Dec 29 2025, real enterprise brand wall, own hackathons) — surfaced a real split between his personal AI-enterprise positioning and his company's still-generic public face.
- Cross-platform check: user-supplied YouTube CSV (480 unique videos after dedup) cross-referenced against LinkedIn for cross-posting patterns — confirmed a 3-year-consistent shoot→tease→reveal→YouTube-drop cycle, 17.3% of his LinkedIn output genuinely cross-promotes (not the 56% my first loose keyword search suggested).
- Competitive landscape: Favikon (public rankings, gated past top 5, no account created), MagicPost (LinkedIn-specific, ungated — found he's #12 globally / only Indian on the Top 20 LinkedIn AI Creators list), and a full "AI-for-enterprise builder" archetype comp set (Nick Saraev, Nate Herk, Manthan Patel, Liam Ottley, etc.) plus Rahul's own manually-built categorized creator spreadsheet, which corrected an earlier wrong claim about how India-empty that specific lane is.
- Quantitative voice/style profile from all 297 real posts (word count, paragraph/line structure, emoji, ALL-CAPS pattern, opening-line style) — this became essential later for ghostwriting accuracy.

**Content strategy work**: recommended content pillars grounded in the research (Enterprise Proof-of-Work as the one real gap — zero public documentation of his real HP/Intel/Lenovo/Coca-Cola workshops exists anywhere), Rahul picked and refined 6 topics, we picked one to draft ("Training interns vs training a C-suite on AI"), and iterated through several drafting failures before landing a final version.

**Full write-up of everything durable**: `Claude Outputs/linkedin-research/Ishan-Sharma-Knowledge-Base.md` — created this session specifically so the research doesn't need re-deriving.

## Key Decisions (and why)

- **Used Favikon/MagicPost public pages instead of creating an account** — Favikon gates full rankings behind signup; refused per the standing "never create accounts" rule, used MagicPost's ungated rankings and manual research instead.
- **Rejected the `alizarin_refrigerator-owner/influencer-discovery` Apify actor** Rahul found — 0 reviews, wrong tool for named-individual deep research (built for broad hashtag-based brand-marketer discovery), and ships an unwanted automated cold-email pipeline. Recommended sticking with the vetted, reviewed actors already in use.
- **Declined to install the Apify CLI** when Rahul proposed it — the REST API via `curl` already worked and does everything needed; CLI would add a system-level install for no functional gain in a non-interactive session.
- **Chose READER mode over DETECTOR mode for the anti-ai skill** on the enterprise LinkedIn post drafts — DETECTOR mode's discourse-fracture technique (dropped apostrophes, rant voice, self-contradiction endings) would have broken Ishan's actual established polished-punchy voice; the skill's own routing rule says formal/established-voice registers where a live-rant voice is absurd should use READER mode instead.
- **Used pure sentence-reordering (zero new words) to fix Rahul's own draft's structural complaint**, instead of rewriting it — this is what got the post to score 100% Human after an earlier full-paraphrase attempt scored 100% AI.

## Learnings / Corrections (candidates for /reflect)

- **Big one, now a permanent CLAUDE.md rule**: paraphrasing a human's own sentences (even lightly, even while nailing their style) converts them to AI tokens and reads as 100% AI on detectors — regardless of how well it matches voice. Only the Interleave Protocol (preserve their sentences verbatim, add only between them, ≤40% AI words) or pure reordering of their own words reliably preserves a Human verdict. De-slop's "AI writing tells" check and a real statistical detector are different targets; passing one says nothing about the other.
- **Matching someone's voice from mechanical stats alone (word count, emoji, ALL-CAPS, line breaks) is necessary but not sufficient.** Missed that Ishan's real posts are first-person experiential ("I did X, here's what happened"), not third-person analytical comparison-essay structure, until Rahul called it out directly and bluntly. The mechanical profile was right; the POV pattern was wrong, and no checklist caught it.
- **Two project skills (`anti-ai`, `de-slop`) had both already been relocated into `.claude/skills/` but my own CLAUDE.md notes were stale**, claiming they were still unmoved / in `Old/`. Fixed both notes this session. Worth periodically re-verifying stale "not yet available" notes rather than trusting them indefinitely.
- **`anti-ai` is nested one folder too deep for the skill auto-scanner** (`.claude/skills/anti-ai-skill/anti-ai/SKILL.md` instead of `.claude/skills/anti-ai-skill/SKILL.md`) — still not invokable as a `/`-slash skill; read the file directly each time until someone flattens the folder.
- **Apify actors reliably default `maxPosts`/count params to a low silent cap (50) when the field is omitted** — always pass it explicitly, and always use the platform's real hard-cap mechanism (`maxTotalChargeUsd`) rather than estimating cost from guesswork.
- **A CSV a user hands over may be a duplicate scrape** (this session's YouTube export was 852 rows for 480 actual unique videos) — dedupe by parsing the actual ID from the URL query string, not the raw URL string, since tracking params make naive string-matching fail silently.

## What's Next

- **The finalized "interns vs C-suite" post is done and tested (100% Human)** — sitting in this conversation's transcript, not yet in a file. If Rahul wants it saved as a standalone deliverable file, that's the next small task.
- **Assignment still needs**: the other 4 of the original "5 post ideas," and the "what topics should I make videos on" deliverable — the original 3-part assignment brief hasn't been fully completed yet, most of the session went into research depth and one sample post.
- **Portfolio angle unresolved**: Rahul has no existing LinkedIn portfolio; the plan discussed was to lead the application with the research itself as proof of platform understanding, but the actual submission package (how the research gets presented to Ishan/his team) hasn't been assembled.
- **Optional follow-up research, not started**: Instagram and X/Twitter scrapes (actors picked, budget estimated, ~$4.28 of the $5 Apify credit still unspent) — was in progress when the session pivoted to the CSV cross-reference and then to the writing/voice-matching work instead.
