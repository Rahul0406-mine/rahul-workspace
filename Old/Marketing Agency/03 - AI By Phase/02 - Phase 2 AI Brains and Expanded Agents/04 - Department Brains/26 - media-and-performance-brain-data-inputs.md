**Overview**

This lesson is the concrete data inventory for the Media & Performance Brain. What gets ingested, where it comes from, who owns the connector, how often it refreshes, what sensitivity tag it carries. An IC reading this should be able to walk into a working session tomorrow with a connector checklist.

For the why behind the categories see the Data Aggregation & Preparation, Static Data, and Dynamic Data lessons in the by-department view. For sequencing context see the Building the Media & Performance Brain lesson alongside this one. The inventory assumes a 25 to 60 person dept with 8 to 20 active clients.

---

**Static Inputs (Refresh Quarterly Or Per Event)**

Ingest once, refresh slowly, tag aggressively.

- **Agency company profile.** Service lines, capability decks, case study archive, pitch materials, awards corpus. Notion. Owner: Head of New Business plus Head of Media. Quarterly. Internal.
- **Team profiles and specialisations.** Planner and buyer profiles, category specialisms (fintech, CPG, auto, regulated, B2B), platform certifications (Meta Blueprint, Google Skillshop, TikTok Academy, LinkedIn Marketing Insider, The Trade Desk Edge Academy), historical campaigns worked, billable utilization, Float availability. HRIS plus Float. Owner: Head of Media plus Head of People. Quarterly plus on new hire. Internal.
- **Client business context.** What the client sells, growth target, margin profile, CMO and CFO pen portraits, brand-safety floor, category sensitivities, prior optimisation playbook. Onboarding docs, account planning files, prior QBRs. Owner: Group Account Director plus Strategy Director. Per annual cycle plus on CMO turnover. Client-confidential.
- **Media KPIs and benchmarks (per client and per category).** Committed KPIs by channel, historical performance ranges, saturation points, attribution model, CAC and ROAS targets. Signed media plans, MSA performance schedules, Prisma archive. Owner: Head of Analytics plus Senior Strategists. On plan signing plus quarterly recalibration. Client-confidential.
- **Channel playbook (dept-level).** How plans get built, how optimisations get decided, how post-buys reconcile, how vendor evaluations are scored, how QBRs get assembled. Notion plus training decks. Owner: Head of Media. Semi-annual. Internal.
- **Vendor and inventory partner master list.** CTV partners, retail media networks, DSPs, SSPs, MMPs, MMM platforms, data partners. Tier, historical terms, commission and rebate structure, contractual obligations. Investment lead's database plus finance. Owner: Investment Lead. Quarterly plus on renewal. Highly confidential, investment-lead-only retrieval.
- **Compliance baselines.** ASA on UK paid media, FTC endorsement guides on US influencer disclosure, GDPR and UK GDPR, CCPA, IAB transparency, MRC viewability, TAG / GARM brand-safety, COPPA, EU AI Act Article 50, financial services advertising rules, gambling and pharma category restrictions. Regulator sites plus subscription services. Owner: Head of Media plus named compliance contact. Quarterly plus on regulator update. Internal.
- **Agency trading agreement and MSA library.** The 4As / ISBA framework, every client MSA, every IO and SOW. AI-ingestion clauses, performance schedules, rate-confidentiality language extracted. Legal repository. Owner: General Counsel plus Finance Director. On signing plus on amendment. Client-confidential, legal-privileged.
- **Pricing schedules and rate cards.** Master rate cards, holding-co deal rates, client-specific deal rates, open-market benchmarks. Investment lead's database plus finance. Owner: Investment Lead. Per renewal. Highest sensitivity in the dept. Tag with rate-confidentiality tier so the retriever filters before similarity search runs.

---

**Dynamic Inputs (Refresh Daily Or Faster)**

The live operational stream. Refresh cadence has to match how fast the underlying data moves. The Brain Refresh & Maintenance lesson in the by-department view goes deeper on cadence design.

