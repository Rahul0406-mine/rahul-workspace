# Joe Rhew: what to do

Runs The Workflow Company (wfco.co), which does AI and automation for go to market teams at funded startups, and sells that service. Source: Joe's posts held by Taplio, 2025-12-23 to 2026-04-27. One practitioner's claims, not checked.

## What Joe asked for when hiring
Posted 2026-03-06, likely closed. [source](https://www.linkedin.com/feed/update/urn:li:activity:7435671146634682368/)

| Needed | Detail |
| --- | --- |
| Business judgment | Know when 80 percent is enough, when to leave a step manual, what a shortcut will cost |
| Technical depth | Read code, spot fragile parts, think about failures, fix the upstream process instead of writing cleverer parsing |
| AI native | Your own Claude Code setup and way of working |
| Tools | Claude Code, GitHub, Slack, n8n, Railway, Trigger.dev, Supabase, PostHog, TypeScript |
| Terms | Remote, 20 or more hours a week turning full time, 4 or more hours overlap with United States Eastern time, Canada preferred |
| How to apply | A video, free format: "Show me how you think" |

Joe posted another opening on 2026-12-03 (New York office, for a company Joe recruits for): [source](https://www.linkedin.com/posts/joerhew_gtm-engineers-im-working-with-an-ai-native-activity-7534292754647003136-CxLB). Not read in full here.

## Build this (a portfolio project from Joe's method)
1. A context repository: version controlled files on company, product, personas, positioning, offers, campaign angles. [source](https://www.linkedin.com/feed/update/urn:li:activity:7417985568497897472/)
2. Small target lists of a few hundred per hypothesis, built by code, not one list of thousands. [source](https://www.linkedin.com/feed/update/urn:li:activity:7417985568497897472/)
3. One reusable enrichment pipeline, pointed at outbound, inbound or event lists: domain check, customer relationship system check at company and contact level, persona match, email lookup across several providers, enrichment, company filters. [source](https://www.linkedin.com/feed/update/urn:li:activity:7442920049226481664/)
4. Several detailed personas (pain, buying trigger, measures, best angle) instead of one fit score. Joe used 27 for one client. [source](https://www.linkedin.com/feed/update/urn:li:activity:7442920049226481664/)
5. Messages written per person from context and rules, not a template with variables. [source](https://www.linkedin.com/feed/update/urn:li:activity:7454519801542111233/)
6. A test step before sending, a record of every decision, and results fed back into the context files. [source](https://www.linkedin.com/feed/update/urn:li:activity:7454519801542111233/), [loop](https://www.linkedin.com/feed/update/urn:li:activity:7441847337813073921/)
7. Cache and batch model calls. Joe reports 60 to 80 percent lower cost. [source](https://www.linkedin.com/feed/update/urn:li:activity:7417985568497897472/)

Limit Joe names: outbound results are slow and noisy, so a loop cannot judge itself like a software test. [source](https://www.linkedin.com/feed/update/urn:li:activity:7441847337813073921/)

## Claude Code practice
- Plan mode before real work; skip it for small tasks. [source](https://www.linkedin.com/feed/update/urn:li:activity:7424820907463991297/)
- Keep CLAUDE.md short at the start, nest one per subfolder, link out when long. [source](https://www.linkedin.com/feed/update/urn:li:activity:7421186608173015040/)
- Do the task once by hand with Claude, then turn it into a skill and update it from your corrections. [source](https://www.linkedin.com/feed/update/urn:li:activity:7426626346396762112/)
- Use an agent only when the input is huge and you need a small answer. It saves context, not time. [source](https://www.linkedin.com/feed/update/urn:li:activity:7429888723598848000/)
- Skills: few of them with one entry point, offer choices and defaults, turn fixed steps into code, log progress to a file for long runs. [source](https://www.linkedin.com/feed/update/urn:li:activity:7453455475586535424/)
- Use git from day one and keep programming interface keys out of it. [source](https://www.linkedin.com/feed/update/urn:li:activity:7422286696827920384/)
- Connect outside tools only when needed, each one uses context. Know who made it before giving it a key. [source](https://www.linkedin.com/feed/update/urn:li:activity:7434650567139942400/)
- Hooks that run plain code are worth keeping; hooks that call a model slow every step. [source](https://www.linkedin.com/feed/update/urn:li:activity:7439652483607465984/)
- Bundle skills into a plugin when a team needs the same setup. [source](https://www.linkedin.com/feed/update/urn:li:activity:7438593858306908160/)

## Tool choices Joe argues for
- Use Clay to prototype, not to run automation long term: weak error handling and hard to orchestrate. [source](https://www.linkedin.com/feed/update/urn:li:activity:7438224912596643840/)
- Learn skills that carry over (code) before one platform's quirks. [source](https://www.linkedin.com/feed/update/urn:li:activity:7414681408507564032/)
- Keep engagement signals inside the customer relationship system, next to deals and email history. [source](https://www.linkedin.com/feed/update/urn:li:activity:7444737517947572224/)

## Idea to use in interviews
For young startups Joe says sell three things: pipeline, what the experiments taught, and a system that keeps running. Joe says this is not yet validated with buyers. [source](https://www.linkedin.com/feed/update/urn:li:activity:7447310150497021954/)
