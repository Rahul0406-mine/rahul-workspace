**Overview**

By the time the agency is building the Media & Performance Brain, the Phase 1 Co-Pilot has been live across the buying floor for three months or more. Planners are pulling QA drafts inside Meta Ads Manager, buyers are sanity-checking Mediaocean flighting against the brief, and AdOps are letting Co-Pilot pre-flag IVT anomalies before the weekly review. What the Co-Pilot still cannot do is remember anything across plans, clients, or years. That is what Phase 2 changes.

This lesson is the by-phase view of what "building the Brain" actually looks like at this point in the rollout: what the build feels like, what the dept must commit to, and what changes the day the Brain goes live. For architecture detail, data inventory, RAG choices, and refresh cadences, see the Overview & Costs, Data Aggregation & Preparation, Static Data, Dynamic Data, RAG Architecture, and Brain Refresh & Maintenance lessons in the by-department view.

---

**What "Building the Brain" Looks Like At This Point In The Rollout**

The build is a 4 to 6 month effort. Calendar time, not engineering time. Most of the calendar is spent on data, contracts, and governance.

- **Months 1 to 2: scoping and contracts.** The Head of Media signs off. The Head of Analytics is named as dept-side owner. The top 10 client MSAs and the agency trading agreement get audited for AI-ingestion language. Three pilot clients are picked. The scope of which channels, platforms, and rate tiers go in is locked. Nothing technical has happened yet and nothing should have.
- **Months 2 to 4: data preparation.** Connectors for Meta, Google Ads, TikTok, LinkedIn Campaign Manager, DV360, The Trade Desk, AppsFlyer, GA4, Mediaocean Prisma, and finance get pulled. Channel taxonomy gets normalised across years. Vendor rebate and commission disclosures get modelled into the metadata. This is where 60 to 75 percent of the budget goes.
- **Months 3 to 5: RAG build and access controls.** The vector database goes up. Chunking gets decided (semantic for QBR transcripts and plan rationales, grain-aware aggregation for campaign-day rows). Hybrid retrieval handles exact-match queries like "find me everything on IO 7842." Per-client and per-rate-confidentiality tags are wired into the retriever so a buyer on Coca-Cola never retrieves a Pepsi spend curve.
- **Months 4 to 6: pilot, calibration, then dept-wide.** Three pilot clients run for six to eight weeks. The Brain gets asked 15 to 20 questions where senior planners already know the answer; the gap list becomes the second-cut backlog. After calibration, the Brain opens to the rest of the dept.

---

**What The Dept Must Commit To During The Build**

The Brain build is not something the analytics team does on the side. It needs commitments from the rest of the dept.

- **Naming convention discipline gets enforced.** Campaign naming on Meta, Google, TikTok, LinkedIn, DV360, and the plan system has to follow the convention. Prisma client codes have to match the agency CRM. The Co-Pilot phase started this habit; Brain phase makes it non-negotiable. A campaign named "FY25-Test-CTV-v2-FINAL" is invisible to the Brain unless the convention is applied.
- **Meeting capture turns on for the dept.** Otter, Granola, or Read on every client QBR, weekly optimisation review, plan presentation, and vendor pitch. Client consent gets added to the MSA where required. Investment-lead-only meetings route to a scoped folder.
- **Post-buy reconciliation gets templated.** Every closed campaign goes through the same template: plan versus actual on spend, impressions, audience delivery, viewability, IVT, brand-safety, and KPI commitment. Make-good positions captured per vendor.
- **Vendor pitch capture starts.** CTV partners, retail media networks, MMP vendors, DSP partnership conversations all get logged. Pitch deck plus transcript plus what was promised versus what was delivered. This is the corpus the vendor scorecard workflow runs on.
- **Two named owners.** The Head of Analytics owns the build. The Head of Media or Chief Investment Officer owns the access policy and the contract scope.
- **Buyer and planner time on calibration.** Senior planners spend two to four hours each in the calibration window asking the Brain the questions they know the answers to. Skipping this ships an uncalibrated Brain to the floor.

---

**What Changes The Day The Brain Goes Live**

Going live is quiet from the outside. Inside the dept, several things shift at once.

