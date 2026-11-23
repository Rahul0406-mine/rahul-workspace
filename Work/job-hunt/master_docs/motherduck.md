# MotherDuck: master document

Review update, November 15: bounded competitor-table and changed-passage checks passed. Earlier first-pass review labels describe historical scope; full company-study gates and complete source coverage remain incomplete.

Review status: saved-evidence consistency and reading-document corrections passed independent review. External source coverage and full company-study gates remain incomplete. Company claims, hypotheses and unresolved questions retain their labels.

Written November 14, 2026 in the same eleven sections as the other company documents. Original first-pass research was unreviewed when written. Facts come from one research session: the company hiring board data, home page, blog front page, case studies page and the workspace posting record read directly; pricing read through a page fetch summary; funding, headcount, acquisition, rivals and release notes read as search summaries only.

Ranking rule for problems: size and impact on the company only. Difficulty and Rahul's experience never lower a problem or its build (decision 237).

Not reached: the apply form (script rendered), LinkedIn, X, YouTube, Reddit, Hacker News, G2, Glassdoor, individual blog posts, rival pricing pages, any workplace policy text, any company statement of customer count or annual recurring revenue.

## 1. Verdict and top three problems

MotherDuck (motherduck.com) sells a serverless cloud data warehouse built on DuckDB and, in 2026, an agent platform around it (Dives, Dive Apps, Flights, Agent Chat). It is a Series B company (52.5 million dollars in 2023, about 100 million raised in total per search summaries) with an estimated 127 to 164 staff.

**Listing observed on November 14, 2026; active screening not independently confirmed.** The hiring board lists it on 2026-11-14, published 2026-10-28 (observed). The apply form was not opened.

**Is it onsite or hybrid: the board says Hybrid, San Francisco.** The posting text says nothing about office days or remote work. Every one of the six board postings is labelled Hybrid and carries a remote flag set to true, so the label may be a company default and the flag is ambiguous. Office days and flexibility are unknown (observed, to ). Five-day attendance and remote flexibility are not established.

**Verdict: research case, needs clarification.** The title is Growth Marketer, but the responsibilities (Clay end to end, build growth agents, Structured Query Language, enrichment, routing) match go to market engineering, and the text says so. Pay 130,000 to 180,000 dollars plus equity overlaps and exceeds the target range. Required evidence for Rahul: lifecycle results with numbers, HubSpot workflow depth, webinar operations and high-growth company background. Qualifying employment history is absent; these specific capabilities and results remain unverified. India eligibility and United States work authorization are unknown. Location does not reject.

**Largest conditional stakes, ranked by size and impact (conditional risks, not proven failures):**
1. **A wide, fast changing product and a three person growth team.** Free signups across many new audiences may not convert to Business without segments, enrichment and usage nurture. Size 5, impact 5; inferred.
2. **Ownership uncertainty around DuckDB.** Amazon agreed to acquire its maker DuckLabs on 2026-08-26 while MotherDuck competes with Redshift; effect disputed. Size 5, impact 4; claimed, secondary.
3. **Event driven lead handling.** A conference, workshops and webinars create leads that need enrichment, routing and handoff. Size 4, impact 4; observed and inferred.

## 2. Company at a glance

- **What it is:** a serverless data warehouse on DuckDB with per user isolated compute (Ducklings), plus Dives (agent built dashboards), Dive Apps, Flights (Python pipelines), Guides (context layer), an Model Context Protocol server, DuckLake and Iceberg storage, Bring Your Own Compute (claimed).
- **People:** chief executive Jordan Tigani; headquarters Seattle; engineers in Berlin, Amsterdam and New York City; chief of staff Kaitlyn Henry.
- **Funding:** Series B 52.5 million dollars (2023, Felicis), extension reported May 2025 at about 496 million valuation (private market data); no 2026 round found.
- **Headcount:** 127 (March), 155 (August), 164 (October) per three estimators; posting record 160 (conflict).
- **Revenue and customers:** not disclosed anywhere found.
- **Recent moves:** first acquisition, Tower (2026-08-25), already the engine behind Flights; DuckLake 1.0 support; Azure waitlist; Amazon Web Services Marketplace; eight launches in eight days in October.
- **Pricing:** Lite from 0; Business 250 dollars a month plus usage; Enterprise custom; compute 0.60 dollars per compute unit hour, instances 2.40 to 24 dollars an hour, storage 0.04 per gigabyte.

