# Blackwall: master document

Written November 13, 2026 in the same eleven sections as the other company documents. Facts come from one research session on November 13, 2026 (posting, careers board, homepage, Series C post, TechCrunch story and two trade interviews opened in full; investor posts, rival pages, event pages and review pages read as search excerpts). Every point carries a claim identifier (bw- for company facts, bv- for market evidence, nf- for findings) or a link, so it can be checked in [the supporting records](../company-research/blackwall/). Evidence labels: **observed** (read on a page), **claimed** (a company or third party statement), **inferred** (our reasoning from evidence), **unknown**.

Ranking rule for problems: size and impact on the company only. Difficulty and Rahul's experience never lower a problem or the build proposed for it (decision 237).

Limits of this study, stated first: it is a first pass. No independent reviewer has checked it; the study checker and the research gate were not run. Searches found no Reddit or forum threads about Blackwall or its former name BotGuard, no first hand customer reviews, and no named partner. G2, Gartner, Trustpilot and Slashdot pages were not read, the company blog index was not found, and the application form was not opened (section 11).

## 1. Verdict and top three problems

Blackwall (blackwall.com, formerly BotGuard) sells GateKeeper, a traffic filter that sits inside the systems of web hosting, cloud and managed service providers. It blocks malicious bots and attacks before they reach servers, and the provider rebrands it, prices it and shares revenue with Blackwall. It started in 2019 in Tallinn, raised a 100 million dollar Series C at a 2.2 billion dollar valuation on October 20, 2026, and says it protects 2.3 million websites through more than 100 partners (bw-01 to bw-04). It is hiring a GTM Engineer to build its outbound growth engine: who to contact, when, with what message, and how to learn from results (posting-snapshot.md).

**Verdict: research case, needs clarification.** The title matches and the company is strong, but the board says Remote - Europe, so a role from India is probably not open without an exception; pay is not stated; and the posting asks for an experienced person with production artificial intelligence work, data science and deep HubSpot knowledge. Rahul reports basic, mostly assisted coding and no employment, so the technical bar is a clear gap. Location alone does not reject it (decision 207). Applications stay deferred (decision 221).

**Largest conditional stakes, ranked by size and impact.** These are conditional risks, not proven company failures.

1. **Cloudflare and bundling routes may pull hosts away from a channel product.** Size 5, impact 5; inferred. GoDaddy chose Cloudflare's crawler control, and a small host bundles Cloudflare on every plan (bv-16, bv-20).
2. **How many partners actively sell protection, and how many protected sites pay, is not public.** Size 5, impact 5; unknown. The 2.3 million and 100 plus figures are unchanged from March 2025 (bv-22).
3. **The agent traffic thesis has no buyer evidence yet.** Size 4, impact 5; inferred. The chief executive and investors argue it; no host is shown paying for it (bv-09, bv-17).

**Immediate scope.** Secfix remains the active demonstration. Blackwall stays a research case. Public data cannot show partner activation, revenue or churn.

## 2. Company at a glance

| Item | What is known | Label and source |
| --- | --- | --- |
| What it is | Web traffic security for hosting providers: bot mitigation, layer seven denial of service protection, web application firewall, load balancing, server side encryption, artificial intelligence agent traffic handling | claimed, bw-03, bv-05 |
| How it sells | Channel: hosts, cloud and managed service providers white label it, set prices, share revenue; free monitoring, paid protection | claimed, bv-05 |
| Founders and leaders | Nikita Rozenberg (chief executive), Denis Prochko (chief technology officer), Roi Carthy (executive chairman) | claimed, bw-01 |
| Funding | Series C 100 million dollars at 2.2 billion dollars (AVP lead, Dawn Capital, MMC Ventures, Tera Ventures), 2026-10-20; Series B 45 million euros (Dawn Capital) in 2025; seed 2021 (Tera Ventures) | claimed, outlets repeat one release, bw-02, bv-25 |
| Reach | 2.3 million sites, 100+ partners, billions of requests a day; same figures in 2025 and 2026 | claimed, possibly stale, bw-04, bv-22 |
| Team | About 65 (2025), 51 to 100, 59 | conflict, bw-05 |
| Pricing | Not published; older marketplace listing priced by server instance hours | observed absence, bv-11, bv-12 |
| Open roles | GTM Engineer, Group Financial Controller, Software Engineer, Web Designer (Europe remote), Pre-Sales Solutions Architect (Latin America) | observed, bw-06 |
| Channel visibility | Diamond partner at CloudFest Americas 2026 and CloudFest Global 2027; distributors and marketplace listings | observed, bv-14, bv-15 |
| Reviews | No first hand customer reviews found; one review site rates it 3.4 of 5 with an unstated method | third party, weak, bv-11 |

