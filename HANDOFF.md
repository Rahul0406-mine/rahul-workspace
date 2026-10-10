---
created: 2026-08-02T17:11
updated: 2026-10-10T18:00
---
# HANDOFF

## Projects

### Job Hunt
State: no company playbook in progress. Goal updated 2026-10-09: GTM Engineer role only, remote or on site but focus more on remote, pay not a criterion.

| Task | Status | Next step |
| --- | --- | --- |
| Job radar | Built, runs | Run `python -I Work/job-radar/radar.py` daily, 09:00 to 22:00 |
| Assivo pilot (`Work/playbooks/assivo/`) | Status unknown | Rahul says where it stands |
| JobsPipe API key | Needs rotating | Rahul rotates it |
| Google search through opencli | Fails with "Navigation rejected" | Diagnose when the radar is next worked on |
| Tools check | 13 of 13 usable | Run `/doctor-tools` before radar work |
| `gh auth login` | Not done | Rahul runs `! gh auth login` when needed |
| Default browser | Windows opens links in Edge despite Chrome setting | Rahul sets Chrome in Settings > Default apps; Claude rechecks |

### Content Creation
State: no post published yet. One draft: `Work/posts/drafts/2026-09-24-readme-skim-vs-full-read.md`. Angles: `Work/posts/angles.md`.

| Task | Status | Next step |
| --- | --- | --- |
| ACE Music test track (`archive/Video Editor/remotion-app/public/music/test-60s.mp3`) | Waiting | Rahul listens, checks no vocals |

## Last session (2026-10-10, repo review)

- Humanizer skill installed in `.claude/skills/humanizer`; runs only when Rahul says "humanize this". anti-ai and de-slop run only when named.
- Diagram Design skill installed in `.claude/skills/diagram-design` (one copy only).
- New hard rule in CLAUDE.md: no abbreviations or codes anywhere.

## Left off

Open: should the automatic anti-ai and de-slop calls be removed from draft-post? How should git treat the two cloned repositories?

## Future tasks


1. Job Hunt, J1: rewrite `.claude/docs/job-hunt.md` (qualify rules), then build J1 from `j1-dry-fill.yaml` in `Building/j1/`: step file, workflow md, leads.jsonl, shared runner.
2. Job Hunt, J2: company research to playbook to draft application, on the first qualified lead.
3. Content, C1: first post from the J2 pilot. Fill in `.claude/docs/content-creation.md`.
4. Verify the MCP fix (PARK-009).
