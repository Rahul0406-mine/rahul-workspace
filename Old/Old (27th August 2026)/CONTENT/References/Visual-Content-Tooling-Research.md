# Visual Content Tooling — Research Notes

Discovery pass on turning carousel visuals into animated content, and how others build this "hybrid code + icons/mascot" style. No build happened yet — this is reference material for when that work starts.

## 1. GIF / animation feasibility

`Old/carousel-pipeline` has two renderers:

- **Hybrid HTML** (`hybrid/*.html` → headless-browser screenshot) — confirmed by reading `slide-03-v2.html`: real HTML/CSS on a fixed 1080×1350 canvas, CSS custom-property tokens, zone-grid layout. **This is directly animatable.** Add CSS keyframes to elements (text reveal, icon pop-in, mascot bounce), then render frames out. Best tool for this: **Remotion** — a library built specifically for programmatic video from React/HTML, with a render path purpose-built for exactly this (better fit than hand-rolling Puppeteer + ffmpeg frame capture).
- **Pure-AI** (Gemini/GPT static PNG output) — **not directly animatable**, no DOM to animate, only pixels. If ever needed: composite the AI-generated art (mascot, background) as a static asset dropped *into* the animatable HTML layer, rather than trying to animate the PNG itself. Cheaper fallback: Ken-Burns pan/zoom via ffmpeg, though that's low-impact.

**Platform reality check:** LinkedIn does not support native animated GIF uploads in feed — a GIF either flattens to a static frame or needs to go up as native video (MP4). So "turn it into a GIF" really means "turn it into a short native video post," which is a different post type than a swipeable carousel (one video, not swipe-through slides).

**Confirmed direction:** target native LinkedIn video via Remotion (animate the Hybrid HTML slides, render as MP4), not literal `.gif` files.

## 2. Asset library (fonts, icons, social icons, elements)

Explicitly deferred until `VISUAL.md` and `VOICE.md` exist — not building this now.

One reference worth knowing about for later: **"opengfx"** — an AI brand-design skill/tool that generates coordinated brand asset systems together (logo, mascot, social templates) rather than one at a time. Not adopted, just flagged as possible prior art for when the asset-library stage actually starts.

## 3. How others build this hybrid code + icons/mascot style

The sample post (`Old/Post 1/...#openclaw...webp`) is a "STEP 05" tutorial-style slide: terminal screenshot + pixel-art mascot + icon-row checklist + photo background + bold typography overlay. Researched whether this is a documented pattern others share, or something `carousel-pipeline` invented in isolation. It's the former:

- **PostNitro's OpenClaw skill** — closest match to the sample's whole category. A chat-triggered agent skill (Telegram/Slack/Discord) that takes a topic, article URL, or X post and outputs a fully designed carousel (PNG or PDF) for LinkedIn/IG/TikTok/X — AI writes the content, designs the slides, delivers the output. Same "agent does the whole carousel" shape as what we're building toward.
- **HTML/CSS + Puppeteer screenshot** — independently documented by multiple current creators, not just us: aimaker.substack.com has specific writeups on "Claude Skills + HTML/CSS" carousel generation; Houtini has a Gemini+Claude carousel tutorial. Confirms `carousel-pipeline`'s hybrid-renderer approach matches a real, currently-practiced technique — not a dead end or an over-engineered detour.
- **Satori** (Vercel) — the production-grade version of "code renders a pixel-perfect image," though built for single dynamic images (Open Graph cards) rather than multi-slide carousels. Relevant as prior art for the rendering mechanism, not a direct tool swap.
- **`awesome-openclaw-skills`** (GitHub, maintained by VoltAgent) — a cataloged list of image/video-generation skills in the OpenClaw ecosystem. Worth browsing for more examples when this becomes active work.

## Decisions on record

- GIF target = native LinkedIn video (Remotion-rendered MP4), not `.gif` files.
- `carousel-pipeline` stays in `Old/`, read-only, for now — today was discovery, not resumption. Revisit once `VISUAL.md`/`VOICE.md` and the asset library are further along.
