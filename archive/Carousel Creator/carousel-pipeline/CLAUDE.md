# Carousel Pipeline — Operating Manual

Purpose: turn an idea into a multi-slide, AI-image-generated carousel that matches Rahul's locked style and learns his taste over time.

Read before any stage: `STYLE.md`, `TASTE.md`, `layouts/LAYOUTS.md`, `mascot/MASCOT.md`.

Two renderers exist:
- **Pure-AI** (Stages 2–3 below): prompts from STYLE.md → Gemini/GPT image APIs.
- **Hybrid HTML** (`hybrid/`): slides coded per `DESIGN.md` (zone grid, tokens, vector specs) → headless Edge screenshot. Pixel-perfect text, zero tokens to render. Character slot awaits AI-generated mascot PNGs.
TASTE.md rules apply to both.

## Stage order

```
idea.md → [1 storyboard] → storyboard.md → [2 compile] → prompts/NN.txt
        → [3 generate] → output/NN_vK.png → [4 review loop] → TASTE.md + regens
        → [5 export] → export/{instagram,linkedin,square}/
```

Each post lives in `posts/<slug>/`. Create the folder + `idea.md` when Rahul brings an idea.

## Stage 1 — Storyboard (Claude, in-session)

Input: `idea.md` (raw idea; capture audience + goal + CTA keyword if any).
Output: `storyboard.md` — a table, one row per slide:

| # | job | reader feeling | headline (mark **orange** words) | support copy | layout | mascot pose | icons/props | visual concept |

Hard rules:
1. **One job per slide.** Jobs: hook / problem / tools / reasoning / proof-step / stats / insight / cliffhanger / setup-step / result / cta.
2. **Each slide answers the question the previous slide planted.** Write that question in the `reader feeling` column. If slide N doesn't create a question for N+1, restructure.
3. **Zero information repetition** across slides. Recaps only as 3-icon strips on the cta slide.
4. Headline ≤ 7 words, ends with a period, 1–2 orange words. Support copy ≤ 20 words.
5. Layout from LAYOUTS.md; follow its sequencing template and never repeat a layout back-to-back (exception: step-receipt).
6. Proof beats claims: any "it works" statement needs a step-receipt slide with a fake-screenshot centerpiece.
7. Slide count: whatever the arc needs — 5–8 short-form, 12–19 for deep dives. Don't pad.

Present the storyboard to Rahul for approval BEFORE compiling prompts.

## Stage 2 — Prompt compile (Claude, in-session)

For each storyboard row, write `prompts/NN.txt` (NN zero-padded, 01-based):

```
{STYLE.md → Master Prompt Block, with {n} filled}
{TASTE.md → Active rules, rewritten as image-prompt directives}
{MASCOT.md → prompt line with this slide's pose}
{LAYOUTS.md → this layout's prompt fragment, with placeholders filled}
Slide {n} of {total}.
Headline: "{headline}" — the words "{orange words}" in burnt orange.
{Support copy line, if any}
Visual concept: {one sentence}.
{Icon rows, if the layout has them: "Icon rows: 1) download icon — 'Fetch the docs' ..."}
```

Constraints: total on-image text ≤ 30 words; never put critical info in small text; fake screenshots described as texture ("terminal panel with a few short lines of code"), never as verbatim paragraphs.

## Stage 3 — Generate

```
python scripts/generate.py posts/<slug>              # all slides, Gemini (Nano Banana Pro)
python scripts/generate.py posts/<slug> --slides 3,7 # selective regen (new version, keeps old)
python scripts/generate.py posts/<slug> --engine gpt # GPT-Image fallback
```

Mascot refs in `mascot/refs/` are attached to every call automatically. Requires `.env` with API key(s).

## Stage 4 — Review loop (the taste engine)

When Rahul reviews outputs:
1. Log every correction verbatim in the post's `review.md` with slide number and date.
2. Classify each correction: **one-off** (stays in review.md, fix that slide) vs **preference** (global phrasing, or second occurrence → add to TASTE.md Active rules with category + Why; first occurrence of a global-sounding rule → TASTE.md Candidate rules).
3. Apply corrections to affected prompts, regenerate only those slides (`--slides`).
4. If a TASTE rule becomes settled brand law, fold it into STYLE.md and remove from TASTE.md.
5. Durable identity-level preferences (e.g., "Rahul's brand palette is X") also get mirrored to Claude's persistent memory.

## Stage 5 — Export

```
python scripts/export.py posts/<slug>
```

Picks the highest version of each slide → `export/instagram/` (1080×1350 jpg), `export/linkedin/carousel.pdf`, `export/square/` (1080×1080 center-crop).

## One-time setup still pending

- [ ] Mascot: generate candidates → Rahul picks → character sheet → `mascot/refs/` + finalize MASCOT.md
- [ ] Rahul reviews STYLE.md tokens (palette/fonts currently seeded from the reference post — should diverge to his own brand)
- [ ] `.env` from `.env.example` with real keys
- [ ] `pip install google-genai openai pillow img2pdf python-dotenv`
