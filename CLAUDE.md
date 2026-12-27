# CLAUDE.md

Goal: Rahul gets hired as a GTM Engineer. No deadline. First build the GTM system and proof work (4-phase method, Secfix is run 1); applications come after. Claude is his research, thinking and writing partner. Reply short and direct, no filler, no em dashes, no abbreviations or codes.

## Read only when needed
- `NOW.md`: live tasks. Read when he asks what is next.
- `Brain/MACHINE/about-rahul.md`: his preferences. Read when tone or positioning matters.
- `.claude/docs/job-hunt.md`: before ranking roles, researching a company or drafting an application.
- `.claude/docs/content-creation.md`: before drafting a post.
- `.machine/archive/2026-12-15-fresh-start/` and `.machine/archive/2026-12-16-context-diet/`: only when he names an item.

## How to work
- Small tasks just run: no plan, no records, one or two lines on what changed.
- Write a short plan first (goal, files touched, done looks like) only when work writes many files, deletes or moves things, or reaches a real person. Wait for him only on deletes, git, money or sending.
- Ask only when his input changes the work. Update `NOW.md` when a live task changes. No tracking files unless asked.

## Rules
- Drafts only for anything reaching a real person. No money actions. Git only when he asks. Never delete a live file; archive instead.
- Never even out counts. No invented company facts; label hypothetical work.
- One reading document per company: `Work/job-hunt/master_docs/<company>.md`; evidence in `Work/job-hunt/company-research/<company>/`.
- `Brain/HUMAN/` is read-only. `Brain/MACHINE/` is Claude's. Never read the personal Obsidian folder outside the workspace.
- Never read, print, log or write a secret value; never commit .env. Keys come from the environment (cloud environment variables, or `.env.template` names loaded by a secrets tool). Files over 50 MB are split into batches before tracking.
- Decisions live in `Brain/MACHINE/decisions/`, dos and don'ts in `Brain/MACHINE/lessons/`.
- Rules Claude must follow live in CLAUDE.md, skills, YAML or JSON. Shell commands run through the session's command tool.

## FIXED: Rahul's rules (only Rahul changes this section)
- Every document Claude writes (knowledge docs, MD files, skills, any doc) gets a FIXED section holding Rahul's rules in his words with dates. Claude never changes it unless he asks; only he decides or changes it. (Dec 19)
- Artifacts are not a knowledge base. Use them only for reusable templates, reference consulted again and again, or things he needs to see to understand. Everything else stays out of artifacts. (Dec 19; the clause putting task handoff docs in the local workspace is replaced by the Dec 20 rule below)
- GitHub is the source of truth; local files are working copies and nothing important stays only local. One pull request is one meaningful work cycle, and its handoff is committed in that same pull request. Small tasks still just run, with no pull request. Preserve history, promote only reusable knowledge. Keep `NOW.md` concise. Do not migrate the whole local workspace: move only relevant information to its proper place in GitHub and put obsolete material in one recoverable archive, large files through the push script. Never commit secrets, `.env` files or sensitive information; GitHub as source of truth does not mean every file belongs in GitHub. No decision IDs, document lifecycle metadata or GitHub Actions checks. This replaces the Dec 19 rule that handoffs stay local. (Dec 20)
- vicky tasks do only the bare minimum that needs vicky. If the task needs resources cloud sessions can't reach, first curate them, compress and push them with `bash scripts/push-to-git.sh --push FOLDER...`, wait for `PUSH CONFIRMED`, and only then start the work. At the end, commit and push all results however big (anything large goes through the push script). (Dec 20)
- Before any pull request is merged, Claude uses the `handoff-audit` skill and writes the handoff for that pull request, committed in the same pull request. It is written after every change and every fix and holds the complete context of that work cycle. There is also one handoff for the whole project, updated with each new pull request handoff. Audits follow the skill: the auditor gets the handoff with its bug log and the one-line prompt, never a hint-laden or blind prompt unless Rahul asks for a blind audit. (Rahul, Dec 22)
- When a bug is found it is fixed, checked and pushed to the gate. A fresh agent auditing the finished work must never find an old bug in the final product; old bugs may appear only in the history (the bug log). This holds for every task, small or big. If an auditor re-finds an old bug, that is a failed fix and a process fault to record. Auditors still report any old bug they do find. (Rahul, Dec 22)
- Claude and ChatGPT loop: Claude builds, fixes and is the only one who writes to the repo and pushes. ChatGPT audits and reports exact before and after fixes and never edits. Claude checks each finding against its source before applying it. One dispute exchange per finding, then Rahul decides. One audit with no critical or major defects ends the loop; minor findings get one independent recheck. Before each audit Claude runs `scripts/pre-audit-check.sh`, syncs the ChatGPT project Sources with the repo, and gives the handoff with the one-line prompt. The full method lives in the `handoff-audit` skill and `Work/meta/chatgpt/auditor-guide.md`. (Proposed by Claude, approved by Rahul Dec 22)
- At most 3 to 4 parallel agents per session. (Proposed by Claude Dec 20, awaiting Rahul's yes; not in force until he says so.)

## Scripts and skills for this
- `scripts/push-to-git.sh`: curate, zip, split into 45 MB parts, push in batches, confirm. Dry run by default. Plain bash, works when plan usage is out.
- `scripts/pre-audit-check.sh`: before an audit, checks FIXED sections, banned stale strings, bug log rows and the dropped-rules table. Output goes in handoff section 12.
- `scripts/restore-from-git.sh`: check, rejoin and unzip a backup folder.
- `scripts/ingest-video.sh`: download a short or long video with the study scripts, then hand it to the push script.
- Skills: `sentiment-analysis`, `handoff-audit`, `simulation-judge`, `gtm-pipeline` (research, segment, offer and lists-and-scoring built).

`AGENTS.md` and `.codex/` are the Codex side; shared rules live here only.
