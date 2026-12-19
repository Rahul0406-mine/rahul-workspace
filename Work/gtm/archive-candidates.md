# Archive candidates (2026-12-19). The two "looks safe" rows were moved to `.machine/archive/2026-12-19-gtm-cleanup/` on 2026-12-19; nothing else moved.

| Candidate | What points at it | Note |
| --- | --- | --- |
| `Work/job-hunt/next-ten-companies*.md` (12 files) | 3 tracked files, the ones sampled are old chat records under `Work/Taplio Research/` | archived; chat records name the files without paths, left unchanged |
| `Work/Taplio Research/earlier-versions/` | 8 tracked files, including its README, maps and research notes, `Brain/MACHINE/timeline.md` | links would need updating |
| `company-research-`, `company-analysis-`, `company-presentation-recommended-final.yaml` | each other, and the generated pipeline maps in `Brain/MACHINE/pipelines/` | pick one chain |
| `.mcp.json.bak-2026-10-09` | `.gitignore` only | untracked |
| `.venv-jobtools-windows-old/` | `.gitignore`, one old chat record | untracked |
| `.claude/hooks/_windows-original/` | nothing | archived |
| `.claude/templates/handoff.template.md` | `close-check.py` and its old Windows copy | goes with that hook |
| `.claude/hooks/close-check.py` | **still live for Codex** (`.codex/hooks.json`); not in Claude settings | not a candidate until Codex stops using it |

References were searched in tracked files only. Obsidian links, global settings and scheduled jobs were not checked.

## Checklists: not restored, they look unused
In `.machine/archive/2026-12-15-fresh-start/.claude/checklists/`. No company research or master document file has changed since 2026-12-15, and `routing.yaml` and the commands do not name the job-hunt pipelines.

| Checklist | Named by |
| --- | --- |
| analysis-framework-definitions, analysis-jobs, analysis-prompts, company-story | company-analysis pipeline and its scripts |
| analysis-runtime, execution-economy | company-analysis, company-research |
| company-study | company research, analysis, presentation; `check-company-study.py`, `build-company-board.py` |
| company-study-recommended-final, company-research-gate | the recommended-final chain, `gate-report.py` |
| research-queries | company-research (both), `check-research-queries.py` |
| research-models, analysis-prompts-by-layer/, analysis-prompts-parts/ | no pipeline or script found |

Until they are restored, `test-analysis-runtime.py`, `test-analysis-execution-log.py` and `test-gate-checks.py` in `tools/checks/` fail on the missing files (they failed the same way before the move).

## Broken links in `.agents/skills/` (fixed 2026-12-19: skills restored from the context-diet archive)
anti-ai, caveman, caveman-commit, caveman-help, caveman-review, diagram-design, dump-to-tasks, excalidraw-drawing, install-repo, sharp-analysis, simulate-perspectives
