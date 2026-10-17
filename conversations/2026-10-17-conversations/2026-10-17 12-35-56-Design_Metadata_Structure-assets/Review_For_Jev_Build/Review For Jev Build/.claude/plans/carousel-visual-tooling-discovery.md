# Carousel/Visual Tooling — Discovery Notes (no build yet)

## Context
Rahul asked three related questions about turning LinkedIn visual content into GIFs, building a future asset library, and how others produce this "hybrid code + icons/mascot" carousel style. This was explicitly a discussion turn ("do you have questions or suggestions"), not a build request — nothing gets implemented from this session. Findings get written to a new durable file in `CONTENT/` (not just this disposable plan file), since this is genuine reference material for future visual-content work, not a one-off note.

## What was found

**1. GIF feasibility** — `Old/carousel-pipeline`'s Hybrid HTML renderer (`hybrid/*.html` → headless-browser screenshot, confirmed real by reading `slide-03-v2.html`: fixed 1080×1350 canvas, CSS custom-property tokens, zone-grid layout) is directly animatable — CSS keyframes + frame capture, ideally via **Remotion** (has a `--codec=gif` / video render path built for exactly this, better fit than hand-rolled Puppeteer+ffmpeg). The Pure-AI static-PNG renderer is not directly animatable (no DOM) — best path if ever needed is compositing AI-generated art as an asset inside the animatable HTML layer, not animating the PNG itself.
Platform reality: LinkedIn doesn't support native animated GIF in feed — it flattens to static or needs native MP4 video. So the real target is a short native video post, not a literal `.gif` file, confirmed as the direction Rahul wants (see decision below).

**2. Asset library** — explicitly deferred by Rahul until VISUAL.md/VOICE.md exist. One reference noted for later: an AI brand-design skill called "opengfx" that generates coordinated logo/mascot/social-template systems together — not adopted, just flagged as possible prior art for that future stage.

**3. Hybrid code+icon carousel style — how others do it** (research, not implementation):
- **PostNitro's OpenClaw skill** — closest match to the sample image's whole category: chat-triggered agent → full carousel (PNG/PDF) for LinkedIn/IG/TikTok/X from a topic/URL.
- **HTML/CSS + Puppeteer screenshot** — independently documented by multiple creators (aimaker.substack.com's "Claude Skills + HTML/CSS" carousel posts; Houtini's Gemini+Claude carousel tutorial) — confirms `Old/carousel-pipeline`'s hybrid approach matches a real, currently-practiced pattern, not a dead end.
- **Satori** (Vercel) — production-grade HTML/CSS→SVG, built for single dynamic images (OG cards) not multi-slide carousels — relevant as prior art for the rendering mechanism only.
- **`awesome-openclaw-skills`** (GitHub, VoltAgent) — cataloged list of image/video-generation skills in this ecosystem, browsable for more examples later.

## Decisions (confirmed with Rahul, nothing executed yet)
- **GIF target = native LinkedIn video** (Remotion-rendered MP4), not literal `.gif` files. Build direction if/when this gets picked up: animate the Hybrid HTML slides, render via Remotion.
- **`carousel-pipeline` stays in `Old/`, read-only, for now.** Today was discovery only — not resuming/relocating it. Revisit once VISUAL.md/VOICE.md and the asset library are further along.

## Output
New file: `CONTENT/Visual-Content-Tooling-Research.md` — the findings above (GIF feasibility, hybrid-style research, the two confirmed decisions), written as a standalone reference doc. No other existing files are edited.

## Verification
N/A — research/discovery deliverable. Next actual build work on GIF/video rendering or the carousel pipeline should start from this file rather than re-discovering the same findings.
