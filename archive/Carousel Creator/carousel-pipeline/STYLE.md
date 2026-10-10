# STYLE.md — Locked Design System

This is the master style block. Stage 2 injects the **Master Prompt Block** below into every slide prompt, verbatim, before the slide-specific scene. Edit this file to evolve the brand — never edit style inline in individual prompts.

> Status: v1 seeded from reference-post reverse engineering. Rahul: replace palette/type choices with your own brand decisions as taste develops. TASTE.md overrides this file where they conflict.

## Design tokens

| Token | Value | Notes |
|---|---|---|
| Background | warm cream `#F2EFE9` | never pure white, subtle paper feel |
| Ink (headlines/body) | near-black `#1A1A1A` | |
| Accent | burnt orange `#E8622C` | 1–2 emphasis words per headline, key numbers, underlines |
| Accent 2 | violet `#7C5CE0` | secondary emphasis, "connection/idea" concepts |
| Panel dark | `#161616` | fake screenshots, terminal panels, code blocks |
| Panel light | `#FAF7F2` on cream, 1px soft border, 24px radius | cards, checklists, takeaway bars |
| Aspect | 4:5 portrait (1080×1350 master) | all platforms derive from this |

## Typography rules

- Headlines: heavy grotesque sans (Helvetica Now / Inter Black feel), tight leading, sentence case, ends with a period. 2–3 lines max.
- Exactly 1–2 words of each headline in accent orange. The emphasized word carries the emotional payload ("smart.", "catch.", "connections.").
- Body: regular sans, short lines, max ~15 words per block.
- Numbers always oversized and in accent color (e.g., "145", "591").
- HARD LIMIT: total on-image text ≤ 30 words per slide (excluding fake-screenshot texture). Small text garbles in generation — anything that must be readable must be BIG.

## Layout grammar (recurring anatomy)

1. Top-left: slide badge — "SLIDE N" in small orange caps with short underline (or orange pill with white text for section starts).
2. Upper third: the headline. Owns the slide.
3. Middle: ONE visual concept — fake screenshot panel, diagram, stat grid, or mascot scene. Never two competing visuals.
4. Left column: 2–4 icon + short-label rows when listing (rounded-square pastel icon chips).
5. Bottom: takeaway bar — light rounded panel, one sentence, key word in accent.
6. Mascot placed right side or bottom-right, interacting with the concept (never just floating).
7. Generous whitespace. Cream background must breathe; ~30% of canvas stays empty.

## Illustration style

- Mascot: pixel-art / voxel character (see mascot/MASCOT.md), consistent via reference images attached to every generation call.
- Icons: simple flat rounded icons inside soft rounded-square chips (pastel tint of the icon's hue).
- Fake UI panels: dark mode, rounded corners 16–24px, subtle drop shadow, mac-style traffic-light dots on terminal windows.
- Accents of hand-drawn energy allowed (scribble underline under key word, sparkles) — sparingly, 1 per slide.

## Master Prompt Block (inject verbatim into every slide prompt)

```
A 4:5 portrait social media carousel slide, flat graphic design on a warm cream background (#F2EFE9).
Design system: heavy black grotesque sans-serif headline in the upper third, sentence case ending with a period, with exactly one or two words in burnt orange (#E8622C); small orange "SLIDE {n}" badge with a short underline at top-left; generous whitespace; one single visual concept in the middle of the slide; rounded light panels with 1px soft borders for cards; a light rounded takeaway bar at the bottom with one short sentence, key word in orange.
Illustration style: cute pixel-art mascot character (match the attached reference images exactly — same character, same proportions, same colors), flat rounded icons in pastel rounded-square chips, dark rounded UI panels (#161616) for any screenshot or terminal, subtle drop shadows, one small hand-drawn scribble accent maximum.
All text must be large and minimal — under 30 words total on the slide. Clean, premium, editorial tech-infographic aesthetic. No watermark, no border around the canvas.
```

## Per-slide scene contract (what Stage 2 appends)

After the master block, each prompt appends:
- `Slide {n} of {total} — {layout pattern name}` (from layouts/LAYOUTS.md)
- Headline text in quotes + which word(s) are orange
- Support copy in quotes (if any)
- Visual concept description (one sentence)
- Mascot pose + prop
- Icon list rows (if the layout has them)