## 3. What they are trying to achieve

- **Build a global traffic management ecosystem around hosting providers.** Company post: "connecting providers, infrastructure and technology" so providers control how traffic is "managed, secured and monetized" (bv-04). Claimed.
- **Expand to 12 regions** across North America, Europe, Asia-Pacific and the Middle East, with new traffic security products (bv-04). Claimed.
- **Own the relationship with the host, not the website owner.** The chief executive says the edge over Cloudflare, Akamai and Imperva is that hosts keep their customers (bv-09). Claimed.
- **Grow into agent access and payment control** as agents transact on websites (bv-09). Claimed; no buyer proof.
- **Why hire a GTM Engineer now (inferred).** Money for 12 regions and a short sales and pre-sales bench suggest outbound to hosts is being built from scratch; the posting calls it a system that decides who to contact and when, not a sales support job (bv-03, bv-13).

## 4. Customers and buying situations

**Segments the sources name:** web hosting providers, managed service providers, cloud providers and e-commerce platforms that host thousands to hundreds of thousands of sites each (bv-08). The end users are small and mid-sized businesses, who never buy from Blackwall directly.

**How a purchase happens (claimed and inferred):** a host runs free monitoring, sees bot load, then pays to block and bundles protection under its own brand with its own price; the sales head says a non-technical person can use the dashboard (bv-26). Distributors and event sponsorship bring hosts in (bv-14, bv-15). Contract terms, partner onboarding time and revenue share rates are not public.

**Who decides (inferred):** a host's product or infrastructure lead likely evaluates; the owner of a small host may decide alone; no source names an approver. Not filled from imagination.

**What customers say first hand:** nothing found. Searches returned no Reddit or forum threads, no reviews from a host and no named partner (bv-22). The only customer voice is an investor claim that the product "went viral" with "thousands of discussions on Reddit" (bv-07), which could not be checked.

**Funnel actions visible:** free monitoring, partner login, become a partner and book a demonstration (observed). Activation, conversion and churn are unknown.

**What keeps customers (inferred):** the product sits inside the host's infrastructure and is wired into provisioning and branding; moving away means re-integrating and re-explaining protection to the host's own customers. Not evidenced.

## 5. Market and competitors

**Market in one line:** bot and agent traffic is now a cost and a security line for hosts, and four routes compete for it: edge networks (Cloudflare, Akamai), channel products for hosts (Blackwall, Imunify360, BitNinja), enterprise bot vendors (DataDome, HUMAN) and doing it in house or doing nothing (nf-01).

**Detailed comparison set (rival pages read as excerpts):**

| Alternative | Offer and price | Who it serves | Edge or limit | Label and source |
| --- | --- | --- | --- | --- |
| Cloudflare (AI Crawl Control, pay per crawl) | Allow, charge or block each crawler; blocks by default since July 2025 | Any site, through hosts such as GoDaddy | Reach and brand; the customer holds a Cloudflare relationship | excerpt, bv-16 |
| Imunify360 | From 12 dollars a month per server; partner program; bot management in its WordPress plugin | Hosting providers | Same buyer; flat server price; malware cleanup | excerpt, bv-18 |
| BitNinja | Reseller program, up to 60 percent off bulk, free and 6 dollar tiers | Shared and virtual server hosts | Cheap for small hosts | excerpt, bv-19 |
| Akamai, Imperva | Enterprise edge and application protection | Large enterprises | Different segment | excerpt, bs-23 |
| Open source (CrowdSec, Tempesta FW) | Free firewall and threat lists | Technical operators | Free; needs skills | excerpt |
| In house, rate limits, doing nothing, bundling Cloudflare | IONOS rate limits crawlers; Kinsta absorbs cost; a small host bundles Cloudflare at 29 dollars | Hosts | Zero new vendor | partial, bv-17, bv-20 |

Wider list of 20 in `vertical-research/competitors-long-list.yaml`; from excerpts and rival pages; none confirmed as a stage peer.

**Frame readings (condensed):**
- *Strategy one pager:* be the traffic layer that hosts own and resell, and extend it to agent access, using events and distributors to reach hosts.
- *Strengths, weaknesses, opportunities, threats:* strengths are funding, a clear host-first model and trade event presence; weaknesses to test are thin public proof and unknown activation; opportunities are agent access control and hosts squeezed by bot load; threats are Cloudflare partnerships and cheap host bundles (bv-16, bv-20).
- *Pricing and value metric:* hosts set the end price; Blackwall's own rate is not public; Imunify360 charges per server, BitNinja per server tier; units differ (bv-18, bv-19).
- *Growth loop:* each host protects many sites and can market protection to its own customers; whether protected sites bring in new hosts is not evidenced. Unknown.
- *Assumption map, weakest evidence:* that hosts want to resell security; that agent traffic management will earn money; that detection beats rivals (no benchmark).

