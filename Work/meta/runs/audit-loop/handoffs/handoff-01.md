# Handoff 01: Claude and ChatGPT audit loop

## 1. Header
- Task: Claude and ChatGPT audit loop, follow-up after its first real use. Item A1.
- Round: 1. Date: 2026-12-22. Written by Claude (worker) after running the loop on PR 8. Sources used: handoff-00, the diff of this branch against `origin/main`, ChatGPT's reply to the PR 8 audit (local copy), the saved copy of the live Instructions text. Not seen: ChatGPT's internal view of its attachments.
- Previous handoff: `handoff-00.md` in this folder (round 0, merged in pull request 9). Related: the PR 8 handoffs in `Work/gtm/runs/secfix/handoffs/` on the PR 8 branch.
- Version under review: branch `tooling/chatgpt-loop-followup-2026-12-22`, commit in section 8.
- Audit type: full context. No audit of this round has been done yet. Roles: Claude builds, fixes and pushes; ChatGPT audits and returns exact before and after text; Rahul decides section 16. See `.claude/skills/handoff-audit/SKILL.md` and `Work/meta/chatgpt/auditor-guide.md`.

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
- Goal: unchanged from round 0. Claude and ChatGPT share the same repo and context and have defined roles, so audits stop re-finding old bugs and the final pushed output is correct. This round closes the gaps the first real use showed.
- Done for this round: the repo holds the live Instructions text, the expected Sources list and the browser procedure, and the guide says how a reply must open and how the next handoff is returned.
- Stopping rule (default from the skill, unchanged): one audit with no critical or major defects, minor fixes with one targeted independent recheck, then stop. Status: the recheck of this round's fixes (B13 to B17) has not been done. Rahul approved merging now and continuing afterwards.

## 5. Work items and live state
| ID | Name | Round | Version | Status | Waits on |
| --- | --- | --- | --- | --- | --- |
| A1 | Audit loop setup and follow-up | 1 | see section 8 | built, merge approved, recheck of B13 to B17 not done | section 16 question 1 |

Not part of this pull request: the PR 8 work (B107 returned, B11, P06 and B100). It continues afterwards on its own branch. Those IDs are from PR 8's bug log; B11 there is not B11 in section 13 here.

## 6. Background and terms
- ChatGPT has no hooks, plugins or runnable skills. It can read the connected repo and the project instructions and sources.
- PR 8 audit session: Claude skipped the handoff skill, gave ChatGPT a blind prompt, pasted unchecked fixes, and ChatGPT re-found old bugs. Stale project files (31 Dec deadline) also fed ChatGPT wrong context.
- Terms: handoff = one file per round carrying full context. Bug log = section 13. Pre-audit check = `scripts/pre-audit-check.sh`. Sources = files uploaded to the ChatGPT project.
- Live text: what is saved in the Instructions field of the ChatGPT project. The repo copy is `Work/meta/chatgpt/project-instructions.md`, below its own FIXED section and divider line.

## 7. How the work was done
1. Ran the loop on PR 8 in the Orca browser: gave ChatGPT the handoff with the one-line prompt and read its reply.
2. Noted what the run showed was missing: no commit or branch in the reply, the next handoff only as a download, and no written browser procedure or Sources list.
3. Updated the project Instructions. The first Save failed with no message because the text was over the field limit of 8,000 characters. Shortened the text, saved again, then closed and reopened the settings to confirm it persisted.
4. Copied the live text into the repo, wrote the two new files, added step 0 to the guide and rule 9 to the skill, committed and pushed.
5. Wrote this handoff and ran the pre-audit check.

