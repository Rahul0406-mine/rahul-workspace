# Track 3 — Stage 2 — Extraction / Verification

No round-2 query bank was needed for this track — round 1's biggest gap was credibility, not coverage, so stage 2 here is entirely the verification pass (WebFetch on claimed-results pages), same lesson carried over from Track 2.

## Case study credibility check (WebFetch, full page read)

| Agency / source | Claimed result | What extraction found | Credibility tier |
|---|---|---|---|
| COLDICP | $1.2M pipeline, 98%+ inbox placement, 90 days | **Most credible found**: specific domains/tools/costs disclosed (Clay ~$500/mo, Instantly ~$100/mo), week-by-week volume progression (200→400 sends/domain), real reply-rate progression shown (2.3%→9.1%), inbox placement progression (82%→98%), SQL count (8→31). Only the final $ pipeline figure stays "impressionistic" (deal stage undefined) | **High** |
| The Kiln (Azuga case study) | 640+ hrs/week eliminated, named real company (Azuga, a Bridgestone Company) | Real quantified metrics: connect rate 4-6%→8%+, 50%+ leads with validated direct dials, deployment 3mo→3wk. But no revenue/pipeline outcome, no workflow architecture detail — reads as testimonial-supported, not fully technical | **Medium** |
| Belkins (16.5M-email claim recycled across the space) | Cited elsewhere as "16.5 million cold emails, 5.8% benchmark" | **Belkins' own page states 7.5 million emails, not 16.5 million** — the number was inflated somewhere in the recycling chain across vendor blogs. What Belkins does disclose is real: client campaign data, Jan-Dec 2025, 34,393 replies, clear metric definition (unique replies ÷ sent, excluding auto-replies) | **Medium** — real methodology, but demonstrates how a real number gets telephone-gamed upward as other blogs repeat it |
| Snipe Outbound (Seventh Gear AI) | $1.15M pipeline in 30 days | No volume metrics, no channel breakdown, vague pipeline definition, standard "results vary" hedge in place of methodology | **Low** |
| DesignScript (via salesblink.io) | 83% open rate, 1,073 replies, $10M+ pipeline, 50+ deals closed | No third-party verification, no metric definitions, single unnamed-CEO testimonial as only substantiation | **Low — unverifiable marketing claims** |
| The Playbook Agency (Clay stack post) | "90% automation" of outbound | Zero client results, zero numbers beyond a headline claim and a cost figure ($11K/mo tech spend) | **Low** |
| Sculpted (agency pivot post) | Pivoted from outbound to CRM enrichment after a deliverability crisis | Real specific evidence given (a client campaign that went from daily leads to zero opens/replies overnight, attributed to July 2024 Google/Microsoft algorithm changes) — assessed as "strategically honest": real problem, but the solution conveniently aligns with the agency's own higher-margin pivot | **Medium** — genuine data point wrapped in self-serving framing |

## X-platform check (opencli twitter, single paced call — query: "outbound agency campaign results")

This query worked far better than Track 1's round-2 X attempts — the difference was using actual niche vocabulary ("agency," "campaign results") instead of generic descriptive phrasing. Full results in `stage-1/track-3-links.md`. Headline finding not yet stated there:

**Two different X accounts (`DinScales26` and `draprints`) posted near-word-for-word identical stats** — "3-4 million LinkedIn inmails sent across 30 different industries," "consistent 20% reply rates... highest ever around 47%," "calls booked with fortune 500 companies like morgan stanley" — down to the exact phrasing. This is a concrete, directly-observed instance of the templated/duplicated-claims pattern this whole track has been circling (DesignScript, Snipe Outbound's vague numbers): either the same operator runs both accounts, or one is a reseller/affiliate copying the other's script. Either way, **identical suspiciously-precise stats across unconnected accounts is itself a reliable tell for low-credibility content**, worth carrying forward as a heuristic into real Dream 100 research.
