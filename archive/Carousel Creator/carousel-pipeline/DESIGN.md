# DESIGN.md — HTML Slide Design Spec

The implementation contract for the **hybrid (HTML → PNG) renderer**. `STYLE.md` governs the AI-image renderer's prompts; this file governs code. `TASTE.md` overrides both when they conflict. Current source of truth rendered in `hybrid/slide-03-v2.html`.

Canvas: **1080 × 1350 (4:5)**. Page padding: **64px top/bottom, 72px left/right**. Everything else lives inside the zone grid.

---

## 1. Color tokens

| Token | Hex | Use |
|---|---|---|
| `--cream` | `#F2EFE9` | page background — never pure white |
| `--ink` | `#1F1D1A` | headlines, primary text |
| `--muted` | `#55524C` | body copy, taglines, secondary text |
| `--orange` | `#E8622C` | THE accent: emphasis words, badges, key icons, numbers |
| `--violet` | `#7C5CE0` | secondary accent: "connection/idea" concepts, alt keywords |
| `--green` | `#4C9A45` | success/check semantics only |
| `--panel-dark` | `#161616` | terminals, fake screenshots, code panels |
| `--panel-light` | `#FAF7F2` | cards, takeaway bars |
| `--border` | `#E3DDD2` | 1px card borders, divider lines |

Pastel chip fills (icon backgrounds): orange `#F8E7DC`, violet `#ECE7F9`, green `#E4EFE1`. Rule: chip tint = 10–12% saturation version of its icon's stroke color.

Terminal internals: text `#E8E6E1`, command verb `#7CE38B`, prompt `$` orange, faint texture bars `#2B2B29`, titlebar border `#262626`, traffic lights `#ff5f57` / `#febc2e` / `#28c840`.

Accent usage budget per slide: orange on 1–2 headline words + ≤3 inline keywords + badge. Violet ≤1 concept. Green only on checks. More = rejected.

## 2. Typography

Family stack: `"Segoe UI Variable Display"` for headlines, `"Segoe UI Variable Text"` for everything else; fallbacks `"Segoe UI", Inter, Arial`. Monospace: `"Cascadia Mono", Consolas`.

| Role | Size | Weight | Notes |
|---|---|---|---|
| Headline (h1) | 96px | **700 — never 800/900** | letter-spacing −1.5px, line-height 1.06, sentence case, ends with `.`, 1–2 words in `--orange` |
| Lede / body | 31px | 400 (bold spans 650) | line-height 1.5, color `--muted`, bold spans in `--ink` |
| Fact-row text | 28px | 400 | inline keywords colored + weight 650 |
| Badge text | 24px | 700 | white on orange, letter-spacing 1.5px, uppercase |
| Tagline (Z1) | 24px | 600 | letter-spacing 2.5px, uppercase, `--muted` |
| Takeaway | 30px | 500 (accent word 700) | |
| Terminal command | 31px | 400 | mono; only ONE readable command line per terminal |

Word budget: ≤ 30 readable words per slide. Headline ≤ 7 words.

## 3. Zone grid (the invisible grid)

Body = CSS grid, `grid-template-rows: auto 1fr auto auto`, `row-gap: 44px`.

```
┌─────────────────────────────────────┐
│ Z1  badge │ divider │ TAGLINE       │  auto
├─────────────────────────────────────┤
│ Z2  ┌───────────────┬────────────┐  │
│     │ heading       │            │  │  1fr
│     │ lede          │  character │  │
│     │ fact rows     │            │  │
│     │  (dividers)   │            │  │
│     └───────────────┴────────────┘  │
├─────────────────────────────────────┤
│ Z3  evidence strip (terminal/eq.)   │  auto
├─────────────────────────────────────┤
│ Z4  takeaway bar                    │  auto
└─────────────────────────────────────┘
```

- **Z1** header strip: orange pill badge (`padding 10px 22px`, radius 12px) + 1×30px vertical divider (`#C9C2B4`) + uppercase tagline. Gap 20px.
- **Z2** content: `grid-template-columns: 1.25fr 1fr`, gap 48px, vertically centered. Left column owns text; right column owns the character. Layout variants may flip columns or go single-column — but text and character never share a column.
- **Z3** evidence: full-width proof visual — terminal, fake screenshot, equation strip (icon + icon = icon), or stat grid. Exactly one.
- **Z4** takeaway: light panel, icon + one sentence, one orange word.

