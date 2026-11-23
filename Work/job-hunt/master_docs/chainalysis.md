# Chainalysis: master document

Written November 13, 2026 in the same eleven sections as the other company documents. Facts come from one research session on November 13, 2026 (posting, careers page and blog index opened in full; funding, security incident, review, rival and comparison sources read as search excerpts). Every point carries a claim identifier (ch- for company facts, hv- for market evidence, hf- for findings) or a link, so it can be checked in [the supporting records](../company-research/chainalysis/). Evidence labels: **observed** (read on a page), **claimed** (a company or third party statement), **inferred** (our reasoning from evidence), **unknown**.

Ranking rule for problems: size and impact on the company only. Difficulty and Rahul's experience never lower a problem or the build proposed for it (decision 237).

Limits of this study, stated first: it is a first pass. No independent reviewer has checked it; the study checker and the research gate were not run. The company's own security incident post was not opened (a guessed address returned nothing), so the incident is described from news reports, whose details differ. Reddit, X, LinkedIn, full Gartner reviews and procurement records were not opened; most competitor evidence is search excerpts and much of it is written by rivals (section 11).

## 1. Verdict and top three problems

Chainalysis (chainalysis.com) sells blockchain data and software: Reactor for tracing funds in investigations, and monitoring and screening products for exchanges, banks and other businesses that must check crypto transactions. Its customers include government agencies, financial institutions, cybersecurity and insurance companies. It was founded in 2014 in New York, raised a 170 million dollar Series F in May 2022 at an 8.6 billion dollar valuation (about 538 million in total), and has roughly 600 to 1,000 employees depending on the source (ch-01 to ch-06). It is hiring a Growth Go-to-Market Engineer, remote in the United States, paid 90K to 155K plus bonus, to build Clay-based research and outbound plays for its sales teams with source references and quality controls (posting-snapshot.md).

**Verdict: research case, needs clarification.** The duties match Rahul's target stack closely (Clay, artificial intelligence classification, account research, outbound plays, Salesforce) and the pay is inside the accepted band. Against that: remote only in the United States, India not listed; the posting asks for outbound or marketing programme experience and a record of working with sales, which Rahul lacks; and on October 30, 2026 the company disclosed a security incident that reports say exposed customer credentials, so priorities may be shifting. Location alone does not reject it (decision 207). Applications stay deferred (decision 221).

**Largest conditional stakes, ranked by size and impact.** These are conditional risks, not proven company failures.

1. **Customer trust after the October 2026 security incident.** Size 5, impact 5; observed event, inferred effect. Buyers are law enforcement and compliance teams; the company's first notice said no credentials were exposed and later notices and reports said a subset of passwords and live session tokens were (hv-01 to hv-03).
2. **A faster-funded rival and a cheaper rival may take deals from the highest-priced vendor.** Size 5, impact 5; claimed and inferred. TRM Labs doubled its valuation to 2 billion dollars in seven months; Elliptic is reported 30 to 40 percent cheaper at mid tier (hv-07, hv-08).
3. **Outbound and research automation must meet a trust standard unusually high for this buyer.** Size 4, impact 5; inferred. The posting asks for "quality controls and source references" and the incident makes accuracy and restraint matter more.

**Most role-grounded capability.** Source-referenced account research with a review gate. It is a choice of what to inspect, not a claim of proven loss.

**Immediate scope.** Secfix remains the active demonstration. Chainalysis stays a research case; public data cannot show pipeline, win rates or how sellers work today.

## 2. Company at a glance

