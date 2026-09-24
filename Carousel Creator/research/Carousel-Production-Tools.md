# Carousel Production Tools — Beyond Canva/Adobe

*Curated from known design-tool ecosystem, not re-verified live this session (unlike the browser research above, this is knowledge-based, not screenshotted). Small/indie tools can shut down or change pricing — verify before depending on one for a real production pipeline. Flagged where confidence is lower.*

---

## Website / blog screenshots (you already have one — these fill gaps around it)

- **Urlbox.io** / **ScreenshotOne** — API-based site screenshot services, more control than a basic tool: full-page capture, mobile viewport, JS-render delay for slow-loading sites. Useful if your current tool can't handle a page that needs a few seconds to load.
- **Screely** — turns a raw screenshot into a styled browser-window mockup (adds the frame/toolbar automatically) — good when a carousel slide needs to *show* a website, not just paste a flat screenshot.
- **Shots.so** — drops a screenshot into a phone/laptop device frame with nice lighting/background presets, built specifically for social content. Faster than doing this manually in Figma.

## YouTube thumbnails — skip third-party "downloader" sites

Don't need a tool at all, and worth avoiding downloader sites generally (we hit a stray ad-driven download tab during the Pinterest research this session — that category of site is a real risk vector). YouTube thumbnails are public at a predictable URL:

```
https://img.youtube.com/vi/<VIDEO_ID>/maxresdefault.jpg
```

Grab the video ID from the YouTube URL (`youtube.com/watch?v=<VIDEO_ID>`), drop it into that pattern, done — no ads, no download-site risk, always current.

## Fonts — beyond Google Fonts/Canva defaults

- **Fontshare** (fontshare.com, Indian Type Foundry) — free, high-quality display + text fonts including several used across the "Editorial Serif Authority" and "Swiss Minimalist" style buckets from this research. *Worth checking directly whether Switzer specifically (your current site's font) is available here under a free commercial license — I recall it is, but confirm before relying on it.*
- **Velvetyne Type Foundry** (velvetyne.fr) — free, experimental/editorial French type collective. Distinctive, not seen everywhere.
- **Grilli Type** (grillitype.com) — premium Swiss-style foundry, matches the Swiss Minimalist bucket directly. Paid, but the actual source of the "Neue Montreal"-style look found in that research.
- **Fonts In Use** (fontsinuse.com) — not a font source, a searchable archive of real-world type usage. Useful for seeing a candidate font in an actual layout before committing.

## Icons — beyond generic stock icon packs

- **Phosphor Icons** (phosphoricons.com) — free, huge set, adjustable weight (thin/regular/bold/duotone) — flexible enough to match almost any of the 9 style buckets.
- **Tabler Icons** (tabler.io/icons) — free, MIT-licensed, very large set.
- **Lucide** (lucide.dev) — actively maintained fork of Feather Icons, clean minimal line style, free.
- **Iconoir** (iconoir.com) — free, modern, slightly warmer than Tabler/Lucide's pure-utility feel.

## Illustration / mascot / character libraries — beyond unDraw/Storyset defaults

(unDraw and Storyset are flagged deliberately below — they're free and good, but so common now that they read as a "generic AI-era startup" tell, the exact thing worth avoiding per the Neural Blue/Chrome Gradient findings.)

- **Open Peeps** (openpeeps.com, by Pablo Stanley) — free, hand-drawn mix-and-match people illustrations. Distinctive hand-drawn line quality, not vector-perfect like the generic packs.
- **Humaaans** (humaaans.com) — similar mix-and-match illustrated-people concept, different style, also free.
- **Blush** (blush.design) — a marketplace of illustration packs from many individual illustrators rather than one house style — more variety, less "every startup used this same pack" risk than unDraw/Storyset.
- **absurd.design** — surreal/collage-style illustrations, genuinely unusual, good if a style bucket wants to look nothing like a typical SaaS site.
- **DrawKit** (drawkit.com) — free illustration packs across several distinct styles, smaller studio than Freepik/Storyset.

## Color / gradient / texture

- **Coolors.co** — palette generator, fast way to test a candidate palette (e.g. the Warm Earthy Editorial cream/olive/terracotta combo) before committing.
- **Haikei.app** — generates blob shapes, wave dividers, and gradient-mesh SVG backgrounds for free — relevant directly to the Pastel Soft Gradient bucket found in this research.
- **Grainy Gradients** (or any "add film grain" tool/plugin) — layers a subtle grain texture over a flat gradient, which is often exactly what separates a premium-feeling gradient from the generic glossy-AI-startup look (Chrome Gradient bucket) — worth using deliberately if leaning into any gradient-based direction.

## Carousel assembly itself

- **Figma** — most flexible option if not already using it; has a large free community-template library too (search "LinkedIn carousel template" or "Instagram carousel template" inside Figma Community directly — often more specific/current than a generic search).
- **Gumroad** — worth a direct search for indie-made carousel template packs matching whichever style bucket gets chosen (e.g. "Swiss carousel template," "editorial LinkedIn carousel") — smaller creators sell narrowly-styled packs that look nothing like the default Canva template look, often for $10-30.

---

## Honesty check

This list is pulled from general knowledge of the design-tool ecosystem, not verified live in this session the way the Pinterest/Instagram/LinkedIn research above was (screenshots, real URLs, real DOM extraction). Small/indie tools in particular can go stale — before building a real production workflow around any of these, worth a quick live check that pricing/availability still matches what's described here. Say the word and I'll verify a shortlist before you invest time in any of them.
