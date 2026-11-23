# Freed: master document

Written November 13, 2026 in the same eleven sections as the other company documents. Facts come from one research session on November 13, 2026 (posting and company pages opened, funding, pricing, review, competitor and hiring sources read) and from the earlier qualified-lead record. Every point carries a claim identifier (for example fr-04) or a link, so it can be checked in [the supporting records](../company-research/freed/). Evidence labels used throughout: **observed** (read on a page), **claimed** (a company or third party statement), **inferred** (our reasoning from evidence), **unknown**.

Ranking rule for problems: size and impact on the company only. Difficulty and Rahul's experience never lower a problem or the build proposed for it.

Limits of this study, stated first: it is a first pass. Most sources were read as search excerpts, not full pages; Reddit, G2, X, YouTube and the application form were not opened; no independent reviewer has checked it; the study checker failed on a missing manifest; no gate pass exists (section 11).

## 1. Verdict and top three problems

Freed (getfreed.ai) sells an artificial intelligence note-taking assistant, called a scribe, to individual clinicians and small independent practices in the United States. It started in January 2023, says it has 26,000 or more paying clinicians, raised a 30 million dollar Series A led by Sequoia in March 2025, and one analyst estimates 33 million dollars of annual recurring revenue in August 2026 (fr-01 to fr-04). It is hiring a GTM Engineer to build and run the internal automations between HubSpot, Stripe, Customer.io, Intercom and n8n for its own sales, support, finance and marketing teams (posting-snapshot.md).

**Diagnosis judgment.** Freed already documents group workflows and migration from individual subscriptions. Withdraw the original first-build recommendation of a clinic graph as a diagnosed missing system. Missed pre-enrolment expansion is still a conditional question. The most directly role-grounded capability is reliable cross-system operation, whose actual failure and scale remain private.

**Largest conditional stakes, ranked by size and impact.** These are not three proven company failures. Their scores remain author judgments, with confidence shown separately.

1. **Free or bundled substitutes may reduce willingness to pay for standalone notes.** Size 5, impact 5; strategic hypothesis.
2. **Unrecognized multi-clinician practices may offer incremental expansion before group enrolment.** Size 4, impact 5; conditional problem.
3. **Tier and product mix may create expansion trade-offs that need matched contribution economics.** Size 4, impact 5; conditional problem.

**Most directly role-grounded diagnostic candidate.** Internal commercial workflows need reliable integration and accountable exception handling. This is a choice of what evidence to inspect, not a claim that it has the largest proven loss or permission to start a build.

**Immediate scope.** Secfix remains the active demonstration. Other companies remain research cases; applications and outreach stay deferred. Before choosing either an exception system or an expansion graph, identify a permitted recurring operator task and audit existing native automation. Keep Freed research only; missing study artifacts and incomplete source reads remain visible. Public data cannot validate internal leakage.

## 2. Company at a glance

