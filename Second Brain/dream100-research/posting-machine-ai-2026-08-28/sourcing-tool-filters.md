# Sourcing Tool Filters — Apollo, Clay, Apify Actors

Reference for finding the 5 personas' real people (see `persona-reassessment.md` for the persona list). Compiled 2026-08-28, live web-verified — Clay direct from its own docs, Apollo stitched from secondary sources since `knowledge.apollo.io` blocks direct fetch (403, bot-walled).

## Location scope

**US + UK only, for now.** Densest source pool (YC/Techstars alumni skew heavy here, ~500-600/yr from YC alone), richest press/Crunchbase trail for anti-fabrication verification, native-English signal you can read and judge tone on directly. Adding Germany/Australia/South Africa grows raw pool size but slows verification per candidate for no real gain — the audience reading the eventual post (LinkedIn/X) is English-global regardless of where the prospect sits. Revisit only if US/UK sourcing runs dry (unlikely at 5-per-persona scale).

---

## Master filter reference

### Apollo — Person-level

| Filter | What it does |
|---|---|
| Job Title | Free text / dropdown match on current title |
| Seniority Level | Owner, C-Suite, VP, Director, Manager, Senior, Entry |
| Department / Function | Engineering, Sales, Marketing, Finance, Ops, HR, Product, Design, Data, Legal |
| Management Level | Sub-tier under seniority |
| Years in Current Role | Tenure at current title |
| Total Years of Experience | Career-length range |
| Location (Person) | Country / region / city |
| Email Verified Status | Verified / Likely / Unknown |
| Last Contacted | Whether you've already reached this person |
| Recently Changed Jobs | Job-change event in a set window |
| Recently Promoted | Promotion event in a set window |

### Apollo — Company-level

| Filter | What it does |
|---|---|
| Industry | Company's listed industry |
| Employee Count / Headcount | Range, e.g. 1-10 up to 10,001+ |
| Annual Revenue | Range |
| Company Type | Public, Private, Nonprofit, etc. |
| Founded Year | Company age |
| Company Keywords | Free-text match against company description |
| Location (Company) | Country / region / city |
| Company Websites / Domain | Direct domain filtering |
| Business Model | B2B, B2C, B2B2C, Marketplace, SaaS, E-commerce |
| Funding Stage | Seed, Series A/B/C, etc. |
| Funding Date Range | When the round closed |

### Apollo — Technographic / Intent / Activity

| Filter | What it does |
|---|---|
| Technologies (Currently Using) | Tech-stack match, AND/OR logic |
| Headcount Growth Rate | % growth over 6 months |
| Currently Hiring | Boolean — has open roles |
| Hiring by Department | Which team is hiring |
| Job Posting Keywords | Text match inside open job listings |
| Intent (Topic-Based) | Buyer-research-signal topics (paid tier) |
| Awards / Certifications | 2026 addition, company-level |
| First-Party Web Activity | Visitor-identification signal (paid tier) |

### Clay — Find People (verified direct from Clay docs)

| Filter | What it does |
|---|---|
| Company size | Employee-count range of current employer |
| Company industry | Employer's industry |
| Company description keywords | Free-text match on what the company does |
| Job title — exact match | Title must equal value |
| Job title — must contain | Title must include value |
| Job title — must match exactly | Stricter exact-string variant |
| Role duration | How long in current role |
| Past position dates | Date ranges of prior roles |
| Experience keywords | Free-text match across work history |
| Location — region/country/city | Include/exclude, each independently |
| Name | Filter by specific person name |
| Connection count | LinkedIn connection-count range |
| Follower count | LinkedIn follower-count range |
| Certifications | Listed certifications |
| Languages | Listed languages |
| Education — school name | Filter by institution |
| Companies | Specific company list to search within |
| Exclude people | Up to 3 exclusion sets via LinkedIn URL |
| Past experiences toggle | Include/exclude historical roles in match |
| Limit results / limit per company | Caps total and per-employer, forces diversity |

### Clay — Find Companies (verified direct from Clay docs)

| Filter | What it does |
|---|---|
| Industries — include/exclude | Match or remove listed industry |
| Company size | Employee-count range |
| Annual revenue | Range |
| Funding amount | Total raised, range |
| Company types | Public/private/etc. |
| Keywords — include/exclude | Free-text match / negative match |
| Semantic company description | AI-matched description similarity |
| Location — country / city-state | Include/exclude |
| Min / max member count | Headcount floor and ceiling |
| AI filter — industries (include only) | Model-inferred industry |
| AI filter — subindustries | Model-inferred niche |
| AI filter — revenue streams | Model-inferred monetization type |
| AI filter — business types | Model-inferred B2B/B2C/etc. |
| Technographics — vendors / products / categories / subcategories | Specific tool or tool-category used |
| Has domain / domain is live / domain redirects | Domain-quality booleans |
| Exclude companies | Via Clay table, CSV, or manual list |
| Limit results | Max 10,000 |

---

## Per-persona filter application

**1 — Solo technical founder (Pre-Seed/Seed, non-marketer)**
| Platform | Filters |
|---|---|
| Apollo | Job Title: Founder/Co-Founder/CEO/CTO · Seniority: Founder, C-Suite · # Employees: 1-15 · Industry: Software/SaaS · Funding: Pre-Seed/Seed |
| Clay | Find Companies: size 1-15, funding = seed range, industry = SaaS → Find People: title Founder/CEO/Co-Founder, org level Founder/Owner |

