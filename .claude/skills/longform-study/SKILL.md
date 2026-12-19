---
name: longform-study
description: Study long YouTube videos for copywriting and retention - transcripts, pacing, per-video notes, creator profiles and a playbook. Use when Rahul gives long-form video links to analyse.
---

# Long-form study

Output folder: `Work/content-creation/references/long-form/`. Media stays in `media/` (gitignored). Short videos belong to `shorts-study`.

1. `python3 .claude/skills/longform-study/scripts/fetch.py ID [ID ...]` (run long batches in the background). Captions first; low-resolution video only for cut pacing. No browser cookies. Confirm channel and title from the output; report failures. If a video has no captions, transcribe with `whisper-cli` and a small model.
2. Read each transcript: opening, chapters, re-hook lines, ending. Read at least two videos in full for a creator profiled in depth. Look at a contact sheet (`ffmpeg -t 150 -i video.mp4 -vf "fps=1/5,scale=320:-1,tile=5x6" -frames:v 1 sheet.jpg`) before claiming anything about the picture.
3. Add one entry per video to `analysis.json` (promise, loops, spine, end, steal, weak), then `python3 .claude/skills/longform-study/scripts/notes.py`.
4. Update `creators/`, `playbook.md` and `earlier-analyses.md`. Quote real lines with timestamps. No invented retention claims: without watch-time graphs these are observed patterns.

Cut counts use ffmpeg scene detection at 0.25, which undercounts zooms and screen recordings.
