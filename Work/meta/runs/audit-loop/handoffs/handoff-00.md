# Handoff 00: Claude and ChatGPT audit loop

## 1. Header
- Task: set up the Claude and ChatGPT audit loop (roles, check script, ChatGPT instructions and guide, CLAUDE.md rule). Item A1.
- Round: 0 (original work). Date: 2026-12-22. Written by Claude (worker). Sources used: the PR 8 audit session transcript, the repo, the ChatGPT project settings and two ChatGPT replies in the project chat "Workspace". Not seen: ChatGPT's internal view of its attachments.
- Previous handoff: none for this task. Related: `Work/gtm/runs/secfix/handoffs/handoff-04.md` (PR 8).
- Version under review: branch `tooling/handoff-rules-2026-12-22`, commit in section 8.
- Audit type: full context. ChatGPT already did a targeted recheck of three files (section 12). Roles: Claude builds, fixes and pushes; ChatGPT audits and returns exact before and after text; Rahul decides section 16. See `.claude/skills/handoff-audit/SKILL.md` and `Work/meta/chatgpt/auditor-guide.md`.

## 2. FIXED: audit protocol
Copied word for word from `.claude/skills/handoff-audit/template.md` section 2 (version 3, approved by Rahul Dec 20). Not reproduced here to avoid drift; the template in GitHub is the authoritative copy. Dropping it from an auditor's reading is a bug.

## 3. FIXED: owner rules for this task
| ID | Rule | Reason | Source and where recorded | Date |
| --- | --- | --- | --- | --- |
| R1 | Before any pull request is merged, write its handoff with the handoff-audit skill, committed in the same pull request. One project handoff is updated each time. | Reason not given | Rahul's words, `CLAUDE.md` FIXED section | Dec 22 |
| R2 | A fixed bug is never found again in the final product. Old bugs live only in the bug log. A re-found bug is a failed fix and a process fault. | Reason not given | Rahul's words, `CLAUDE.md` FIXED section | Dec 22 |
| R3 | Claude builds, fixes and is the only writer. ChatGPT audits and never edits. One dispute exchange per finding. One audit with no critical or major defects ends the loop. | Claude and ChatGPT must have defined roles and talk to each other to reach a corrected final output | Proposed by Claude, approved by Rahul ("yes, approved"); `CLAUDE.md` FIXED section | Dec 22 |
| R4 | "Have a chat with chatgpt" means talk to it in the Orca browser at chatgpt.com in the project "Workspace", where the GitHub repo is connected. | Reason not given | Rahul's words in chat; memory note | Dec 22 |
| R5 | No deadline. Build the GTM system and proof work first. | Reason not given | `CLAUDE.md`, memory note "No job deadline" | Dec 22 |
| R6 | Every document Claude writes gets a FIXED section holding Rahul's rules in his words with dates. | Reason not given | `CLAUDE.md` FIXED section | Dec 19 |
| R7 | The auditor gets the handoff with its bug log and the one-line prompt, never a blind or hint-laden prompt unless Rahul asks. | Reason not given | `CLAUDE.md` FIXED section | Dec 22 |
| R8 | Git, push and pull request actions only when Rahul asks. | Reason not given | `CLAUDE.md` rules | standing |

## 4. Goal, done, and stopping rule
- Goal: Claude and ChatGPT share the same repo and context and have defined roles, so audits stop re-finding old bugs and the final pushed output is correct. Serves the Workspace project, which supports Job Hunt and Content Creation.
- Done: roles, rules, script, ChatGPT instructions, sources and guide are in place; ChatGPT can read them in the repo; one targeted recheck passes.
- Stopping rule (default from the skill, accepted by ChatGPT): one audit with no critical or major defects, minor fixes with one targeted independent recheck, then stop. Status: met for setup. Next use is on real work (PR 8).

## 5. Work items and live state
| ID | Name | Round | Version | Status | Waits on |
| --- | --- | --- | --- | --- | --- |
| A1 | Audit loop setup | 0 | see section 8 | done, merge pending | section 16 |

## 6. Background and terms
- ChatGPT has no hooks, plugins or runnable skills. It can read the connected repo and the project instructions and sources.
- PR 8 audit session: Claude skipped the handoff skill, gave ChatGPT a blind prompt, pasted unchecked fixes, and ChatGPT re-found old bugs. Stale project files (31 Dec deadline) also fed ChatGPT wrong context.
- Terms: handoff = one file per round carrying full context. Bug log = section 13. Pre-audit check = `scripts/pre-audit-check.sh`. Sources = files uploaded to the ChatGPT project.

