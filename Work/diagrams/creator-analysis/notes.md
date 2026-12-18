# Creator analysis: working notes (saved 2026-12-16, about 21:20)

Resume from here. Extraction is finished. Analysis files and the zip are NOT written yet.

## State
- Plan: the "Creator style library" message (Steps 0 to 8). Rahul approved running straight to the zip, no stop after Nick. Purpose: his own long-form video style.
- Done: Steps 0 to 2 for all 15 videos in `raw/<id>/` (frames_1s, cut_windows, cuts.csv, motion.csv, ocr.json, palette.csv, transcript.json, audio.json). Nick also has `raw/5C_l4yBFeq8/frames_5fps/` (file index / 5 + start second = time).
- `metrics/<id>.json`: written for 8 videos only. Rerun `tmp/venv-frames/bin/python -I tmp/scripts/creator/metrics.py` for all 15.
- Sheets: `tmp/sheets/v_<id>.jpg` via `tmp/scripts/creator/pick.py <id>...`. Still to build and view: 8ZC1G1ezN5o, jEUHvkhUD_w, vXNrzWe5cNI, H2nWsau3ItE, 4HcU5leyATA.
- Still to do: creators/<name>/ (graphics.json, editing.json, sound.json, frequency.json, summary.md, ref_frames/ max 40), inventory.json, combinations.json + .md, zip without raw frames or video.
- Not asked yet: adding `Videos/` and `tmp/` to .gitignore. `raw/` is also large and not ignored. Old index.html: archive (my suggested default).

## Creators (seen on screen or in transcript)
- Nick Saraev: 5C_l4yBFeq8
- Greg Eisenberg: 83fWzQSWB10, jJIOA4GroBw, DvKZlIiiQGM, pYsK9dfUnYA (8ZC1G1ezN5o, jEUHvkhUD_w likely, check)
- Nate Herk: hdFfDdPXRVk, csuqL67z0iE (H2nWsau3ItE likely, check)
- Diandra Escobar: Bkx6G_4zX6M, Gs7ijBsc4Yk (vXNrzWe5cNI likely, check)
- Harry Long: niAKQyv5hZU, 4HcU5leyATA