Zones may be omitted per layout (e.g. cliffhanger drops Z3), never reordered.

## 4. Spacing scale

Use only these steps: **4, 8, 12, 16, 20, 24, 28, 34, 44, 48, 64, 72**.

- Zone gap: 44 · Z2 column gap: 48 · headline→lede: 18 · lede→fact rows: 34
- Fact row padding: 24 vertical · chip→text gap: 22 · Z1 gaps: 20
- Panel padding: terminal body `28 36 32`, takeaway `26 36`, terminal titlebar `17 22`

## 5. Radii & shadows

| Element | Radius | Shadow |
|---|---|---|
| Terminal / dark panels | 22px | `0 16px 36px rgba(26,22,15,.16)` |
| Takeaway / light cards | 20px | none — 1px `--border` instead |
| Icon chips | 16px | none |
| Badge | 12px | none |
| Character ground shadow | ellipse `rgba(30,25,15,.10)`, ~250×24px | |

Rule: dark panels get shadow, light panels get border. Never both.

## 6. Vectors (lines, dots, arrows, accents)

All inline SVG. Icons: **Lucide paths only** — `fill="none"`, `stroke-width="1.8"`, `stroke-linecap="round"`, `stroke-linejoin="round"`, 30×30 in a 58×58 chip.

| Vector | Spec |
|---|---|
| **Row divider** | 1px **dashed** `--border`, between fact rows only (`.fact + .fact`) |
| **Z1 divider** | 1px solid `#C9C2B4`, 30px tall |
| **Scribble underline** | hand-drawn wave under ONE headline word: `<path d="M4 12 Q 50 2 100 11 T 200 10 T 296 9" stroke="#E8622C" stroke-width="7" stroke-linecap="round" fill="none">`, stretched `preserveAspectRatio="none"`, ~20px tall, sits −22px below the word. Max one per slide |
| **Sparkle (4-point)** | orange star path (see Z4 icon in v2) — takeaway bars, "magic" moments. Max 1–2 |
| **Pixel sparkles** | 1×1 grid-cell rects in `#F2B234` / `#E8622C`, scattered 2–3 near character |
| **Traffic lights** | 3 × 14px circles, gap 11px |
| **Terminal caret** | 16×34px solid `#7CE38B` rect, inline after command |
| **Faint text texture** | 11px tall bars, radius 6, `#2B2B29`, widths 40–60%, gap 13 — fake "more output" without readable words |
| **Arrows** | Lucide `arrow-right`, 1.8 stroke — cliffhanger "next →" and takeaway CTAs only |
| **Connection dots/lines** | graph motifs: 10–14px colored dots + 1px dashed lines — used in diagram-type Z3 strips |
| **Thought bubble** | pixel-style: rounded rect outline + 2 shrinking squares stepping toward character |

## 7. Character slot

- Position: Z2 right column (or Z3-adjacent for step slides), bottom-aligned, ground shadow underneath.
- Size: 300–400px wide (~25–30% of canvas width). Never overlaps text column.
- Current: hand-coded pixel SVG (`shape-rendering="crispEdges"`, 12px grid cells). **Interim only** — will be replaced by AI-generated transparent PNGs per pose (see `mascot/MASCOT.md` pose library). The slot contract stays the same: `<div class="character">` + shadow + image.
- Must interact with slide content (prop = slide verb). Floating/decorative = rejected.

## 8. Per-zone content rules

- Z1 badge text: `STEP NN` (proof steps) or `SLIDE N` (other), tagline = section name ≤ 3 words.
- Z2 fact rows: exactly 3 (2 acceptable, 4 never — TASTE pending). Each row ≤ 12 words, one colored keyword.
- Z3 terminal: 1 readable command max, 2–3 faint bars, nothing else legible.
- Z4: one sentence, ≤ 8 words, pattern "Statement. **Accent** payoff."

## 9. Render pipeline

```
& msedge --headless --disable-gpu --screenshot="<out>.png" --window-size=1080,1350 --hide-scrollbars "file:///<slide>.html"
```

Zero tokens, ~1s per slide. Export formats via `scripts/export.py`.
