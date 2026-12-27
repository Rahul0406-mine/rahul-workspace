---
name: pick-videos
description: Rank a creator's videos against their own usual views and pick the few worth pulling, plus a couple of average ones to compare. Use when Rahul asks which videos of a creator to pull, study or transcribe, or says "pick videos" or "/pick-videos". Ranks only; it downloads nothing.
---

# Pick videos

## FIXED (only Rahul changes this section)
- "ok build them but dont pull any yt videos yet" (Rahul, Dec 22)

## Input

A list of videos with title, date, views, length and link, as CSV, JSON, JSON lines, or a folder of yt-dlp `info.json` files. Add a `creator` column when the file holds more than one creator.

Use a list that is already saved or that Rahul gives. Getting a new list from a platform is a request to that platform: the FIXED section above stands until Rahul lifts it.

## Run

```bash
python3 .claude/skills/pick-videos/scripts/pick_videos.py LIST... --out picks.md --urls picks.txt
```

`--top` (default 3), `--average` (default 2), `--min-score` (default 1.5), `--min-age-days` (default 14), `--window` (default 20), `--min-group` (default 8), `--asof YYYY-MM-DD` (the day the view counts were read).

## How it ranks

- Each creator is judged alone, short videos (180 seconds or less, Shorts and Reels) apart from long ones.
- Score = views divided by the median views of the videos published nearest in time (up to `--window`, itself excluded), so old videos are not favoured for having had longer to collect views. This only works when a group has more than `--window` + 1 videos; otherwise every video is compared with all the others, and the pick list says so.
- Videos younger than `--min-age-days` are left out of picks and of the median.
- A group with fewer than `--min-group` usable videos gets no picks.
- Rows with missing views or date are listed as skipped, never guessed.

## Then

Show Rahul the pick list. Pull only on his yes: `bash scripts/ingest-video.sh $(cat picks.txt)`. That script downloads the full video, long ones included.
