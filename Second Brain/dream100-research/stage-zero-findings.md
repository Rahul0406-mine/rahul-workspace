# Stage Zero Research — Findings Synthesis

Distilled from the full 3-track validation research in `Second Brain/dream100-research/stage-zero-research/` (pilot + Track 1/2/3, each with a round-1 discovery pass, an extraction/verification pass, and a processed findings file). This page is the synthesis; the dated research folder holds the full evidence trail if a claim below needs tracing back.

Purpose of the research: before picking any real Dream 100 company, test whether [[dream100-pipeline]]'s 5-stage design (pick/research/angle/copy/post) actually holds up against what real individuals and real agencies do in this space.

## What held up

**Individual build-in-public GTM creators are a real, rewarded category — not an invented premise.** Real precedent exists in volume (Shawn Tenam, Neeraj Kumar, Adil Aijaz, Rakibul Sumon, Armand Farrokh/30mpc, and others), some with real engagement built on real substance, not gimmicks. The pipeline's Stage 4 substance gate (don't just optimize craft/hooks) is validated as the right deliberate choice for Rahul's actual goal — credibility, not vanity metrics — even though it demonstrably isn't what maximizes raw engagement numbers.

**The pipeline's anti-fabrication rule (Stage 2/4) is necessary, not a nice-to-have.** Checking real agency case studies (Track 3) found only 1 of roughly a dozen genuinely credible; the rest ranged from partially-real-but-gapped to outright unverifiable, including two accounts caught posting near-identical fabricated-sounding stats. The ambient standard in this content category is inflated or unverifiable numbers — a campaign write-up that discloses real methodology stands out by contrast because it's measurably rare, not because it's a clever positioning trick.

**Stage 1's existing pick gates (signal freshness + public data depth) are the right mechanism, more so than assumed going in.** Track 2 found no credible, industry-segmented cold-email benchmark exists anywhere — the one source with real methodology gives no industry breakdown, and every source with a breakdown has weak methodology. Industry-level stats can't reliably pre-filter candidates; company-level signal quality has to do that work instead.

## What this research corrected or overturned

**"Healthcare/finance/legal are compliance-blocked from cold email" is overstated for B2B-to-company outreach.** Checked against actual rules, not vendor narrative: HIPAA doesn't govern B2B provider outreach (CAN-SPAM does), FINRA/SEC require fair content + disclosure rather than banning outreach, and ABA's solicitation rule targets consumer-facing distress cases, not B2B. These three verticals shouldn't be excluded from Dream 100 consideration on legal-risk assumptions alone.

**A real number gets inflated as it's recycled, without anyone needing to lie outright.** Belkins' own page states 7.5 million emails analyzed; other blogs citing "Belkins data" report 16.5 million. One misquote, repeated, becomes the new "fact." Any candidate company's or agency's quoted stats need tracing to their original source, not taken at face value one blog away.

## New pattern found, not anticipated going in

**Comment-bait CTAs ("drop X below," "comment 'COLD' for the case study") are a standard engagement-inflation tactic**, confirmed independently in both Track 1 (individual creators) and Track 3 (agency-adjacent accounts) — including the single highest-engagement post found in the entire study (1,792 comments, driven by the mechanic, not the content). The pipeline's Stage 5 (Post) rules don't currently say whether this is allowed. **This is an open decision for Rahul, not resolved by this research** — it sits in real tension with the pipeline's "no-ask, appreciation-framed" stance, but it's also demonstrably effective on raw metrics.

**Identical claims across unconnected accounts are a reliable tell.** Two different X handles posted near-word-for-word the same inflated outbound stats. Worth adopting as a standing research heuristic for real Dream 100 work: matching language across unrelated sources is itself a red flag, independent of whether the underlying number sounds plausible.

## Still genuinely untested

**Stage 3's core bet (one deep angle per company beats many shallow ones) was never tested by this research.** Every real creator found posts frequently across many different companies/situations — that's breadth of *output*, a different axis from the pipeline's actual claim, which is about depth *per company* once one is picked. This can only be tested against real Dream 100 execution, not more discovery research.

## Process lesson, carried across all three tracks

The first pass at Track 1's findings was built from title/snippet screening with zero pages actually read, and Rahul caught it. Every track after that used the same fix: **an unread link is never a finding.** Extraction (`opencli browser` for gated LinkedIn posts riding a live logged-in session, `WebFetch` for public pages) has to happen before anything gets written into a processed file — and that check is what surfaced most of the real findings above (a deleted post, a 404, admitted-AI-generated content, an inflated statistic, duplicate fabricated claims). Screening tells you what to check; it never tells you what's true.

## Links

- [[dream100-pipeline]] — the 5-stage method this research tested
- [[jordan-crowford]] — the tension-heuristic method behind the pipeline's Research/Angle stages
- [[gtm-repo-landscape]] — the repo study that first identified the Stage 4 craft-vs-substance gap this research went on to validate
- `Second Brain/dream100-research/stage-zero-research/` — full pilot + 3-track evidence trail