| Item | What is known | Label and source |
| --- | --- | --- |
| What it is | Blockchain analytics: Reactor (investigations), transaction monitoring and address screening (compliance), data products | claimed, ch-01 |
| Who buys | Government and law enforcement, exchanges, banks, insurers, cybersecurity firms | claimed, ch-01 |
| Leadership | Jonathan Levin, co-founder, chief executive since December 2024 | company and press, ch-02 |
| Funding | Series F 170 million dollars (May 2022) at 8.6 billion, led by GIC; about 538 million total; no later round found | third party, ch-03 |
| Revenue | Not published; mid-20 percent growth said by the chief executive (December 2024); one estimate 87 million dollars | claimed and third party, ch-05, hv-05 |
| Customers | Over 1,000 in 70+ countries (careers page); over 1,500 (proof page); 1,450 in 100 countries with 250+ over 100,000 dollars (Fortune) | conflict, ch-04, hv-06 |
| Team | About 600 (stored record), 900 (2023), 994 (March 2026); about 150 cut in October 2023 | conflict, ch-06 |
| Satisfaction | Gartner Peer Insights 4.7 from 141 reviews, 92 percent would recommend; company says 97 percent from surveys | independent and claimed, ch-08, hv-10 |
| Pricing | Quoted by volume and modules; one comparison puts a mid-sized crypto business at 120K to 250K euros a year | third party, hv-08 |
| Security incident | Disclosed 2026-10-30, updated through November 10; attacker used "offensive agentic techniques"; names, emails, user IDs and role labels accessed; later reports say password hashes and live tokens for all customers; several products taken offline | claimed and reported, ch-07, hv-01 to hv-03 |
| Open role | Growth Go-to-Market Engineer (only one seen) | observed, posting |
### Second pass: security incident
Disclosed Oct 30, eight dated updates to Nov 10 (hv-14). First said no credential or session token access (hv-15); Nov 4 said names, usernames, password hashes and live tokens for all users exposed, found Monday Nov 2 (hv-16); some KYT accounts appear accessed. Reactor offline about 5 days, Data Solutions 8, KYT 2 to 3; all restored by Nov 10 (hv-18). No user count, hashing method, token type or entry point (hv-20). Label observed.


## 3. What they are trying to achieve

- **Stay the benchmark for investigations and compliance.** The proof page says "nine of the top ten crypto exchanges" use it and quotes a government agent that Reactor is "easy to use and more intuitive than the competitors" (hv-10). Claimed.
- **Grow beyond current mix.** The chief executive said growth is highest in Europe and Asia-Pacific and that the company plans more acquisitions (hv-05). Claimed.
- **Make artificial intelligence a way of working.** The posting says artificial intelligence fluency "is tied directly to how we measure performance" and that employees own output quality (hv-13). Observed.
- **Use research as the public face.** About three dated posts a week on sanctions, hack tracing and adoption by region, plus flagship reports (hv-11). Observed.
- **Why hire a Growth GTM Engineer now (inferred).** Sellers need account context and buying signals at scale, and rivals are growing; the posting wants repeatable plays that carry source references, which fits a company whose product is evidence.

## 4. Customers and buying situations

**Segments the sources name:** government and law enforcement, centralised exchanges, banks and payment firms, crypto businesses, insurers and cybersecurity firms (ch-01). Mid-sized crypto service providers appear in price comparisons (hv-08).

**How a purchase happens (observed and inferred):** buyers request a demo and a quote; pricing varies by investigation volume and modules and comes in annual or multi-year terms (Gartner page excerpt). Government purchases follow procurement cycles; the share of government revenue is unconfirmed (hv-12, weak source).

**Who decides (inferred, no direct evidence):** a compliance, investigations or risk leader champions; a chief compliance officer, general counsel or agency program office approves; analysts and investigators use the tools. No source names the approver. Customer feelings are not filled from imagination; see section 10.

**What customers say first hand (small samples):**
- Praise: a Gartner reviewer, April 24, 2026: "Best solution on the market. Great support from the vendor side." (hv-09). Independent but one of 141.
- Complaint: "When dealing with smart contacts and nfts, chainalysis is difficult to understand. Other tools such as etherscan is needed to suppliment" (Gartner, date not shown) (hv-09).
- Company-published: a government special agent says Reactor is more intuitive than competitors (hv-10). Interested.