## 7. How the work was done
1. Read the PR 8 session and listed five failures: skipped skill, stale sources, unchecked pasted fixes, no stopping rule, dropped-rules table missing a rule.
2. Wrote the loop section in the skill (not in its FIXED section), the check script, the ChatGPT guide and instructions, and a proposed CLAUDE.md wording. Rahul approved; wording applied to `CLAUDE.md`.
3. In the Orca browser: saved new project Instructions (backed up the old text), removed stale Sources, uploaded a corrected `anchor-read-first.md`.
4. Chat with ChatGPT: sent the full text, it replied with gaps, Claude applied them, ChatGPT verified at commit `11e7b089`, Claude fixed four more findings, ChatGPT passed a targeted recheck at `44dcfbbc`.
5. Checked ChatGPT's script finding against the real section 13 table in `handoff-04.md` (status is column 8, exact values).

## 8. Where the work lives
- Repo `Rahul0406-mine/rahul-workspace`, branch `tooling/handoff-rules-2026-12-22`, pull request 9. Rechecked commit by ChatGPT: `44dcfbbc3d1af3a2e3b1fcac4d34c55c6c00abae`. This handoff and the file fixes after it are in the later commit on the same branch (see pull request).
- Files: `CLAUDE.md`, `.claude/skills/handoff-audit/SKILL.md`, `scripts/pre-audit-check.sh`, `Work/meta/chatgpt/` (guide, instructions, obsolete proposal note), this handoff.
- ChatGPT project "Workspace": Instructions field (text equals `new3.txt` backed up in `/tmp/gptsync/`, local only and may vanish; the repo copy is `project-instructions.md`, which is a shorter version). Old Instructions backup is `/tmp/gptsync/old.txt`, local only.
- Sources sync done Dec 22: removed `anchor-workspace-rules-CLAUDE.md`, `update-2026-12-12-baseline-updates.md`, `current-state.md`, old `anchor-read-first.md`; uploaded corrected `anchor-read-first.md`. Archive copies are in `.machine/archive/2026-12-15-fresh-start/`.
- Unreachable for ChatGPT: the live ChatGPT settings screen, local files, the command line.
- Side effects: uncommitted unrelated changes (`NOW.md`, `sharp-analysis`, timeline, Secfix run files, content folders) were left alone and not committed. PR 8 is a separate branch touching `Work/meta/handoffs/project-handoff.md`.

## 9. The work under review
Manifest, all in the branch: `CLAUDE.md` (two added lines), `.claude/skills/handoff-audit/SKILL.md` (new section "Claude and ChatGPT working loop (v2)", FIXED text untouched), `scripts/pre-audit-check.sh` (four checks), `Work/meta/chatgpt/auditor-guide.md`, `Work/meta/chatgpt/project-instructions.md`, `Work/meta/chatgpt/proposed-claude-md-rules.md` (marked approved and applied). Read them in the repo at the commit above.

