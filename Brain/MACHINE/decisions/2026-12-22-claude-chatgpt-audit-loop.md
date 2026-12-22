# 2026-12-22: Claude and ChatGPT audit loop
- Claude builds, fixes and is the only writer to the repo. ChatGPT audits and returns exact before and after text; it never edits.
- One dispute exchange per finding, then Rahul decides. One audit with no critical or major defects, plus one targeted recheck of minor fixes, ends the loop.
- The pre-audit check script runs before every audit; the ChatGPT project Sources are synced with the repo first.
- Where it lives: `CLAUDE.md` FIXED section, `.claude/skills/handoff-audit/SKILL.md`, `Work/meta/chatgpt/auditor-guide.md`. Handoff: `Work/meta/runs/audit-loop/handoffs/handoff-00.md`.
- Approved by Rahul Dec 22. Recorded here and not in the ChatGPT decisions file, per the no-decision-IDs rule.