- **Plan-build kickoff changes.** Senior planners stop starting from a blank page. They start by asking the Brain to pull every comparable plan from the last 24 months and the saturation reads from those plans. The Plan-Build Sub Agent is the daily delivery vehicle (see the Example Media & Performance Brain Workflows lesson in the by-department view).
- **The weekly optimisation review has a different agenda.** The Optimisation Lever Recommendation Sub Agent shows up with a ranked recommendation set per at-risk campaign, grounded in what has worked on comparable campaigns. Buyers spend less time recalling past attempts and more time on the actual call.
- **QBR prep stops eating the week before.** The QBR Preparation Sub Agent assembles the 12 to 20 page draft from plan, flighting, platform performance, MMP and MMM reads, brand-lift, and prior QBR feedback. The eight to fourteen hours per QBR compresses to two to three hours of editorial.
- **The at-risk view becomes proactive.** The At-Risk Surfacing Sub Agent flags pacing problems Tuesday morning with cross-signal context (pacing plus IVT spike plus a client Slack message overnight). The Head of Media gets a ranked risk list each morning.
- **Vendor rebuy conversations get evidence-led.** Before the next CTV rebuy, the Vendor Scorecard Sub Agent produces the historical delivery profile across all clients who used the partner. The investment lead walks into the negotiation with a defensible position.
- **Tribal knowledge stops walking out the door.** When a senior buyer leaves, the four-year playbook they built no longer leaves with them. Analyst attrition stops eroding the dept's pattern memory. This is the most strategic shift and it shows up across the year after go-live, not on day one.

The buyer's judgement, the planner's read of a brief, the investment lead's negotiation instinct stay human. What changes is the recall, synthesis, and pattern-surfacing steps.

---

**What Does Not Change**

The Brain is not autonomous. Every output goes through human review before it touches a client deck, a plan, an optimisation decision, or a vendor conversation. The Co-Pilot stays in the daily workflow tools. The Brain sits above the dept and answers cross-cutting questions. Sub Agents that read from the Brain stay HITL-heavy through Phase 2.

The compliance posture does not change either. ASA standards on UK paid media, FTC endorsement guides on influencer disclosure, GDPR and UK GDPR on customer-match audiences, CCPA on US targeting data, brand-safety frameworks, EU AI Act on automated decisioning, COPPA on kids-targeted inventory, and the agency's competing-brand conflict policy all still apply. The Brain makes compliance easier to audit because every retrieval is logged and every chunk carries access tags, but it does not absolve any of it.

---

**What This Means For You**

- **For the Head of Media / Chief Investment Officer**: strategic infrastructure at the dept level. The visible deliverable is a working Brain; the durable deliverable is institutional pattern memory that survives buyer attrition. Your sign-off is on access policy, client scope, and rate-confidentiality model.
- **For the Head of Analytics / Media-Ops Lead**: you own the build. Vendor rebate confidentiality, customer-match PII handling, and competitive-advertiser walls are the highest-risk design surfaces. Get the access tags right at retrieval before anything else.
- **For Senior Planners, Buyers, and Investment Leads**: your calibration time during the pilot is what makes the Brain trustworthy on day one. The Brain's quality on dept-wide rollout is set by your calibration work.
- **For Senior Producers, AdOps Leads, and Studio Managers**: campaign naming discipline and post-buy template discipline are the daily habits that make the Brain functional. Frame.io and Adobe Creative Suite asset IDs need to carry creative-spine metadata so the Brain joins variant performance back to the asset.
- **For Junior Buyers and Analysts**: the Co-Pilot now answers more historical questions correctly because it can query the Brain. You still only see what your role grants you in the underlying systems.
- **For Finance / CFO**: Year 1 cost lands in the $70K to $140K band for a 25 to 60 person dept; Year 2 drops to the maintenance line. ROI shows up in faster optimisation cycles and fewer missed make-goods.

---

**Apply It**

Set the build kick-off the week the Phase 1 Co-Pilot crosses three months of adoption at 70 percent weekly active. In the kickoff, lock four things: the named Head of Analytics owner, the three pilot clients with AI-permissive MSAs, the access policy for rate confidentiality and competing-brand walls, and the calendar for the four-to-six-month build. Read the Overview & Costs lesson in the by-department view alongside this one so leadership and the analytics lead are on the same page about what the project actually involves.