## 10. Changes this round
None, original work. (Fixes made after ChatGPT's findings are in section 13.)

## 11. Decisions and assumptions
- D1: ChatGPT Instructions edited in place, not replaced, so Rahul's earlier rules stay. Claude changed the 31 Dec goal, the "local workspace is source of truth" line and the authority list. Rahul asked for the setup; he approved Sources changes. Not confirmed line by line.
- D1 confirmed by Rahul Dec 22.
- D2: No second checklist for ChatGPT; the guide in the repo is its skill equivalent (ChatGPT recommended this).
- D3: The skill and template section 2 say the auditor "fixes" bugs. For ChatGPT this means exact before and after text. The clarification is in the new section, not the FIXED text (Rahul's). Whether to amend the FIXED text is section 16.
- D4: The project handoff is not updated in this pull request, because `Work/meta/handoffs/project-handoff.md` exists only on PR 8's branch and editing it here would conflict. Assumption: add the PR 9 row after PR 8 merges. This departs from R1 until done; flagged in section 16.
- Assumption: ChatGPT's access through its GitHub connection stays read-only by agreement, not by permission.

## 12. Verification and known limits
- Script test (Claude): sample handoff with one valid and one invalid status row flagged only the invalid one. Missing file returns exit code 2. Not yet run on a real handoff.
- ChatGPT static review at `11e7b089` (4 findings), targeted recheck at `44dcfbbc`: pass on three files. ChatGPT did not execute the script.
- Limit: ChatGPT cannot verify its own project settings screen; Claude read the saved Instructions back and confirmed no "31 Dec 2026" text.
- Limit: ChatGPT still sees a cached `/mnt/data/current-state.md` in the old chat only.
- Roll back: revert the branch commits; restore Instructions from `/tmp/gptsync/old.txt` (local only, so copy it to the repo if wanted).
- Pre-audit check on this handoff: pass, 12 bug rows (Dec 22).

## 13. Bug log
| ID | Item | What is wrong | Kind | Severity | Found | Status | Fix or note | Checked by |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| B01 | A1 | Project Instructions held the 31 Dec 2026 deadline and "local workspace is the source of truth" | work defect | major | Claude, round 0 | fixed verified | Instructions rewritten and read back | Claude; ChatGPT recheck read the repo copy only |
| B02 | A1 | Stale Sources fed ChatGPT old rules: `anchor-workspace-rules-CLAUDE.md`, baseline update, `current-state.md` (Dec 12), `anchor-read-first.md` (31 Dec) | work defect | major | ChatGPT, round 0 | fixed verified | Removed, corrected `anchor-read-first.md` uploaded; ChatGPT confirmed the file text | ChatGPT |
| B03 | A1 | Status check accepted any row containing a valid status word | work defect | major | ChatGPT | fixed verified | Column 8 exact match; sample test | ChatGPT (static) |
| B04 | A1 | Script ignored a missing base ref or `HEAD` | work defect | minor | ChatGPT | fixed verified | Two checks, exit 2 | ChatGPT (static) |
| B05 | A1 | Guide understated ChatGPT's repo access | work defect | minor | ChatGPT | fixed verified | Access line replaced | ChatGPT |
| B06 | A1 | Guide step 2 and instructions said the auditor fixes or re-reports bugs, conflicting with a read-only role | work defect | minor | ChatGPT | fixed verified | Reworded in guide and `project-instructions.md` | ChatGPT |
| B07 | A1 | FIXED check was noisy: flagged unrelated untracked files, and the script flagged itself as a banned-string hit | work defect | minor | Claude | fixed verified | Scope limited to the task folder; script and skill excluded | Claude only |
| B08 | A1 | `proposed-claude-md-rules.md` still said "not in force" after approval | work defect | minor | Claude | fixed unverified | Header note added in this pull request | Claude only, not independent |
| B09 | A1 | Skill FIXED text and template section 2 say the auditor fixes bugs, conflicting with a read-only ChatGPT | process defect | minor | ChatGPT | fixed unverified | Rahul answered yes Dec 22: owner note added to template section 2 and a bullet to the skill FIXED section (both dated Dec 22, his approval) | none yet |
| B10 | A1 | Project handoff not updated in this pull request (R1) | process defect | minor | Claude | awaiting owner | Rahul answered yes Dec 22 to a follow-up after PR 8 merges; not yet done, PR 8 still open | none |
| B11 | A1 | Script not yet run on a real handoff | environment | minor | Claude | open | First real use: PR 8 `handoff-04.md` | none |
| B12 | A1 | Dec 22 rule not in `anchor-decisions-live.jsonl` (ChatGPT's copy ends at DEC-282) | out of scope | minor | ChatGPT | fixed unverified | Rahul answered yes Dec 22: decision file `Brain/MACHINE/decisions/2026-12-22-claude-chatgpt-audit-loop.md` (no ID, per rule). ChatGPT's uploaded ledger copy is unchanged | none yet |

## 14. Dropped-rules check
| Rule | Where it appears |
| --- | --- |
| R1 | `CLAUDE.md` FIXED section; skill order of work; PR 9 carries this handoff. Project handoff row open (B10) |
| R2 | `CLAUDE.md`; guide "Old bugs" and step 3; skill rule 7 |
| R3 | `CLAUDE.md` FIXED section; skill "Roles" and rules 4 and 5; guide steps 7 and 8 |
| R4 | Guide FIXED section; memory note |
| R5 | `CLAUDE.md`; `NOW.md`; ChatGPT Instructions and `anchor-read-first.md` corrected |
| R6 | Guide has a FIXED section; skill unchanged FIXED section; this handoff sections 2 and 3; new files checked by the script |
| R7 | Skill step 2; guide FIXED section |
| R8 | Push and pull request were done only after Rahul said "yes push it" and "yes open the pull request" |

## 15. Round result and next step
- A1: setup complete under the stopping rule. Found and fixed 7 defects; 2 awaiting owner, 1 open, 1 unverified, 1 won't fix.
- Next for an auditor: read this handoff, check B08 and B10 and the guide against the repo. No full audit needed.
- Next for the work: use the loop on PR 8's real audit; run the script on `handoff-04.md` (B11).

## 16. For the owner
Answers, Dec 22: question 1 yes (merge), 2 yes, 3 yes, 4 yes, 5 yes. Questions as asked:
1. Merge pull request 9 after reading this? (Waits on you.)
2. B09: amend the FIXED wording in the skill and template section 2 so it says the auditor proposes exact fixes where it cannot edit, or keep the clarification only in the new section?
3. B10: after PR 8 merges, add the PR 9 row to `Work/meta/handoffs/project-handoff.md`. OK to do that as a small follow-up?
4. B12: add the loop rule to the decision ledger in the Dec 12 style, or leave it in `CLAUDE.md` only?
5. D1: confirm the Instructions edits (deadline, GitHub as source, authority list).
