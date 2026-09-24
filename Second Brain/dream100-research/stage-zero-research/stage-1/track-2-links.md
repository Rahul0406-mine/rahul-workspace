# Track 2 — Stage 1 (Round 1) — Industry Cold-Email-Friendliness

Run 2026-08-28. No LinkedIn/X automation used for this track — industry benchmark and compliance research lives on public blogs, not gated social posts, so WebSearch/Exa/WebFetch cover it without touching Rahul's live session at all.

## Round 1 raw links (screening-level, per query bank in `plan.md`)

| Query | Engine | Reported numbers (as claimed by source, not yet verified) | Source type | Relevance | Status |
|---|---|---|---|---|---|
| which industries respond best to cold email B2B | WebSearch | Food & Beverage 3.47%, Legal 10%, E-Learning 7.8%, Chemical/Industrial 7.3%; SaaS called most competitive/saturated | belkins.io, cleverly.co, martal.ca, litemail.ai (all cold-email SaaS/agency vendor blogs) | high (but see verification) | new |
| cold email reply rate by industry benchmark | WebSearch | Recruiting 5.8-7.2%, Financial Services 1.5% (lowest), SaaS-to-SaaS 2.4% | woodpecker.co, belkins.io, instantly.ai, martal.ca | high (but see verification) | new |
| industries hardest to cold email cybersecurity compliance | WebSearch | Cybersecurity "hardest" at 1.5-3%, cited as due to email security gateways (Proofpoint/Mimecast) + compliance concern; Healthcare called "toughest vertical" | warmy.io, supersend.io, astragtm.io, puzzleinbox.com | high (but contradicts a later source, see round 2) | new |
| B2B industries with low cold outreach response rate | WebSearch | Financial services 1.5-3.5%, SaaS 2-4%, Healthcare 2-4% — attributed to inbox saturation, not (yet) attributed to real compliance barriers | belkins.io, artisan.co, sopro.io | med | new |
| cold email deliverability by industry vertical | WebSearch | No vertical-specific deliverability data found — general infra stats only (7-8% bounce rate, 16.9% never reach inbox) | massmailer.io, martal.ca | low (query didn't return vertical-specific data) | new |
| which verticals ban or restrict cold email outreach | WebSearch | **No vertical-specific bans found at all** — only jurisdiction-level laws (CAN-SPAM, GDPR, TCPA), explicitly stated: "no major laws ban cold outreach outright" | overloop.com, emailferret.io, mailtrap.io | high (a real negative finding — worth confirming with a targeted regulatory follow-up, see round 2) | new |
| cold email reply rate healthcare finance legal cybersecurity | WebSearch | Legal 10% (highest), Healthcare/MedTech 4-6%, Financial Services 3.4%, Cybersecurity 3-5% — **directly contradicts the "cybersecurity hardest, 1.5-3%" claim from 2 queries above** | belkins.io, cleverly.co, satellyte.ai, leadriver.io | high — the contradiction itself is the finding | new |
| best performing industries for outbound sales 2026 | WebSearch | Financial Services 30-35%, Healthcare 28-32% — **these numbers are wildly out of range vs. every other source's reply-rate figures (1-10%), likely measuring a different metric (win rate / conversion, not reply rate) and conflated by the search summary** | callboxinc.com, sopro.io, leadhaste.com | low — likely a metric-mismatch artifact, flag but don't use | new |
| Exa: which B2B industries are most receptive to cold email outreach | Exa | Recruiting 6.2%, IT consulting 5.1%, cybersecurity 4.9% (**third different cybersecurity number**); one source claims "50,000 campaigns analyzed" | b2bdataindex.com, rocketsdr.ai, warmysender.com, capleads.org | high — flagged for methodology verification | new |
| Exa: why is cold email hard in regulated industries like cybersecurity and finance | Exa | Generic "compliance scrutiny" narrative repeated across sources, no vertical-specific legal citation given | warmysender.com, bouncezero.io, sendstrike.ai, revenueflow.com, fluum.ai | med — narrative claims, no legal citation, needs the regulatory follow-up | new |

## Round 1 verdict — the real finding is the contradiction itself

Cybersecurity alone was cited at **1.5-3% ("hardest")**, **3-5%**, and **4.9% ("top performer")** across three different vendor sources in a single round of queries. Financial services ranged from **1.5% to 3.4% to "30-35%"** (the last almost certainly a different metric — conversion/win rate — being miscited as a reply rate by a search summary, not a real data point). Every single domain returning numbers is a cold-email SaaS tool, lead-gen agency, or list-data vendor blog — this space has near-zero independent/academic research, it's all self-published vendor content.

**Round 2 priorities, not a repeat of the round-1 bank:**
1. Verify methodology on the 2-3 sources that claim real sample sizes (b2bdataindex "4.2M sends," Instantly's own report, warmysender's "50,000 campaigns") — check whether any actually discloses real data sourcing, or if it's a marketing headline.
2. Chase the "no vertical-specific bans" negative finding directly with real regulatory sources (HIPAA, FINRA/SEC, attorney-solicitation rules) instead of vendor blogs repeating "compliance is scary" without citing an actual rule.
