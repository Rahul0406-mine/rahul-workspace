**Overview**

A Co-Pilot is a powerful tool, not a magic wand. Knowing the four real limitations - connector gaps, hallucinations, the human-in-the-loop ceiling, and platform dependency - lets your Strategy & Planning team adopt the Co-Pilot with calibrated expectations and avoid the early-adopter mistakes other strategy teams have already made. This lesson is the honest brief on what Co-Pilots cannot do in Phase 1, with the point-of-view-protection and citation-integrity angles that matter specifically for strategic work.

---

**Limitation 1: Connector Gaps**

The Co-Pilot can only act on the systems it is connected to. In a strategy team this matters because:

- **Most syndicated research platforms do not have native Co-Pilot connectors yet.** Kantar, Mintel, Forrester, Gartner, Euromonitor, Nielsen, GWI, YouGov, Brandwatch, Sprinklr - the platforms strategy teams pull from daily mostly do not expose a native AI connector. Workarounds (export reports to drive folders, paste sections into chat, scrape table outputs into Sheets) add friction. Phase 1 typically works around this by giving the Co-Pilot read access to a drive folder where the team exports and tags syndicated reports as they download them.
- **Brand voice and brand-book corpora often live as PDFs and Keynote decks.** This is usually fine - the Co-Pilot can read documents from the connected drive - but the corpus has to be well-organised. A scattered, version-conflicting brand-book corpus produces a confused Co-Pilot that will mix client A's voice into a draft for client B.
- **Pitch archives are often a mess.** Most agencies have an aspiration of a clean pitch archive and the reality of a folder structure with three competing conventions, stale decks tagged as current, and live decks never moved. The Co-Pilot will read what is in the folder; the team has to do the organisation work to make the answers useful.
- **Audience panel platforms** (GWI, YouGov, Statista, in-house panels) usually require export-then-read rather than direct query. The native connector layer for these is still 18 - 24 months out.

The practical move: in the pilot phase, only connect systems that have native, supported connectors plus the drive folders that hold exported syndicated reports, brand books, and the pitch archive. Defer the awkward direct platform integrations to Phase 2 once the team's Co-Pilot fluency is higher and the connector ecosystem has matured.

---

**Limitation 2: Hallucinations**

Frontier models are confident-by-default. They will produce a fluent, well-structured answer even when they should say "I don't know." This shows up in strategy work in five specific ways - and the consequences are higher here than in most other dept work because the agency's reputation rests on the credibility of what it asserts in front of a client CMO:

- **Fabricated research citations.** A Co-Pilot asked for "the Kantar finding about Gen Z brand loyalty in beverages" will sometimes give a specific study name, year, and statistic that look plausible but do not exist - or that misattribute a real statistic to the wrong source. The mitigation: every cited source in a strategic deliverable is verified by the human against the live source before the citation lands in a client deck. Treat every Co-Pilot citation as a hypothesis to verify, not a fact to use.
- **Misattributed strategic frameworks.** Byron Sharp's distinctive brand assets get attributed to Binet & Field; the 60/40 rule gets attributed to Mark Ritson; Cialdini's principles get garbled; jobs-to-be-done gets confused with the diffusion-of-innovations curve. The mitigation: any framework attribution in a strategic deliverable is verified against the original source. The senior strategists know these frameworks cold and will spot wrong attributions; the rollout's job is to make sure juniors do not let them through.
- **Invented competitor activity.** A Co-Pilot asked for "what has \[Competitor Brand] done in this category in the last 18 months" will sometimes invent campaigns, partnerships, or product launches that never happened. The mitigation: competitor activity claims are verified against the agency's own competitive tracker or against primary sources (the competitor's site, press releases, ad library), never used from training memory alone.
- **Hollowed-out audience insights.** When summarising qual transcripts, the Co-Pilot will smooth interesting tensions into generic platitudes ("consumers want both convenience and quality"). The mitigation: the planner reads the original verbatims, not just the Co-Pilot summary, on any project where the audience insight will shape the strategic recommendation. The Co-Pilot's summary is the index, not the finding.
- **Confident generic strategy.** Asked to draft a positioning for a client in a category the Co-Pilot has seen many times, it will produce a fluent, internally-coherent positioning that could be for any brand in that category. The mitigation: the planner is the author of the positioning, the proposition, and the point of view. The Co-Pilot's draft is a scaffold to react against, not a recommendation to submit.

The pattern: hallucinations cluster where the Co-Pilot has been asked to generate from memory rather than synthesise from a grounded source. Keep it grounded - and in Strategy, verify every citation, every framework attribution, every competitor claim, and every audience insight against the live source before it enters a client-facing deliverable.