- **Meta Ads Manager.** Hourly during launch, daily otherwise. Spend, impressions, clicks, conversions, audience deliveries, creative performance, placements, bid-strategy outcomes. Meta Marketing API. Owner: Head of Analytics. Client-confidential.
- **Google Ads.** Same cadence. Plus quality score, search-term reports, brand vs non-brand, shopping feed. Google Ads API. Owner: Head of Analytics.
- **TikTok Ads Manager.** Same cadence. TikTok Marketing API. Creator-led metadata routes to the influencer corpus alongside Tagger and Aspire.
- **LinkedIn Campaign Manager.** Daily. Primary value on B2B. LinkedIn Marketing API.
- **DSP delivery (The Trade Desk, DV360, Yahoo DSP, Amazon DSP, Xandr, Adform).** Daily. Supply path, viewability, IVT, brand-safety, deal-ID usage, PMP vs open-exchange, CTV. Per-DSP reporting API. Owner: Head of Analytics plus programmatic lead. Client-confidential plus rate-confidentiality on deal IDs.
- **MMP event streams (AppsFlyer, Adjust, Branch, Singular).** Daily or near-real-time. Attribution, funnels, cohort retention, LTV proxies. Webhook plus pull API. PII hashed or excluded.
- **Web analytics (GA4, Adobe Analytics, Mixpanel, Amplitude).** Daily. GA4 Data API plus Adobe AEP.
- **Mediaocean Prisma plan and flighting.** Near-real-time. Plan changes, budget shifts, channel reallocations, IO status, make-good logs. Prisma API at enterprise tier. Owner: Senior Producer.
- **MMM outputs (Recast, Lifesight, Mutinex, Meta Robyn, Nielsen MMM).** Weekly or monthly. Marginal channel ROI, saturation, halo, incrementality. MMM export or API.
- **Brand-lift studies (Nielsen, Kantar, Brand Lift in-platform, Upwave, Lucid).** On completion. Owner: Senior Strategist.
- **Finance reconciliation (NetSuite, Xero, QuickBooks, vendor billing portals).** Daily during reconciliation, weekly otherwise. Actual vs plan, vendor invoices, rebate accruals, make-good positions, IO closure. Owner: CFO or Finance Director. Client-confidential plus rate-confidentiality on commission and rebate detail.
- **AdOps trafficking (CM360, Sizmek, Flashtalking).** Real-time during launch. Tag deployment, trafficking status, brand-safety, viewability vendor config. Owner: AdOps Lead.
- **Influencer and creator data (Tagger, Aspire, Cision, Muck Rack).** Daily for active campaigns. Creator roster, content performance, FTC disclosure verification, brand-safety screening, contract terms. Owner: PR Director or influencer lead. Client-confidential plus PII on creator contracts.
- **Social listening (Brandwatch, Sprinklr, Sprout Social, Hootsuite).** Daily. Brand sentiment, conversation volume, share of voice, competitive activity. Owner: Senior Strategist plus PR Director.
- **Slack and Teams archives.** Daily incremental. Client account channels, paid-social-leads, programmatic-traders, AdOps, optimisation. Investment-lead-only channels route to a scoped folder. Per-channel access tags.
- **Project management (Workamajig, Asana, Monday, Trello, Float, Toggl, Harvest, Pendo).** Daily. Task status, billable utilization, project margin, deadline drift. Owner: Senior Producer plus CFO. Internal.

---

**Meeting Records (Refresh On Completion)**

Highest qualitative value per minute of input. Capture tooling (Otter, Granola, Read, Fireflies, Zoom AI summaries, Microsoft Teams summaries, Loom for asynchronous reviews) is mature; the work is on routing and consent.

- **Client QBRs.** Transcript plus deck plus action items. Per-client folder scoped to the account team. Owner: Group Account Director. Client-confidential.
- **Weekly optimisation reviews.** Transcript plus optimisation log. Dept-scoped. Owner: Senior Buyer or Investment Lead.
- **Plan-presentation calls.** Transcript plus pitched plan deck. Per-client folder. Owner: Group Account Director.
- **Vendor pitch meetings.** Transcript plus pitch deck plus promised-vs-delivered tracking. Investment-lead-scoped. Owner: Investment Lead. Highly confidential, rate detail at the rate-confidentiality tier.
- **AdOps stand-ups and post-mortems.** Transcript plus incident log. Dept-scoped. Owner: AdOps Lead.
- **Post-mortems (overspend, IO breach, fraud incident, regulator query).** Transcript plus structured template. Per-client or dept-scoped. Owner: Head of Media. Highest internal sensitivity.

