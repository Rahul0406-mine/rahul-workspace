# Creator style library: extraction and build plan

For Claude Code on vicky (analysis) and the cloud Workspace project (library build). Written Dec 16, 2026.

## 1. Goal

For each creator (Nick Saraev, Diandra Escobar, Harry Long, Nate Herk, Greg Eisenberg), extract what they actually use, not presets:

- every static and motion graphic they use, as reusable components
- editing style: cuts, camera moves, zooms, transitions, captions, colour grading and backgrounds, sound
- the fonts, colours and sounds they use most often, with counts

Then build one editable HTML library, organised by creator, that copies the layout and editing controls of **Nick Saraev's own library tool**, with both static and animated components.

## 2. What we tried today

1. A first Remote Control session on vicky installed a venv (`tmp/venv-frames`: imagehash, Pillow, opencv, scenedetect), downloaded 2 videos and stopped before filtering.
2. You downloaded all 10 videos into `Workspace/Videos` (1.1 GB, filenames carry the video IDs).
3. A second session pulled one frame per scene change, deduplicated them and removed face-only frames. Nick's video came down to 122 kept of 167 frames. The other 9 kept 7 to 82 each.
4. HTML with CSS variables was approved as the format, after a reading of 24 of Nick's frames.
5. Parallel subagents (one per video) wrote notes into `tmp/library`. A workspace guard blocked their direct writes, and the notes for one video (8ZC1G1ezN5o) were lost.
6. The Remote Control session was stopped and the build moved to the cloud. That session built `index.html` with 5 presets, 8 shared templates and 12, then 17, animation presets, plus `edit-specs.md`, in `Work/diagrams/design-systems/`.
7. 5 new videos were added and analysed in the cloud, using about 20 frames each and no face filter.

## 3. Mistakes, so we don't repeat them

1. **Scene-change sampling, not time sampling.** One frame per scene change missed everything inside a shot: graphics building up, zooms, captions.
2. **Too little was actually viewed.** 24 of Nick's 122 frames, and about 20 per video for the rest.
3. **Made-up presets instead of extraction.** All presets shared the same 8 templates, so the creators only differed by font and colour.
4. **Animations were guessed from stills.** Nothing was measured from motion.
5. **No audio work at all.** No music, sound effects or transcript.
6. **The approved rerun never ran.** The build went ahead on partial notes.
7. **Nick's 289 MB file never reached the cloud,** so his pacing was never measured.
8. **The UI wasn't Nick's.** Layout, control fonts, buttons and sliders were invented.
9. **Never opened in a browser.** The page was untested.
10. **Work was lost between sessions.** Subagent writes were blocked and the notes were rebuilt from memory.

## 4. Route

