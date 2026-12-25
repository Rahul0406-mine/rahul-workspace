# Handoff: visual style library, from vicky to the cloud

Written Dec 23, 2026. Branch `content/style-library-2026-12-22`. Merged into main on Dec 26, 2026, no pull request.

## FIXED: Rahul's rules (only Rahul changes this section)

- "now start updating the notion page with what you have already pulled, but can you work in cloud only and create the page and continue the whole work in cloud only" (Rahul, Dec 22)
- "Don't choose the brand design." (Rahul, Dec 22)
- "Store images only when their license allows it (public domain, Creative Commons, free stock), with credit. For anything else, link to it. The repo is public." (Rahul, Dec 22)

## State

- 181 styles, every one with at least one picture. Counts are in `README.md`.
- `python3 tools/check.py` prints ALL GOOD. All Wikipedia and Wikimedia Commons pages linked before the last seven second examples exist (bulk query). blender.org refuses automated checks.
- No painting or historic print picture is missing: 22 styles, two each.

## Added on Dec 22 in the cloud: the real art

Branch `content/style-library-real-art-2026-12-22`, based on this one. Merged into main on Dec 26, 2026, no pull request. Work is paused on Rahul's word until ChatGPT has done its part.

- 85 new entries: 35 artists, 20 tools and materials, 30 Japanese and world traditions. 76 have a picture, 9 are link only (still in copyright).
- 112 pictures are linked from Wikimedia, not stored, because the cloud machine could not download them. Author and license were read from each file's Commons data. Each was looked at as a small preview, not full size. If Wikimedia renames a file, the picture breaks.
- 9 pictures are our own, drawn by `renders/art/real_art.py`. None copies a real painting.
- `check.py`, `build.py` and the page now accept linked pictures and link-only entries. The page change was not opened in a browser. Published as an artifact, the page may block pictures from other sites, so download them first.
- Facts, dates and "used well" lines come mostly from memory. Copyright status differs by country and is not legal advice. Prompts were not run.
- Weak pictures: Gond (shows a painter at work), Aboriginal dot painting (a dish, painter not named), truck art and papel picado second pictures (small files), graffiti (wall painters not named). Warli second picture: the license covers the photo, the painting may have its own rights.

## Left to do

1. Build the page: `python3 tools/build.py OUTPUT_FOLDER` (needs ImageMagick). It writes `index.html`, `data.json`, the media and `files.txt`. About 300 files, over the 256 file limit of one artifact publish call, so publish in two calls.
2. Turn on the page's shared storage (`db`) after the first publish. Marks are saved under `picks/{id}`. Until then they stay in one browser. Not tested with storage on. The page passed a local test with 159 styles: marks, notes, filters, copy list, before and after slider, phone width.
3. Give Rahul 5 to 8 directions worth trying first, with a reason each. A draft is at the end of this file.

## Notion

A private draft "Visual style library" exists: https://app.notion.com/p/43ec9add1f968134be0cfc719cb685e4 . It has a database with all columns, a picture gallery view and one test row (Bento grid). Notion accepted a GitHub raw link in the `Pictures` column. Nobody has looked at it on screen yet.

Rahul said on Dec 22 that the Notion page he asked for is for his own content library, not this style library. So no style rows were added.

## Weak or unfinished

- One example only: 75 styles. Art made by us 22, design 31, video 18, photo 4 (environmental portrait, split light, film snapshot, tintype).
- Real second examples were being searched for the art and design styles when work moved. Seven were added, all in design, and the halftone example was remade.
- Not used: a 1930 Hildesheim exhibition poster for Dada (it is not Dada). The 1970s fanzine photo is linked only, because it shows covers by others.
- Check again: the Armin Hofmann 1959 poster in Swiss International Style is marked public domain on Commons, but its designer died in 2020. If in doubt, replace it with a link.
- Surrealism: no free painting found. One made by us, one earlier print by Redon.
- Engraving: second example is a five dollar note.
- Two-color gel light: both are stage light, not studio portraits. Widescreen cinematic still: neither photo is extra wide. Neon night portrait: no visible faces. Studio product: both on black.
- `usedWell` facts and named examples come mostly from memory, not checked online.
- Prompts were not run in an image generator.
- Color looks are our approximations.

## Directions to try first (a draft, not a choice)

Based on `feed-count/README.md`: GTM feeds are mostly plain photos and dense white infographics.

1. Editorial magazine: photo, serif headline, one red block. Looks authored, and one of the stand-out images used it.
2. Newspaper front page: fits articles and news-like buying signals. Another of the images that stood out.
3. Stipple portrait with warm paper and ink: makes Rahul's face a repeatable mark across posts and video covers.
4. Whiteboard doodle or handwritten notebook: lowest effort, good for explaining a system. Already used by some, so it needs one fixed pen and color.
5. Swiss International Style with black, white and one signal color: fast to repeat, readable on a phone, the opposite of a crowded infographic.
6. Neo-brutalism: none seen in the set, simple to build. Risk: can look like a trend.
7. Risograph print or halftone: two inks give photos and drawings one look, and hide uneven source photos.
8. Paper collage explainer for video, with photomontage for stills: one look across both. Highest effort of the eight.

For video, any of these can sit on window light, one everyday grade such as Portra 400 or clean neutral, and one caption style.