## Nick: his tools (seen)
Two tools.
A. Style lab + library (localhost:8765/mg/index.html, then published "Motion graphics library").
- Library header: title "Motion graphics library"; line "54 templates in your house style: Paper colours, grain background, lifted card, Chakra Petch. Each graphic plays when it scrolls into view. Click a graphic to open it large with a scrubber." Buttons top right: Style lab, Source copies; below: Face cam slot: on (white filled), Restart all.
- Category pills with counts: All 54, Data 11, Process 10, Compare 10, UI 11, Emphasis 10, Explain 1, Structure 1. Active pill has white outline.
- 2-column grid. Card: preview (grain paper #d3d3cb, white card, grey "face cam" slot at right middle), name, "Category · id" in mono, one-line description, pause button, orange scrubber, seconds in mono. Click opens a large modal with previous, pause, scrubber, time, next, close.
- Colours: page #0a0a0a, pills #171717, buttons #1b1b1b, card footer #131313, accent #fc5a2c, button-on #eeeeee, face slot #bebdb8. UI font looks like Manrope (inferred).
- Style lab: sticky summary line "Fonts 25: Chakra Patch 700 + Chakra Patch · Colour: Paper · Background: Grain · Card: Lifted · Face cam slot: off" with "Copy my pick" button. 4 sample graphics (Effort slider, Typing prompt card, Delegation tree, Filtering funnel), each with Pause, Restart, scrubber, time. Buttons "Source copies", "Restart all".
- Controls in order, label left, pill row: Colour (Ember, Electric, Mint, Sun, Coral, Signal, Ocean, Paper, Greyscale; each with colour dot), Background (Flat, Centre glow, Floor wash, Grain), Card (No card, Flat, Lifted, Accent line, Lit edge), Face cam slot (Off, On), then "Font pairings" 5-column tile grid (selected tile has orange outline; tile shows title sample, "Effort setting · 43M comments", number + names, category tag in orange).
- Font pairings: 0 Instrument Serif+Manrope (source) | Sans: 1 Inter Tight+Inter, 2 Space Grotesk, 3 Sora+Inter, 4 Outfit, 5 Plus Jakarta Sans, 6 Schibsted Grotesk, 7 Hanken Grotesk, 8 Familjen Grotesk+Inter, 9 Red Hat Display+Red Hat Text | 10 Archivo (wide sans) | Condensed: 11 Bebas Neue+Manrope, 12 Anton+Inter, 13 Oswald+Inter, 14 Big Shoulders Display+Barlow, 15 Barlow Condensed+Barlow | Display: 16 Syne+Manrope, 17 Unbounded+Inter, 18 Krona One+Manrope, 19 Michroma+IBM Plex Sans, 20 Dela Gothic One+Inter, 21 Bowlby One+Manrope, 22 Rubik Mono One+Rubik, 23 Tilt Warp+Inter, 24 Bagel Fat One+Outfit | Tech: 25 Chakra Petch (his pick), 26 Major Mono Display+Space Mono, 27 Space Mono | Expressive serif: 28 Fraunces+Inter, 29 DM Serif Display+DM Sans, 30 Gloock+Manrope.
B. Review library (seconds 475 to 535): 359 items, dark olive-black, serif names. Filter bar: Mark (All 359, Keep 0, Cut 0, No mark 359), Type (All, 2D 359, 3D 0), Round (All 359, First 100 80, New 100 100, Library 9:16 159, Reels 9:16 20), count text. Card: preview with horizon-glow background, number + name, mono id, when-to-use line, tags, Keep, Cut, Full size, Note box. Seen: 001 Phone, 002 Window, 005 Headline, 006 Social post, 013 Bar ranking, 014 Before/after wipe, 021 Product spotlight, 022 Line race.

Template names seen (of 54): Setting slider, Typing prompt card, Delegation tree, Filtering funnel, Hero stat, Ranked bars, Self-drawing line chart, Before and after, Leaderboard swap, Impact-effort quadrant, Numbered steps, Pipeline token, Messy in clean out, Ticking checklist, Week video pipeline (kanban), Six week agency build (timeline), Hidden work iceberg, Automation pyramid, Tech layer stack, Balance scale, Chat thread, Terminal deploy run, Code diff, Browser wireframe, The client dashboard (annotated UI), One task four agents (fan out and merge), The build loop.
Good frames: 1812 (library), 1524 and 1620 (controls), 1644 and 1680 (fonts), 492 (review library), 1808, 1824, 1836, 1840, 1844, 1852, 2040 (templates).

## Nick: final edited intro (seconds 2535 to 2610), house style applied
Graphics: price comparison cards, count-up stat + donut, 5-step process row (Human vs 100% AI), headline only, then-vs-now line chart, stopwatch.
Timings measured from 5 fps (plus or minus 0.4 s):
- Price cards: highlight row "This video" enters, $0 pops 0.4 s later, old prices strike through and grey about 0.8 s after that.
- Count-up 0M to 30M+ over about 2 s; donut 0 to 100% over about 1.2 s, starting about 3.6 s after the counter starts.
- Process row: chips appear together, first chip outlined with "Human" label, then the other four tint left to right over about 1.2 s, then "100% AI" rule and label.
- Card to card: blur wipe, about 0.4 s. Full face cam cuts between graphics.
Layout: white lifted card on grain paper, title top left in Chakra Petch bold, small grey subtitle, orange accent only on the point, face cam slot right middle.

## Nick: older edit style (his published videos shown, seconds 165 to 230, 897 to 921)
Dark charcoal/black with orange horizon glow, Instrument Serif headings with light sans, accent line in orange ("to the bottleneck."), pyramid, delegation tree, dotted world map, article and tweet screenshots on cards, small face cam at right with "+10" style skip markers. His shorts: Windows 95 style faceless news; word-by-word captions under a screen capture.
This recording itself: Excalidraw whiteboard and screen share on a soft sage blurred background with rounded face cam card at right.

## Others (seen in sheets)
Diandra (Bkx6, Gs7): dark teal gradient with faint grid and cyan glow; bold Helvetica-like sans (inferred), white + cyan two-tone captions, often ALL CAPS; glowing 3D-style icons (ladder, chess pieces, search bar, door, stairs, cards); light cream vignette for profile screenshots with numbered teal circles and coloured annotation boxes; chat bubbles; circle face cam during screen share; warm lamp-lit room, floating UI cards beside her head, words floating around her.
Harry (niAK): blue-to-black radial gradient, big white Inter-like sans with glow, blue step number + white step title, typewriter reveal with blue cursor, blurred whip and solid blue wipes, lower-third offer text, blue label tags top left ("Step 2 / Prompts"), white article cards beside face, circle face cam bottom left on screen share, bright white studio.
Nate (hdFf): near-black with teal floor glow, centred sans headline with one coral (or teal) phrase, dark cards, terminal windows with typing and orange or gold highlight box, light docs pages with yellow highlight, tweet cards, level board, pixel mascot, pill callouts over face cam. csuq: no motion graphics, raw screen share of X, docs and a dark colour-coded Excalidraw board with face cam bottom right.
Greg (83fW, DvKZ, jJIO, pYsK): warm bookshelf face cam full frame; dark Excalidraw hand-drawn boards (also white boards on orange frame) with small rounded face cam left; white dotted-grid background with floating screenshots and logos; orange and lime "Startup Ideas Podcast" bumper with milk carton doodles; Brex sponsor cards; stock B-roll (DvKZ, pYsK); big orange-red italic "RULE #2" and green "MISSION CONTROL" titles; small white animated captions; jJIO adds navy gradient with glowing bullets and "6 Core Skills" icon tiles.

## What Rahul said (this chat, 2026-12-16)
- Purpose: use these creators' infographics and editing styles to make his own style for the long-form videos he posts online. The library is for himself.
- He has no direct access to Nick's tool; rebuild it from the video frames.
- Approved installing faster-whisper and librosa into tmp/venv-frames (done). scikit-learn and pytesseract not needed.
- He will upload the final zip himself. He asked to run it straight through.
- Videos came from OmniGet; all 15 are now in Videos/.
- He asked for a progress command: `watch -n 30 bash ~/Work/Workspace/tmp/scripts/creator/progress.sh`.

## Plan text (saved so it survives /clear)
Full plan was pasted in chat. Remaining: Step 4 per creator (graphics with type, layout, fonts, colours, animation timings; editing.json: cut rate, shot lengths, shot types, zooms, camera moves, transitions, captions, grading, face-cam layouts; sound.json: music, tempo, loudness against voice, effects with counts (types are inferred only), speaking pace; frequency.json; summary.md one page with evidence; ref_frames up to 40). Step 5: 10 combinations of font pairing, colour palette, emphasis and layout, with closest creator. Step 6: zip JSON, markdown, ref_frames only. Step 7 (cloud): single HTML app copying Nick's layout and controls, one tab per creator, static and animated components from their JSON, no shared templates, playable editing previews, combinations as starting points, Copy-my-pick exports JSON. Step 8 (cloud): browser check of each component against its reference frame. Every claim carries measured, seen or inferred. Fonts read from frames are closest matches.