---

**Internet Research (Refresh Weekly)**

External signals the dept cannot generate internally.

- **Platform release notes.** Meta, Google, TikTok, LinkedIn, Pinterest, Reddit, Snap, X, Amazon, The Trade Desk, DV360, Yahoo, Microsoft Advertising. Source: RSS plus platform blog. Owner: Head of Analytics. Sensitivity: public.
- **Measurement standard updates.** IAB, MRC, Brand Safety Institute, TAG, ANA cross-media measurement. Owner: Head of Analytics.
- **Privacy and signal-loss roadmap.** Chrome cookie status, Safari ITP, iOS / Android tracking updates, retail-media identifier shifts. Owner: Head of Analytics.
- **Regulatory updates.** ASA rulings, FTC actions, EU AI Act guidance, GDPR enforcement, CCPA and CPRA, DSA / DMA, Ofcom, NAD rulings, gambling and pharma category regulation, financial services advertising rules. Owner: Head of Media plus named compliance contact.
- **Inventory market signals.** CTV pricing, upfront market reads, retail-media launches, programmatic deal markets. Source: eMarketer, AdExchanger, trade press. Owner: Investment Lead.
- **Competitive launches and effectiveness case studies.** WARC, IPA effectiveness databank, 4As / ANA awards, AdExchanger, Adweek, Marketing Brew. Owner: Senior Strategist.

---

**Inputs To Explicitly Exclude**

As important as what goes in.

- **Customer-match audience seed lists with PII.** Hash before ingest or exclude. Default: exclude.
- **Investment-lead-only Slack DMs and rate negotiation back-channels.** Exclude unless the investment lead opts in.
- **Client CDP exports with PII.** Exclude unless hashed at source.
- **Holding-co master rate cards at a tier no buyer outside the investment-lead group should ever query.** Tag and access-restrict; do not exclude entirely or the rate-confidentiality lessons cannot be learned.
- **Competing-brand conflict-walled material.** Chinese walls extend into the Brain. The retriever filters before similarity search.

---

**What This Means For You**

- **For the Head of Media / Chief Investment Officer**: this inventory is what your sign-off is on at the build kickoff. Rate-confidentiality tier and competing-brand wall design will sink the project if wrong. Lock the access policy before any ingest runs (see the Building the Media & Performance Brain lesson in the by-department view).
- **For the Head of Analytics / Media-Ops Lead**: this is your connector backlog. Sequence: Prisma, Meta, Google, TikTok, AppsFlyer, GA4, Slack first. DSPs, MMMs, brand-lift, finance in wave two. Vendor pitch and influencer in wave three. Internet research last.
- **For Senior Producers and Workamajig owners**: your tooling is in scope from day one. Connector config excludes confidential staffing and rate detail.
- **For Senior Buyers and Investment Leads**: the vendor pitch capture habit is what makes the Vendor Scorecard Sub Agent useful. Otter or Granola on every pitch from this quarter forward.
- **For PR Directors and influencer leads**: Tagger and Aspire feed the influencer corpus. FTC disclosure verification structured so the Brain joins performance back to creator selection.
- **For Finance / CFO**: finance reconciliation is dynamic. Vendor commission and rebate detail need rate-confidentiality tags so a make-good audit cannot reach into a tier the requester cannot access.
- **For Legal / General Counsel**: agency trading agreement and MSA library go in as static. Your annual MSA review now includes the AI clause audit.

---

**Apply It**

Take this inventory into a working session with the Head of Analytics, the Investment Lead, and the dept's compliance contact. For each line, name the owner, the connector status, the access tag, and the wave. The output is the connector backlog the analytics engineering team works through in months 2 to 4. Cross-reference the Data Aggregation & Preparation, Static Data, and Dynamic Data lessons in the by-department view for the rationale behind each category.
