# Track 2 — Stage 2 (Round 2) — Industry Cold-Email-Friendliness

Round 2 targeted two things round 1 flagged: (1) whether any "benchmark" source has real methodology, (2) real regulatory rules by vertical instead of vendor-blog narrative. Extraction (WebFetch) run directly on the methodology question rather than logging screening snippets first — the credibility check *is* the research question here, not a separate later step.

## Methodology verification (WebFetch, full page read)

| Source | Claimed data | What extraction found | Verdict |
|---|---|---|---|
| b2bdataindex.com/research/cold-email-benchmarks-2026 | "4.2 million B2B cold email sends across 14 industries and 20 countries" | No disclosure of data collection method, date range, campaign sources, per-industry sample sizes, or third-party verification. Reads as a marketing document. | **Not credible as a standalone source** — directional at best |
| instantly.ai/cold-email-benchmark-report-2026 | "Billions of cold email interactions... 700k+ businesses," Jan 1 – Dec 18 2025 | Real platform, real explicit date range, plausible data-source claim (their own users) — **the most credible methodology found in this track**. But: **does not break down by industry at all**, only an overall average (3.43%) | Credible source, but doesn't answer the industry question |
| warmysender.com "50,000 Campaigns Analyzed" | 50,000 campaigns, Jan 2025–Jan 2026, 12 industries | No data source disclosed (own users? third-party?), "reply" left undefined despite acknowledging total-reply vs. positive-reply differ, no sampling method. **The article itself tells readers to distrust external benchmarks** ("benchmark yourself honestly... rather than an external number") | **Self-undermining** — flagged its own numbers as unreliable |

**Finding: the one source with genuinely credible methodology (Instantly) gives no industry breakdown, and every source that gives an industry breakdown has weak-to-no disclosed methodology.** There is no source in this space that is both credible and industry-specific. Any single "industry X gets Y% reply rate" claim should be treated as directional noise, not a number to plan around.

## Regulatory verification (WebSearch, real rule citations)

| Vertical | Real rule found | What it actually restricts | Does it ban/hard-block cold email? |
|---|---|---|---|
| Healthcare | HIPAA (via hipaajournal.com, getprovyx.com) | **HIPAA does not restrict B2B commercial email to providers** — a physician's name/NPI/practice email is professional directory info, not PHI. **CAN-SPAM, not HIPAA, governs B2B healthcare cold email.** HIPAA only kicks in when marketing to patients themselves or using PHI. | **No** — common assumption that healthcare is HIPAA-blocked from cold email is overstated for B2B-to-provider outreach specifically |
| Financial Services | FINRA Rule 2210, SEC rules (via bluetie.com, litemail.ai) | Content must be "fair, balanced, not misleading," no performance guarantees, regulatory disclosure + opt-out required, records must be retained | **No** — cold email is explicitly legal for financial advisors; it's a content-and-recordkeeping constraint, not a ban |
| Legal | ABA Model Rule 7.3 (via americanbar.org, nysba.org) | Prohibits solicitation of **individuals in personal distress** needing legal services. **B2B cold email from a law firm to a company is standard commercial communication**, treated like any other B2B email under CAN-SPAM | **No** for B2B — the strict ethics rule is about consumer-facing personal-injury-style solicitation, a different use case entirely |

**Finding: the popular narrative that healthcare/finance/legal are "hard to cold email because of compliance" is real for consumer-facing marketing, but substantially overstated for B2B-to-company outreach specifically** — the actual rules mostly require honest content and an opt-out, not a ban. This directly contradicts several round-1 vendor-blog claims that treated these verticals as legally risky to cold email at all.