**Funnel actions visible:** demo and contact form, training and certification, reports and webinars (careers and blog pages). Conversion, win rate and retention are unknown.

**What keeps customers (inferred):** attribution data depth, a court record for Reactor evidence (the blog reports it "Withstands Daubert Scrutiny Again on Appeal"), training and certification, and workflows built on the platform (hv-11). After the incident, security itself becomes part of the decision.

## 5. Market and competitors

**Market in one line:** blockchain intelligence is a three-way contest of Chainalysis, TRM Labs and Elliptic, with niche and data-layer entrants, all adding artificial intelligence (hv-07, hv-08, hv-15).

**Detailed comparison set (rival pages read as excerpts):**

| Alternative | Offer and price | Who it serves | Edge or limit | Label and source |
| --- | --- | --- | --- | --- |
| TRM Labs | Custom pricing; 2 billion dollar valuation (September 9, 2026); annual recurring revenue quadrupled in three years; 77+ chains and FedRAMP High per a data vendor | Government, exchanges, payments firms (Coinbase, PayPal, Stripe, Visa named) | Faster growth claim; real-time and API-first screening | company claim and rival, hv-07 |
| Elliptic | Priced 30 to 40 percent below Chainalysis at mid tier (one source); 50+ chains | Exchanges, banks, UK and European regulators | Cheaper, strong regulator ties; narrower long-tail coverage claimed | comparison, hv-08 |
| Crystal Intelligence | On-premise deployment, explainable scoring | Teams with data residency needs | Deployment control | rival, hv-15 |
| Allium and in-house builds | Raw standardised data across 150+ chains | Teams that want a data layer | Control, not a finished workflow | rival, hv-15 |
| CipherTrace (Mastercard) and others | AML and travel rule | Banks | Reduced standalone development (rival claim) | rival, hv-15 |

Wider list of 12 in `vertical-research/competitors-long-list.yaml`; all from excerpts or rival pages, none confirmed as a stage peer beyond the funding figures shown.

**Frame readings (condensed):**
- *Strategy one pager:* defend the investigations benchmark, grow compliance revenue, add artificial intelligence, rebuild trust after the incident.
- *Strengths, weaknesses, opportunities, threats:* strengths are data depth, court record, brand and ratings; weaknesses to test are price, coverage on smart contracts and long-tail chains, and incident fallout; opportunities are Europe, Asia-Pacific and regulation-driven demand; threats are TRM Labs, Elliptic and data-layer vendors (hv-07 to hv-09).
- *Pricing and value metric:* quoted by usage, modules and customer type; rivals also quote, so units are unclear (hv-08).
- *Growth loop:* research publications drive attention and enforcement outcomes; no customer-to-customer loop evidenced. Unknown.
- *Assumption map, weakest evidence:* that research content produces pipeline; that price premium is justified for mid-tier buyers; that the incident will not change buying.

**Beliefs the category takes for granted, and what would break them:** attribution depth equals trust (the incident shows vendor security also matters, hv-01); the biggest exchanges are already customers, so growth must come from elsewhere (hv-10); artificial intelligence is the next differentiator (every vendor says so). **Blind spots:** no public retention, private-sector churn, win rate or pipeline data (hf-05). **Product gaps:** three recorded with competing explanations in `vertical-research/product-gaps.yaml`; none treated as open until checked.
### Second pass: market evidence
**Second pass.** Buying is largely regulatory cover, so a breach may be survivable (hv-22, hv-24; claimed, weak). Many exchanges run two vendors, so switching cost is lower than the incumbent story (hv-24; claimed). A practitioner using all three says they sell the same thing and differ in feel and coverage (hv-23; claimed). No independent accuracy comparison exists; 0.01 percent false positives is the company own (hv-26). Everyone is blind on customer reaction to the incident (hv-21; unknown). Candidate unbuilt pain: proving what a customer did to meet screening duties during a vendor outage (hf-10; inferred). Gaps: TRM FedRAMP and Crystal on-premise edges weakened because Chainalysis lists both (hv-26); chain coverage counts conflict (hv-25-conflict); smart contract gap unverified, documentation not opened. Competitors added: Hoptrail, Elliptic product lines, free block explorers, Dune, running two vendors.

