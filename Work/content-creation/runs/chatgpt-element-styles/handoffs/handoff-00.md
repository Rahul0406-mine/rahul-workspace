# Handoff 00: ChatGPT element styles, batch 1

## 1. Header

ChatGPT element styles, batch 1. Round 0, 2026-12-27. Written by Claude from the branch files; not the session that did the work. No previous handoff. Full context.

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

R1. "yes, add them to notion and merge both branches" (Rahul, Dec 27).

## 4. Goal, done, and stopping rule

Keep batch 1 results and the pack on main. Stop when a round finds no new critical or major bugs.

## 5. Work items and live state

ChatGPT element styles, batch 1, round 0, done.

## 6. Background and terms

Element iterations: brand element styles to choose from. Claude versions are in brand-textures/v2; ChatGPT versions in brand-textures/chatgpt-round-1.

## 7. How the work was done

A pack of five batches was built for ChatGPT; batch 1 was run and checked by Claude.

## 8. Where the work lives

Repo rahul-workspace, branch content/chatgpt-element-styles-2026-12-26.

## 9. The work under review

chatgpt-round-1: pack, scripts, batch 1 results and CHECK.md. Read the pull request diff.

## 10. Changes this round

This handoff added.

## 11. Decisions and assumptions

Batches 2 to 5 have no results in the repo.

## 12. Verification and known limits

Per CHECK.md: check.py passes. Not re-audited on Dec 27.

## 13. Bug log

B1 open: in lines-1 and lines-2 a leader line runs through text. B2 open: versions.csv and ChatGPT's report call two CC BY-SA sources public domain (corrected in Notion only). B3 open: files in parts/ are nearly whole pictures, not abstract patches.

## 14. Dropped-rules check

R1 kept.

## 15. Round result and next step

No audit run. Next step: merge.

## 16. For the owner

Run batches 2 to 5 or not?