---

**Limitation 3: The Human-in-the-Loop Ceiling**

In Phase 1, the Co-Pilot is review-then-send for everything. This is by design - the trust has not been earned yet, the team is still calibrating where the Co-Pilot is reliable, and the client-credibility bar requires it. The practical implications:

- Every email drafted to a client is reviewed and sent by the planner. The Co-Pilot does not have send authority.
- Every workshop recap, brief, or strategic deliverable is reviewed before save and before share.
- Every cited research source is verified by the human before it enters a client-facing deck.
- Every framework attribution is verified by the human before it enters a client-facing deck.
- Every strategic recommendation (positioning, proposition, audience definition, comms architecture) is authored by the human planner. The Co-Pilot at most helps with the structure or the scaffolding.

The strategy-specific addition: even when the Co-Pilot has expanded write access in Phase 2 (months from now), the strategic recommendation and the client-facing point of view always go through the same Strategy Director review the agency uses today. The Co-Pilot speeds up the production layer; the strategic-quality review does not move.

This ceiling is intentional. The autonomy graduation - where the Co-Pilot becomes the Sub Agent that acts on its own under bounded conditions - is what Phase 2 and Phase 3 are about. In Strategy & Planning, that graduation is slower than in most other depts because the deliverable IS judgement, and judgement is the last thing to be delegated. That is the right pace.

---

**Limitation 4: Platform Dependency**

You are renting capability from a third party (Anthropic, Microsoft, Google, OpenAI). Three risks come with that:

- **Model deprecation.** The model the Co-Pilot is built on today will be retired in 12 - 24 months and replaced with a newer one. Behaviour will shift slightly - prompts that worked perfectly may need re-tuning. Build in a quarterly review of "is anything broken or behaving differently?", and run it through the Strategy Operations lead and the Strategy Directors.
- **Pricing changes.** Enterprise platform pricing has been falling, but contract structure (per-seat vs per-message vs per-token) can shift on renewal. For agencies inside holding-company contracts, watch the parent-level renewal cycle; the AI add-on usually lives inside the parent's Microsoft enterprise agreement and follows its terms.
- **Vendor lock-in.** A Co-Pilot you have configured deeply on one platform (custom GPTs, custom connectors, custom Co-Pilot configurations, pitch-archive integrations) is not trivially portable to another. The mitigation is to use open standards (MCP for connectors) where possible and to keep custom configuration documented separately from the platform.

The strategic answer is not to avoid the dependency - all four platforms are owned by the most-funded enterprise vendors in the world and they are not going away. The answer is to keep eyes open, plan as you would for any other strategic vendor, and ensure the agency's research repository, pitch archive, and brand-book corpora are portable in principle in case of a platform switch.

---

**What This Means For You**

- **For the Managing Director / Head of Strategy**: limitations are not weaknesses, they are the boundaries of what you should trust the Co-Pilot to do in Phase 1. Operating inside those boundaries protects the agency's strategic-credibility reputation and client trust; pushing past them is what creates the embarrassing AI moment that loses a pitch or makes the rounds on industry LinkedIn.
- **For the Senior Strategists / Strategy Directors**: the hallucination risk on citations, framework attribution, and competitor claims is where most of the strategic-credibility damage happens. Every cited source verified. Every framework attribution checked. Every competitor claim grounded in a primary source. The Co-Pilot is a production tool; the strategic credibility stays with you.
- **For Planners**: review every Co-Pilot output before sending or saving. The trust is built one accurate output at a time. Three months from now you will know exactly where it is reliable and where it is not - and where the senior strategist or the research-services team needs to weigh in instead.
- **For Operations / IT / Studio Manager**: the platform-dependency risk is your watch. Quarterly review of platform changes, annual review of contract terms, audit-log retention documentation discipline, and a portability plan in case a platform switch becomes necessary. None of this is theoretical for an agency where client-confidential data and pitch IP flow through the system daily.

---

**Apply It**

Add the four limitations and their mitigations to your agency's AI use policy as a short appendix - and include the strategy-specific rules explicitly ("Co-Pilot does not author the strategic recommendation, the positioning, the proposition, or the point of view" and "every cited research source, every framework attribution, and every competitor claim is verified by the human planner before it lands in a client-facing deliverable"). Walk through them in the cohort-1 training so the first batch of planners arrives calibrated. A team that knows the limitations on day one trusts the Co-Pilot more, not less - and so does the Head of Strategy.