Full reads later the same day (hv-29 to hv-38): the product page for the transaction monitoring tool lists bulk alerts, case management, custom groups and behavioral alerts, so that gap is closed; chain coverage is a three-way conflict between rival claims; the Gartner count is 139 or 141 depending on the page; Crystal publishes no price; a 2024 Fortune piece says the Chainalysis court win leaned on other evidence (hf-12). Customer reaction to the incident was still not found.


## 6. The role and what the employer needs

**The role:** Growth Go-to-Market Engineer, Sales department, remote in the United States, full time, 90K to 155K plus bonus. Duties: find segments, buying situations and account triggers with Sales; develop outbound plays (audience, buyer problem, messaging, offer, seller action, success criteria); build and own Clay tables and research workflows; use artificial intelligence to classify accounts and prepare research and messaging; map buying committees; test plays with Sales and measure; "Establish quality controls and source references"; turn experiments into reusable templates; connect outbound with account based marketing, paid media and lifecycle marketing; work with revenue operations on Salesforce and governance (posting-snapshot.md, observed).

**What the employer needs (inferred):** someone who can turn Clay and artificial intelligence into trustworthy seller context, not a volume sender. The posting insists the role "is not a traditional demand generation or marketing operations role" and emphasises evidence over assumption.

**Application rules:** no deadline, contact rule, application questions or interview stages visible; sponsorship not stated. Rahul sends anything; nothing is drafted.

**Rahul fit map (requirement, evidence, gap or unknown). Not applicant readiness:**

