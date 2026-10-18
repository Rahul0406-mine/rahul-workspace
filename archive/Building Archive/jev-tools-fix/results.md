# Jev tools: fix and test results

Tested 2026-10-16 on 24 prompts (19 of Rahul's real past prompts, 5 written). Labels for the right model and the right docs are Claude's, written in `tests/test-set.json` with a reason beside each. Rahul can overrule any label.

## Summary

| Tool | Job | Works? | Score |
|---|---|---|---|
| jev-router | Picks Haiku, Sonnet or Opus per prompt | Runs end to end, but its picks are poor | Jev picked the right model on 8 of 24; too cheap on 15, too strong on 1 |
| jev-rules | Picks which workspace docs Claude gets | Yes, in a real session too | 20 of 24 before the fix, 23 to 24 of 24 after |
| claude-jev compaction | Keeps the rows that matter at compaction | Yes, on one real transcript | Kept Rahul's constraint, the approved plan and the last prompt; cut 72 percent |
| claude-jev off switches | Router, subagent picker and rule checker stay off | Yes | No router log after two real runs |
| Agent and skill picker | Picks agents or skills | Not built | Gap: nothing uses Jev for this yet |

## Model router (jev-router)

**End to end.** Two real `jev-claude -p` runs: the proxy started, Jev answered in about 350 milliseconds, the request was rewritten and served. "What is 2+2" went to Haiku. "Use opus for this" went to Opus (the override works).

**Flaw 1: old models.** In both runs the account model list was not fetched, so jev-router fell back to its built-in ids: Haiku 4.5 (`claude-haiku-4-5-20251001`), Sonnet 5 and Opus 5. The current models are Haiku 5.5, Sonnet 5.5 and Opus 5.5 (both checked as served on this account). Fix staged: `jev-router-model-ids.patch`. It changes jev-router's code, so it waits for Rahul's yes.

**Flaw 2: Jev picks too cheap.** Run with the 5.5 models offered, Jev picked:

- Haiku for 13 of the 21 prompts labelled Sonnet or Opus, and Sonnet for 2 of the 5 labelled Opus. It picked Haiku for "which models to pick for the council, consider the cost" and "what would a hiring manager want in a portfolio".
- Haiku with confidence 0.97 for installing the Composio command line tool and logging in.

Its question is written for coding work ("Pick the cheapest exact model that can fully complete this coding request"). Most of Rahul's prompts are research, judgment and writing, so the question fits them badly.

**Flaw 3: in this workspace it may never switch down from Opus.** The router starts each conversation on Opus. It refuses to switch to a cheaper model once the conversation is over 20,000 tokens, because a switch rebuilds the prompt cache. A scratch project with only CLAUDE.md measured about 7,600 tokens on the first turn. A real workspace session adds memory, the skills list and hook output, and one recent session measured about 25,000 tokens before the first reply. If a real session starts over 20,000 tokens, every pick stays Opus and the trial week measures nothing. The first interactive line in `~/.jev-claude.log` shows `ctx~` and settles this.

**Low confidence.** When Jev is unsure (under 0.3), the router keeps the current model. That happened on 6 of 24 prompts.

## Doc picker (jev-rules)

**Before the fix (live pointer files), two runs, 20 of 24 each time:**

- git was sent for "so is the work completed?" and "what is next" (its description said "what is saved to the repo").
- tools was sent for the job pipeline diagram prompt.
- job-hunt was missed on the GTM research prompt (SaaS and B2B).

**After the fix (staged in `jev-map/`), three runs: 23, 23 and 24 of 24.** One prompt sits near the 0.6 cut-off and flips between runs (job pipeline diagram or GTM research missing job-hunt). Extra picks dropped from 3 to 0.

**Real session.** In a fresh `jev-claude -p` run, the hook fired and wrote `~/.jev-rules.log`. That proves the plugin loads once Claude Code is restarted.

**Edit check: idle by design.** Its before-edit hook only judges rules in `.claude/jev-rules/`, a folder we do not use. Pointer files are judged on prompts only. It costs one quick Node start per edit and does nothing.

## Compaction (claude-jev)

Ran its own selection on the transcript of the remove-status-line chat (81 blocks, 30,415 characters):

- It kept 26 blocks and 8,504 characters (72 percent smaller) in 0.55 seconds.
- Kept in full: Rahul's constraint "don't change anything else with what we built" (scored 0.97 as a constraint), the approved plan text, and the last prompt "undo everything".
- Dropped: most tool results (file listings, settings dumps). They can be read again.
- Not checked: a live `/compact` in a session, and whether our state.yaml restore still runs after it. That needs a session started with `jev-claude -d`.

## Still unverified

- Whether interactive `jev-claude` fetches the model list (print mode does not).
- The real first-turn context size in this workspace (Flaw 3).
- A live `/compact` with claude-jev.

## Not fixed, by choice

- The jev-router question and its 20,000 token rule: the decision is to run jev-router as it is for the week, so changing its judgment would spoil the trial. These findings go to the 2026-10-23 review.
- claude-jev's hooks still start Node on every shell command even with features off (about 0.25 to 0.45 seconds each). Only an edit to the plugin's files fixes this, and an update would overwrite it.
