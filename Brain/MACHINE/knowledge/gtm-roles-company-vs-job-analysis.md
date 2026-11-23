---
created: 2026-11-13
type: study note
project: job-hunt
status: comparison from master document role sections; claims not re-checked against evidence
---
# GTM Engineer roles: the 11 researched companies against the 302-job analysis

Basis: the "role and what the employer needs" sections of the 11 master documents in `Work/job-hunt/master_docs/`, against the skills ranking (302 jobs at 245 companies, collected 2026-10-25, `archive/Job Hunt Before Nov/Work/job-hunt/skills-ranking/skills-ranking.md`). The 11 companies were picked from the radar and job boards, not at random. The skills ranking comes from scripted keyword matching and is directional.

## Where the 11 match the 302-job analysis

| Job analysis finding | In the 11 companies |
| --- | --- |
| Clay in 55% of jobs | Named in 8 of 11: required or core at BetterContact, Blackwall, CaptivateIQ, Chainalysis, Fleetio and Magic; differentiator at Runware; nice to have at Secfix |
| HubSpot 39%, n8n 35% | HubSpot at BetterContact, Blackwall, Freed, Fleetio and Runware. n8n at BetterContact, Freed and Runware |
| Claude and Claude Code 30% | Must have at Secfix. Named at Magic, CaptivateIQ and Mudita (with Codex and OpenCode) |
| Workflow automation 90%, interfaces 85%, enrichment 62% | Present in nearly every posting |
| Startup ownership 72% | First or founding hire at Secfix, Nango, Magic and BetterContact |
| Experience required | Fleetio 5+ years, Magic 3+ years, Runware and BetterContact want production systems |

## Same title, opposite jobs

1. **Internal systems and reliability:** Freed (billing, support and customer-tool wiring; alerts, error handling and logging are a named duty), Secfix (Python and database queries daily, "code first, not tool configuration"), Fleetio (operate an existing large outbound stack).
2. **Outbound and research with AI:** Blackwall, CaptivateIQ, Chainalysis, Magic, BetterContact.
3. **Growth built inside the product:** Nango (TypeScript, signup flow, attribution; a full-stack engineer who runs experiments).
4. **Product usage feeding sales:** Runware (first interface calls, stalled evaluations, scoring and handoff).
5. **Marketing generalist:** Mudita Studios (ads, search, social and community, with automation as a smaller part).

Sharpest contrasts:
- Chainalysis says its role "is not a traditional demand generation or marketing operations role"; Mudita is mostly marketing execution.
- Secfix is a fresh graduate role, remote from India, 20,000 to 32,000 dollars. Freed is San Francisco hybrid at 170,000 to 210,000, Magic is in person in New York at 150,000 to 190,000, Fleetio wants a seasoned operator.
- Fleetio extends a big stack with a Systems team and Data Engineering team already in place. Secfix, Nango, Magic and BetterContact want someone to build from nothing.
- Code depth runs from daily Python and database queries (Secfix) through propensity models (Blackwall) and TypeScript (Nango) to code as a nice to have (Chainalysis).

## What the job analysis under-weights

- **Reliability and monitoring:** a named duty at Freed, Secfix and Runware; the analysis counts software engineering practices at 33%.
- **Evaluating AI output:** Runware and Blackwall ask for evaluation and guardrails; the analysis counts only "AI agents" and "language models".
- **Product usage signals:** central at Runware and Nango; intent signals are 19% in the analysis.
- **Evidence and source quality:** the core of Chainalysis; not a category in the analysis.
- **Industry context:** hospitality (Magic), crypto (Chainalysis), fleet software (Fleetio), AI inference (Runware); the analysis counts only "B2B SaaS context" at 59%.
- **Email deliverability:** 16% in the analysis, central at Magic, Runware and BetterContact.

## Reading

A tool-only plan covers about half of what these roles ask. Outbound and research with AI is the largest group among the 11 and matches the job analysis best. Secfix, the active case, sits in the code-first internal group, which the job analysis undercounts. Freed's study is incomplete.
