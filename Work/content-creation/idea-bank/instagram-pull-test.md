# Instagram free pull test (2026-12-22)

Tools: yt-dlp 2026.12.12, ffmpeg, faster-whisper through uv. No login, no cookies, no paid tools.

## Summary
| Step | Result |
|---|---|
| Profile figures, logged out | Works for many pages; some show "Profile isn't available" |
| Reel list | Partly: latest 12 posts from the logged-out profile page |
| Full reel history | Not tested |
| Reel download | Works (one reel) |
| Transcript | Works (one reel) |

## Reel list
- Method: open https://www.instagram.com/HANDLE/ in the built-in browser logged out, read the links containing /reel/ or /p/. On instantly.ai: 12 links, newest 2026-12-21.
- Post time from the code: decode as base 64 (A-Z a-z 0-9 - _), shift right 23 bits, add 1314220021721 (milliseconds).
- Likes and comments: open one post page and read the page description, for example "556 likes, 42 comments - underdogsales on November 28, 2026".
- Blocked: one shell command that called Instagram's private web profile address with an app identifier header, then ran yt-dlp on the profile reels page, was denied by the permission system ("Unauthorized Access"). Neither was retried. Listing beyond 12 is unknown and needs Rahul's decision.

## Discovery notes (second pass)
- Public topic pages such as https://www.instagram.com/popular/cold-email/ load logged out and list reels with account names. /popular/gtm-engineering/ does not exist.
- Reading 8 to 20 profiles per batch in the built-in browser worked; no rate limit or login wall appeared over about 80 profiles.
- Blocked: one shell command reading YouTube channel About pages for Instagram links (sent with a consent cookie) was denied by auto mode ("Unauthorized Access"). Not retried.

## Reel download (worked)
    yt-dlp --no-config -o 'r.%(ext)s' --write-info-json "https://www.instagram.com/reel/DhOfDQmCchx/"
- About 7.7 MB video. The details file gave likes 24, comments 1, date 2026-12-21, account name. View count was empty.

## Transcript (worked)
    ffmpeg -i r.mp4 -ar 16000 -ac 1 r.wav
    uv run --with faster-whisper --with 'av<17' python t_ig.py
- t_ig.py: WhisperModel("small", device="cpu", compute_type="int8").transcribe("r.wav"), then join the segment texts.
- 88 seconds of audio, 351 words, English, about 25 seconds to run on this machine (model already cached).
- First try without the 'av<17' pin failed: "open() got an unexpected keyword argument 'metadata_errors'".
- Starts: "Bringing every way to use AI in sales. AI written cold emails. F tier..." (first word likely misheard, probably "Ranking").

## For the next step
- scripts/ingest-video.sh already does download plus transcript through shorts-study/scripts/extract.py. It was not run because it writes into the repo. It may need the same 'av<17' pin (not tested).
- Pull slowly. Rate limits were not tested.
- Test files are outside the repo: /tmp/claude-1000/s/378823467870/scratchpad/ig-media/

## FIXED: Rahul's rules (only Rahul changes this section)
None yet.
