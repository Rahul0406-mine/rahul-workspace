Turn marketing mix modelling from a six-month annual study into a continuously-running spend optimiser - so your media team is reallocating budget against fresh evidence every week, not unwrapping a deck the world has already moved past.

---



For most of the last decade, MMM was an annual artefact. A six-figure study commissioned in Q1, delivered in Q3, ignored by the next planning cycle. The deck was good. The cadence was wrong.

This agent makes mix modelling continuous. It ingests media spend, sales, and external factors automatically; runs a Bayesian MMM that re-trains weekly; and produces in-flight recommendations - *"shift £180K from linear TV to YouTube and CTV over four weeks; expected incremental revenue £420K–£610K"* - that planners can act on before the quarter closes.

Mid-market agencies typically cut MMM study cost from **$120K–$400K to $25K–$80K**, reduce time-to-first-insight from **3–6 months to 4–8 weeks**, and unlock **5–15% media efficiency** on client spend. For a client running £5M+ in annual media, that's £250K+ in recovered impact - every year.

Start narrow. One client, one mix, one quarter. Prove the model against held-out spend. Expand once planners trust the recommendations enough to act without re-deriving them in a spreadsheet. The OTS MMM landscape is mature; for Phase 1, OTS is almost always the right answer.

**Off-the-shelf options worth comparing:** Mass Analytics (Marketing Mix Modeling platform), northbeam (Ecommerce marketing attribution). The hybrid pattern works. OTS for the data and base modelling. Custom for orchestration and bespoke views. The MMM math is solved well by vendors - Mass Analytics, Nielsen, Cassandra, Meridian, Robyn, Recast all implement defensible Bayesian models. Full build-vs-buy framing in When Custom Implementation Wins below.

---



Before AI-native MMM, the modelling cycle at most agencies looks like this:

**Trigger:** An annual planning cycle, a post-campaign review, or a CMO who wants to know what TV is actually doing for them.

**Human steps:**

1. **Data collection:** Senior analyst chases sales data from the client's BI team, media spend from each platform (Meta, Google, DV360, TV agency, OOH, radio, retail media), and external factors - competitor spend from Nielsen / Kantar, weather, promotions, macro. 2–4 weeks.
2. **Cleaning and normalisation:** Align cadences, reconcile currencies, map channels to a consistent taxonomy, impute missing weeks, handle the gross-vs-net reporting split. 2–3 weeks.
3. **Model build:** Senior econometrician (often a PhD) builds in R, Python, or SAS - decay curves, saturation curves, hierarchical Bayesian priors, regional or product-tier random effects. Iterate against client sense-checks. 3–6 weeks.
4. **Validation and prior reconciliation:** Out-of-sample testing, residual analysis, sensitivity checks. Reconcile with the client's strongly-held priors - *"TV cannot be that low"* - where the most fragile compromises get baked in.
5. **Insight deck:** Translate model coefficients into a narrative the CMO can use. Spend reallocation table, optimal mix curve, scenario simulations. 1–2 weeks. Present.
6. **Annual review:** Findings land in a board pack. By the time anyone acts, the media landscape has shifted, channels have new ad formats, and the next planning cycle is already underway.

**Outcome:** A beautifully written, six-figure deck - delivered 3–6 months after the data window closed, treated as ground truth for 12 months even though half the inputs are stale. The current quarter runs on intuition.

---

This process evolved for legitimate reasons. MMM is a real econometric craft - saturation curves, adstock decay, multicollinearity between always-on channels, identification problems when spend barely moves. PhD-grade judgment matters, and a bad model is worse than no model because it gets acted on with false confidence. Annual cadence reflected the labour cost: 600 analyst hours, once a year, live with the answer.

But the cost compounds. Planners run in-year quarters on intuition because the modelled answer is too stale. Clients pay $100K–$400K for a study and re-litigate its conclusions in every internal meeting. The model is ground truth right up until it disagrees with the CMO's gut - then quietly shelved.

The process built to provide rigour became the cadence that destroyed its usefulness.

---



AI-native MMM platforms collapse the annual study into a continuously-running model - data ingestion, cleaning, training, and recommendation regenerated every week.

**Trigger:** A weekly data refresh, a planner query (*"what's the highest-incremental £200K I can move this month?"*), or a scheduled quarterly board read-out.

**AI steps:**

