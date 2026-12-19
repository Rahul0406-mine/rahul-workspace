---
name: simulation-judge
description: Test a plan or strategy question by running N independent agent simulations (default 3), each forced onto an opposite strategy, then a blind judge who picks the best, audits the steps and checks how alike the outputs are. Use when Rahul asks to simulate paths, compare strategies, stress-test a plan, or "run simulations and judge them".
---

# Simulation and judge

## FIXED (only Rahul changes this section)
- When auditing with another agent, pass a handoff doc with the full context; the auditor works from the doc alone. (Rahul, Dec 19)
- Every document has a fixed section that only Rahul changes. (Rahul, Dec 19)
- No spending beyond his three AI plans (Claude $20, ChatGPT Go, Grok $8). (Rahul, Dec 20)
- At most 3 to 4 parallel agents per session. (proposed by Claude Dec 20, awaiting Rahul's yes)

## Why it is built this way (from the Dec 20 GTM-path runs)
- Same-model agents given the same brief converge: three unassigned runs ended about 75 to 80 percent the same plan. So every agent gets an assigned strategy that is the opposite of the others. Unassigned runs are only worth it as a control.
- Asking agents for their full reasoning tripped a safety check and stopped the first run. Ask only for the approach, the outcomes and one self-review. Never ask for a chain of thought, hidden reasoning or "all your thinking".
- The judge sees only the rules, don'ts and goal plus the outputs. It never sees the briefs or earlier verdicts, so it judges what each plan does, not what it was told to be.
- Outcome numbers alone cannot rank runs when they all land in the same place; the judge ranks by what each plan produces, how early, and whether its claims hold, and spot-checks facts (the Dec 20 judge found one wrong price used by four of six runs).

## Files
- `brief-template.md`: the brief every simulation agent gets (one copy per agent, differing only in the assigned strategy).
- `judge-brief.md`: the judge's brief and the verdict layout.
- Source run: Duet project files `simulations/2026-12-20-gtm-paths/` (brief.md, round2/brief-1..3.md, judge2/verdict.md).

## Steps
1. **Write down the fixed parts with Rahul's words:** starting point, final goal, rules, and don'ts. Ask Rahul for anything missing that changes the result (budget, time, hard limits). These go in every brief and in the judge's `rules-and-goal.md`.
2. **Pick N opposite strategies** (default N = 3). Each must exclude what the others rely on, for example: audience first (no own tool, no cold selling), people first (no public content, no own tool), sell first (sell in week 1, no stack built first). Write each as 2 or 3 sentences that say what the agent does and what it must NOT do, and that it still pursues the full goal. Show Rahul the strategies before running if he has not chosen them.
3. **Make the run folder:** `Work/<area>/simulations/<YYYY-MM-DD>-<topic>/` with `brief-1.md` to `brief-N.md` (from `brief-template.md`) and `judge/rules-and-goal.md`.
4. **Run the agents in parallel**, at most 4 at a time, each with no other context: Agent tool, `model: "opus"`, prompt "Read <path>/brief-K.md and do what it says. Write your output to <path>/sim-K-handoff.md." Each output is a round-0 handoff (template in `.claude/skills/handoff-audit/template.md`): approach as a plan of actions, what was done week by week, realistic results at checkpoints, sources with links and what each gave, and one self-review at the end (what went right, what went wrong, what it would do differently), with the problems logged in its bug log.
5. **Prepare the judge's folder:** copy `rules-and-goal.md` and the outputs as `sim-1.md` to `sim-N.md` into `judge/`. Remove any line that names the assigned strategy's intent beyond what the output itself says. The judge must not see the briefs, other folders or earlier verdicts.
6. **Run the judge** (one fresh agent, `model: "opus"`) with `judge-brief.md`. It writes `judge/verdict.md`.
7. **Report to Rahul:** the pick in one line, the sameness finding (how many real approaches there were), the facts the judge found wrong, and the decisions only he can make. Offer a next round only if it would answer one of those decisions (for example, run on ChatGPT or Grok for a different model's priors, or assign a new opposite strategy).

## Research limits for every agent and the judge
- Research only with the built-in web search and web fetch tools. No API keys, no external services, minimal browser use (none unless a page cannot be read by fetch), no social media pages.
- About 25 searches and 25 fetches per simulation agent; the judge spot-checks with fewer.
- No sign-ups, logins, posts or messages to anyone: it is a simulation.
- Do not call any `mcp__hearthbot__` tool.
