---
source: https://exa-gtm-toolkit.vercel.app/
type: article
lane: SaaS GTM
studied: 2026-10-06
last-verified: 2026-10-06
---

# Exa GTM Toolkit

## What it is

Exa's own showcase of GTM tools built on its search API: 4 demos (SDR Workflow, Account Researcher, Competitive Intel, GTM Assistant), 10 output "data components", and a copy-paste implementation guide for a coding assistant. Vendor marketing, but the patterns are real and runnable.

## Who already did it

- Exa built the demos. The SDR Workflow runs: company + ICP in, "5 varied List Building queries, fans them out in parallel, dedupes", one enrichment call per prospect, then a drafted email grounded in the signals found (demo page `/demos/outbound`).
- The implementation guide's three building blocks: enrichment with an `outputSchema` where each field's description is the prompt; list building by "mixing 4-8 descriptive keywords across dimensions like stage, geography, technology, competitor, use case, or buyer persona"; Monitors that re-run a search on a schedule (`1h` to `7d`) and push new results to a webhook.
- We used it on 2026-10-06 to build `Work/job-radar/`. Live tests with our own key, results in `Work/job-radar/README.md`.

## What to copy

- Schema-driven enrichment: the field description is the instruction. A deep search on "Research Clay" returned funding fields with citations and a confidence label.
- Fan out several varied queries, then dedupe. Better recall than one query.
- Pair a funding signal with a hiring check. Our first run found Vocca: raised $20M on 2026-10-06, GTM Engineer role published on its Ashby board on 2026-10-05.

## The 1% better

Exa finds a company once; free tools watch it after that. Exa's dates are missing for ATS and LinkedIn pages, and it does not index X or Reddit at all. So: Exa only for funding news and finding boards by meaning, the companies' own ATS APIs for real publish dates and remote flags, and a watchlist that re-polls every board found. Exa cost fell from about $0.20 to about $0.10 per run while sources grew.

## Unsure / unverified

- Exa Monitors: pricing not on the docs page, and delivery is webhook-only (no polling found). Not used.
- Exa's open-web job results were mostly aggregator copies (remoterush appeared about 15 times in one run). Measured once, not over time.
- Whether the demos' "built in 4 minutes" claim holds outside their demo setup: not tested.
