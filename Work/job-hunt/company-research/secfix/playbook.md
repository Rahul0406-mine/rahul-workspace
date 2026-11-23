---
company: Secfix
role: GTM Engineer (Fresh grad, India)
date: 2026-11-11
version: 1
---

# GTM playbook for Secfix

Draft by Claude for Rahul's review. Plays are proposals built from the posting and public facts. Nothing here has been built for Secfix or tested with their data. Research file: `research.md` (source links there; short links repeated below).

## Company in one paragraph

Secfix, Munich, founded 2021, sells security compliance software plus CISO-as-a-Service to small and mid-sized European companies that need ISO 27001, SOC 2, TISAX, NIS2 or GDPR to win bigger customers. About 36 people, $12M Series A in February 2026 ($17M raised in total), hundreds of customers in over 15 countries ([Tech Funding News](https://techfundingnews.com/secfix-raises-12m-to-cut-compliance-work-90-for-european-smbs), [posting](https://jobs.ashbyhq.com/secfix/59670476-4f25-48a3-a11e-66c7a72416bf)).

## Who they sell to

European SMB and mid-market companies, with the sales team split into SMB and mid-market account executives and business development representatives, hired as German-speaking roles in Munich or remote in Europe, the Middle East and Africa ([Secfix board](https://jobs.ashbyhq.com/secfix)). The company says certification used to take 12 to 18 months and cost deals, which is why buyers come to it ([Tech Funding News](https://techfundingnews.com/secfix-raises-12m-to-cut-compliance-work-90-for-european-smbs)).

## How they go to market now

Sales led with BDR outbound. The posting says every person on the GTM team "runs their own setup for data, outreach and communication", and the CRM should become "the single source of truth for every target account" ([posting](https://jobs.ashbyhq.com/secfix/59670476-4f25-48a3-a11e-66c7a72416bf)). Events add to it: a security leaders dinner in Munich with AWS on 2026-05-07 ([LinkedIn](https://www.linkedin.com/company/secfix)). The company plans to expand beyond its German-speaking base and add coverage for the EU AI Act, NIS2 and ISO 42001 over the next 12 months ([Tech Funding News](https://techfundingnews.com/secfix-raises-12m-to-cut-compliance-work-90-for-european-smbs)).

## Gaps and opportunities I see

Each gap is stated by the posting or the research; the fix is my proposal.

1. **Scattered data.** Everyone has their own data setup (posting). Opportunity: one account and contact model in the CRM, fed by automated pipelines.
2. **No signal-based targeting yet.** The posting lists signal-based outbound and routing as things to build. Regulation creates natural signals: NIS2, DORA and EU AI Act deadlines, new security hires, funding, new customer tenders that ask for ISO 27001 (research, section 2).
3. **Manual rep work.** The success measure is reps spending less time on manual work; the posting names research, proposals and CRM updates (posting).
4. **Expansion beyond the German-speaking base** (Tech Funding News) needs account lists in new countries without hiring local researchers.
5. **Reliability.** The posting asks for scheduled jobs, error handling, monitoring and alerts "when something breaks", and documentation so "nothing depends on one person".

## What I would build in the first 90 days

The CRM is not named in the posting or anywhere I found, so each play says "the CRM" and the tool choice is a first question to the team.

### Play 1: One account record (weeks 1 to 3)

- Problem: reps keep their own data; no single view of a target account, its contacts and the buying committee.
- Build: an account, contact and buying committee model in the CRM, plus a Python and SQL pipeline that pulls from the sources the team already uses, deduplicates by company domain and writes back. Every field keeps its source and fetch date.
- Tools: Python, SQL, the CRM's API, a small database or warehouse for the central layer, Git, a scheduler.
- How to measure it: share of target accounts with complete records; duplicate rate before and after on a sample checked by hand; hours the team spends on data entry, asked of the reps.

### Play 2: Signal-based account scoring and alerts (weeks 3 to 6)

- Problem: reps do not know which account to call today or why.
- Build: a scoring job over public signals (regulation deadlines for the account's sector, funding, security job postings, leadership changes) that writes a score and a plain reason into the CRM and sends the owning rep a short daily alert.
- Tools: Python, public company and jobs data, webhooks, the CRM API, Claude for turning signals into a one sentence reason.
- How to measure it: reps' own rating of alerts (useful or not, logged); share of alerts that lead to a call; meetings booked from alerted accounts compared with the same accounts before alerts, with the sample size stated.

### Play 3: Account research assistant for account executives (weeks 6 to 9)

- Problem: account executives spend time on research, proposals and CRM updates (posting).
- Build: a Claude based tool that, given a company, reads its site and public security pages, drafts a one page brief and a proposal outline using Secfix's own wording, and proposes CRM updates. A human reviews every output before it is used.
- Tools: Claude API or Claude Code, Python, the CRM API, a review step in the CRM.
- How to measure it: minutes per brief with and without the tool, timed on 10 accounts; reviewer corrections per brief; share of briefs the rep says they used.

### Play 4: Reliability layer for all of it (weeks 1 to 12, alongside)

- Problem: one off scripts break silently and depend on one person.
- Build: scheduled runs with retries and rate limit handling, logs, an alert to chat when a job fails, a short runbook per job, and tests on a fixture set.
- Tools: Python, Git, the scheduler, logging, an alert channel.
- How to measure it: failed runs that were caught by an alert, not by a rep; time to fix after an alert; every job has a runbook.

First 30 days I would also use for sitting in on BDR and account executive calls and writing down what slows them down, so the build order comes from them, not from this draft.

## Proof I can show

Only work that exists in Rahul's workspace. None of it touched a Secfix system or real customer data.

- A job radar for GTM Engineer postings with a gate, daily caps and read only rules: `Work/job-hunt/job-radar/` (blocked since 2026-11-11, code intact; shows scheduled jobs, error handling, rate limits).
- A job and company database (3,639 jobs, 7,740 companies, 15 checks pass), with a skills ranking from 302 jobs: archived in `.machine/archive/Job Hunt Before Nov/Work/job-hunt/` (gtm.db and skills-ranking) (shows data pipelines, deduplication, rule based tagging).
- A company list from 1,680 sources and 6,320 Y Combinator companies: `Building/company-sourcing/` (shows sourcing at scale).
- A tested create, read, update and delete connection to a customer tool (Twenty): in workspace records (shows CRM API work).
- A postings pull for November: 123 postings checked against each company's own board: `Work/job-hunt/job-postings/2026-11-01-to-2026-11-11/` (shows verification of data).
- Daily work with Claude and Claude Code in this workspace (the posting's must-have). No public repository or post exists yet.

Gap: no public link and no real operator use yet. Before sending, a small public demonstration of Play 2 on public data is the best addition (see questions).

## Questions I would ask them

- Which CRM and data tools does the team use today, and where does the data live?
- Which sources feed outbound now, and which signals do reps already trust?
- Who owns the account list, and how are accounts routed between BDRs and account executives?
- What does the first GTM engineer own on day 30, and who reviews the work?
- Is the 9:00 to 13:00 CET overlap fixed, or can the four hours move?
- How is the pay set for India, and what do the shares vest on?

## Sources

See `research.md` in this folder. Direct: [posting](https://jobs.ashbyhq.com/secfix/59670476-4f25-48a3-a11e-66c7a72416bf), [Secfix board](https://jobs.ashbyhq.com/secfix), [Tech Funding News](https://techfundingnews.com/secfix-raises-12m-to-cut-compliance-work-90-for-european-smbs), [LinkedIn](https://www.linkedin.com/company/secfix).
