# GTM engineering is moving into code (condensed)

Source: Jai Toor, Deepline, YouTube, 2026-08-09, 12:46. https://www.youtube.com/watch?v=dvSdi86fa9A
What it is: a talk on GTM logic moving from tools into code run by coding agents, and on starting with a signal audit of past wins and losses.
Condensed in Claude's words from the auto captions. Every claim and figure is the speaker's, not checked. Times in brackets are video timestamps.

## FIXED (only Rahul changes this section)
None yet.

## Position
- Main claim: within a year, GTM engineering work will look almost nothing like it does now. [00:00, 00:14]
- Audience: outbound teams, growth engineers, RevOps and anyone building systems to find, qualify and reach buyers. [00:00]
- He calls this good news: new ways to win were technically impossible eight months ago. [00:14]
- Credential: years in growth and data at Uber, Ferishop (name not checked) and Capchase. [00:14]
- He says he felt the shift directly because he moved often between coding and go-to-market work. [00:32]
- Core change: GTM logic used to sit in tools, prompts, spreadsheets and heads; now it can sit in code. [00:55]
- Once in code, GTM systems can be tested, evaluated, copied and improved by agents. [00:55]
- He says people who work in Clay, n8n, Python, SQL or CRMs, or who keep building outbound systems, will see their job change. [00:55]
- The edge is no longer skill with one GTM tool. [01:36]
- The new edge is stating outcome, constraints, data and judgment calls clearly enough for an agent to build on. [01:59]
- Winners will be systems thinkers who define their GTM logic clearly, not teams with the most tools or budget. [12:06]

## Actions
1. This week, run a signal evaluation on closed-won and closed-lost accounts, if historical data exists. [07:54]
2. Gather as many signals as possible by script: contacts, intent, website changes, CRM, first-party and third-party data. [08:19]
3. Back test which signals told wins from losses before the deal closed. [08:19]
4. Turn the result into a better outbound scoring or inbound qualification system. [09:41]

## Old way: piping data between tools
- Recent GTM engineering mostly meant moving data between tools. [01:21]
- Typical build: enrich accounts, qualify and classify them, push results elsewhere, then redo a variant for the next customer. [01:21]
- He calls this powerful but still deterministic workflow thinking. [01:21, 01:36]
- In code, anyone can inspect, share and test the logic. [01:36]
- Agents can work on it because rules are no longer locked in a UI, a person or a tool config. [01:36]
- He says agents are not good at using tool configurations. [01:36]

## Problem: logic spread across tools
- He says most teams already do work that was unimaginable a few years ago. [01:59]
- The problem: that logic is usually trapped across many data tools and workflows. [02:12]
- Places the logic hides: a Clay table or workflow, a script, n8n, an LLM prompt, a CRM rule, someone's head. [02:12]
- Asked whether logic can be reused for inbound or outbound, the usual answer is maybe. [02:12]
- Asked what changed since the last campaign, someone must reverse engineer the logs. [02:12]
- This holds up for ad hoc testing. [02:12, 02:41]
- It fails when making systems production-ready and repeatable on real accounts, prospects, data and routing. [02:41]
- Production needs reliability, review and constant monitoring, which is hard when data sits in every system. [02:41]
- Example: ICP enrichment and scoring. [02:41]
- Outbound, inbound qualification, the CRM and the founder each define the ICP differently. [02:41, 03:05]
- Everyone thinks they mean the same customer, but the rules differ. [03:05]
- Better: one shared ICP system, or at least one place to see changes across systems. [03:05]
- Segment or vertical adjustments are still allowed; the core rules stay in one place. [03:05, 03:33]
- Core rule questions: what makes a good fit, what disqualifies, which signals count. [03:33]
- These questions are mostly qualitative and unstructured. [03:33, 03:40]
- They can now become context, and the systems around that context can be code. [03:40]
- In code, an agent can enrich accounts, score them, explain why, and back test against past wins and losses. [03:40]
- He says this now runs across the whole funnel. [03:40]
- New order: define good first, then work back to what was built by hand before. [03:40]
- Before, the system lived in the workflow UI. [04:06]
- With everything in code, the table, prompt or workflow is no longer the part worth owning. [04:06]

## Coding agents
- He says coding agents differ from the first wave of LLM tools. [04:06]

| Wave | Gave us | Time |
|---|---|---|
| ChatGPT and text generation | Email drafting | 04:06 |
| Classifier workflows and web agents | Better research | 04:06 |
| Coding agents | Code that builds systems around the earlier waves | 04:06 |

- Example: not summarising an account's qualification reasons, but a system that gathers data and qualifies the account end to end. [04:06, 04:35]
- These agents write the code, pull data and run evaluations to check results. [04:35]
- You can feed them many outcomes and examples and work back to the goal. [04:35]
- The agent builds the system that enriches, checks, explains and improves itself over time, replacing manual work. [04:35]
- Common mistake: giving the agent a task and spelling out every step, which he says gives weak AI results. (name not checked) [04:35, 05:04, 05:08]
- Better: give examples of the target and let it iterate until it reproduces them exactly. [05:08]

| Instead of | Give it | Time |
|---|---|---|
| Research this account | 10 hand-made research reports to recreate exactly from all available sources | 05:08 |
| Draft a follow-up email | Your last 20 follow-ups, to turn into a template or structure that always produces them from the same conversation | 05:08, 05:37 |
| Find me accounts like this | A set of wins and losses, with as many good and bad examples as possible | 05:46 |