**Beliefs the category takes for granted, and what would break them:** bots cost hosts money (strong; every source agrees, bv-06, bv-17); hosts will pay to manage agents (breaks if hosts treat it as a cost line, as Kinsta does, bv-17); the host keeps the relationship (breaks if hosts hand customers to Cloudflare, as GoDaddy did, bv-16). **Blind spots:** partner activation, paid share, detection quality, false blocks (nf-04, nf-05). **Product gaps:** five recorded with competing explanations in `vertical-research/product-gaps.yaml`; none treated as confirmed because no public documentation exists to check.

## 6. The role and what the employer needs

**The role:** GTM Engineer, Sales department, Remote - Europe, fully remote; pay not stated. Duties: dynamic ideal customer profiles and segmentation; propensity models with Python and SQL surfaced in HubSpot; research and enrichment with large language models, agents and Clay; personalised messaging by segment and trigger; multichannel sequences across email, LinkedIn and event invitations; HubSpot automation and data; reporting in HubSpot and Jira; documented repeatable systems (posting-snapshot.md, observed).

**What the employer needs (inferred):** one technical person who treats outbound as a measured system, not campaigns, for a company about to enter 12 regions with few sellers. Web hosting experience is explicitly not required.

**Application rules:** the form loaded by script and was not opened; no deadline, contact rule, interview stages or sponsorship statement on the page. Rahul sends anything; nothing is drafted.

**Rahul fit map (requirement, evidence, gap or unknown). Not applicant readiness:**

| Requirement | What exists | Status |
| --- | --- | --- |
| Production ready artificial intelligence workflows with evaluation and guardrails | Secfix demonstration (assistant written, Rahul review pending) | partial, unproven |
| Data science, propensity scoring, model validation | Not recorded | gap |
| Python and SQL, independently on complex data | Basic, mostly assisted coding (confirmed) | gap |
| Deep HubSpot | Not recorded | unknown |
| Clay or comparable tools | Not recorded | unknown |
| Experienced | No employment or internship | gap |
| Europe remote | Rahul is in India; exception unknown | unknown (not a rejection) |
| Degree | Unknown | unknown |

## 7. Ranked problems and gaps

Active ranks use size plus impact only, then higher impact and size. Confidence and difficulty never discount rank. A score describes the stakes **if the problem is material**, not demonstrated loss. Full records in `problems-and-builds.yaml`.

| Rank | Problem or risk | Size | Impact | Evidence label | Size reason | Impact reason |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Cloudflare and bundling routes may pull hosts away from a channel product | 5 | 5 | inferred | The whole host market Blackwall sells into | Could cap growth or survival if hosts take the other route |
| 2 | Partner activation and paid conversion are unknown | 5 | 5 | unknown | Every partner and every protected site | Revenue only arrives when partners sell |
| 3 | The agent traffic thesis has no buyer evidence yet | 4 | 5 | inferred | The announced new product line | Decides the growth story behind the valuation |
| 4 | A new global outbound motion needs target lists, signals and a measured loop | 4 | 5 | inferred from posting and funding | Partner acquisition in 12 regions | Sets how fast new hosts arrive |
| 5 | Public proof is thin: no named partners, benchmark, price or first hand reviews | 4 | 4 | observed | Every host evaluation | Could slow or lose deals against known brands |
| 6 | Hosts disagree on whose problem bots are | 3 | 4 | observed | The hosts that treat bots as a cost line | Limits resale willingness |
| 7 | Mistakes that block legitimate customers or agents land on the host's support desk | 3 | 4 | inferred | Hosts using blocking | Could cause cancellations |
| 8 | Hosting is margin pressured and consolidating | 3 | 4 | inferred, weak | The buyer pool shape | Could shrink or concentrate buyers |
| 9 | Selling in 12 regions needs local language and presence | 2 | 3 | inferred | New regions | Slows early traction |