## 8. Where the work lives
- Repo `Rahul0406-mine/rahul-workspace`, branch `tooling/chatgpt-loop-followup-2026-12-22`, based on `origin/main` at `bd7cd7f6` (merge of pull request 9). Work commit: `8fe3efe500e451c7276216cf83afd493773d8acf`. This handoff is in the next commit on the same branch. The pull request is opened after this file is committed, so its number is not here.
- Files changed: `.claude/skills/handoff-audit/SKILL.md`, `Work/meta/chatgpt/auditor-guide.md`, `Work/meta/chatgpt/project-instructions.md`, `Work/meta/chatgpt/sources-expected.md` (new), `Work/meta/chatgpt/talk-to-chatgpt.md` (new), and this handoff (new).
- ChatGPT project "Workspace": the Instructions field holds the live text. Expected Sources: 12, listed in `sources-expected.md`, with three removed on purpose.
- Local only and may vanish: `/tmp/gptsync/`, which holds the saved live text, earlier versions and ChatGPT's replies (B18).
- Unreachable for ChatGPT: the live settings screen, local files, the command line.
- Side effects: unrelated uncommitted changes in the working tree (`NOW.md`, `sharp-analysis`, timeline, content folders, Secfix run files, a docx) were left alone and not committed.

## 9. The work under review
Manifest, all in the branch; read them in the repo at the commit above:
- `Work/meta/chatgpt/project-instructions.md`: the live Instructions text.
- `Work/meta/chatgpt/auditor-guide.md`: new step 0.
- `Work/meta/chatgpt/sources-expected.md`: expected and removed Sources.
- `Work/meta/chatgpt/talk-to-chatgpt.md`: browser steps, wait times, character limit.
- `.claude/skills/handoff-audit/SKILL.md`: new rule 9 in the working loop section. FIXED section untouched.

## 10. Changes this round
What the PR 8 audit run showed:
- ChatGPT's reply lacked the commit and branch it had inspected (B13).
- It returned its next handoff as a download link, not as text (B14).
- The repo copy of the Instructions differed from the live field (B15).
- The Instructions field holds at most 8,000 characters. Above that, Save stays disabled with no message, so the first update failed silently (B16).
- Nothing written said how to drive the browser tab or which Sources to expect (B17).

What changed:
- `project-instructions.md` now equals the live field text, about 7,800 characters, verified as persisted.
- `auditor-guide.md` step 0: a reply opens with repository, branch and commit SHA, and the next handoff is returned as text.
- New `sources-expected.md`: 12 Sources, three removed on purpose.
- New `talk-to-chatgpt.md`: browser steps, wait times, character limit.
- Skill rule 9 points to these files.

