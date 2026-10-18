# NotebookLM prompt, version 4

Changes from version 3 (mean 0.90 of 1): the front man scored lowest (2.38 of 3). Follow-ups found no confidence rule (0.06) and no question on added delay or cost (0.09). Jev also said yes (0.84) to a loop limit the front man does not have; it borrowed "at most twice" from the build judge section, so version 4 states the limit inside the front man idea too.

## Prompt

**Goal.** Decide how to rebuild my one-person AI workspace so Jev (TypeSafe's System One model) makes the small decisions and Claude (a large language model agent, Claude Code) does the thinking and writing. I need to know, from the sources, which of my three ideas hold up, which do not, and where Jev fails.

**My workspace (see the source "Workspace brief").** Claude Code runs it. Parts: a job radar and a job lead pipeline (Python, pull jobs and funding news, filter by title, write a digest), daily caps and lockouts for LinkedIn, X and Exa in code, writing checks (a de-slop scorecard, a humanizer), a plan-then-act rule set for Claude, hooks that save chat state, and records in YAML and JSONL. Today Claude makes every decision; nothing calls Jev yet.

**The three ideas, defined.**
1. **Front man.** Before Claude sees a request, Jev classifies it (query or task, which project, in scope or not) and checks every output Claude makes against fixed questions (rules broken, facts without a source, format). If Jev's confidence in its sorting is below a threshold, Claude sorts the request instead. A fail sends the output back to Claude with the failed question, at most twice, then to the human.
2. **CEO.** Jev routes every action: it handles a step itself when the step is a judgment over given text (classify a request, rank job leads, check a title, pick a skill or file), and calls Claude only when the step needs writing, planning or reasoning beyond the given text. When Jev's confidence is below a threshold, the step goes to Claude. Actions that send messages, spend money or delete files are never decided by Jev; they stay with fixed code rules and the human. Success is measured as Claude tokens and dollars saved per day against the same work done by Claude alone, with no drop in a labeled accuracy check.
3. **Build judge.** A build is any new or changed file before it goes live: a Python script, a rule file, a doc, a post draft. Jev answers fixed questions per type (for a script: does it read keys only from the environment, does it log every run, does it handle a failed call; for a draft: does every claim have a source, does it break a style rule). The scores combine in code with set weights; under the threshold (set from a labeled test set, not guessed) the file is blocked and goes back to Claude with the failed questions, at most twice, then to the human.

**Questions.**
1. For each idea: is there a source where someone built this or something close? What did they build, what worked, what broke?
2. What kinds of decisions does Jev get wrong, or should never be given (long state, many options, math, facts not in the state, open questions)? Quote the numbers given.
3. How should the handoff between Jev and a language model be decided: a confidence threshold, a fixed rule, or both? What thresholds do the sources use, and how were they set? How do sources measure the cost and time saved, and how much delay does a Jev check add per request?
4. How should questions to Jev be written so the answers are reliable (yes or no versus score versus choice, wording, how many at once)?
5. What should a judge built on Jev check for a code file or a written draft, and how do sources keep its pass rate honest (labeled test sets, calibration)?

**Answer format.** Bullets under each question number. Every claim gets a citation. If the sources do not cover something, write "not in sources" rather than guessing. End with: the three ideas, each marked holds, partly or fails, with one line of reason.