- **Analysis on vicky (Claude Code, your plan).** It has the full files, ffmpeg, audio and face detection. All heavy numeric work runs as scripts and costs no tokens. Only selected frames are read by the model.
- **Library build in the cloud.** Upload only `analysis/` (JSON, markdown and about 40 key frames per creator, plus Nick's UI frames). The cloud never reads raw frames, so that's where tokens are saved.
- **Open point:** check in Settings > Usage which usage pool the cloud Workspace project draws on before relying on it being free.

## 5. Rules for the local run

- Scripts live in `tmp/scripts/`, outputs in `Work/diagrams/creator-analysis/`. Never write inside `Videos/`, and never delete anything there.
- Run Python with `-I`. Install only into `tmp/venv-frames`, and ask Rahul before any install.
- Each step writes its output to disk before the next starts, so nothing is lost between sessions.
- Numbers come from scripts. The model only describes what it sees and must cite frame filenames or timestamps.
- Every claim carries a confidence: measured, seen, or inferred.

## 6. Steps

### Step 0: Tools

Check or add to the venv: ffmpeg, PySceneDetect, opencv, imagehash, faster-whisper (word timestamps), librosa (onsets, tempo, loudness), an OCR engine (paddleocr or tesseract), and scikit-learn (colour clusters).

### Step 1: Inventory

Create `inventory.json` with video ID, file, duration, resolution, fps and creator for all 15 videos.

- Known: `5C_l4yBFeq8` Nick Saraev; `4HcU5leyATA` and `niAKQyv5hZU` Harry Long; `Bkx6G_4zX6M` Diandra Escobar.
- The rest: match to Nate Herk or Greg Eisenberg from on-screen names and the transcript. Ask Rahul only about any that stay unclear.

### Step 2: Raw extraction (scripts only, all videos, run in parallel)

For each video:

1. Frames at 1 per second, saved as `frames_1s/`.
2. Cuts with PySceneDetect (adaptive), saved to `cuts.csv` with the timestamp and length of each shot.
3. Every frame within ±0.5 s of each cut, saved as `cut_windows/`.
4. Audio as WAV, plus a transcript with word timestamps (`transcript.json`).
5. From the audio: onsets, tempo, loudness curve and music-versus-voice segments (`audio.json`).
6. Per second: amount of motion, zoom and pan estimates from optical flow, and whether a face is present and how big (`motion.csv`).
7. OCR on every 1 s frame for on-screen text and caption boxes (`ocr.json`).
8. Top 5 colours per frame (`palette.csv`).
9. Shot type per shot, from the above: face cam, screen recording, graphic, B-roll or mixed.

### Step 3: Nick first (checkpoint)

1. From the transcript, find every stretch where he shows his own library tool (style lab, templates, copy-my-pick). Extract those stretches at 5 frames per second.
2. Write up the tool's UI exactly: page layout, panels, every control (type, label, order), the fonts and sizes of the controls, colours, spacing, states, how editing works, the template grid, and the 7 categories with all 54 templates.
3. List every graphic he shows: static or animated, structure, fonts, colours, and how it enters, builds and leaves.
4. Write his editing analysis (Step 4 format).
5. **Stop and show Rahul before continuing.**

### Step 4: Per-creator analysis

The model reads only frames picked by the scripts: change peaks, every graphic frame, cut windows and caption samples. Output goes in `creators/<name>/`:

- `graphics/`: one entry per distinct graphic, with reference frames, type (static or motion), layout, elements, fonts, colours, and animation with timings taken from frame windows.
- `editing.json`:
  - cuts per minute; median and spread of shot length
  - share of each shot type
  - zooms: how often, how strong, how fast
  - camera moves and transitions: types with counts
  - captions: font, size, position, colours, highlighted words, words per line, animation
  - colour grading and backgrounds
  - face-cam layouts
- `sound.json`:
  - music: present or not, tempo, loudness against voice
  - sound effects by type (whoosh, pop, riser, click, hit) with counts, and how they line up with cuts and graphics
  - speaking pace in words per minute
- `frequency.json`: most-used fonts, colours, graphic types and sound types, with counts.
- `summary.md`: one page, plain language, every point linked to evidence.
- `ref_frames/`: up to 40 best frames for the build.

### Step 5: 10 best combinations

Across all creators: 10 combinations of font pairing, colour palette, emphasis (bold, italic, underline, highlight, case) and layout. Each notes which creator it's closest to and where it works best. Output: `combinations.json` and `combinations.md`.

### Step 6: Hand-off package

Zip `creator-analysis/` (JSON, markdown and ref\_frames only, no raw frames or video) and upload it to the cloud Workspace project.

### Step 7: Library build (cloud)

1. A single HTML app copying Nick's tool layout and controls from Step 3.
2. One tab per creator, with their static and animated graphics as components, driven by their JSON. No shared templates.
3. Each creator's editing panel: caption style, zooms, transitions and cut rhythm shown as playable previews.
4. The 10 combinations available as starting points in the controls.
5. Copy-my-pick exports the chosen settings as JSON.

### Step 8: Check

Open the page in a browser and screenshot each component beside its reference frame. Fix anything that doesn't match before calling it done.

## 7. Open questions

1. If a video file is too big to process in one go, is it fine to process it in parts?
2. Sound: descriptions only, or also short reference clips kept for your own use?
3. Should the old `index.html` be kept aside or archived?
