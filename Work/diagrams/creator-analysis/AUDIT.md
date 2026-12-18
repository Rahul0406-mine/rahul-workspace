# Creator style library: audit (2026-12-16)

Checked: the creator-library branch (commit 4f65c1d5, 22,503 files), the notes in `notes.md`, the earlier `design-systems/` build, and Nick's raw data against the video itself. Evidence tags: measured, seen, inferred.

## What the analysis did well

- Extraction finished for all 15 videos: 1 frame per second, cuts, motion, text read from frames, colours, word-timed transcript and audio (all 15 folders hold every file; verified).
- Nick's tool was read closely. `notes.md` holds the page layout, 7 categories with counts, 9 colour schemes, 4 backgrounds, 5 card styles, 31 font pairings and 27 template names. I checked it against full-size frames (1524 to 1852 s) and it is accurate.
- Nick's final intro timings in the notes hold up against the 5 frames per second images (price row, $0 pop 0.4 s later, strike-through 0.8 s after that).
- Audio was analysed this time, so the "no audio" mistake is not repeated.

## Gaps and mistakes found

| # | Finding | Effect | Status |
|---|---|---|---|
| 1 | Whole-video averages describe the tutorial, not the edit style. Nick's video is 57 minutes of screen share: 67% screen or text, 11% face cam, 3.0 cuts a minute. | A library built from that would say he cuts every 3.5 s. His real edited stretches: final intro 5.6 cuts a minute, his published videos shown on screen 26 and 45 cuts a minute (median shot 0.7 to 0.8 s). | Fixed for Nick: five edited stretches measured on their own. |
| 2 | `metrics/` held 8 of 15 videos. | Seven creators' numbers missing. | Fixed: rerun, now 15 of 15. |
| 3 | 5 frames per second images cover only four windows of Nick's video (about 300 of 3,410 s): 1290 to 1330, 1570 to 1700, 1800 to 1860, 2500 to 2570. His published-video clips and the short were only sampled once a second. | Fast motion in those clips is under-sampled. | Open. The 30 frames per second cut windows exist on Rahul's computer (4,728 for Nick) but are not on the branch. |
| 4 | The earlier `design-systems/index.html` still builds on shared presets, 8 shared templates and an Excalidraw whiteboard preset (index.html line 59 and 61, edit-specs.md line 6). | The exact mistakes the plan names. | Replaced by `creator-library/index.html` for Nick. Old file untouched. |
| 5 | The earlier guides rest on partial viewing: Nick 24 of 122 kept frames reviewed by the main session, 4 by a subagent. | Claims in `guides/` are weak. | Superseded for Nick by `creators/nick-saraev/`. |
| 6 | Nick's tool page was invented in the earlier build (layout, fonts, controls). | Not his page. | Fixed: rebuilt from frames 492 and 1524 to 2040. UI font is inferred (looks like Inter or Manrope). |
| 7 | Creator labels for four videos are guesses marked "likely, check" in the notes: 8ZC1G1ezN5o and jEUHvkhUD_w (Greg), H2nWsau3ItE (Nate), vXNrzWe5cNI (Diandra). `inventory.json` was never written. The notes spell Greg's surname "Eisenberg"; the brief spells it Isenberg. | A wrong label would put a creator's graphics in another creator's library. | Open, needed before the other four. I use Isenberg. |
| 8 | The branch carries `raw/` frame folders (20,000+ files) and `tmp/`. `.gitignore` covers secrets only. | Heavy branch, slow to open. | Open, your call. |
| 9 | Audio detector limits: tempo (117 bpm) comes from a voice-led track so it is not a music tempo. The onset detector would miss soft whooshes under about -40 dB. | Sound effect types cannot be named from the data. | Kept as a stated limit. No effect types are claimed. |
| 10 | The edited stretches are his published videos played inside a screen recording, so their music and effects are re-recorded. | Sound findings for those stretches are second-hand. | Stated in the Sound tab. |
| 11 | Notes said donut starts 3.6 s after the counter. Frames give 3.6 to 4.0 s. | Small. | Corrected. |
| 12 | The page was never opened in a browser. | Untested. | Tested now: no script errors, all 23 components mount, all seven views render, scrubbers, modal compare, style lab, combinations and the rhythm, caption and wipe demos checked. Google Fonts are blocked inside the Claude browser pane, so font rendering was checked only by confirming all 41 font families resolve from Google (HTTP 200). |

## What Nick's library holds now

- 23 components: 17 motion, 6 static, each tied to reference frames, with evidence tags on every timing.
- His own seven categories, 31 font pairings, 9 colour schemes, 4 backgrounds, 5 card styles, face cam slot, Copy my pick. Added: emphasis, case and layout controls.
- Editing (measured per stretch), Sound, Frequency, Source copies (30 frames), 10 combinations.
- Not rebuilt: 41 of his 54 templates were never on screen long enough to copy (names listed in `graphics.json`).

## Before the other four

1. Confirm which creator owns each of the four guessed videos (I can check by reading names on screen).
2. Decide on `.gitignore` for `raw/`, `Videos/` and `tmp/`.
3. Decide whether to run the 30 frames per second pass on the published-video clips for Nick.
