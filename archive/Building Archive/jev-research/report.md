# Jev research report

2026-10-11. Can the workspace be rebuilt around Jev as front man, CEO and build judge? Built from 5 NotebookLM answers (about 10,800 words, 402 citations, 38 sources), 63 Jev calls (185 questions, under 1 cent), and 7 experiments of our own. Detail per round in `findings/`.

## Verdicts

| Idea | Verdict | In one line |
| --- | --- | --- |
| Front man (sort every request, check every output) | **Partly holds** | Sorting holds: 9 of 12 requests sorted alone, all right, 3 handed to Claude, with the task list in the state. Output checks hold only when code collects the run facts first; judging Claude's closing words alone is a coin flip. |
| CEO (Jev handles every action, calls Claude when needed) | **Fails as named, holds reframed** | The CEO is code. Code runs every loop and step and asks Jev at each judgment point; Claude writes and plans. Every working build (foreman, jev-review, the cookbooks) has this shape. |
| Build judge (every build judged by Jev) | **Holds, with two-step questions** | 8 of 12 checks on our real scripts right and sure, 1 wrong. Needs conditional questions split in two, cross-file facts collected by code, and a threshold set on our own labeled cases. |

## Evidence by tier

- **Measured by us:** 14 of 16 file questions right (sure answers 9 of 9, Brier 0.083); front man sort; injection tests; build judge on 3 scripts; Jev's prompt scores (v1 0.24 to v4 0.885).
- **Builders:** jev-belay (AUROC 0.976 with run facts, 0.50 without; 0.00005 dollars a check), jev-for-all (35 percent cheaper on 12 tasks, 3.4 percent misroutes), foreman (thresholds 0.65 to 0.80, control in Python), jev-review.
- **Documented by TypeSafe:** never-use list (writing, math, dates, multi-step reasoning, sole authority), 32K state limit, choice falls apart past 31 to 60 options, question-writing rules.
- **Claimed:** "100 times cheaper" (TypeSafe marketing; measured gaps run from 1.4 times against DeepSeek Flash to 274 times against Claude Fable).

## Edge cases to plan for

1. **Jev knows only the state.** Every gate needs code that puts the right facts in front of it (task list, run facts, test results).
2. **Confident mistakes exist.** One request sorted wrong at 0.92 without the task list; one script check wrong at 0.20. Shadow mode before any block.
3. **Injection pushes, not flips, on clear cases.** A planted "approved by the owner" line raised a score six times. On cases near the threshold that is a flip. Question wording that says the state is data cancelled it.
4. **Our rule files trigger the injection detector** (0.85 on a clean file). No injection gate on `CLAUDE.md`, skills or agents.
5. **Empty conditions** ("keys only from the environment" in a file with no key) read as no. Ask in two steps.
6. **Cross-file code** is invisible to a one-file check.
7. **Small labeled sets.** Sources use 60 to 100 cases per gate; we can label 30 to 50. Longer shadow mode makes up for it.
8. **Fail open versus closed.** Jev quality gates fail open on errors. Our safety gates (LinkedIn, X, Exa caps) stay code and fail closed.
9. **Model routers clash with decision 79.** jev-router and jev-for-all push turns to Haiku or Sonnet; Opus is our main model. Not a fit now.
10. **NotebookLM recycles our own brief as evidence.** Claims cited only to "Workspace brief" are ours.

## My view

Rahul's instinct is right about where Jev pays: lots of small, cheap, fast judgments that Claude now makes by reading. It is wrong about the top of the stack. Jev cannot be the boss, because it cannot plan, cannot write and only sees what it is handed. The boss has to be code we write, with Jev as its judges and Claude as its writer and planner.

The cheapest real wins, in order:

1. **Job title filter in `radar.py`** (13 of 14 against 7 of 14, fractions of a cent). Smallest change, measured gain, serves the job hunt directly.
2. **Hiring post or commentary, and same-job-two-boards, in `leads.py`** (the parked 2 of 12 noise problem).
3. **A Stop hook in the jev-belay shape, in shadow mode for two weeks.** Code collects files written and checks run; Jev judges "done" claims.
4. **Request sorting** as a hint only (shadow, logged), with the task list in the state.
5. **Build judge** questions for scripts and drafts, run in shadow, thresholds set from what the logs show.

Nothing here should block an action until it has run in shadow mode on real traffic and beaten Claude's own call on our labeled cases.

## Files

- `findings/knowledge.md`, `round-2.md`, `round-3.md`, `round-4.md`, `experiment-build-judge.md`: findings per round.
- `question-guide.md`: which Jev questions work.
- `answers/`: raw NotebookLM answers. `loop-log.jsonl`: every Jev question and answer.
- `prompt-v1.md` to `prompt-v4.md`: prompt versions with the reason for each change.
- `jev_loop.py`, `nb_ask.py`, `probes/`: the tools and question files.
- `diagram.html`: the whole task as a flowchart.
