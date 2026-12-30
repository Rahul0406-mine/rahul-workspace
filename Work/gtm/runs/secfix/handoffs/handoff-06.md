# Handoff 06: Secfix run 1, grouping and offer (v2.1)

## 1. Header
Round 0, 2026-12-27. Written by Claude, the worker. Previous: handoff-05.md, which covers the older method. Full context.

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
R1. "newer, approved": the v2.1 research is the live run. R2. "approve groups". R3. "go, and push it": keep the drafts provisional, park B's free offer, walkthrough on A only. (All Rahul, 2026-12-27.) Plus the FIXED section of `.claude/skills/gtm-pipeline/SKILL.md`.

## 4. Goal, done, and stopping rule
Proof work for a GTM Engineer job: hypothetical Secfix run. Done when steps 5 to 10 are written and gated. Stop when a round finds no new critical or major bugs.

## 5. Work items and live state
S1, grouping and offer, round 0, drafted; two checks fail.

## 6. Background and terms
A: asked for a certificate, no platform yet. B: bought a platform, work still theirs. Both provisional.

## 7. How the work was done
Grouping and first ranking by Claude; second ranking by a separate agent from evidence summaries; offer part by a separate agent; walkthrough by a fresh agent.

## 8. Where the work lives
Repo rahul-workspace, `Work/gtm/runs/secfix/01-understand/`, `register.md`.

## 9. The work under review
See the register and the pull request diff. Start with `gate-pack.md`.

## 10. Changes this round
Original work.

## 11. Decisions and assumptions
Category mode (Claude). Older method kept as history.

## 12. Verification and known limits
The offer drafts were not reviewed line by line by Claude's main session. Nothing is user tested. The offer agent used web searches.

## 13. Bug log
B1 open: no claim is shown to beat the current alternative (step 8). B2 open: free-resource audit partial for A. B3 fixed unverified: reply range contradicted "promise the high date" in magnet-A.md.

## 14. Dropped-rules check
R1 to R3 kept.

## 15. Round result and next step
No audit run. Next: Rahul chooses first tests or fixing B1 and B2.

## 16. For the owner
Start step 11 first tests, or fix B1 and B2 first?
