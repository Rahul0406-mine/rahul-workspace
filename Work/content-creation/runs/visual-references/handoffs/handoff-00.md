# Handoff 00: GTM visual references

## 1. Header

Idea bank and content: GTM visual references (pull request 18). Round 0, 2026-12-27. Written by Claude from the pull request description and file list; not the agent that did the research. No previous handoff. Full context.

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

R1. Do not merge without Rahul's yes (standing workspace rule, CLAUDE.md). He approved on 2026-12-27: "do it", after Claude proposed retargeting to main and merging.

## 4. Goal, done, and stopping rule

Give Rahul examples of GTM visual styles and a weekly shortlist for one person. Done: one research file on main. Stop when a round finds no new critical or major bugs.

## 5. Work items and live state

V1, visual reference research, round 0, done. Nothing running or blocked.

## 6. Background and terms

Style library: the 266-style library in Work/content-creation/style-library. Style IDs and effort scores in the file refer to it.

## 7. How the work was done

Per the pull request description: external examples were opened and inspected through source pages or image previews, then matched to the closest library style.

## 8. Where the work lives

Repo rahul-workspace, branch content/visual-reference-research-2026-12-23, retargeted from content/style-library-real-art-2026-12-22 (already merged) to main.

## 9. The work under review

One new file, the 2026-12-23 GTM visual references and weekly style shortlist document (263 lines). Read it from the pull request diff.

## 10. Changes this round

None to the research file. This handoff added.

## 11. Decisions and assumptions

Retarget to main (Claude proposed, Rahul approved 2026-12-27).

## 12. Verification and known limits

Not verified on 2026-12-27: the content was not re-audited. Stated limit from the author: stored JPG and MP4 previews of the library were not rendered, so the shortlist rests on library metadata. Roll back by reverting the merge commit.

## 13. Bug log

None logged.

## 14. Dropped-rules check

R1 kept.

## 15. Round result and next step

No audit run. Next step: merge.

## 16. For the owner

None.