## 11. Decisions and assumptions
- D1: ChatGPT Instructions edited in place, not replaced, so Rahul's earlier rules stay. Claude changed the 31 Dec goal, the "local workspace is source of truth" line and the authority list. Rahul asked for the setup; he approved Sources changes. Not confirmed line by line.
- D1 confirmed by Rahul Dec 22.
- D2: No second checklist for ChatGPT; the guide in the repo is its skill equivalent (ChatGPT recommended this).
- D3: The skill and template section 2 say the auditor "fixes" bugs. For ChatGPT this means exact before and after text. The clarification is in the new section, not the FIXED text (Rahul's). Whether to amend the FIXED text is section 16.
- D4: The project handoff is not updated in this pull request, because `Work/meta/handoffs/project-handoff.md` exists only on PR 8's branch and editing it here would conflict. Assumption: add the PR 9 row after PR 8 merges. This departs from R1 until done; flagged in section 16.
- Assumption: ChatGPT's access through its GitHub connection stays read-only by agreement, not by permission.
- Round 1, D4 still holds: `Work/meta/handoffs/project-handoff.md` is still only on PR 8's branch, so it is not updated here either. When PR 8 merges, add rows for pull request 9 and for this one (B10).
- Round 1, D5: the Instructions text stays under 8,000 characters, so any addition needs a cut elsewhere.
- Round 1, assumption: ChatGPT will follow step 0 of the guide. No audit has run since it was added.

## 12. Verification and known limits
- Repo text against the saved copy of the live field: the text below the divider in `project-instructions.md` equals `/tmp/gptsync/live-final.txt` exactly, 7,834 characters (Claude, Dec 22). The whole repo file is longer because of its own header.
- Persistence: settings closed and reopened after Save, text still there (Claude, Dec 22).
- Not verified: B13 to B17 have had no independent check, and no new ChatGPT reply has tested step 0.
- B08: no independent check result was available for this round, so its status is unchanged.
- B11: a saved local output shows the script passing on PR 8's `handoff-04.md` with 128 bug rows. Its status is left open here until that is recorded and checked with the PR 8 work.
- Limit: ChatGPT cannot verify its own settings screen, and cannot run the script.
- Roll back: revert this branch's commits. The Instructions field must be changed back by hand in the browser.
- Pre-audit check on this handoff: pass, 18 bug rows (Dec 22).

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
| B13 | A1 | ChatGPT's PR 8 audit reply did not name the commit and branch it inspected | process defect | minor | Claude, round 1 | fixed unverified | Guide step 0 and skill rule 9: reply opens with repository, branch and commit SHA | none yet |
| B14 | A1 | ChatGPT returned its next handoff as a download link, not as text | process defect | minor | Claude, round 1 | fixed unverified | Guide step 0: next handoff returned as text in the reply | none yet |
| B15 | A1 | Repo copy of the Instructions differed from the live field | work defect | minor | Claude, round 1 | fixed unverified | `project-instructions.md` replaced with the live text; compared by Claude, section 12 | none yet |
| B16 | A1 | The 8,000 character limit of the Instructions field was unknown; the first save failed silently | environment | major | Claude, round 1 | fixed unverified | Text cut to about 7,800 and persistence confirmed by reopening; limit written in `talk-to-chatgpt.md` | none yet |
| B17 | A1 | No written procedure for driving the ChatGPT browser tab, and no expected Sources list | process defect | minor | Claude, round 1 | fixed unverified | New `talk-to-chatgpt.md` and `sources-expected.md`; skill rule 9 points to them | none yet |
| B18 | A1 | Conversations with ChatGPT are not logged in the repo; replies were kept only in `/tmp/gptsync`, local and temporary | process defect | minor | Claude, round 1 | open | Owner question in section 16 | none |

## 14. Dropped-rules check
| Rule | Where it appears |
| --- | --- |
| R1 | `CLAUDE.md` FIXED section; this handoff is committed in the same pull request before the merge. Project handoff row still open (B10) |
| R2 | `CLAUDE.md`; guide "Old bugs" and step 3; skill rule 7; B01 to B12 kept with their IDs |
| R3 | `CLAUDE.md` FIXED section; skill "Roles" and rules 4 and 5; guide steps 7 and 8 |
| R4 | Guide FIXED section; `talk-to-chatgpt.md` FIXED section; memory note |
| R5 | `CLAUDE.md`; `NOW.md`; live Instructions text; `anchor-read-first.md` as listed in `sources-expected.md` |
| R6 | FIXED sections in the guide, `project-instructions.md`, `sources-expected.md`, `talk-to-chatgpt.md` and the skill; sections 2 and 3 here |
| R7 | Skill step 2; guide FIXED section; `talk-to-chatgpt.md` FIXED section and step 3 |
| R8 | Pull request and merge done on Rahul's approval of Dec 22 (section 16) |

## 15. Round result and next step
- A1: 6 bugs logged this round, B13 to B18. Five are fixed unverified, one is open. Statuses of B01 to B12 are unchanged.
- Next for an auditor: read this handoff and do one targeted check of B08, B09, B12 and B13 to B17 against the repo. No full audit needed.
- Next for the work: continue PR 8 on its own branch. Its next audit is the first test of guide step 0 (B13, B14).

## 16. For the owner
Answers so far:
- Round 0, questions 1 to 5: all yes (Dec 22), see `handoff-00.md` section 16.
- Merge of this pull request: approved Dec 22, "for now merge, we will work on this afterwards".

Open question:
1. B18: log the ChatGPT conversations in the repo? Suggested place: `Work/meta/chatgpt/logs/`. (Waits on you.)
