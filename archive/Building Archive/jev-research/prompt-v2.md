# NotebookLM prompt, version 2

Changes from version 1, driven by Jev's round 1 scores (mean 0.24 of 1): added the goal, workspace context, a definition for each idea, specific questions, a weak-spot question, and the answer format. Version 1 scored lowest on "done defined" (0.17 of 3) and "build judge defined" (0.13 of 3).

## Prompt

**Goal.** Decide how to rebuild my one-person AI workspace so Jev (TypeSafe's System One model) makes the small decisions and Claude (a large language model agent, Claude Code) does the thinking and writing. I need to know, from the sources, which of my three ideas hold up, which do not, and where Jev fails.

**My workspace (see the source "Workspace brief").** Claude Code runs it. Parts: a job radar and a job lead pipeline (Python, pull jobs and funding news, filter by title, write a digest), daily caps and lockouts for LinkedIn, X and Exa in code, writing checks (a de-slop scorecard, a humanizer), a plan-then-act rule set for Claude, hooks that save chat state, and records in YAML and JSONL. Today Claude makes every decision; nothing calls Jev yet.

**The three ideas, defined.**
1. **Front man.** Before Claude sees a request, Jev classifies it (query or task, which project, in scope or not) and checks every output Claude makes against fixed questions (rules broken, facts without a source, format). A fail sends the output back to Claude with the failed question.
2. **CEO.** Jev routes every action: it handles a step itself when the step is a judgment over given text (classify, rank, check, pick), and calls Claude only when the step needs writing, planning or reasoning beyond the given text.
3. **Build judge.** Every finished file (script, doc, post draft) is scored by Jev on a fixed set of questions; below a threshold it is blocked.

**Questions.**
1. For each idea: is there a source where someone built this or something close? What did they build, what worked, what broke?
2. What kinds of decisions does Jev get wrong, or should never be given (long state, many options, math, facts not in the state, open questions)? Quote the numbers given.
3. How should the handoff between Jev and a language model be decided: a confidence threshold, a fixed rule, or both? What thresholds do the sources use?
4. How should questions to Jev be written so the answers are reliable (yes or no versus score versus choice, wording, how many at once)?
5. What should a judge built on Jev check for a code file or a written draft, and how do sources keep its pass rate honest (labeled test sets, calibration)?

**Answer format.** Bullets under each question number. Every claim gets a citation. If the sources do not cover something, write "not in sources" rather than guessing. End with: the three ideas, each marked holds, partly or fails, with one line of reason.
