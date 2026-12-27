## Fixed section (Rahul's, do not change)

Rahul's rules for the GTM idea bank, from his messages of 2026-12-22. Only Rahul changes this section.

- The end goal is an idea bank. It is not a pile of 100 or 200 ideas. It holds the basic foundation of GTM and the relations between topics, so we can categorize what information creators put out and engineer a system that generates posts that work.
- The idea bank is backend only. It is never visible online and is only for use in our system.
- A second, public endpoint is a single place (Notion page or website, starting in Notion) holding everything he puts online, such as lead magnets, so a new follower can find all of it without searching his social channels.
- Sources are only YouTube, Instagram and X: whole transcripts of YouTube videos, whole transcripts of Instagram reels, and X posts and articles. LinkedIn is not a source, because its information is on the surface and not in depth.
- Step one is to find the accounts only: first YouTube channels, then Instagram accounts, then X accounts that are very active in this space.
- GTM scope is all of it: GTM engineering, outbound and cold email, Clay and other tool tutorials, Claude Code and AI for GTM, RevOps, and positioning. Vendor and company channels count.
- Seeds: Tim Yakubson (both channels), Eric Nowoslawski, Jordan Crawford and Maja Voje.
- Later steps he named: extract every GTM video and reel from the chosen accounts, pull the transcripts, run emotional analysis on them, and build a skill that extracts the possible golden ideas from which a post can be picked.
- His own posts will be videos and articles, on LinkedIn and X.
- Everything is stored in his local workspace and his GitHub repo, under Work/content-creation/idea-bank/. Transcripts and reports go in git; videos never do.

## Handoff: YouTube creator search (2026-12-22)

**Goal of this cycle:** step one of the idea bank, YouTube side only: find active GTM channels, score them, propose the deep-pull set. Instagram and X were moved to a vicky session on Rahul's ask; that session writes its own files in idea-bank/.

**What was done**
- Four parallel searches in the cloud browser (named and seed channels, general search, Clay and Claude Code tools, cold email and outbound), merged on handle into 95 rows: 73 read and scored, 22 without a usable channel or unverified.
- Score = 0.40 depth + 0.25 GTM share + 0.20 activity + 0.15 engagement (details in the list, section 5).
- Deep-pull set: 12 channels (about 2,125 GTM videos, estimate) plus 5 small add-ons.
- Feasibility: cloud shell cannot reach youtube.com (proxy 403), so transcripts must be pulled on vicky with scripts/ingest-video.sh (longform-study fetch.py, captions only).

**Files**
- creator-list-youtube-2026-12-22.md: the list, deep-pull set, overlap, feasibility.
- creator-list-youtube-2026-12-22.csv and youtube-creators-2026-12-22.json: all rows with sources and estimate flags.
- leads-instagram-x-2026-12-22.md: the few Instagram and X figures found before that search moved to vicky.
- scripts/: merge.py, extra.py, score.py, report.py as run (they read the cloud working folder, so treat them as a record, not a tool).

**Known weak points (fix these first if auditing)**
- W1. Depth was judged from titles, lengths and descriptions, not from watching videos.
- W2. Typical views and GTM video counts are estimates; uploads in 30 days come from relative dates.
- W3. 6 leads were never opened: Kidous Mahteme, Remo Duzkale, SalesCaptain, @GetArtisanAI, Nenad Pavlov, Stan Stojanovic. Pavilion and HubSpot for Startups not read.
- W4. Channels' Podcasts and Shorts tabs were mostly not checked; some channels (CS2 GTM Ops) may be active there.
- W5. Not tested on vicky in this cycle: caption pull rate limits for about 2,000 videos.

**Next step:** Rahul confirms or edits the deep-pull set; then a vicky task pulls captions for those channels in batches and pushes transcripts; then combine with the Instagram and X lists from vicky.