### 1. Cloudflare and bundling routes may pull hosts away from a channel product
**What supports it:** GoDaddy integrated Cloudflare's crawler control (April 2026); a small host bundles Cloudflare on every plan; Imunify360 and BitNinja chase the same host (bv-16, bv-20, bv-18, bv-19). This describes a competitive threat, not a measured Blackwall loss.
**Mechanism and consequence:** A host that picks the other route never becomes a partner, and a partner that bundles Cloudflare stops reselling.
**Strongest alternative:** Cloudflare needs the customer to hold an account, which hosts dislike; Kinsta passes the choice to customers; Blackwall's valuation quadrupled in a year (adversarial-test.yaml).
**Evidence that changes the decision:** Which hosts left or were lost; how many prospects name Cloudflare.

### 2. Partner activation and paid conversion are unknown
**What supports it:** The reach figures are unchanged for 20 months and no partner is named (bv-22). A valuation is not revenue.
**Mechanism and consequence:** Partners that sign but do not sell produce reach without revenue share.
**Strongest alternative:** Revenue share means Blackwall is only paid when partners sell, so the model filters itself.
**Evidence that changes the decision:** Share of partners with paid protected sites, time to first paid site.

### 3. The agent traffic thesis has no buyer evidence yet
**What supports it:** Chief executive and investors describe agents paying and being authorized; hosts respond with blocks, rate limits or absorbing cost (bv-09, bv-17). The hard part is telling legitimate agents from bad bots (bv-21).
**Mechanism and consequence:** If hosts will not charge for agent access, the new revenue line does not appear.
**Strongest alternative:** The market is early and the product may ship in the partner dashboard, which is not public.
**Evidence that changes the decision:** Pilot partners using agent controls and what they charge.

### 4. A new global outbound motion needs target lists, signals and a measured loop
**What supports it:** The posting builds the system from nothing; only a sales role and a pre-sales role are open; events are the visible channel (bv-03, bv-13, bv-14).
**Mechanism and consequence:** Without a ranked host list and trigger signals, sellers spend time on the wrong hosts.
**Strongest alternative:** Distributors and events may already carry most acquisition; outbound may be minor.
**Evidence that changes the decision:** Source of the last 20 partners.

### 5 to 9
Recorded in `problems-and-builds.yaml` with claim references. Problem 8 rests on trade headlines only.

### Adversarial test and changes
Top three tested in two rounds (`vertical-research/adversarial-test.yaml`). Problem 1 survived narrowed to the long tail of hosts and hosts that want agent charging. Problems 2 and 4 stay unknown and inferred. Ranks unchanged.

## 8. Conditional build proposals and the evidence decision

No implementation starts from these proposals. A requested capability or a high-impact risk does not prove an unmet need. Existing tools and manual decisions are the baseline.

**Concrete workflow to diagnose.** Blackwall opens a new region, a seller picks hosts from event lists and memory, sends outreach, and logs it in HubSpot. The first test is whether Blackwall already ranks hosts by fit and signals.