- He says the same pattern covers enriching a list and scoring leads. [05:37]
- He compares it to coding agents in software development. [05:46]
- Asking only for look-alike accounts mostly returns what you could have found yourself. [05:46]
- Include losses so the agent learns what a bad account looks like. [05:46]
- Ask it to iterate until it recreates your wins and losses as an ICP definition. [05:46]
- Ask it to send borderline accounts to you for feedback, which yields the rules. [05:46, 06:14]
- Rule: stop asking agents for tasks; define good and let them design the system that repeats it. [06:14]

## The GTM engineer role
- A great GTM engineer is no longer the one who knows how every tool works. [06:27]
- A top GTM engineer will look more like a traditional software engineer. [06:27]
- They must understand the customer, the market and how sales and revenue teams are structured. [06:27]
- They must grasp the general principles and key concepts of what they aim to achieve. [06:27]
- Main focus: when a human steps in and what must be defined upfront. [06:27]
- A typical software engineer may code better but miss what makes a good GTM system, due to operational complexity. [06:27, 06:57]
- He says the role will get more technical and also more operationally relevant. [06:57]
- He sees GTM engineering and RevOps merging, with both getting more technical. [06:57]
- Coding agents are strong at code, SQL, data work and iteration. [07:14]
- They still require a goal, constraints, context and some check on whether they are heading right. [07:14]
- He says human judgment stays. [07:14]

| When | Human job | Time |
|---|---|---|
| Before the run | Define the outcome and the quality bar | 07:28 |
| After the run | Review uncertainty, failures and edge cases; guide what the agent could not solve live | 07:28 |
| On new market lessons | Update the system and keep it on course | 07:28 |

- The more autonomous the system, the more precise the spec must be. [07:28]
- Vague input lets the agent fill gaps, likely wrongly. [07:54]
- He calls this a specification problem, not a model or harness problem: the system was never told what good meant. [07:54]

## Signal audit
- He says this sounds messy and once needed a data science team. [08:19]
- He says even 50 wins and 20 losses give something interesting. [08:19, 08:42]
- What changed: everything can be tested by script, cheaply and quickly. [08:42]
- Most common question 1: best data provider. His answer: none; it depends on needs, vertical and customer base. [08:42]
- Most common question 2: which signals matter. [08:42]
- Both were hard to answer and now get directional answers fast and cheaply. [09:11]
- Agent tasks: pull data, compare providers, generate hypotheses, back test signals, show where assumptions hold or fail. [09:11]
- Goal: disprove what you believed, not build a statistically significant model. [09:11]
- Customer example: they named HIPAA-compliant customers as a best fit. [09:11]
- The data showed lower win rates, longer sales cycles and lower ACVs for that group. [09:11, 09:41]
- He asked whether they really wanted that as the ICP, since more opportunity sat elsewhere. [09:41]
- Rule: you can declare any ICP, but reality may contradict it. [09:41]

## Why it changes now
- Shift: from one-off workflows to full systems with shared infrastructure, definitions and reusable code. [09:41, 10:10]
- Parallels he draws: Terraform in DevOps, dbt in data engineering. [10:10]
- Those gave a common language for solvable but hard-to-port, custom-built work across companies and teams. [10:10]
- He says GTM is now moving to a more standard approach. [10:10]
- He says knowledge is freely available everywhere. [10:39]
- He says internet data is now effectively free and easy to access. [10:39]
- Agents can write and run code to build systems for once-hard tasks. [10:39]
- He says testing and evaluation costs are falling toward zero. [10:39]
- He says repeating manual work now looks absurdly costly. [10:39]
- He says most business work turns out to be small, messy tasks repeated for pay. [10:39, 11:05]
- Repeated GTM tasks: research an account, spot a signal, clean a list or CSV, qualify a lead, route a record, then do it all again next week. [11:05]
- Once in code, focus on defining good and let the system keep improving. [11:05]
- Logic once gathered from outbound tools, CRMs and data providers becomes explainable, observable infrastructure. [11:05, 11:35]
- He says all of it can be expressed in code. [11:35]
- Fuzzy parts stay and matter more: defining the ICP, a qualified account, a buying signal, customer relationships. [11:35]
- They should not take hundreds of hours of spreadsheet work. [11:55]
- Judgment can become rules, examples, constraints, evaluations and review gates. [11:55]
- He places the value there, because it allows testable systems. [11:55, 12:06]
- Then agents can run the system, test it, justify their solution and improve it. [12:06]

## Side topics
- The channel is Deepline's; the description sells Deepline for building GTM systems from Claude Code, Codex, Hermes agents or any app, with a quickstart link. [12:35]
- He links a skill for the signal audit in the comments. [12:06]
- He plugs another video showing his stack, with the data layer running inside Claude Code, promising a running setup within minutes. [12:06, 12:35]

## Left out
- Opening promise of strategy and tactics to use this week instead of a year late: no information. [00:32, 00:55]
- Sign-off and repeated recap lines: merged into the lines above.
- Captions say "Ferishop", kept as heard (name not checked).
- Captions say "CapChase", written Capchase.
- Captions say "N8N", written n8n.
- Captions say "DBT", written dbt.
- Captions say "go-to-record engineering", written GTM engineering.
- Captions say "AN", written AI.
- Captions say "closed one", written closed-won.
- Captions say "Cloud Code", written Claude Code.
- Captions say "what code looks like" at 12:06, read as what good looks like.
- Captions say "zero evals" at 11:55, left out as unclear.
- Captions say "niche signal audit", written signal audit, matching the description chapter.
