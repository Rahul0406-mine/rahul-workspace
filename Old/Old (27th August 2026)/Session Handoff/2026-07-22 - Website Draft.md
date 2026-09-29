# Session Handoff — Website Draft
**Date:** 2026-07-22

## What happened this session

Started with a general question about building a website (UI/UX transitions, images, video, deploy to Cloudflare Pages) and ended with a staged first draft of the Automations Pal marketing site.

**Copy** (staged in `Intelligence/website-copy.md`):
- Modeled on varickagents.com's design/structure only — explicitly not their case studies or invented stats, per Rahul's read that their restraint (no exaggerated numbers) is what makes the site work.
- Also looked at learn.varickagents.com (their FDE-recruiting page) — content wasn't reusable (wrong audience) but its interactive audit-demo pattern mapped onto our own audit-then-build mechanism, so that got reused structurally.
- Written section by section in direct "you/your" address, approved one section at a time: Hero, The Gap, How It Works, Who This Is For.
- CLOSING CTA line was drafted ("You Can Prove AI Is Actually Paying Off For You.") but never explicitly confirmed — still open.
- Mid-session: new standing rule from Rahul, never use em dashes anywhere in this project. Applied retroactively to everything already written.

**Build** (`Claude Outputs/Website/`, plain HTML/CSS/JS, no framework):
1. First scaffold: grayscale, pill buttons. Rahul's verdict: "~20% there."
2. Redesign to match Varick's real system: blue `#0A3EFF` + navy `#102A6E`, sharp-corner buttons, big rectangular hero CTA blocks, navy full-bleed break section, mono numbered footer. Their real photography replaced with solid gradient color-block panels (no stock imagery — Rahul's choice).
3. Rahul pushed back again ("still looks bad," asked directly if I had limitations matching grid/animation). Did a real extraction pass: pulled the actual left-anchored grid (ours had been wrongly centered) and the actual animation timing via `document.getAnimations()` — 800ms, `cubic-bezier(0.12,0.23,0.5,1)`, `translateY(30px)`, 75ms stagger. No hard limitation, just hadn't done full extraction yet.
4. Layout rework per direct request: cut section padding (120px → 72px), added a two-column split layout alternating per section (heading one side, body the other, zigzag down the page), using CSS `order` to keep the heading first in reading order regardless of visual side.

Session ended with Rahul staging this state as a checkpoint.

## Key decisions and why

- Design system + structure reused from Varick, content and stats entirely ours — Rahul's explicit boundary, matches existing brand restraint.
- Color-block panels over stock photography, static illustration over full click-through interactivity — Rahul picked the lower-effort option both times when asked directly.
- Same blue/navy accent as Varick, not a new brand color — explicit choice, fastest path to matching the reference.
- GitHub-connected Cloudflare Pages deploy, carved out as a scoped exception to the workspace's local-only git rule (logged in `CLAUDE.md`) — Rahul's direct instruction, applies only to the website subfolder.

## Learnings worth keeping (candidates for /reflect)

- Never use em dashes anywhere in this project — new global rule for this workspace, not just website copy.
- "Match this reference site" needs real computed-style/color/animation extraction, not screenshot-and-vibes matching. `document.getAnimations()` pulls exact Web Animations API timing even for JS-driven (non-CSS-transition) animation — reach for it early, not as a third correction pass.
- Framer sites inline all CSS into `<style>` tags — readable straight from the DOM, no scraping tool needed, and no scraping tool could reach Framer's real proprietary source anyway (never ships to the browser).
- Browser pane scroll/screenshot tools intermittently hang or blank out past the first viewport — a tool quirk (happened on the reference site too), not a bug in our build. Work around with `window.scrollTo` via `javascript_exec` plus `get_page_text`/`read_page`.
- Local `file://` previews render as static snapshots even inside the project folder — always use a real local server (`python -m http.server`) for live QA. (Repeat finding from the 2026-07-21 session — worth making a standing habit.)

## What's next

1. Confirm the CLOSING CTA copy line, then add it to both `Intelligence/website-copy.md` and `index.html`.
2. Get a repo name + public/private preference from Rahul, create the GitHub repo, connect Cloudflare Pages.
3. Nothing committed to git yet — current state is staged (on disk) only.
4. Local dev server (port 8743) was not left running — restart it (`python -m http.server 8743` from `Claude Outputs/Website/`) to resume visual QA.