### Problem 4: Hosting provider map and signal scoring for outbound
- **Proposed owner:** The GTM Engineer with the sales head.
- **Decision:** Which hosts to approach first, with what trigger and angle.
- **Full system and boundary:** Find hosts worldwide from public directories and network registries; resolve their many brands and network numbers into one account; estimate size and fit; add pain signals (public policy posts on crawlers, status incidents, event sponsorship, rivals' partner directories); score; send ranked accounts with reasons into HubSpot for human review.
- **Existing or manual alternative:** Event lists, seller memory, distributors.
- **Inputs and access:** Level one: Blackwall's partner list and won deals, to learn what a good partner is. Level two: public sources above. Level three: synthetic hosts for tests.
- **What is hard:** Entity resolution across brands, resellers and network numbers; estimating hosted domains without private data; scoring with no labelled wins; staying inside outreach rules.
- **Outcome and baseline:** Qualified partner meetings per month; baseline unknown.
- **Main failure:** A list of big names that are already Cloudflare customers.
- **Stop condition:** A partner database and scoring already exist, or fewer than a few hundred resolvable hosts.
- **Learning needed:** Entity resolution, scoring and evaluation, Python and SQL depth, HubSpot data model (gaps, not reasons to reduce scope).

### Problem 1: Host adoption radar for rival routes
- **Decision:** Where to defend, where to approach, which message against which rival.
- **Full system and boundary:** Track public signs that hosts adopt Cloudflare crawler control, Imunify360 bot management, BitNinja or in house rules (announcements, documentation, plan pages, status posts).
- **Inputs and access:** Level two public pages only.
- **What is hard:** Telling a feature page from real adoption; reading changes in unstructured pages.
- **Outcome and baseline:** Hosts moved from risk to retained or won; baseline unknown.
- **Stop condition:** Adoption rarely appears publicly.

### Problem 3: Agent versus bot classification benchmark
- **Decision:** Whether agent control can be sold as trustworthy and where rules fail.
- **Full system and boundary:** A labelled replay set from public verified bot lists and published address ranges; run simple rules and a model; report false blocks of legitimate agents and missed bots with confidence intervals.
- **Inputs and access:** Level two public lists, level three synthetic traffic; real traffic needs a partner's consent.
- **What is hard:** Ground truth for intent; adversarial agents that imitate verified ones.
- **Stop condition:** Public lists too thin to label.

### Problem 5: Cost of bots calculator for hosts
- **Decision:** Whether a host should trial protection.
- **Full system and boundary:** A tested model where a host enters server count and bot share and sees cost and speed effects, every input sourced and uncertainty shown, replacing the untested 10 to 25 percent claim.
- **Inputs and access:** Level two public bot share data; level three synthetic hosts.
- **What is hard:** Honest uncertainty; most inputs are private.
- **Stop condition:** Hosts do not use calculators when buying.

### Problem 2: Partner activation tracker (company data needed)
- **Decision:** Which partners get help, which need a different offer.
- **Full system and boundary:** Join onboarding, protected site counts and paid status; flag stalled partners.
- **Inputs and access:** Level one only for truth; synthetic events prove only that rules run.
- **What is hard:** A causal reading of what makes partners activate.
- **Stop condition:** Blackwall already has it.

**Three separate tests (each build).** Commercial: inspect the burden with company data. Policy: compare the rule with the existing manual alternative against the stated outcome. Technical: freeze the rule and test failure and recovery on labelled fixtures. Need does not prove policy value; synthetic execution proves neither. No test was executed.

**Rahul fit remains in section six.** Basic assisted coding is not proof of independent implementation. Difficulty does not shrink these designs.

## 9. Content and channels

Sample read: Series C post, homepage, two interviews, careers page, partner event pages, a chief executive profile snippet. The company blog index returned not found. No LinkedIn or X feed was read and nothing was watched, so grades apply only to this sample (`content-analysis.yaml`).

- **Company website and Series C post:** generic to mixed. Clear channel pitch, promotional, no named partner (bv-04, bv-05).
- **Trade interviews:** mixed. They speak the hosts' language of margins and bundling; two items, same reach figures (bv-26).
- **Press coverage:** many outlets repeat one release; TechCrunch added the only interview detail (bv-09, bv-10).
- **CloudFest sponsorship:** a visible Diamond sponsor; talks and results not seen (bv-14). Not assessed.
- **Chief executive LinkedIn:** not assessed; a profile snippet only (bv-23).
- **Not established:** traffic, leads, which channel brings partners, outbound results.

## 10. Open questions, reclassified candidates and next actions

**Unknown, with how to find out:**
- Posting date, applicant count, pay, hiring manager, contact rule: open the application form with a browser.
- Whether Europe means residents of Europe only or allows other regions with an exception: not stated; do not ask cold (decision 223).
- Partner activation, paid share, revenue, churn: company data only.
- Current tools beyond HubSpot, Clay and Jira named in the posting: not found.
- Who the 100 plus partners are: search press for named hosts.
- Reddit and forum views, first hand reviews, G2 and Gartner pages: retry with a browser.
- Rahul's degree, Python, SQL, HubSpot and data science experience: his answers.

**Next action.** Rahul reads sections 1, 6 and 8. If Blackwall stays interesting, open the application form and look for named partners. Keep Blackwall research only; no company is contacted, no account is created and no paid source is used.

## 11. Source map and research record

**Status:** first pass, November 13, 2026. No independent review, no checker run, no gate. Sources opened in full: posting, careers board, homepage, Series C post, TechCrunch story, two trade interviews. Everything else is a search excerpt or a partial read.

**Where each kind of fact lives** (all under [company-research/blackwall](../company-research/blackwall/)):
- `company.yaml`, `opportunity.yaml`, `posting-snapshot.md`: entity facts, lead record, saved posting.
- `vertical-research/sources.yaml`: 23 sources with retrieval state and what was not reached.
- `vertical-research/claims.yaml`: 26 claims (bv-01 to bv-26).
- `vertical-research/findings.yaml`, `competitors-long-list.yaml`, `product-gaps.yaml`, `adversarial-test.yaml`: reading of the market.
- `content-analysis.yaml`: channel grading.
- `problems-and-builds.yaml`: 9 ranked problems and 5 build outlines.

**Known conflicts kept:** location (Tallinn in the stored record, Remote - Europe on the board); team size (about 65, 51 to 100, 59); funding dates and earlier round amounts (one post each); reach figures unchanged since 2025.