**2 — Freshly-funded founder under investor pressure**
| Platform | Filters |
|---|---|
| Apollo | Job Title: Founder/CEO · Seniority: Founder, C-Suite · # Employees: 2-50 · Funding: Seed-Series A, date range = last 6 months · Industry: SaaS/B2B |
| Clay | Find Companies: funding = Seed-Series A, size 2-50, industry SaaS → Find People: title Founder/CEO. **Caveat:** Clay's funding filter is amount-based, not recency-based — layer a Crunchbase-news enrichment column to check the 6-month freshness |

**3 — Non-founder senior exec building personal brand**
| Platform | Filters |
|---|---|
| Apollo | Job Title: CMO/VP Marketing/Head of Growth · Seniority: VP, C-Suite (exclude Founder) · Department: Marketing · same company firmographics as #1/#2 |
| Clay | Find People: title CMO/VP Marketing/Head of Growth, org level VP/C-suite, exclude Founder titles · Exclude people: the company's own CEO |

**4 — Fractional CMO / GTM consultant (channel angle)**
| Platform | Filters |
|---|---|
| Apollo | Job Title (keyword match): "Fractional CMO," "Fractional Head of Marketing," "GTM Consultant," "Growth Advisor" — people-search only, no company filters, not tied to one account |
| Clay | Find People directly (no company-first step): title "must contain" one of the fractional-CMO phrases · Experience: multiple past positions, short overlapping tenures · Profile: high connection count |

**5 — Accelerator/studio growth partner (unconfirmed persona, low confidence)**
| Platform | Filters |
|---|---|
| Apollo | Job Title: Growth Partner/Platform Lead/Program Director/Venture Partner/EIR · Company Industry: Venture Capital & Private Equity, or Keywords "accelerator"/"studio" · Location: startup hub cities |
| Clay | Find Companies: industry = Venture Capital, keywords "accelerator"/"studio" → Find People: title contains Growth Partner/Platform/Program Director, scoped to Companies list from step 1 |

Structural note: Apollo = one search, both filter types together. Clay = always two steps (Find Companies → Find People), except persona 4, which is people-first by nature and skips the company step.

---

## Apify actors — Apollo/Clay substitutes

Rule in effect: **max 50 results per query**, every run, no exceptions.

| Actor | Price/1K | Rating (users) | Fit |
|---|---|---|---|
| `code_crafter/leads-finder` | $1.50 | 3.61★ (46K users, 2.7K MAU, 99.4% success) | Best balance — real usage base, decent rating, covers the full useful filter subset |
| `x_guru/leads-scraper-apollo-zoominfo` (Rahul's find) | $1.00 | **1.98★** (6.2K users, 361 MAU) | Cheapest, richest filter match on paper — rating is genuinely bad, not just low-sample noise |
| `silentflow/linkedin-sales-navigator-scraper-ppr` | $8.50 | 5.0★ (only 246 users, 51 MAU — thin sample) | Only actor with LinkedIn-behavioral fields (posting cadence, job-change, recently-funded flags) |

At the 50-result cap, testing all three costs under $0.55 total combined — cost is not the binding constraint at this scale.

### Actor input fields, side by side

| Filter | leads-finder | x_guru | silentflow (LI Sales Nav) |
|---|---|---|---|
| Job title | Yes | Yes (multiple) | `jobTitles`, `pastJobTitles` |
| Seniority | Yes | Yes (Owner/CXO/VP/Director/Manager/Senior/Entry) | `seniorityLevels` |
| Department/function | Yes (functional level) | Yes (10 categories) | — |
| Location | Yes (city) | Yes (country/region/city) | `locations` |
| Company domain | Yes | Yes | — |
| Industry | Yes | Yes (+ keyword layer) | `industries` |
| Company size | Yes | Yes (1-10 to 10,001+) | `companyHeadcounts` |
| Revenue range | Yes | Yes | `annualRevenue` |
| Funding stage/date | Yes (stage) | Yes (date range) | `recentlyFunded` |
| Business model | — | Yes | `companyTypes` |
| First/last name | — | Yes | `firstName`/`lastName` |
| Email validation status | Yes | Yes | — |
| Include phones | — | Yes (boolean) | — |
| Years in role/company | — | — | `yearsInCurrentPosition`, `yearsInCurrentCompany` |
| Job change in last 90 days | — | — | `changedJobsLast90Days` |
| Posted in last 30 days | — | — | `postedLast30Days` |
| Open to work | — | — | `openToWork` |
| News mentioned | — | — | `newsMentioned` |
| Connection degree | — | — | `connectionDegrees` |
| Schools/education | — | — | `schools` |
| Past companies | — | — | `pastCompanies` |

Blank = actor doesn't expose that field.

## Open questions, not yet decided

1. **Scale mismatch:** this campaign needs 25 people total (5 personas × 5 each). Apollo's free browse-and-export (no email reveal, no credits spent) may already cover that without standing up any actor. Actor investment only pays off if the goal is a reusable pipeline for future Dream 100 rounds, not just this one campaign.
2. **Posting-cadence gap:** none of the cheap actors expose LinkedIn behavioral signals (post frequency). Only `silentflow` does, at $8.50/1K with a thin review sample. This may end up requiring a manual LinkedIn check regardless of which actor is picked.
3. **LinkedIn scraping ToS:** flagged, not blocking — scraping LinkedIn/Sales Navigator sits in a gray zone against LinkedIn's own terms.
4. **x_guru's 1.98★ rating** (Rahul's own find) is a real signal, not sample noise, at 31 ratings — worth a 50-result smoke test before trusting it for real personas.
