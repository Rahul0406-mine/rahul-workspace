---
name: "source-command-github-review"
description: "github-review"
---

# source-command-github-review

Use this skill when Rahul types /github-review or asks for it by name. It is the Claude Code command `github-review`, kept in `.claude/commands/github-review.md`. Where the text below says $ARGUMENTS, use what Rahul wrote after the command name.

# /github-review

Grades the GitHub repos Rahul has starred. Run by hand only, when he says so.

## What it does

1. Run `python -I .machine/scripts/github-review.py fetch`. It lists starred repos that are not graded yet, plus repos tagged `regrade`, with their README text.
2. For each repo, read the README and give one tag:
   - `worth-it`: interesting and helpful for Job Hunt or Content Creation. Go in depth next (only when Rahul asks).
   - `useful`: helpful as a reference or method, no deep dive.
   - `regrade`: not clear yet. Read again later.
   - `skip`: not useful for us.
   Give one line of reason. For `worth-it` and `useful`, give the next step.
3. Save each verdict with `python -I .machine/scripts/github-review.py record <owner/repo> <tag> "<reason>" "<next step>"`.
4. Report: a short table of repo, tag, reason. Then the count with `status`.

## Deep dive

Only for `worth-it` repos, and only when Rahul asks. Read the parts of the repo that answer his question. Follow the `study` skill method: who already did it, what to copy, the one improvement.

## Rules

- Read only the README in the first pass. Never open the rest of a repo in the first pass.
- Never read a repo tagged `skip` or `useful` again unless Rahul asks.
- Grading only. Never star, unstar, fork, clone or contact anyone on GitHub.
