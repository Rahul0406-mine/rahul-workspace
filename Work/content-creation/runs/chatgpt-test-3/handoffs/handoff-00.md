# Handoff 00: ChatGPT test instructions and comparison method

## 1. Header

ChatGPT test instructions and comparison method. Round 0, 2026-12-27. Written by Claude from the branch files; not the session that did the work. No previous handoff. Full context.

## 2. FIXED: audit protocol

1. First fix every bug with status open in section 13, including bugs the worker logged in round 0, and show proof for each fix. For each bug marked disputed, weigh both sides and either confirm the fix or reopen the bug, with the reason; if it turns on something only the owner can decide, mark it awaiting owner and add it to section 16.
2. Check section 14 to make sure no rule in section 3 and no decision agreed in earlier rounds was dropped.
3. Then audit the current version for new bugs.
4. Try to fix every new bug you find.
5. Write the next handoff using this template. Copy sections 2 and 3 unchanged, except for changes the owner stated during this round, recorded as section 3 describes.

Don’t report bugs already in section 13, whatever their status; add new evidence to the existing entry instead. If you think an earlier fix is wrong, mark it disputed, give the reason, and don’t quietly undo it. If you think a fixed rule causes a problem, raise it in section 16 and keep following the rule.

Approved by the owner on Dec 20.

Owner note, Dec 22: where the auditor cannot edit files, "fix" means exact before and after text, applied by the session that ran the audit.

## 3. FIXED: owner rules for this task

R1. "merge the 4" (Rahul, Dec 27).

## 4. Goal, done, and stopping rule

The branch files are on main. Stop when a round finds no new critical or major bugs.

## 5. Work items and live state

ChatGPT test instructions and comparison method, round 0, done.

## 6. Background and terms

Part of the idea bank and content work; see NOW.md.

## 7. How the work was done

Compared the branch with main, found the files missing there, merged.

## 8. Where the work lives

Repo rahul-workspace, branch content/chatgpt-test-3-2026-12-24.

## 9. The work under review

COMPARE.md, HANDOFF.md and two check scripts under idea-bank/chatgpt-test-3. Read the pull request diff.

## 10. Changes this round

This handoff added.

## 11. Decisions and assumptions

None.

## 12. Verification and known limits

Merges cleanly. Code was not run or audited on Dec 27. Roll back by reverting the merge commit.

## 13. Bug log

None logged.

## 14. Dropped-rules check

R1 kept.

## 15. Round result and next step

No audit run.

## 16. For the owner

None.