## 3. What they are trying to achieve

Stated: "make data warehousing fun, frictionless" for developers and data practitioners building internal and customer facing analytics (posting). Observed direction in 2026: from "DuckDB in the cloud" to "your AI data team", with agents building queries, apps and pipelines and the warehouse as the place where context lives. The chief executive's post "The dawn of the Data Intelligence Engineer" (2026-11-11) frames this. The growth role exists to push lifecycle programs "10x further than they are today" with automation (posting, claimed).

## 4. Customers and buying situations

Case study quotes (claimed; employer names not captured): a design enablement engineer using Dives and chat through Claude, a data engineering director on agent query cost, a healthcare chief technology officer building agent tools, an investment firm using Omni, a data scientist moving agriculture telemetry off MySQL, a co-founder reporting pipelines from eight hours to eight minutes.

Buying situations inferred from the page: (1) a team outgrows a transactional database for analytics; (2) a developer embeds customer facing analytics in a product; (3) a cost conscious team leaves a large warehouse; (4) a non technical team builds data apps with an agent. Entry is a free tier, then Business, then Enterprise (inferred).

## 5. Market and competitors

MotherDuck publishes "alternatives" and "vs" pages for Snowflake, BigQuery, Databricks, ClickHouse and Redshift, which shape search results for rivals (observed in search results, interested source).

Position: a lighter, cheaper, developer friendly warehouse; MotherDuck itself says larger estates need Snowflake. The Amazon agreement to acquire DuckLabs, which holds equity in MotherDuck, is the largest change in 2026 and its effect is disputed.

The offer column includes pricing when that is what the source recorded; price is not funding. Funding, pricing and company claims below retain their saved evidence limits. A source link proves what was recorded or published, not current accuracy, product performance or a full stage match. Product overlap and buyer fit are analytical inferences.