| Requirement | What exists | Status |
| --- | --- | --- |
| B2B outbound, growth marketing, demand generation or account based programmes | No employment or internship experience (Rahul's confirmed answer) | gap |
| Hands on Clay or similar enrichment platforms | No Clay project recorded | unknown |
| Practical artificial intelligence use for research and classification | Daily Claude Code use here; Secfix demonstration scores evidence on synthetic data (assistant written, Rahul review pending) | partial, unproven |
| Track record working directly with Sales | None | gap |
| Identify buying signals and map buying committees | Not recorded | unknown |
| Distinguish verified evidence from assumptions | Evidence tiers and claim ledgers in this workspace are real practice | partial |
| Interfaces, webhooks, SQL (nice to have) | Basic coding, mostly assisted | gap |
| Remote in the United States | Rahul is in India; exception unknown | unknown (not a rejection) |
| Degree | Unknown | unknown |

## 7. Ranked problems and gaps

Active ranks use size plus impact only, then higher impact and size. Confidence and difficulty never discount rank. A score describes the stakes **if the problem is material**, not demonstrated loss. Full records in `problems-and-builds.yaml`.

| Rank | Problem or risk | Size | Impact | Evidence label | Size reason | Impact reason |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Customer trust after the October 2026 security incident | 5 | 5 | observed event, inferred effect | Every customer and prospect | Could change retention and new sales |
| 2 | A faster-funded rival and a cheaper rival may take deals | 5 | 5 | claimed and inferred | The whole competitive field | Could change growth path |
| 3 | Automation must meet an unusually high trust standard | 4 | 5 | inferred | The whole outbound motion | One wrong claim to a security buyer costs more than usual |
| 4 | Growth beyond the biggest exchanges and government buyers | 4 | 4 | inferred | Commercial segments | Could limit expansion |
| 5 | Premium pricing may price out mid-tier buyers | 4 | 4 | claimed by comparison sources | Mid-tier segment | Could lose deals to Elliptic or TRM |
| 6 | Research content may not become seller context | 4 | 4 | observed asset, unknown use | A large content output | Could lift pipeline per research post |
| 7 | Coverage gaps on smart contracts, NFTs, long-tail chains | 3 | 4 | claimed | Some use cases | Could lose specific deals |
| 8 | Government reliance and some private-sector attrition | 3 | 4 | weak aggregator, unknown | One revenue segment | Could concentrate risk |
| 9 | Headcount and customer counts differ by source | 3 | 3 | observed | One trust signal | Weakens proof |

### 1. Customer trust after the October 2026 security incident
**What supports it:** A notice dated October 30, 2026, updated three times by November 10; reports of credentials, hashes and live tokens exposed for all customers, with some products taken offline; the first notice said credentials were not exposed (hv-01 to hv-03). Details differ between outlets, and one write-up is from a security vendor (interested).
**Mechanism and consequence:** Buyers who run investigations and compliance for governments and banks may question a vendor whose own accounts were compromised; deals may slow or churn.
**Strongest alternative:** The company reports no access to investigation data, responded quickly, and customers value attribution depth over the incident.
**Evidence that changes the decision:** The company's own full notice, customer renewals after the incident, security questionnaires from new buyers.

### 2. A faster-funded rival and a cheaper rival may take deals
**What supports it:** TRM Labs raised at 2 billion dollars in September 2026, claims annual recurring revenue quadrupled in three years and lists major payments customers; Elliptic reported cheaper (hv-07, hv-08). Chainalysis has not raised since 2022 in the sources read.
**Mechanism and consequence:** Price-sensitive and growth buyers split purchases.
**Strongest alternative:** Chainalysis's attribution depth, court record and nine of the top ten exchanges hold the high end.
**Evidence that changes the decision:** Win and loss by rival, price against discount, share of renewals lost.

### 3. Automation must meet an unusually high trust standard
**What supports it:** The posting requires "quality controls and source references" and says employees own output quality; the incident involved attackers using agentic techniques (hv-13, hv-01).
**Mechanism and consequence:** Sales content that misstates a fact, or reaches an affected customer in the wrong way, damages trust faster than usual.
**Strongest alternative:** Human review already gates all outbound.
**Evidence that changes the decision:** The current review process and error rate.

### 4 to 9
Problems 4 to 9 are recorded in `problems-and-builds.yaml` with claim references. Problem 8 rests on a weak aggregator whose text is generated from language model answers (hv-12) and is kept only as an unknown.
### Second pass: adversarial test
**Rank 1.** **What supports it:** the company notice read in full: three positions in five days (hv-14 to hv-16), outages of 2 to 8 days (hv-18), some KYT accounts appear accessed (hv-16); press lists unanswered questions (hv-19, hv-20).
**Strongest alternative:** regulator recognition and dual vendors make switching hard; all products restored by Nov 10; no churn evidence (hv-22, hv-24).
**Adversarial test, two rounds:** survives narrowed. The problem is trust after staged disclosure and outages; churn untested as no customer reaction was found (hv-21). Scores stay 5 and 5 as conditional stakes. Label observed event, inferred effect, untested churn.

**Rank 2.** Adversarial test: survives narrowed to price and coverage pressure claimed by comparison sources. Gartner holds 141 ratings for Chainalysis against 2 for TRM Labs (hv-27); price gaps conflict (hv-25-conflict); no win and loss data. Label claimed, inferred.

**Rank 3.** Adversarial test: survives narrowed. The notice changed eight times in 11 days (hv-14), so a stale-message failure is observed as possible; seller volume unknown (hf-11).


## 8. Conditional build proposals and the evidence decision

No implementation starts from these proposals. A requested capability or a high-impact risk does not prove an unmet need. Existing tools and manual decisions are the baseline.

**Concrete workflow to diagnose.** A seller receives an account list, researches it, and sends outreach. Today this may be manual, Clay-assisted, or ad hoc. The first test is whether any claim in a seller's message can be traced to a source and whether affected or sensitive accounts are excluded.

### Problem 3: Source-referenced account research and outbound quality control

- **Proposed owner:** Proposed head of sales operations with security and compliance review.
- **Decision:** Whether a research summary or message is safe to send, needs human review, or must be suppressed.
- **Full system and boundary:** Clay tables that attach a citation to every claim, a classifier for claim type (fact, opinion, sensitive), a rules layer (suppress incident-affected accounts, no unverified statements, no named customers without approval), a review queue, and an audit log joined to outcomes.
- **Existing or manual alternative:** Seller judgement and manager review.
- **Inputs and access:** Level one: company accounts, sequences and outcomes (needs access). Level two: public pages, filings, press, sanctions lists. Level three: synthetic accounts and messages labelled synthetic.
- **What is hard:** Defining what counts as a safe claim; deciding what may be said to a customer affected by an incident; keeping citations fresh; measuring quality without hiding bad news.
- **Outcome and baseline:** Fewer unsupported claims sent, seller time saved, replies and meetings after review cost. Baseline unknown.
- **Main failure:** Fluent text with a citation that does not support it; rules so strict sellers bypass them.
- **Stop condition:** Outbound volume is low, or an existing review already meets the standard.
- **Learning needed:** Clay, evaluation of language model outputs, retrieval with citations, Salesforce basics (gaps, not reasons to reduce scope).

### Problem 2: Competitive displacement signal system

- **Decision:** Which accounts to approach because they may use or evaluate TRM Labs or Elliptic, or have a new compliance trigger.
- **Full system and boundary:** Combine public signals (job posts naming rival tools, licence announcements, sanctions events, hacks, regulator actions, funding) into an account score with the evidence shown to the seller.
- **Existing or manual alternative:** Intent data vendors and seller research.
- **Inputs and access:** Public proxies; real learning needs deal outcomes.
- **What is hard:** Inferring tool use from public text; low base rates; avoiding false claims about a customer's vendor.
- **Outcome and baseline:** Meetings per signalled account against a control; baseline unknown.
- **Main failure:** Stating a vendor a prospect never used.
- **Stop condition:** Signals do not beat the current list.

### Problem 6: Research-to-play engine

- **Decision:** Which published research event deserves a seller play and for whom.
- **Full system and boundary:** For each research post or report (sanction designation, hack tracing, regional adoption), map affected account segments and buying committees, draft an evidence-backed seller brief with citations to the post, and queue plays for approval.
- **Existing or manual alternative:** Marketing forwards reports to sellers.
- **Inputs and access:** Public blog and reports; account data for matching needs company access.
- **What is hard:** Linking an event to the right accounts without overclaiming; timing; legal sensitivity.
- **Outcome and baseline:** Replies and meetings on event-triggered plays against generic outreach; baseline unknown.
- **Main failure:** Briefs that attach an account to an event it has no link to.
- **Stop condition:** Sellers already do this.

### Problem 1: Trust recovery outreach guard and message sequencing

- **Decision:** What the company may say about the incident, to whom and when.
- **Full system and boundary:** Rules layer that only allows statements traceable to verified company updates, tracks which customers were notified, and blocks conflicting messages across sellers and marketing.
- **Existing or manual alternative:** Legal and communications review of each message.
- **Inputs and access:** The company's official updates and customer notification lists (company only); public notices for labelled fixtures.
- **What is hard:** Keeping messages consistent while facts change; handling a notice that was revised.
- **Outcome and baseline:** Message inconsistencies found, renewals protected; baseline unknown.
- **Main failure:** An outdated line sent after a correction.
- **Stop condition:** Communications already controls it centrally.

### Problem 8: Government buying-cycle tracker

- **Decision:** When and where to approach agencies.
- **Full system and boundary:** Public federal contract awards, notices and vendor pages to estimate buying cycles and renewal windows by agency, with entity matching and uncertainty.
- **Existing or manual alternative:** Public sector sales team knowledge.
- **Inputs and access:** Public records only; no private data.
- **What is hard:** Matching contract records to organisations and products; resellers and vehicles hide the buyer.
- **Outcome and baseline:** Outreach timed to windows against a control; baseline unknown.
- **Main failure:** A renewal window inferred from a reseller contract.
- **Stop condition:** The sales team already tracks these windows.

**Three separate tests (each build).** Commercial: inspect the burden with company data. Policy: compare the rule with the existing manual alternative against the stated outcome. Technical: freeze the rule and test failure and recovery on labelled fixtures. Need does not prove policy value; synthetic execution proves neither. No test was executed.

**Rahul fit remains in section six.** Basic assisted coding is not proof of independent implementation. Difficulty does not shrink these designs.

## 9. Content and channels

Sample read: blog index (about 21 dated titles from September 16 to November 10, 2026), careers page, proof page. Nothing was watched and no post was read in full, so grades apply only to this sample (`content-analysis.yaml`).

- **Blog and research:** strong for the sample. Roughly three dated posts a week tied to named events (sanctions, hack tracing, adoption reports, a court ruling on evidence); substance not read; confidence medium (hv-11).
- **Annual and flagship reports:** not assessed beyond titles.
- **Customer proof:** mixed. Satisfaction and exchange-share claims with one unnamed government quote; Gartner rating is independent (hv-09, hv-10).
- **Incident communication:** not assessed; the company notice was not opened.
- **Not established:** traffic, leads, pipeline from content, outbound reply rates, the number of sellers, current Clay use.
### Second pass: content
Read in full (hv-14). Strengths: dated timestamped updates, customer email text published, specific recovery steps. Weaknesses: first notice said no credential access and was reversed Nov 4; no user count, hashing method or entry point; the Nov 2 update was silent on a discovery made that day. One page, confidence medium.


## 10. Open questions, reclassified candidates and next actions

**Unknown, with how to find out:**
- Posting date, applicant count, hiring manager, application fields, contact rule: open the Ashby page and form.
- India eligibility and any remote exception: not stated; do not ask cold (decision 223).
- The company's own incident notice and later updates; whether the hiring plan changed: read the notice in full.
- Win and loss against TRM Labs and Elliptic, retention, private-sector churn: company only.
- Current outbound tools and review process: not found.
- Reddit, X, LinkedIn, full Gartner reviews: retry with a browser or sign-in.
- Rahul's degree, any Clay or outbound experience: his answers.

**Next action.** Rahul reads sections 1, 6 and 8. If Chainalysis stays interesting, read the company's incident notice in full and open the application form. Keep this research only; no company is contacted, no account is created and no paid source is used.
### Second pass: unknowns
Customer reaction, churn, what the company knew on Nov 2, whether Chain (Beta) returned: not found; company only.


## 11. Source map and research record

**Status:** first pass, November 13, 2026. No independent review, no checker run, no gate. Sources opened in full: posting, careers page, blog index. Everything else is a search excerpt.

**Where each kind of fact lives** (all under [company-research/chainalysis](../company-research/chainalysis/)):
- `company.yaml`, `opportunity.yaml`, `posting-snapshot.md`: entity facts, lead record, saved posting.
- `vertical-research/sources.yaml`: every source with retrieval state.
- `vertical-research/claims.yaml`: 13 market claims (hv-01 to hv-13).
- `vertical-research/findings.yaml`, `competitors-long-list.yaml`, `product-gaps.yaml`: reading of the market.
- `content-analysis.yaml`: channel grading.
- `problems-and-builds.yaml`: 9 ranked problems and 5 build outlines.

**Known conflicts kept:** customer counts; headcount (600, 900, 994); incident details (credentials exposed or not, "stole" against "exposed"); one aggregator page (government share) is generated from language model answers and is treated as weak.

### Second pass status
Second pass, November 13, 2026. Pages read in full: posting, careers, blog index, incident notice, Ars Technica, The Record, an empty Hacker News thread. Claims hv-01 to hv-28. Still no independent review, checker or gate.