1. **Continuous data ingestion:** Pulls media spend from Meta, Google, DV360, retail media APIs, TV systems, OOH suppliers, and client sales / e-commerce / CRM data. Configured once, runs continuously.
2. **Auto-normalisation and curve fitting:** Aligns cadences, reconciles taxonomies, imputes gaps, fits adstock and saturation curves per channel using warm-started priors. Cleaning that took 3 weeks now takes hours.
3. **Bayesian MMM re-trains weekly:** A hierarchical Bayesian model - Meridian, Robyn, or vendor-proprietary - re-fits on the rolling window. Posteriors surface as credible intervals, not point estimates, so planners see uncertainty honestly.
4. **Scenario simulation on demand:** *"What if I cut paid search 20% and reallocate to CTV?"* Model returns predicted incremental revenue plus credible interval, with a sensitivity flag if the answer extrapolates beyond observed spend.
5. **Spend reallocation brief:** Weekly - current mix, recommended shifts, expected impact range, what's confident, what isn't, what to monitor. Planner-readable.

**Outcome:** A fresh, defensible spend recommendation every week, acted on inside the quarter that produced the data. The annual deck still exists - but it's a summary of decisions already made, not a finding waiting to be ignored.

---

- **Customer:** A media partner that answers *"is TV working?"* in days rather than months, with credible-interval honesty rather than false precision. CMOs defend the mix in board meetings with current evidence, not a screenshot from a six-month-old deck. The conversation moves from *"trust us, it's working"* to *"here's the model, here's the confidence interval, here's what we'd do next."*
- **Employee:** Senior analysts stop spending 60–80% of their time wrangling CSVs and reconciling channel taxonomies. The role becomes interpretation, scenario design, and client conversation. Planners get an answer to *"where should the next £100K go?"* in minutes, not a ticket to analytics.
- **Business:** Media efficiency lift on client spend (the prize), faster turnaround on planning questions, lower cost per study, and continuous evidence that supports retainer renewals and measurement-service upsells. Typical lift: **5–15% media efficiency**, with the largest gains for multi-channel clients still planning on last-touch attribution or stale annual MMMs.

---

**Concrete ROI Estimations** - a mid-market agency running MMM for 8–12 clients per year:

- Manual study: \~600 senior-analyst hours × $120–$200 / hour = **$72K–$120K direct labour per study**, billing $150K–$400K to client
- AI-native study: \~120 hours setup + ongoing automation = $14K–$24K per study, plus vendor SaaS of $30K–$120K / year amortised across the book
- **Recovered analyst capacity: 4,000–5,500 hours / year** for a 10-client book - re-deployable into interpretation, new studies, or net-new service lines
- Plus client-side prize: **5–15% media efficiency on $5M client spend = $250K–$750K unlocked impact per client per year** - perceived value clients pay for, often via retainer expansion or measurement upsells
- **Typical payback: 6–10 months at agency level; first quarter for the client**

---

**Downside scenario:** if media efficiency comes in at 2–3% rather than 5–15%, analyst-capacity recovery alone produces positive agency ROI within 9–12 months, and the client retains the engagement because cadence has improved. The labour and cadence case is the floor. Efficiency lift is the multiplier.

Validate analyst hours, fully loaded econometrician cost, average study fee, and historical media-efficiency baselines with Finance, the Head of Performance, and the client's analytics lead before projecting. Efficiency lift is client-specific - best confirmed via controlled pilot over 2–3 quarters. The labour math is the floor.

---



Weekly Bayesian MMM with auto-retrain, scenario simulation, and planner-reviewed reallocation briefs is a narrow domain - most of this candidate pool is off-target (social schedulers, ESPs, agency reporting). Only Mass Analytics is purpose-built for the full MMM lifecycle (econometric modeling, adstock, optimisation, scenarios). Northbeam covers MMM as a feature alongside multi-touch attribution, which is a useful angle for DTC buyers who want MTA + MMM in one tool but won't match a pure MMM platform's modelling depth. There is no credible third pick in this pool - buyers seriously evaluating in-house Bayesian MMM should also look at Meridian (Google open-source), Robyn (Meta open-source), Recast, or Analytic Partners, none of which are in this candidate set.



---

*Vendor research reviewed 31 May 2026 · refreshed monthly.*

---

### Mass Analytics