| Alternative | Offer and funding as read | Serves | Edge or limit | Label |
| --- | --- | --- | --- | --- |
| Snowflake | Enterprise cloud data warehouse with credit pricing; changed pricing on 2026-04-01 moving agent features to a separate credit schedule (per MotherDuck page); funding not established | Buyer segment not established in saved entry | incumbent leader; MotherDuck itself says Snowflake fits multi-petabyte estates and deeper governance; product peer only, stage match unconfirmed; source coverage insufficient to confirm offer or comparison | unknown;  [saved entry: Snowflake](../company-research/motherduck/vertical-research/competitors-long-list.yaml) |
| Google BigQuery | Serverless warehouse; funding not established | Buyer segment not established in saved entry | incumbent; most direct "cost conscious" rival named by MotherDuck's alternatives page; product peer only, stage match unconfirmed; source coverage insufficient to confirm offer or comparison | unknown;  [saved entry: Google BigQuery](../company-research/motherduck/vertical-research/competitors-long-list.yaml) |
| Databricks SQL | Lakehouse platform with SQL warehouses; funding not established | Buyer segment not established in saved entry | incumbent; MotherDuck publishes a "Databricks alternatives for SQL analytics workloads" page; product peer only, stage match unconfirmed; source coverage insufficient to confirm offer or comparison | unknown;  [saved entry: Databricks SQL](../company-research/motherduck/vertical-research/competitors-long-list.yaml) |
| Amazon Redshift | Amazon warehouse; funding not established | Buyer segment not established in saved entry | incumbent; product peer only, stage match unconfirmed; source coverage insufficient to confirm offer or comparison | unknown;  [saved entry: Amazon Redshift](../company-research/motherduck/vertical-research/competitors-long-list.yaml) |
| ClickHouse Cloud | Column store for fast dashboards and streaming ingestion; funding not established | Buyer segment not established in saved entry | closest rival for application facing analytics; MotherDuck says ClickHouse wins at petabyte streaming; product peer only, stage match unconfirmed; source coverage insufficient to confirm offer or comparison | unknown;  [saved entry: ClickHouse Cloud](../company-research/motherduck/vertical-research/competitors-long-list.yaml) |
| Postgres based analytics (Neon, Supabase, pg_duckdb) | Run analytics near the transactional database; funding not established | Buyer segment not established in saved entry | adjacent; the MotherDuck home page links "Postgres is Full" content and a "vs Postgres" page; product peer only, stage match unconfirmed; source coverage insufficient to confirm offer or comparison | unknown;  [saved entry: Postgres based analytics (Neon](../company-research/motherduck/vertical-research/competitors-long-list.yaml) |
| Self hosted DuckDB on object storage | Free; funding not established | Buyer segment not established in saved entry | the largest substitute; every user starts here; source coverage insufficient to confirm offer or comparison | unknown;  [saved entry: Self hosted DuckDB on object storage](../company-research/motherduck/vertical-research/competitors-long-list.yaml) |
| Firebolt | Fast cloud warehouse for customer facing analytics; funding not established | Buyer segment not established in saved entry | not checked; product peer only, stage match unconfirmed; source coverage insufficient to confirm offer or comparison | unknown;  [saved entry: Firebolt](../company-research/motherduck/vertical-research/competitors-long-list.yaml) |
| Tinybird | Real time analytics endpoints on ClickHouse; funding not established | Buyer segment not established in saved entry | not checked; product peer only, stage match unconfirmed; source coverage insufficient to confirm offer or comparison | unknown;  [saved entry: Tinybird](../company-research/motherduck/vertical-research/competitors-long-list.yaml) |
| Hex, Omni and Sigma | Front ends to the warehouse; funding not established | Buyer segment not established in saved entry | Partners and channels; not rivals | unknown;  [saved entry: Hex](../company-research/motherduck/vertical-research/competitors-long-list.yaml) |
| Open DuckDB hosting projects (OpenDuck) | Open source distribution of DuckDB; funding not established | Buyer segment not established in saved entry | a Korean language blog reports its appearance; not read; product peer only, stage match unconfirmed; source coverage insufficient to confirm offer or comparison | unknown;  [saved entry: Open DuckDB hosting projects (OpenDuck)](../company-research/motherduck/vertical-research/competitors-long-list.yaml) |

Wider list and retrieval limits: [competitor evidence](../company-research/motherduck/vertical-research/competitors-long-list.yaml) and [source record](../company-research/motherduck/vertical-research/sources.yaml). This table reorganizes saved evidence; no new rival-page check is implied.

## 6. The role and what the employer needs

Source: board data, 2026-11-14 (opportunity.yaml, posting-snapshot.md).

- **Title:** Growth Marketer (record title Growth Marketer / go to market Engineer). Responsibilities pass the accepted role test.
- **Listing:** present on the checked date; screening unknown. **Workplace:** Hybrid, San Francisco, days unknown. **Pay:** 130 thousand to 180 thousand dollars plus equity.
- **Owns:** lifecycle programs and audiences; Clay end to end; growth agents; ad audience feeds; webinar, form and event operations; routing and data hygiene.
- **Asks for:** Claude Code or agent use on real growth work; lifecycle results with numbers; Clay workflow; HubSpot at workflow and data level; Structured Query Language; webinar operations; developer audience familiarity.
- **Process:** recruiter, growth lead, growth team with a walkthrough of a workflow or agent built, chief executive.
- **Employer need in plain words:** a fourth growth person who turns signups and event leads into segmented, enriched, nurtured audiences using automation.
- **Eligibility:** India and United States authorization unknown.

## 7. Ranked problems and gaps

Full record: `problems-and-builds.yaml`. Ranked by size and impact only.

1. **Wide product, small growth team, free tier conversion** (size 5, impact 5, inferred).
2. **DuckDB ownership uncertainty after the Amazon agreement** (size 5, impact 4, claimed, secondary).
3. **Event lead handling at conference and webinar scale** (size 4, impact 4).
4. **Multi meter pricing and a reported paid plan rise** (size 4, impact 3; price history from one blog).
5. **Upgrade readiness rules unknown; proposed usage signals need validation** (size 3, impact 4).
6. **Cloud coverage and demand capture (Azure waitlist)** (size 3, impact 3).
7. **Customer count and independently checked outcomes not established; a company-published eight-hours-to-eight-minutes testimonial exists** (size 2, impact 3).

## 8. Conditional build proposals and the evidence decision

Select the three highest-ranked conditional problems because of their potential company impact. The unrestricted inventory remains in section seven and the supporting records. None is a verified unmet need or an authorized build.

1. **Product usage to lifecycle audience system.** Join signup, usage and enrichment to segment-specific activation and conversion tests. Internal joins and current lifecycle rules are unknown.

2. **Ownership uncertainty question and evidence system.** Track verified primary announcements and customer questions, then route approved answers. No commercial impact follows from acquisition excerpts alone.

3. **Event lead pipeline.** Reconcile form and event identity, enrichment, routing and follow-up against a manual baseline. Needs internal event and account records.

Rahul has no employment or internship history and reports basic coding with substantial assistant help. Specific tool proficiency, independent execution and commercial results remain unverified unless inspected. Access and test difficulty do not reduce the problem rank. Secfix remains the active demonstration; applications and interview preparation remain deferred.

## 9. Content and channels

Full record: `content-analysis.yaml`. Blog front page only (about 20 posts in 8 weeks, observed).

- About two to three posts a week, written by engineers and the chief executive with runnable Structured Query Language examples.
- Mix: launches, agent era essays, language model function tutorials with company claimed results (100,000 rows in 82 seconds), Data Outpost conference content, monthly ecosystem newsletter, "alternatives" pages.
- Community led funnel: free books, cheatsheet, Slack, newsletter, merchandise (observed in navigation).
- Not reached: LinkedIn, X, YouTube.

## 10. Open questions, reclassified candidates and next actions

Open questions:
- How many office days, and is San Francisco residence required?
- Does the company sponsor work authorization or hire from India?
- What did the Amazon agreement change for MotherDuck? Read the original posts and the DuckDB FAQ.
- Customer count and annual recurring revenue: not disclosed anywhere found.
- Meaning of the remote flag on all board postings.

Next actions (drafts only, nothing sent):
1. Open the apply form in a browser and read the fields and any location statement.
2. Read the Tower and Amazon posts in full, and the individual product launch posts.
3. Read LinkedIn and X posts of the growth lead and chief executive.
4. Retain the ranked conditional proposals for later selection. No build or application starts; Secfix remains active.

Fit and readiness not assessed here beyond the notes in section 1.

Current action: continue public-source verification of the decision-changing gaps above. No cold location question, application, interview exercise or new build starts from this document. Any later company question follows relevant work, sharing by Rahul and a response. Contract and freelance postings remain excluded from employment targets.

## 11. Source map and research record

Sources and read depth: `vertical-research/sources.yaml`. Claims with evidence type: `claims.yaml`. Findings: `findings.yaml`. Adversarial test: `adversarial-test.yaml` (changed the workplace conclusion to "board says hybrid, days and remote flexibility unconfirmed", weakened company health to unverified, kept the acquisition as an open question).

Raw data: `company-research/motherduck/raw/ashby-board.json`. Posting text: `posting-snapshot.md`.

Original research status before this correction task: first pass without independent review; the study checker and research gate were not run.

### Direct source links and retained evidence

- [Ashby public job board interface, MotherDuck, with compensation](https://api.ashbyhq.com/posting-api/job-board/MotherDuck?includeCompensation=true): in full as data (six postings, full description text of the target role).
- [Apply page](https://jobs.ashbyhq.com/MotherDuck/20df87d4-bcb0-42d3-b302-7266fe0830da): not reached beyond the title (script rendered).
- [Company home page](https://motherduck.com/): in full as text (about 9,400 characters).
- [Pricing page](https://motherduck.com/product/pricing/): through a page fetch summary, not raw text.
- [Blog front page](https://motherduck.com/blog/): in full as text (about 20 post titles and summaries); individual posts not opened.
- [Case studies page](https://motherduck.com/case-studies/): first 3,000 characters of text; employer names not captured.
- [Careers page and about page](https://motherduck.com/careers/): only job list data and one about page sentence seen; no workplace policy text found.
- [Careers page and about page](https://motherduck.com/about-us/): only job list data and one about page sentence seen; no workplace policy text found.

Retained checks: [posting snapshot](../company-research/motherduck/posting-snapshot.md), [source ledger](../company-research/motherduck/vertical-research/sources.yaml), [claim ledger](../company-research/motherduck/vertical-research/claims.yaml), [problem inventory](../company-research/motherduck/problems-and-builds.yaml), [content findings](../company-research/motherduck/content-analysis.yaml).

Evidence interpretation: a listing proves public presence, not active screening. A requested duty does not establish an absent system. A missing item in an inspected page sample does not establish company-wide absence. Company-published customer quotations remain company claims. Opinions about buyer or hiring-manager motivations are inference, not observed human evidence.