| Item | What is known | Label and source |
| --- | --- | --- |
| What it is | Artificial intelligence scribe that listens to a visit and writes the note; also pre-visit summaries, patient letters, diagnosis and billing code suggestions, cited clinical answers, and a phone receptionist product (Front Desk, beta) | claimed, [homepage](https://www.getfreed.ai) |
| Who buys | Individual clinicians and small to mid-sized independent practices; "We're not made for massive healthcare systems"; groups buy through sales | claimed, fr-29, fr-26 |
| Founders | Erez Druk (chief executive) and Andrey Bannikov (chief technology officer), both ex-Facebook; Druk's earlier company UrbanLeap closed in 2022; his wife, a family physician, inspired the product | claimed, fr-01, [CNBC](https://www.cnbc.com/2025/03/05/freed-raises-30-million-led-by-sequoia-to-tackle-clinician-burnout.html) |
| Other named leaders | Valerie Zlotsky, chief marketing officer (company LinkedIn page); founder welcomed her to "a company-defining role" (date unread) | claimed, fr-28 |
| Funding | Seed 4 million (November 2023, one source), Series A 30 million (March 5, 2025) led by Sequoia with Scale Venture Partners, Daniel Gross, Gokul Rajaram, Ted Zagat; about 34 million in total | claimed, fr-02 |
| Scale | 17,000 clinicians (February 2025); 26,000 or more now; 1,300 plus clinics (homepage) or 1,700 plus (story page); 32.6 million visits transcribed in 2025 (company) | claimed, fr-03, fr-30 |
| Revenue | Not published by the company. Analyst estimates: 19 million (March 2025), 27 million (end 2025), 33 million (August 2026); growth 66 percent in 2025, 22 percent so far in 2026 | third party estimate, fr-04 |
| Pricing | Starter (40 notes a month), Core (unlimited), Premier (adds health record push, diagnosis and billing codes), Groups (custom). Starter 39, Core 79, Premier 119 dollars a month (Premier 104 when paid yearly) on the help centre; the pricing page and an aggregator show 59 monthly or 39 yearly for Starter and 79 monthly or 59 yearly for Core. Front Desk 149 dollars a month per 250 calls. Students and trainees get Core free | observed conflict, fr-05, fr-06, fr-23 |
| Trial | 7 days, no card, Premier features; after the trial new recordings stop but old notes stay | claimed, fr-07 |
| Billing paths | Direct through Stripe, or through Apple or Google at a higher flat price that Freed cannot change or cancel | claimed, fr-08 |
| Team size | About 50 (March 2025), 141 to 144 now | third party, fr-12 |
| Open roles (November 13, 2026) | GTM Engineer, Member of Technical Staff, ML Engineer, Group Account Manager, New Business Sales Manager | observed, fr-09 |
| Compliance | HIPAA (the United States health privacy law), SOC 2 Type II, recordings not stored | claimed, fr-35 |
| Conflicts to keep | Headquarters San Francisco against Santa Rosa; founded 2023 against 2022; clinic count; trial shown as unavailable on Capterra | observed, fr-30, fr-31 |

## 3. What they are trying to achieve

- **Be the main software a small clinic runs on, not only a note tool.** Scribe, evidence answers, coding, visit preparation, patient letters and the phone line are now one suite; an investor wrote that Freed is "well on its way to becoming the core system of engagement for its clinician base" (investor post, fr-29). Claimed.
- **Move from single seats to groups without losing the product-led engine.** Investors credit "individual clinicians paying $99" with no health record integration and no long sales cycle (fr-29). The company now has a Groups plan with single sign-on, centralised billing and a dedicated account manager, plus two sales roles (fr-10, fr-11, fr-26). Inferred.
- **Add revenue per clinician through higher tiers and new products.** Premier carries coding and record push; Front Desk is priced per call block (fr-05, fr-23). Inferred from the pricing structure.
- **Defend the entry tier against free tools.** The price path from 99 dollars (March 2025) to a 39 dollar headline and the Starter plan with a 40 note cap look like a response, but the company has not said so (fr-05, fr-06). Inferred.
- **Why hire a GTM Engineer now (inferred).** Subscriptions now come from three billing paths, trials feed several messaging tools, and group deals need clinic-level data. The posting itself says the engineer will "own operational reliability of critical workflows" across those systems (posting-snapshot.md).

## 4. Customers and buying situations

**Segments the sources name:** solo clinicians and nurse practitioners (mental health, family and internal medicine are the specialty pages), small practices of two to five providers (the Group Account Manager portfolio), multi-site community health centres (Camarena Health, 40 to 50 providers across 24 clinics, a company story), trainees (Core free), and clinics that want phone cover (Front Desk) (fr-11, fr-25, fr-23).

**How a purchase happens (observed and claimed):** a clinician starts a 7 day trial with no card, uses real visits, and subscribes in the app or on the website. Freed prefers the website because the app stores charge more and Freed cannot support those subscriptions (fr-07, fr-08). Groups talk to sales and get onboarding, single sign-on, a dedicated account manager and dashboards (fr-26). A footer form lets a clinician ask an employer to pay ("Stop paying for Freed yourself"; the form was not opened) (fr-27).

**Who decides (inferred, no direct evidence):** in a solo practice the clinician is user, buyer and payer. In a group the user is the clinician, the likely buyer is a practice owner or manager, and a medical director or office manager may influence; no source names the approver. Customer feelings and authority are not filled from imagination; see section 10.

**What customers say first hand (independent, small samples):**
- Praise: "I can complete my progress notes MUCH faster, allowing me to see 2-3 more clients every week" (Capterra, November 12, 2026); "best overall. Only downside is cost, especially as newer free versions are becoming available" (App Store, August 28, 2025) (fr-20).
- Complaints: "NOT A SINGLE NOTE TODAY WORKED" after an update (Google Play, April 23, 2026); "My templates are gone and my notes are inaccurate" (January 27, 2025); notes "very poorly structured" so that editing took ten minutes against five to write (App Store, April 2, 2024); "Freed AI is very simple, but being limited to SOAP feels restrictive" (study of clinician threads) (fr-19, fr-21).
- Ratings: Capterra 4.8 (12 reviews), App Store 4.8 (514 ratings), Google Play about 4.0 (about 55 reviews), G2 5.0 (13 reviews on an aggregator) (fr-18). Small, mixed-year samples.

**Customer journey and funnel actions that are visible:** possible discovery through search and company-claimed word of mouth; sampled answer-engine visibility is not an observed customer journey (fr-32); 7 day trial; subscribe on the website or in a store; upgrade between Starter, Core and Premier; group sale through sales; referral link in the footer (fr-27). Activation rates, conversion rates and retention are unknown.

**What keeps customers (sticky stack):** personalised templates and style learning, notes history, and health record push are the only switching frictions named; after cancellation notes and templates are kept, which lowers lock-in (fr-06). Inferred: low lock-in on the single seat.

## 5. Market and competitors

**Market in one line:** note taking by artificial intelligence was a breakout category in 2023 to 2025 and is now being repriced as a free or bundled feature (fr-13 to fr-15).

**Detailed comparison set (pages opened where possible):**

| Alternative | Offer and price | Who it serves | Proof or edge | Label and source |
| --- | --- | --- | --- | --- |
| Heidi Health | Free plan with unlimited transcription; Clinician plan 110 a month yearly or 150 monthly (third party) | Individual clinicians, now enterprise and outside the United States | Estimated 50 million dollars of annual recurring revenue by March 2026 and a 900 million valuation (analyst) | partial read, fr-16 |
| Twofold Health | Personal 49 dollars a month yearly, unlimited notes, signed business associate agreement on every plan, 7 days free | Solo and small practices, therapists | Writes "Top Freed AI Alternatives" pages | own page read, fr-17 |
| Doximity Scribe | Free to verified United States clinicians; notes copied into the record by hand | Any verified clinician in its network | Paid for by advertising; no record integration | snippet only, fr-13 |
| OpenEvidence Visits | Free, advertising funded; adds coding suggestions and an after-visit summary | Clinicians already using it for evidence search | Reaches a large share of physicians (third party) | snippet only, fr-14 |
| Record system tools (Epic, athenahealth, Oracle) | Included or on record system terms | Practices already on those records | Notes land inside the chart | snippet only, fr-14 |
| Doing nothing or typing | Clinician time; company says about 19 hours a week goes to paperwork | Everyone | No change of habit | company claim |

Wider list: 22 scribe alternatives and 10 phone-agent alternatives are in `vertical-research/competitors-long-list.yaml`; all but two were read from third party text only, and none is a confirmed company-stage peer.

**Frame readings (condensed):**
- *Strategy one pager:* sell more to the same independent clinician, and sell to groups, while the entry product is repriced (fr-05, fr-10).
- *Strengths, weaknesses, opportunities, threats:* strengths are growth, funding, answer-engine visibility and ratings; possible frictions are package fit, reported historical release failures and record-transfer fit for particular plans and systems; their current prevalence is unknown; opportunities are groups, coding revenue and the front desk; threats are free scribes and record-native tools (fr-04, fr-13, fr-18, fr-32).
- *Pricing and value metric:* charged per clinician per month with a note cap on the entry tier and an added per-call block for Front Desk; buyers compare it against free (fr-05, fr-23).
- *Growth loop:* a referral link exists; no evidence that a clinician's use brings in colleagues beyond word of mouth quoted by investors (fr-27, fr-29). Unknown.
- *Assumption map, weakest evidence:* that free tools cause churn (no cohort data); that group deals are a large share of revenue (one undated founder comment); that Front Desk has demand (one customer result).

**Beliefs the category takes for granted, and what would break them:** a good scribe is worth paying for (breaks if free tools are good enough); accuracy keeps customers (breaks if price and record fit decide); product-led growth reaches the whole independent segment (breaks if groups buy as groups) (findings.yaml). **Blind spots:** no source shows retention or switching; comparison pages are written by rivals or by Freed. **Product gaps:** six recorded with competing explanations in `vertical-research/product-gaps.yaml`; none is treated as open until checked against the current product.

**Record integration recheck.** The [owning integration page](https://www.getfreed.ai/ehr-push), opened November 13 during this review, lists Athena, Practice Fusion, Tebra, eClinicalWorks, Elation, SimplePractice, AdvancedMD, Kipu, OptiMantra and ModMed, with an “isn’t listed” route. These are offered browser push integrations, not proof of adoption or complete coverage. Historical complaints predating this feature cannot establish its current absence.

**Diagnosis source update.** The [group administrator guide](https://help.getfreed.ai/en/articles/14502569-getting-started-with-your-freed-group-plan-a-guide-for-administrators) documents group handling and individual-to-group transition. The prior missing-system assumption is withdrawn. Pre-enrolment discovery and incremental expansion remain unknown; these are different questions from administering a group.

## 6. The role and what the employer needs

**The role:** GTM Engineer, Engineering department, San Francisco, hybrid, full time, base 170K to 210K plus equity. It is explicitly internal: "internal customer-focused GTM Engineer" for Sales, Customer Success, Marketing, Support, onboarding, Finance and Analytics. The listed stack is HubSpot, Stripe, Customer.io, Intercom, n8n and "internal tools". Reliability is a named duty: alerts, error handling and logging for every automation. The engineer uses artificial intelligence coding agents and is responsible for understanding and testing what they write (posting-snapshot.md, observed).

**What the employer needs (inferred from the posting plus the company's moves):** one person who can connect the billing, messaging, support and customer systems reliably as the company adds Groups and Front Desk, and who can serve many internal customers. The same page that asks for HubSpot experience also lists a sales manager inheriting only three account executives, which suggests the sales organisation is young (fr-10).

**Application rules:** the posting gives no deadline, no contact rule, no hiring manager and no statement about work outside the United States. The application form returned no readable content on the review attempt; fields and restrictions remain unknown. Rahul sends anything; nothing is drafted.

**Rahul fit map (requirement, evidence, gap or unknown). Not applicant readiness:**

| Requirement | What exists | Status |
| --- | --- | --- |
| Experience with internal stakeholders and owning projects end to end | No employment or internship experience (Rahul's confirmed answer) | gap |
| HTTP, REST, JSON, authentication; learn an unfamiliar interface from its documentation | Basic coding, mostly artificial intelligence assisted (Rahul's confirmed answer); no inspected project yet | unknown |
| HubSpot or Salesforce, hands-on | A local customer-relationship tool (Twenty) is installed; no HubSpot use is recorded | gap |
| SQL and finding duplicate or inconsistent records | Not recorded | unknown |
| Comfort with artificial intelligence coding agents and judgment to test output | Daily use of Claude Code in this workspace; Rahul has not shown he can explain and change generated code (Secfix demonstration pending) | partial, unproven |
| n8n, Make, Zapier | Not recorded | unknown |
| Projects or working examples to walk through | Secfix demonstration (assistant written, Rahul review pending) | partial |
| Location: hybrid San Francisco, Bay Area preferred | Rahul is in India; sponsorship and any remote exception unknown | unknown (not a rejection) |
| Degree | Unknown | unknown |

## 7. Ranked problems and gaps

The prior list mixed business risks, requested work, customer reports and our own missing information. This diagnosis separates them. All original candidates and scores remain in the supporting `problem-diagnosis.yaml`; no evidence is deleted. Active ranks use size plus impact only, then higher impact and size. Confidence and difficulty never discount rank. A retained score describes the stakes **if the revised problem is material**, not demonstrated loss. No data here calibrates the exact numerical differences.

**Disposition:** 10 conditional problems or capability candidates remain ranked; 2 items move to research gaps or category context. They were removed because their premise was not a company problem, not because evidence confidence lowered their score.

| Rank | Problem or risk | Size | Impact | Diagnosis | Size reason | Impact reason |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Free or bundled substitutes may reduce willingness to pay for standalone notes | 5 | 5 | strategic hypothesis | Core paid scribe proposition | Could change growth if free substitutes reduce willingness to pay |
| 2 | Unrecognized multi-clinician practices may offer incremental expansion before group enrolment | 4 | 5 | conditional problem | Several group expansion workflows | Could change expansion-led growth if missed clinics are material |
| 3 | Tier and product mix may create expansion trade-offs that need matched contribution economics | 4 | 5 | conditional problem | Several plan and product revenue paths | Could change growth if mix reduces contribution per clinician |
| 4 | Direct and app-store subscription transitions may create reconciliation or support friction | 5 | 4 | conditional problem | Core trial-to-subscription path | Could move conversion or avoid reconciliation loss |
| 5 | Some historical notes were reported to miss or misstate clinically important information | 3 | 5 | reported customer friction | Clinical note quality for affected users | Could create severe trust harm if consequential errors occur |
| 6 | Some releases were followed by reported recording or template failures | 4 | 4 | reported customer friction | Recording and template workflows | Could improve reliability and retained usage |
| 7 | Record-transfer fit depends on plan, browser workflow and the buyer’s record system | 4 | 4 | documented offer boundary | Several record-transfer workflows | Could improve adoption and retained usage |
| 8 | The phone product must earn its contribution against relevant alternatives | 3 | 4 | strategic hypothesis | New phone product buyer segment | Could improve acquisition or product contribution |
| 9 | Internal commercial workflows need reliable integration and accountable exception handling | 3 | 3 | employer-requested capability | One internal operations layer | Could improve saved work and workflow reliability |
| 10 | Search visibility could be vulnerable where comparison-driven discovery materially feeds paid acquisition | 3 | 3 | strategic hypothesis | One visible acquisition route | Could improve qualified acquisition if material |

**What must be true for each candidate to matter.** These are diagnostic claims and tests, not accounts of incidents we observed. Each explanation links to its saved evidence or owning page; the supporting diagnosis preserves the exact claim references and retrieval limits.

### 1. Free or bundled substitutes may reduce willingness to pay for standalone notes

**What supports it:** Free alternatives and a few customer cost statements support a threat, not measured Freed churn. [Saved claim evidence](../company-research/freed/vertical-research/claims.yaml).

**Current workflow:** Freed offers multiple tiers and additional workflows; actual switching cohorts are private.

**Mechanism and consequence:** A buyer’s substitute must satisfy its workflow at comparable quality and total cost before it threatens retained contribution.

**Strongest alternative:** Paid workflow fit, service or features sustain retention despite free tools.

**Evidence that changes the decision:** Matched cancellation and retained cohorts with stated alternatives, plan and workflow; no churn claim from rival existence alone. If the rival explanation accounts for the case and no material repeat burden remains, withdraw the unmet-need claim.

### 2. Unrecognized multi-clinician practices may offer incremental expansion before group enrolment

**What supports it:** Groups and migration already exist; no source establishes missing clinic identity resolution. [Saved claim evidence](../company-research/freed/vertical-research/claims.yaml); [Setting up group account](https://help.getfreed.ai/en/articles/14502569-getting-started-with-your-freed-group-plan-a-guide-for-administrators).

**Current workflow:** Group administration and individual-to-group transition are documented; pre-enrolment discovery is unknown.

**Mechanism and consequence:** Only finding additional eligible practice opportunities and generating net incremental contribution justifies an account graph.

**Strongest alternative:** Current sales and group tools already find them, or group discounts reduce total contribution.

**Evidence that changes the decision:** Permitted audit of current practice identification, missed eligible clinics, offer uptake and contribution after discounts and sales effort; do not rebuild group administration. If the rival explanation accounts for the case and no material repeat burden remains, withdraw the unmet-need claim.

### 3. Tier and product mix may create expansion trade-offs that need matched contribution economics

**What supports it:** Different packages and billing terms exist; the prior falling-revenue calculation was invalid. [Saved claim evidence](../company-research/freed/vertical-research/claims.yaml).

**Current workflow:** Multiple tiers and Groups already exist; actual same-period mix and contribution are private.

**Mechanism and consequence:** Upgrade and attachment decisions should improve retained contribution, not only move users into a higher label.

**Strongest alternative:** Lower entry prices improve acquisition and profitable upgrades already follow.

**Evidence that changes the decision:** Same-period paid seats, revenue, refunds, cost-to-serve, upgrade and retention by eligible cohort; no deterioration claim from a headline-price comparison. If the rival explanation accounts for the case and no material repeat burden remains, withdraw the unmet-need claim.

### 4. Direct and app-store subscription transitions may create reconciliation or support friction

**What supports it:** Help excerpts describe billing differences; group migration automates a different transition. [Saved claim evidence](../company-research/freed/vertical-research/claims.yaml); [Setting up group account](https://help.getfreed.ai/en/articles/14502569-getting-started-with-your-freed-group-plan-a-guide-for-administrators).

**Current workflow:** Direct and store billing exist; actual mismatch, refund and support rates are unknown.

**Mechanism and consequence:** Reconcile entitlement and payment before triggering any lifecycle action; fix real exceptions rather than force channel migration.

**Strongest alternative:** Store convenience is worth its price and existing reconciliation already handles exceptions.

**Evidence that changes the decision:** Permitted exception examples, entitlement history, store and direct events and resolution time; compare existing billing reports first. If the rival explanation accounts for the case and no material repeat burden remains, withdraw the unmet-need claim.

### 5. Some historical notes were reported to miss or misstate clinically important information

**What supports it:** Sparse store reviews and secondary discussion describe errors; current rate is unknown. [Saved claim evidence](../company-research/freed/vertical-research/claims.yaml).

**Current workflow:** Current clinical quality review is private; no qualified clinical assessment was conducted here.

**Mechanism and consequence:** A reproducible consequential error needs product quality review and correction; acquisition scoring cannot fix it.

**Strongest alternative:** Historical issues are fixed or examples are unrepresentative.

**Evidence that changes the decision:** Qualified reviewers on permitted representative examples, version and severity; synthetic tests only prove workflow handling, never medical accuracy. If the rival explanation accounts for the case and no material repeat burden remains, withdraw the unmet-need claim.

### 6. Some releases were followed by reported recording or template failures

**What supports it:** Dated individual store reports exist, not an incident-rate series. [Saved claim evidence](../company-research/freed/vertical-research/claims.yaml).

**Current workflow:** Current monitoring, release and rollback processes are unknown.

**Mechanism and consequence:** Version-linked reproducible failures can trigger a product fix or rollback and restore service.

**Strongest alternative:** Device conditions, old versions or selected angry reviews explain the reports.

**Evidence that changes the decision:** Versioned support and incident data with denominator and reproduction; compare current triage before a new complaint monitor. If the rival explanation accounts for the case and no material repeat burden remains, withdraw the unmet-need claim.

### 7. Record-transfer fit depends on plan, browser workflow and the buyer’s record system

**What supports it:** Current push is offered; historical no-integration comments are stale for supported flows. [Saved claim evidence](../company-research/freed/vertical-research/claims.yaml); [Integration selection](https://www.getfreed.ai/ehr-push).

**Current workflow:** Push exists for named systems and Premier; current coverage of actual buyers is unknown.

**Mechanism and consequence:** A supported transfer can reduce handoff effort; an unsupported workflow requires a product or plan decision, not a false missing-feature claim.

**Strongest alternative:** Target practices use supported systems and transfer is already reliable.

**Evidence that changes the decision:** A permitted target-workflow reproduction with plan and record system plus actual affected buyer share; do not infer broad missing integration. If the rival explanation accounts for the case and no material repeat burden remains, withdraw the unmet-need claim.

### 8. The phone product must earn its contribution against relevant alternatives

**What supports it:** Front Desk offer and competing products exist; one story is not a conversion benchmark. [Saved claim evidence](../company-research/freed/vertical-research/claims.yaml).

**Current workflow:** Beta offer, price unit and named claimed outcome are public; actual adoption and costs are private.

**Mechanism and consequence:** A comparable call workload and safe service outcome determine economics; raw monthly competitor prices may use different units.

**Strongest alternative:** Freed’s workflow integration and service performance justify the offer.

**Evidence that changes the decision:** Matched call volume, included minutes, escalation, failed outcomes, cost and retention; no price disadvantage from unmatched packages. If the rival explanation accounts for the case and no material repeat burden remains, withdraw the unmet-need claim.

### 9. Internal commercial workflows need reliable integration and accountable exception handling

**What supports it:** The employer names HubSpot, Stripe, Customer.io, Intercom and reliability ownership. [Saved employer wording](../company-research/freed/posting-snapshot.md).

**Current workflow:** These systems already exist; architecture, current alerts and operating pain are private.

**Mechanism and consequence:** A reconciled exception with a responsible owner can reduce repeated support or finance work if the exception currently escapes handling.

**Strongest alternative:** Current alerts and integrations are sound; the hire supports scale or new products.

**Evidence that changes the decision:** A permitted real recurring workflow, exception and operator task with current native automation, resolution time and failure cost; no missing-reliability assertion. If the rival explanation accounts for the case and no material repeat burden remains, withdraw the unmet-need claim.

### 10. Search visibility could be vulnerable where comparison-driven discovery materially feeds paid acquisition

**What supports it:** A dated answer study and rival pages show visibility, not acquisition dependence. [Saved claim evidence](../company-research/freed/vertical-research/claims.yaml).

**Current workflow:** Current paid acquisition sources and buyer paths are unknown.

**Mechanism and consequence:** Only a measurable source-to-paid path makes a visibility change commercially material.

**Strongest alternative:** Referrals, sales and direct traffic dominate, or the sampled visibility is stable.

**Evidence that changes the decision:** Dated qualified acquisition and paid cohorts by source, then comparable query samples; do not optimize mention counts as revenue. If the rival explanation accounts for the case and no material repeat burden remains, withdraw the unmet-need claim.

## 8. Conditional build proposals and the evidence decision

No implementation starts from these proposals. A requested capability or a high-impact risk does not prove an unmet need. The top five active problems receive full-scope conditional designs where five exist; the three-candidate Mudita list is not padded. The most role-grounded diagnostic candidate may differ from the highest-impact scenario. That does not change the impact ranking or authorize a lower-ranked build. Existing tools and manual decisions are the baseline, not assumed obstacles.

**Concrete workflow to diagnose.** A subscription or group lifecycle event should reconcile payment, entitlement and operational state, then assign a genuine exception to a responsible support or finance owner. Current automatic group conversion is a baseline to preserve, not rebuild. Only exceptions outside that working path would justify additional integration.

**Counterexample to test.** Proposed synthetic counterexample: a clinician accepts a group invitation while a delayed direct-subscription event arrives. An exception design must preserve the group transition and avoid duplicate lifecycle messages. No evidence shows this incident occurred at Freed.

### Problem 1: Substitute-specific retention and product-response decision support

- **Proposed owner:** Proposed product and commercial owners.
- **Decision:** Choose a specific product, service or packaging response to an evidenced switching reason.
- **Full system and boundary:** Join dated alternatives to matched cancellation, retention and workflow-fit evidence, choose an eligible intervention, and compare incremental retained contribution with guardrails. A competitor timeline alone is not a retention solution.
- **Existing or manual alternative:** Current cancellation review and a manual workload comparison.
- **Inputs and access:** Private matched cohorts, stated reasons, actual competing workflow and contribution; public alternatives only as context.
- **Outcome and baseline:** Incremental retained contribution after intervention cost and quality guardrails. Baseline unknown.
- **Main failure:** Attributing simultaneous product and price changes to a rival launch without comparable cohorts.
- **Stop condition:** Free substitutes are not a material switching reason or no feasible intervention improves outcomes.

**Two challenges.** First: Paid workflow fit, service or features sustain retention despite free tools. Second: the existing or manual alternative may already suffice. No inspected company operating data resolves either objection; the design remains conditional until its discriminating test supports it.

**Three separate tests.** Commercial: inspect the burden and decision evidence named in section seven. Policy: compare the declared action with the existing or manual alternative against the stated net outcome, with appropriate intervention assignment and guardrails. Technical: freeze policy and test identity, uncertain state, failures, out-of-order events and recovery on clearly labelled permitted fixtures. Need does not prove policy value; historical association does not prove lift; synthetic execution proves neither. No test was executed in this diagnosis.

### Problem 2: Pre-enrolment practice opportunity audit and incremental expansion

- **Proposed owner:** Proposed group-sales owner with commercial systems support.
- **Decision:** Decide whether an eligible practice opportunity missing from current discovery merits an offer.
- **Full system and boundary:** Audit current practice identification first; only if material gaps exist, add reviewable evidence-based matching with a no-match state, correction and merge reversal, current-owner checks and an incrementality test. Reuse existing group invitation and subscription conversion.
- **Existing or manual alternative:** Existing group tools and a manual exact-identifier practice review.
- **Inputs and access:** Permitted current practice matching, individual subscriptions, sales ownership and labeled practice membership; a public provider registry alone is not ground truth.
- **Outcome and baseline:** Net incremental retained contribution after group discounts and sales effort, with false-merge and unwanted-contact limits. Baseline unknown.
- **Main failure:** Merging unrelated clinicians or rebuilding working administration rather than finding incremental opportunities.
- **Stop condition:** Existing matching and group handling cover the cases or discounts only redistribute existing revenue.

**Two challenges.** First: Current sales and group tools already find them, or group discounts reduce total contribution. Second: the existing or manual alternative may already suffice. No inspected company operating data resolves either objection; the design remains conditional until its discriminating test supports it.

**Three separate tests.** Commercial: inspect the burden and decision evidence named in section seven. Policy: compare the declared action with the existing or manual alternative against the stated net outcome, with appropriate intervention assignment and guardrails. Technical: freeze policy and test identity, uncertain state, failures, out-of-order events and recovery on clearly labelled permitted fixtures. Need does not prove policy value; historical association does not prove lift; synthetic execution proves neither. No test was executed in this diagnosis.

### Problem 3: Contribution-aware tier and product experiment workflow

- **Proposed owner:** Proposed product, finance and lifecycle owners.
- **Decision:** Offer an appropriate upgrade only to an eligible user whose contribution can improve.
- **Full system and boundary:** Join same-period entitlement, use, billing, refund and serving-cost evidence, define an eligible offer and randomized unit, record treatment and guardrails, and distinguish attachment from discount-driven cannibalization.
- **Existing or manual alternative:** Existing billing and product reports plus a manual eligible-cohort review.
- **Inputs and access:** Private matched plan, serving cost, refund, retention and consent data.
- **Outcome and baseline:** Incremental retained contribution, not upgrade labels or average revenue from mismatched populations. Baseline unknown.
- **Main failure:** Comparing capped Starter with former unlimited pricing or ignoring refunds and operating cost.
- **Stop condition:** Baseline contribution is unavailable, existing offers suffice or guardrails worsen.

**Two challenges.** First: Lower entry prices improve acquisition and profitable upgrades already follow. Second: the existing or manual alternative may already suffice. No inspected company operating data resolves either objection; the design remains conditional until its discriminating test supports it.

**Three separate tests.** Commercial: inspect the burden and decision evidence named in section seven. Policy: compare the declared action with the existing or manual alternative against the stated net outcome, with appropriate intervention assignment and guardrails. Technical: freeze policy and test identity, uncertain state, failures, out-of-order events and recovery on clearly labelled permitted fixtures. Need does not prove policy value; historical association does not prove lift; synthetic execution proves neither. No test was executed in this diagnosis.

### Problem 4: Entitlement and payment exception reconciliation

- **Proposed owner:** Proposed support and finance owners with commercial systems engineering.
- **Decision:** Resolve a genuine disagreement between payment, entitlement and lifecycle state.
- **Full system and boundary:** Consume authoritative direct and store events, preserve source precedence and event time, reconcile entitlements and exceptions, deliver approved support actions once, and recover from out-of-order events. Preserve documented group migration and do not send automatic sales messages from uncertain state.
- **Existing or manual alternative:** Existing billing reports, native integrations and manual support exception review.
- **Inputs and access:** Private direct, store, entitlement and group-transition records with authorized processing.
- **Outcome and baseline:** Fewer unresolved incorrect states and repeat support minutes at unchanged refund and access correctness. Baseline unknown.
- **Main failure:** A late individual event overrides a valid group entitlement or creates duplicate outreach.
- **Stop condition:** Current native systems already handle the cases or no repeat costly exception is found.

**Two challenges.** First: Store convenience is worth its price and existing reconciliation already handles exceptions. Second: the existing or manual alternative may already suffice. No inspected company operating data resolves either objection; the design remains conditional until its discriminating test supports it.

**Three separate tests.** Commercial: inspect the burden and decision evidence named in section seven. Policy: compare the declared action with the existing or manual alternative against the stated net outcome, with appropriate intervention assignment and guardrails. Technical: freeze policy and test identity, uncertain state, failures, out-of-order events and recovery on clearly labelled permitted fixtures. Need does not prove policy value; historical association does not prove lift; synthetic execution proves neither. No test was executed in this diagnosis.

### Problem 5: Qualified release-quality evidence and remediation system

- **Proposed owner:** Proposed clinical quality and product-release owners; no clinician role is assumed for Rahul.
- **Decision:** Route a qualified, reproducible note-quality defect to appropriate review and remediation.
- **Full system and boundary:** Use authorized examples, qualified severity labels, versioned regression sets, reviewer adjudication and release decisions; link support reports to defect resolution. Synthetic cases can test evidence handling only, not clinical accuracy.
- **Existing or manual alternative:** Current qualified manual quality review and release process.
- **Inputs and access:** Permitted representative examples, qualified reviewers and approved quality definitions; no patient data access is authorized.
- **Outcome and baseline:** Reviewer-defined defect and remediation measures with appropriate denominators; no claim of medical safety or commercial lift from software tests. Baseline unknown.
- **Main failure:** Treating an unqualified text comparison or selected review as a clinical benchmark.
- **Stop condition:** Qualified labels, data permission or operating owner are unavailable, or current review already suffices.

**Two challenges.** First: Historical issues are fixed or examples are unrepresentative. Second: the existing or manual alternative may already suffice. No inspected company operating data resolves either objection; the design remains conditional until its discriminating test supports it.

**Three separate tests.** Commercial: inspect the burden and decision evidence named in section seven. Policy: compare the declared action with the existing or manual alternative against the stated net outcome, with appropriate intervention assignment and guardrails. Technical: freeze policy and test identity, uncertain state, failures, out-of-order events and recovery on clearly labelled permitted fixtures. Need does not prove policy value; historical association does not prove lift; synthetic execution proves neither. No test was executed in this diagnosis.

### Problem 9: Operator-owned internal workflow exception handling

- **Proposed owner:** Proposed support or finance workflow owner with commercial systems engineering.
- **Decision:** Take responsibility for one real recurring exception instead of silently dropping or duplicating work.
- **Full system and boundary:** Map the real workflow’s authoritative records and native controls, then add only missing identity reconciliation, explicit failure state, retries, reason, owner and audited resolution. Measure adoption and removed repeat effort before expanding across the named stack.
- **Existing or manual alternative:** Current native automation, alerts and a manual exception queue.
- **Inputs and access:** One permitted recurring workflow and current operator evidence; actual internal architecture remains unknown.
- **Outcome and baseline:** Net saved operator time and fewer unresolved exceptions after maintenance and error costs. Baseline unknown.
- **Main failure:** Assuming every named tool is disconnected or treating a green integration run as a correctly resolved business exception.
- **Stop condition:** No recurring burden, native controls suffice or users do not adopt the workflow.

**Two challenges.** First: Current alerts and integrations are sound; the hire supports scale or new products. Second: the existing or manual alternative may already suffice. No inspected company operating data resolves either objection; the design remains conditional until its discriminating test supports it.

**Three separate tests.** Commercial: inspect the burden and decision evidence named in section seven. Policy: compare the declared action with the existing or manual alternative against the stated net outcome, with appropriate intervention assignment and guardrails. Technical: freeze policy and test identity, uncertain state, failures, out-of-order events and recovery on clearly labelled permitted fixtures. Need does not prove policy value; historical association does not prove lift; synthetic execution proves neither. No test was executed in this diagnosis.

**Rahul fit remains in section six.** Basic assisted coding and tool use are not proof of independent implementation, clinical expertise or commercial results. Difficulty does not shrink these designs; access and validation claims stay honest.

## 9. Content and channels

Sample read: the blog index (about nine titles), homepage, pricing page, Front Desk page, release note dates, and search summaries of the founder and company LinkedIn pages. Nothing was watched and no feed was read in full, so grades apply only to this sample.

- **Blog and customer stories (company):** specificity visible in the sampled titles; substance not assessed. Titles carry a number or a named practice ("97% zero edits", "1/3 the cost", "60% fewer after-hours calls", coding revenue "in 6 weeks"), aimed at specialty and group buyers. All are company published and baselines were not read (fr-25). Confidence low to medium.
- **Comparison pages (company and rivals):** mixed. Freed publishes "Freed vs Suki" and a list of receptionist products that ranks Freed first; rivals publish "Freed alternatives" pages (fr-33). All interested.
- **Founder LinkedIn and blog:** not assessed. About 7,200 followers, activity lines are hiring calls, a launch share and a personal essay; dates not read.
- **Press releases:** named backers and numbers visible in excerpts; full content quality not assessed.
- **Search and answer-engine presence:** a single [August 2026 study](https://naumanriaz.com/research/ambient-scribe-ai-visibility/) reports Freed mentioned in 81 of 114 complete answer texts (71 percent), while its domain was cited in 37 of 190 answers across five platforms. The two denominators describe different measures; the source was reopened during this review. This establishes sampled visibility, not paying acquisition or channel dependence (fr-32).
- **Referral and employer-pay forms:** exist in the footer; forms not opened (fr-27).
- **Not established:** traffic, leads, attribution, which channel produces paying clinicians. The company's own claims of results are different from independent evidence.

## 10. Open questions, reclassified candidates and next actions

**Unknown, with how to find out:**
- Posting date, applicant count, hiring manager, reporting line: not on the page; ask only if Rahul applies, through the owning source.
- Whether anyone outside the United States can be hired, sponsorship, remote exception, interview stages: not stated.
- What the application form asks and whether any contact is allowed: open the form (not done).
- Trial-to-paid, retention, plan mix, store share, group share of revenue, cancellation reasons: company data only.
- The Business Wire date of the Front Desk release and any release notes after August 19: check the owning pages again.
- Reddit, G2, X, YouTube and Trustpilot evidence: retry with a browser or sign-in.
- Which target buyers use the supported record systems and whether browser push fits their workflow: company usage and customer evidence are still needed.
- Rahul's degree and graduation year; whether he has used HubSpot, SQL or n8n.

**Moved out of the company-problem ranking.** These historical candidates remain fully recorded, with their original scores, in `problem-diagnosis.yaml`.

| Earlier rank | Reclassified item | Why it is not a diagnosed company problem |
| --- | --- | --- |
| 9 | Coding-assistant outcome evidence was only sampled from a vendor headline | A partial read cannot diagnose weak return evidence or establish premium-tier conversion loss. |
| 12 | Public counts and historical prices require matched dates and definitions | Outside inconsistencies do not establish an internal data failure. |

**Next action.** Before choosing either an exception system or an expansion graph, identify a permitted recurring operator task and audit existing native automation. Keep Freed research only; missing study artifacts and incomplete source reads remain visible. Public data cannot validate internal leakage.

Research completeness and implementation permission remain separate. No company is contacted, no account is created and no paid source is used.

## 11. Source map and research record

**Current problem diagnosis:** [problem-diagnosis.yaml](../company-research/freed/problem-diagnosis.yaml) contains all original candidates, reclassification reasons, two challenge rounds per candidate, public-source checks and conditional designs. This supersedes earlier problem selections only; original evidence and review history remain. Independent review of this diagnosis failed twice: several BetterContact market and customer citations point to the wrong supporting ledger. Earlier wording findings were fixed; the citation defect remains. The complete correction set is not review-passed, and no full study or board is certified.

**Where each kind of fact lives** (all under [company-research/freed](../company-research/freed/)):
- Role: `opportunity.yaml` (the earlier lead record), `posting-snapshot.md` and `raw/posting-2026-11-13.md` (exact text); company facts: `company.yaml`.
- Claims: 35 claims in `vertical-research/claims.yaml` (fr-01 to fr-35), each with source id, type, retrieval state and limit.
- Sources, with what was opened and what was not reached: `vertical-research/sources.yaml` (38 sources).
- Competitors: `vertical-research/competitors-long-list.yaml` (22 scribe and 10 phone-agent entries). Gaps: `vertical-research/product-gaps.yaml` (6). Beliefs, blind spots and the adversarial test: `vertical-research/findings.yaml`.
- Ranked problems and builds: `problems-and-builds.yaml`. Content: `content-analysis.yaml`. Raw page copies: `raw/`.

**Review status (kept out of the sections above on purpose):**
- First pass only, written by the assistant in one session. No independent reviewer has checked it. The study checker was attempted during this review and failed because `study/manifest.yaml` does not exist. The current contract also requires questions, stage evidence and independent review that were not produced. No gate pass or whole-study completion is claimed; the frame board was not built.
- Most pages were read as search excerpts; the opened pages are the posting, company board, homepage, pricing, Front Desk, blog index, release notes list, Sacra company page, the analyst note and Twofold pricing. Doximity's page was blocked.
- Revenue and growth figures are analyst estimates, not company statements. Some customer results are vendor published and their baselines were not read.
- Conflicts kept, not resolved: tier prices, clinic count, headquarters, founding year, trial status.
- Decision-changing gaps: company retention and plan data, the application form, India eligibility and buyer fit for the offered record push.