[*Website Link*](https://mass-analytics.com/)*&#x20;· Marketing Mix Modeling Platform · Match 9/10 · Confidence: High*

---

TL;DR - Best if you want a commercially supported, econometrically rigorous MMM platform with automated adstock/decomposition and on-demand scenario optimisation - especially if you already run on Snowflake and want PACE's always-on refresh to drive the weekly retrain. Coverage gap: No first-class HITL approval/gating workflow - planner review is implicit via dashboards and exports; pair with a lightweight approval layer (e.g., briefs delivered via Slack/Teams) for an explicit sign-off step.





Pick for this workflow if - You want a commercially supported, econometrically rigorous MMM platform with automated adstock/decomposition and on-demand scenario optimisation - especially if you already run on Snowflake and want PACE's always-on refresh to drive the weekly retrain.

Skip for this workflow if - You have no dedicated MMM analyst to interpret model outputs, or if you specifically need a Bayesian-by-default framework with explicit prior specification (Mass Analytics is econometric/ML-driven, not advertised as Bayesian).

Gotcha - The capabilities and differentiators don't explicitly call out Bayesian inference - buyers running a Bayesian-first methodology should confirm in demo whether MassTer supports priors and posterior credible intervals natively or whether you'd need to bolt on Meridian/Robyn for that specific requirement.

Coverage gap - No first-class HITL approval/gating workflow - planner review is implicit via dashboards and exports; pair with a lightweight approval layer (e.g., briefs delivered via Slack/Teams) for an explicit sign-off step.

Vs. top competitor for this workflow - Mass Analytics beats Northbeam on every modelling step (2, 3, 4, 5) because it is a purpose-built MMM suite with explicit adstock, decomposition, and constrained optimisation; Northbeam wins only on step 1 if your data is already flowing through it for attribution.

---

- Build Marketing Mix Models without coding via drag-and-drop UI
- Run AI Automodeler to automatically fit econometric model structures
- Apply nested, multiplicative, and hierarchical modelling configurations
- Validate models with in-sample, out-of-sample, and cross-validation methods
- Decompose results into channel, base effect, and synergy contributions
- Automate data preparation pipelines from ad platforms, CRMs, and analytics tools
- Simulate what-if budget scenarios across channels, campaigns, and time periods
- Run constrained budget optimisation to maximise ROI, profit, or custom KPIs
- Forecast outcomes incorporating both media and non-media factors
- Visualise channel saturation curves, ROI, and marginal ROI in interactive dashboards
- Refresh models continuously on Snowflake for always-on decision support
- Export scenario and optimisation results to Tableau or Power BI
- Report performance by period (week/month/quarter), segment, or channel type
- Run multi-KPI, multi-market models across business units from one platform

---

1. **Continuous data ingestion** - Automate data preparation pipelines from ad platforms, CRMs, and analytics tools; Refresh models continuously on Snowflake for always-on decision support
2. **Auto-normalise + adstock fit** - Run AI Automodeler to automatically fit econometric model structures; Apply nested, multiplicative, and hierarchical modelling configurations
3. **Bayesian MMM re-trains weekly** - Build Marketing Mix Models without coding via drag-and-drop UI; Validate models with in-sample, out-of-sample, and cross-validation methods; Refresh models continuously on Snowflake for always-on decision support
4. **Scenario simulation on demand** - Simulate what-if budget scenarios across channels, campaigns, and time periods; Forecast outcomes incorporating both media and non-media factors
5. **Spend reallocation brief** - Run constrained budget optimisation to maximise ROI, profit, or custom KPIs; Export scenario and optimisation results to Tableau or Power BI
6. **Planner review - HITL gate** - Visualise channel saturation curves, ROI, and marginal ROI in interactive dashboards

---

- **Pricing** - Flat annual software license starting around £12,000/yr; enterprise deals are quote-only and often bundled with managed/consulting services.
- **Setup** - Heavy (1-3 months) · requires dedicated admin
- **Stack** - requires Snowflake (for MassTer PACE cloud version); works standalone; complements Microsoft Excel, Snowflake Data Cloud
- **Scale fit** - Enterprise (50-5,000+ employees)
- **Breaks at scale** - Reviewers report performance degradation when handling 30,000+ variables; the legacy desktop interface is considered outdated and unintuitive at scale.
- **Buying motion** - demo-led · trial available for serious eval · medium procurement

---

- **Major integrations** - Snowflake, Microsoft Excel
- **Flags** - AI-native · Trial
- **Deployment** - Hybrid

---

- *Strongest* - **Snowflake-native always-on MMM.** MassTer PACE (launched March 2026) runs the full MMM lifecycle - data ingestion, model refresh, scenario planning, and budget optimisation - entirely inside the customer's Snowflake account with no data movement.
- *Strong* - **AI automodeling with econometric rigour.** Combines machine-learning-driven auto-model selection with nested modeling, in-sample/out-of-sample/cross-validation, and granular decomposition of base, channel, and synergy effects - positioning it between pure consulting and pure open-source frameworks.
- *Strong* - **End-to-end MMM suite in one platform.** MassTer Flow (automated data prep), MassTer Studio (model building and validation), and MassTer Mind (budget optimisation and scenario planning) form a tightly integrated pipeline that competing point solutions lack.
- *Strong* - **Cross-functional, code-free model interrogation.** Marketing, finance, and analytics teams can run scenarios, update models, and explore forecasts directly without a data scientist present - a deliberate design choice that differentiates it from open-source frameworks.
- *Mature* - **Purpose-built for in-housing MMM.** The platform is explicitly designed to help brands bring MMM in-house from agencies or consultancies, offering dedicated onboarding, training, and a specialist support team rather than delegating interpretation to vendors.

---

- **Vendor** - Founded 2016 · Private · Unknown · Stability: Watching
- **Recent 12 mo** - March 2026: launched MassTer PACE as a Snowflake Native App on Snowflake Marketplace; February 2026: appointed Rick Bruner as Head of U.S. Partnerships and announced global collaboration with Central Control for integrated marketing measurement; active US expansion underway from London HQ.
- **Support** - channels: Email, Phone, Online/Documentation, Live Webinars, In-person Training, Video Resources · Quality: Strong
- **Common complaints** - Outdated, clunky UI requiring excessive clicking between screens, Steep learning curve for analysts new to MMM methodology, Limited self-serve documentation and help resources

---

- **Contract:** Annual · **Migration:** High · **Data export:** None disclosed
- Custom-built MMM model configurations, variable transformations, and historical calibration data are deeply embedded in the platform, making model re-creation in another tool costly and time-intensive.

---

### Northbeam

[*Website Link*](https://www.northbeam.io/)*&#x20;· Ecommerce Marketing Attribution · Match 7/10 · Confidence: Medium*

---

TL;DR - Best if you're a DTC/ecommerce brand spending $50K–$500K/month on paid media and want MMM+ bundled with multi-touch attribution and incrementality testing in one tool, rather than a standalone MMM platform. Coverage gap: No HITL planner approval gate and limited explicit adstock/Bayesian methodology disclosure; pair with a separate briefing/approval workflow (Notion, Linear, Slack) for the human gate.





Pick for this workflow if - You're a DTC/ecommerce brand spending $50K–$500K/month on paid media and want MMM+ bundled with multi-touch attribution and incrementality testing in one tool, rather than a standalone MMM platform.

Skip for this workflow if - You're B2B, retail-heavy, or non-Shopify ecommerce - Northbeam is optimised for DTC and its MMM+ is positioned as an attribution complement, not a rigorous standalone Bayesian MMM with documented adstock/saturation methodology.

Gotcha - Northbeam markets MMM+ as 'high-speed' but published capabilities don't detail adstock fitting, Bayesian priors, or weekly retrain cadence - confirm in demo whether MMM+ delivers the econometric depth your weekly retrain actually needs, or whether you're effectively buying attribution with a scenario planner attached.

Coverage gap - No HITL planner approval gate and limited explicit adstock/Bayesian methodology disclosure; pair with a separate briefing/approval workflow (Notion, Linear, Slack) for the human gate.

Vs. top competitor for this workflow - Northbeam loses to Mass Analytics on every core modelling step (it's attribution-first with MMM bolted on), but wins on data ingestion if you're already on Northbeam for MTA - and it has native incrementality testing that Mass Analytics lacks.

---

- Attribute revenue across all channels with multi-touch attribution
- Track view-through conversions from video and impression-based campaigns
- Model marketing mix with high-speed MMM+ for budget scenario planning
- Forecast revenue impact under different spend allocations
- Run incrementality tests to measure true channel lift
- Send first-party performance signals to ad platform algorithms via Apex
- Analyse creative asset performance across channels to surface top ads
- Identify best-performing products in paid advertising campaigns
- Correlate channel metrics to prove halo effects via Metrics Explorer
- Consolidate all channels, campaigns, and ads in a unified attribution view
- Optimise budget allocation accounting for promotions and seasonality
- Measure offline and retail revenue attribution beyond digital clicks
- Connect to 20+ ad platforms including Meta, Google, TikTok, and Amazon

---

1. **Continuous data ingestion** - Connect to 20+ ad platforms including Meta, Google, TikTok, and Amazon; Consolidate all channels, campaigns, and ads in a unified attribution view
2. **Auto-normalise + adstock fit** - Model marketing mix with high-speed MMM+ for budget scenario planning
3. **Bayesian MMM re-trains weekly** - Model marketing mix with high-speed MMM+ for budget scenario planning
4. **Scenario simulation on demand** - Forecast revenue impact under different spend allocations; Model marketing mix with high-speed MMM+ for budget scenario planning
5. **Spend reallocation brief** - Optimise budget allocation accounting for promotions and seasonality
6. **Planner review - HITL gate** - *not covered natively*

---

- **Pricing** - Starter at $1,500/month (month-to-month) for brands spending under \~$250K/month on ads; Professional and Enterprise require custom annual contracts based on ad spend volume and data processing needs.
- **Setup** - Moderate (1-4 weeks)
- **Stack** - requires Shopify (Starter tier); any ecommerce platform with pixel/API access (Professional+); works standalone; complements Meta Ads Manager, Google Ads, TikTok Ads, Klaviyo, MNTN
- **Scale fit** - Mid-market (10–500 employees)
- **Breaks at scale** - Platform is optimized for DTC/ecommerce; B2B, SaaS, or brick-and-mortar retailers without significant paid media spend will find limited value. Starter tier reportedly received reduced onboarding/integration support, creating a rough self-serve experience for smaller customers.
- **Buying motion** - demo-led · medium procurement

---

- **Compliance** - SOC 2 Type 2, GDPR, CCPA
- **Auth** - SSO
- **Major integrations** - Meta (Facebook), Google Ads, TikTok, Amazon Ads, Snapchat, Pinterest, Klaviyo, The Trade Desk
- **Flags** - AI-native
- **Deployment** - SaaS

---

- *Strongest* - **First-party deterministic view attribution.** Northbeam's Clicks + Deterministic Views model connects ad impressions across Meta, TikTok, and others to actual revenue without relying on probabilistic heuristics, reporting 283–550%+ lift in attributed transactions in early deployments.
- *Strong* - **Apex bidirectional ad platform feed.** Northbeam Apex feeds its first-party attribution signals back into ad platform bidding algorithms (Meta, TikTok, Snapchat, Pinterest), enabling platforms to optimize toward Northbeam-attributed conversions rather than platform-native last-click data.
- *Strong* - **Infinite lookback window MTA.** Unlike most attribution tools that cap lookback at 7–30 days, Northbeam offers unlimited lookback windows on first-party data, allowing brands to measure upper-funnel and brand-building impact over longer cycles.
- *Strong* - **Integrated MMM+ with budget forecasting.** Enterprise tier includes Media Mix Modeling Plus natively alongside MTA, with scenario planning and budget allocation forecasting - avoiding the need for a separate MMM vendor.
- *Emerging* - **Native incrementality testing module.** Launched April 2026, Northbeam Incrementality is a built-in holdout testing product enabling causal lift measurement directly inside the attribution workflow rather than requiring a third-party tool.

---

- **Vendor** - Founded 2019 · Private · Growth (Series A+, $32.6M total; $15M round closed May 2025) · Stability: Stable
- **Recent 12 mo** - May 2025: closed $15M growth round led by HighPost Capital and Silversmith Capital Partners. October 2025: launched industry-first Clicks + Deterministic Views attribution model. December 2025: partnership with MNTN for CTV measurement. April 2026: launched Northbeam Incrementality testing product. Trajectory shows active product investment and revenue growth.
- **Support** - G2 4.6 · Channels: Email, Slack (Enterprise only), Dedicated CSM (Enterprise) · Quality: Mixed
- **Common complaints** - Starter tier support stripped of onboarding/integration assistance, Initial setup complexity for non-Shopify platforms, Small review sample limits confidence in ratings

---

- **Contract:** Annual · **Migration:** Medium · **Data export:** Both
- Attribution history and model calibration data are proprietary to Northbeam's platform; while raw data exports are available at Enterprise tier, re-creating historical attribution logic in a competing tool requires significant re-calibration.

---

### Other Worth Considering

- [**Causal**](https://www.causal.app/) *FP\&A / xP\&A platform* - Pick instead if you only need steps 4–5 (scenario simulation + reallocation modelling) at FP\&A level, you don't actually need a Bayesian MMM, and you'd rather model spend trade-offs against revenue forecasts in a finance-led tool.
- [**Google Marketing Platform (DV360 + CM360 + GTM)**](https://marketingplatform.google.com/) *Integrated programmatic ad suite* - Pick instead if you're an enterprise advertiser already on GMP and plan to run Meridian (Google's open-source Bayesian MMM) on BigQuery - GMP supplies the cross-channel data layer but you supply the MMM yourself.
- [**Power BI (or Tableau) + ChatGPT Business**](https://www.tableau.com/) *BI + AI narrative stack* - Pick instead if your MMM math runs in Python/R/Meridian on a warehouse and you only need a BI + narrative layer to deliver the weekly reallocation brief to planners - not a full modelling platform.
- [**Workday Adaptive Planning**](https://www.workday.com/) *Enterprise FP\&A platform* - Pick instead if marketing spend reallocation needs to land inside enterprise FP\&A budgets and rolling forecasts - Adaptive handles scenario modelling and AI variance narration but won't fit the MMM itself.

---



**The hybrid pattern works.** OTS for the data and base modelling. Custom for orchestration and bespoke views. The MMM math is solved well by vendors - Mass Analytics, Nielsen, Cassandra, Meridian, Robyn, Recast all implement defensible Bayesian models. Rebuilding the core math is wasted engineering.

Custom earns its keep when there's genuine cross-client or cross-market complexity to encode: holding-co rosters where measurement infrastructure is shared across sister agencies; proprietary panel or first-party data lakes that vendors can't ingest cleanly; multi-market hierarchical models with country-specific priors; bespoke scenario tools tied to proprietary planning software.

---

**The realistic build path.** A real custom version isn't "Claude Code makes it easy" - it's hiring an engineer, or commissioning an AI agency, with Claude Code as the productivity tool inside that engagement. In mid-2026 what a good engineer + Claude Code can ship is genuinely further than 12 months ago. The cost isn't the build - it's everything underneath:

- **You own the compliance posture.** Vendor SOC 2 / ISO 27001 / GDPR / HIPAA / SOX coverage becomes your problem. So does the audit response.
- **You own the customer data.** Where it lives, who can access it, how breaches are reported, how it gets deleted on request.
- **You own the model risk.** Tuning, drift, evaluation harness, regression catches - none of which come free with the LLM API.
- **You own the org-change cast.** Both paths need someone making the call (CAIO-level), a department lead bought in as workflow owner, an AI engineer building or integrating, and an AI champion driving adoption inside the team. Custom multiplies all four - senior decision weight, engineering hours, and the change-management surface area that has to land with the people doing the work.
- **You own the distraction.** Every hour your team spends on custom infrastructure is an hour not on your differentiated product. For most teams in most workflows, that opportunity cost is the real reason OTS wins - not the build cost.

---

**The strategic counter.** Custom isn't only about this workflow - it's one step closer to a cohesive Company AGI: where every AI system knows of the others, shares the company context, and every prompt, eval, and learned behaviour is IP you own rather than rent. There are diminishing returns to this - off-the-shelf delivers \~80% of the impact at \~20% of the effort for most workflows, and that math is usually the right one. But a truly IP-owned asset has full customisation, compounds as your context graph thickens, and doesn't reset every time a vendor pivots. The question worth asking: is this workflow one where compounding ownership matters - or one where the 80/20 trade is the smart trade?

---

**Where this is heading.** The tooling cost of custom is collapsing. A near-term reality - months, not years - is AI taking a workflow spec like this one plus your company context and software stack and assembling the automation itself. The build line shrinks toward zero. What doesn't shrink is the change-management work: trust, gold-standard outputs against your brand and positioning, encoding what "good" looks like for *your* company. That's still real work, and it's the part no vendor can do for you. When you put that work in, custom can genuinely outperform off-the-shelf - your specific voice, your specific judgment, your IP - but it earns its lead through the work AI can't shortcut.

---

**The Shopify-moment risk.** Conducting AI is building software to make Company AGI a platform, and Claude Code, OpenAI, and others will ship their own versions in time. There's a real chance that purely custom AI work in 2026 ends up looking like custom ecommerce sites in the mid-2000s - locally optimal until a Shopify-equivalent arrives and turns most of it into legacy. The custom path is most defensible where the workflow is genuinely irreducible to platform abstractions. Most exposed where it isn't.

---

Treat the build as CAPEX, the ongoing inference + maintenance as OPEX, and the operational burden as the third hidden line item - usually larger than the other two combined.

---

If your agency runs MMM for a manageable book of clients in standard channel mixes (digital, TV, OOH, radio, retail media) and doesn't have shared measurement infrastructure across a holding company, OTS covers you. Most independent and mid-market agencies should start on Mass Analytics or Recast and consider custom only once the book passes 20+ clients with shared-infrastructure pain.

---



**Goal:** Land continuous MMM on one client without eroding senior planner confidence in the model or the recommendations.

- **Scope the pilot:** One client with a clean media mix (3–5 main channels), at least 18 months of historical data, and a CMO who'll engage with weekly cadence. Run modelling-only first - recommendations stay advisory, planners still own the spend decision.
- **Set expectations:** AI models and recommends. Senior planners own the spend decision during pilot. Continuous re-training comes after first model validation against held-out data.
- **Run side-by-side:** For one quarter, compare AI-native outputs against the prior annual study. Track agreement on channel ROI ordering, magnitude of recommended shifts, and out-of-sample fit.
- **Show it live:** Walk through a weekly recommendation in the client media review. Credible-interval framing - *"we're 80% confident this shift produces incremental revenue between £300K and £550K"* - earns trust faster than point estimates.
- **Measure outcomes:** Media efficiency, time-to-recommendation, client-side acted-on rate, analyst hours per study, planner satisfaction. Compare pilot to a control client still on annual MMM.
- **Create a correction loop:** Planners flag recommendations that conflict with on-the-ground knowledge (creative refresh, competitive launch, stockout). Use those flags to refine priors. Weekly review with the Head of Performance for 8–12 weeks.
- **Expand deliberately:** Add clients one at a time. Automated weekly recommendations only after planners trust the model on the pilot. Client-facing scenario self-service last.

---

- Recommendation outside the observed spend range (extrapolation risk)
- Model uncertainty above a confidence threshold (wide credible intervals)
- External shock detected (competitive launch, stockout, macro event) not yet ingested
- Any auto-recommendation that would shift more than a configured % of monthly spend
- **Annual review gate** - senior econometrician sign-off on the model spec before each board read-out, regardless of weekly cadence

Phase 2 expands into client-facing self-service scenario tools and cross-channel attribution stitching (MMM + experiments + MTA triangulation). Phase 3 chains MMM into automated in-flight optimisation - the agent recommends, the buying platforms execute against guardrails, the planner reviews exceptions.

---



MMM touches one of the most senior, identity-laden parts of a media agency. Econometricians and senior planners have spent careers earning the right to judgement on what drives sales. Treat the rollout as a change in working pattern, not a tool deployment. **Secure a manager-level rollout sponsor - typically the Head of Performance, CSO, or MD - BEFORE the pilot starts.** Without that sponsor, the model gets re-litigated in every client meeting and never earns trust.

- **Control & Trust:** AI models and recommends - humans still own the spec, the priors, and the client conversation. Senior analysts can override recommendations, adjust priors, exclude problematic windows. Show the reasoning behind each recommendation - channel contribution, adstock decay, credible intervals - so the system feels transparent, not magical. A sceptical econometrician should be able to inspect the spec and reproduce a result.
- **Cognitive Load:** Surface recommendations inside the existing planning workflow - the weekly media review deck, the planner's dashboard. Don't make planners log into a separate tool to read a number. The recommendation should feel like an upgrade, not a new system to learn.
- **Motivation:** Less data wrangling, more interpretation and client conversation. Track and share the metric senior analysts care about most: client-side acted-on rate. *"My recommendations got actioned and produced lift"* is the work people came into measurement for.
- **Identity:** Position the agent as the analyst's modelling co-pilot, not their replacement. The agent runs the model; the analyst owns the spec, the client conversation, and the call on when the model is wrong. Careers move toward higher-trust client and consulting work - not vanish.

---

**Change Management Team.** As with every agent deployment, four equivalent job duties need to ideally be in place: CIO / CAIO-level coverage top down, an AI Lead and Department Lead working closely together to embed the agent into existing workflows, and an AI Champion driving on-the-ground adoption, training, and feedback capture. Conducting AI's training on these roles launches shortly.

Early adopters surface the benefit first. Broader uptake follows. Expect 1–2 senior measurement people per team to resist initially - that's normal, not a rollout failure. The resistance is often *"I can build a better model in R"* - sometimes true at the margin, rarely with the cadence the client now needs.

Some analysts will feel surveilled by recommendation tracking, particularly if their acted-on rate becomes visible. Address it head-on: tracking measures the system, not the analyst - a low acted-on rate usually signals a broken input or missing client context, not a bad analyst. Keep it a team-level signal, not an individual performance lever. Trust is earned by transparency on the parts that affect their reputation.

---



MMM processes aggregate media spend, sales data, and third-party panel data - typically pseudonymised or fully aggregated, with limited direct PII exposure. Frameworks that still apply:

- **GDPR (EU / UK):** MMM generally works on aggregate spend and sales - minimal direct PII. Where audience-level data (panel, DSP segments) is ingested, confirm vendor lawful basis and ensure DSARs and deletion requests can be honoured across the pipeline.
- **GDPR Article 22:** MMM recommendations affect spend decisions, not individuals - Art 22 obligations are minimal. **Safeguard pattern:** ensure the senior planner sees and can override recommendations, log auto-applied spend shifts, surface those decisions in periodic client review.
- **CCPA (California):** Where audience or panel data touches California residents, honour opt-out-of-sale and deletion downstream; verify vendor compliance.
- **Client data confidentiality:** The highest-stakes dimension for an agency. Ensure the pipeline does not leak one client's spend, sales, or strategic data into prompts or training sets touching other clients or third-party model providers. Prefer VPC-deployed models, dedicated tenancies, or vendors with strict no-cross-client-training commitments. Cross-client benchmarks should always be anonymised and aggregated.
- **IP & copyright:** Models, priors, and bespoke scenario tooling may contain trade-secret-grade insights. Clarify ownership in the SOW - client owns the spec, agency owns the platform, or hybrid.
- **Vendor data sourcing and residency:** Review where panel and competitive-spend data are sourced (Nielsen, Kantar, DSPs). Confirm where client data is stored across the chain. EU / UK data may require SCCs.
- **MIT V4 risk taxonomy:** **Safe** - MMM is aggregate-level analysis with low individual-impact risk. The relevant residual is model misspecification leading to misallocated spend.
- **SOC 2:** CC default. Confidentiality (C) elevated given client-spend and sales exposure. Privacy (P) limited but check where audience or panel data enters the pipeline.
- **EU AI Act:** MMM is **Minimal Risk** - no high-risk obligations apply. Recommendations affect spend, not individuals.
- **Auditability:** Log model inputs, prior choices, recommendation outputs, and override patterns for at least 24 months - board decisions referencing the model may be re-examined years later. Track override patterns to catch model drift.

Review with legal / security teams before rollout, particularly for agencies handling EU / UK client data, regulated client verticals (financial services, healthcare, pharma, gambling), holding-co structures with shared measurement infrastructure across sister agencies, or jurisdictions with strict client-data-residency requirements.

---



Continuous marketing mix modelling is the highest-leverage Phase 1 agent for any agency running paid media at scale. The annual study still has a place - but the question for the next decade isn't *"what did our mix do last year?"*, it's *"what should our mix do this quarter, with the evidence we have right now?"*.

The math is straightforward. The discipline is harder. Start with one client and modelling-only. Prove credible intervals against held-out data. Build trust through transparency on priors and uncertainty. Expand weekly recommendations and scenario self-service only after each prior layer has earned it.

Done well, this agent doesn't replace senior measurement judgment - it concentrates it on the work that actually moves the mix.
