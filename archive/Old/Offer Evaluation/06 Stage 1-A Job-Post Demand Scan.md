---
type: stage
offer: "[[30 Agency AI Training]]"
stage: "1-A"
status: done
---
# 06 Stage 1-A Job-Post Demand Scan

Part of [[EVAL 06 Agency AI Training]]. Template: [[P1-A Job-Post Demand Scan]].

## Filled prompt

```text
You are a demand researcher. A job post is a budget — I'm checking whether companies are actively hiring for the work my offer does.

VARIABLES:
OFFER: Role-specific AI training for marketing-agency teams: live workshops, per-role prompt libraries, adoption measurement, optional enablement retainer.
BUYER: Marketing agency owner or department head, department-structured agency, 10-100 staff, US-focused.
ROLES THE OFFER REPLACES/AUGMENTS: AI trainer, AI enablement lead/manager, L&D specialist with AI focus, "AI champion" / AI adoption lead — AT MARKETING AGENCIES specifically
TIME WINDOW: last 90 days

TASK:
Search job boards (LinkedIn, Indeed, Wellfound, niche boards) for postings of those roles at companies matching BUYER. For each finding capture: company, role title, date posted, salary if listed, location, URL, and one line on what the posting reveals about the pain.
ADDITIONALLY: tag each finding with the agency's sub-type (paid media / SEO-content / creative-production / PR-influencer / full-service) — I need to see WHICH kind of agency is hiring for this.

OUTPUT FORMAT:
## Stage 1A — Job-post demand
| # | Company | Agency sub-type | Role | Posted | Salary | URL | Pain signal |
### Count summary
Total relevant postings found: [N]
By sub-type: paid media [N] / SEO-content [N] / creative [N] / PR [N] / full-service [N]
Assessment: STRONG (20+) / MODERATE (5–19) / WEAK (<5)
### Caveats
[what the search could NOT see — boards not indexed, etc.]

RULES: Only real postings you actually found — NOT FOUND is a valid answer. Never estimate counts you didn't verify. Minimum 10 searches across different phrasings before concluding WEAK. Output tables only, no prose padding.
```

## Answer

_Desk-run by Wony, 2026-07-14. Job boards not directly crawlable from search — aggregate signals only; agency-specific postings NOT FOUND._

## Stage 1A — Job-post demand
| # | Company | Agency sub-type | Role | Posted | Salary | URL | Pain signal |
|---|---|---|---|---|---|---|---|
| — | Agency-specific "AI trainer / AI enablement" postings | — | NOT FOUND at agency level | — | — | — | — |

Aggregate signals (not agency-specific):
- 141,000+ "marketing AI" jobs live, LinkedIn US (2026-07) — https://www.linkedin.com/jobs/marketing-ai-jobs
- AI-automation roles median $116.3K/yr; AI marketing specialists $65K–$155K — ZipRecruiter/Built In (2026-07)
- Applied-AI skill premium in marketing/sales ~43% pay bump — Murray Resources (2026)

### Count summary
Total relevant agency-specific postings found: 0 direct (aggregate demand for AI-skill roles very high)
By sub-type: indeterminable from desk search
Assessment: **WEAK as direct role-hiring signal / STRONG as substitution signal** — agencies mostly can't pay $116K for an AI lead; that gap is the outsourcing wedge, but this scan alone doesn't prove they buy training instead.

### Caveats
LinkedIn/Indeed listings not crawlable via search engine; needs 30-min manual LinkedIn Jobs filter ("AI" + "advertising services" industry + 11–200 employees) to close properly. Do during Day-1 manual block.
