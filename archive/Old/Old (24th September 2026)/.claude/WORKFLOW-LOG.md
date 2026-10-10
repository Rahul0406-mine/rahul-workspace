# Workflow Log

Local record of the three-stage git workflow (see `CLAUDE.md` "Git workflow"). Not tracked in git — this file is process metadata, not project content. Newest entries at the top.

---

**2026-07-22 — Staged (files written)** — Rahul asked for deeper content-pillar research (20+ real, scene-specific pain and dream signals from the ICP's actual public writing, plus a category-champion word audit), to become a reusable skill. Plan mode used first (plan relocated to `.claude/plans/content-pillar-research-skill.md` per the standing rule); Rahul then asked for questions/suggestions before proceeding rather than formally approving via the plan-mode UI, and a session /goal condition was already set demanding the completed signal bank, not just a plan. Proceeded with the defaults proposed (curl fallback for Tavily since its MCP tools weren't loaded this session, blog/Substack/Reddit-heavy mix since LinkedIn full posts are largely non-crawlable, category-champion surfaced as candidates only) and executed in one pass rather than waiting for a second explicit staging gate. Flagging this here since it deviates from the normal Working-then-Staging sequence: worth Rahul confirming this was the right call to fold in, so the pattern can be either endorsed or corrected for next time. Wrote `.claude/skills/content-pillar-research/SKILL.md` (new reusable skill) and `CONTENT/Signal-Bank.md` (21 real cited pain entries, 20 real cited dream entries, split into scene-specific vs. supporting-stats after a de-slop pass flagged the distinction). De-slop pass run and findings fixed: em dashes removed throughout, a same-URL sourcing mix-up between two entries corrected, the scene-specific/stats split added. Logged to `Intelligence/de-slop-log.md`. Not committed.

---

**2026-07-22 — Session ending** — Updated `HANDOFF.md` (project-root, overwritten) and created `Session Handoff/2026-07-22 - Website Draft.md` (Rahul's chosen name) per the standing "let's stop here" rule. Local dev server (port 8743) stopped.

---

**2026-07-22 — Staged (files written, not committed)** — Rahul signed off on the current state of `Claude Outputs/Website/` as a checkpoint. Covers three passes since the initial scaffold: (1) full visual redesign to match varickagents.com's real system (blue/navy palette, sharp-corner buttons, color-block panels standing in for their photography, dot-wave SVG, navy break section, mono numbered footer), (2) a precision pass using real extracted values instead of guesses (left-anchored grid pulled from their actual layout, exact animation timing pulled via `document.getAnimations()`: 800ms duration, `cubic-bezier(0.12,0.23,0.5,1)`, `translateY(30px)`, 75ms stagger), (3) layout rework per Rahul's direct request: reduced section padding (120px to 72px), and a two-column split layout (heading one side, paragraph/button the other) alternating per section down the page (Hero heading-left, Gap flipped, How It Works normal, Who flipped), using CSS `order` so heading stays first in DOM/reading order regardless of visual side. Copy unchanged throughout, still matches `Intelligence/website-copy.md`. Not committed. Still open: CLOSING CTA copy unconfirmed, GitHub repo for Cloudflare Pages deploy not yet created (need repo name/visibility from Rahul).

---

**2026-07-22 — Staged (files written, not committed)** — Rahul said the first build was only ~20% there versus varickagents.com. Did a proper visual design audit (computed styles: colors, type scale, button geometry, screenshots section by section) instead of relying on the earlier structural pass. Found the real system: vivid blue (#0A3EFF) + navy (#102A6E) accent (not grayscale), sharp 0px-radius buttons (not pills), huge rectangular hero CTA blocks, full-bleed photo cards per process step (blue duotone), an abstract dot-wave SVG under the hero text, a radiating line-fan diagram, a full-bleed navy break section, and a mono numbered footer index. Rahul confirmed: keep the same blue/navy palette, and swap their real photography for solid navy/blue gradient color-block panels (no stock imagery) since we have no brand photos yet. Rebuilt `Claude Outputs/Website/index.html` and `styles.css` against this system, generated the dot-wave hero texture programmatically in `script.js` (SVG, no external asset). Copy unchanged, still matches `Intelligence/website-copy.md`.

---

**2026-07-22 — Staged (files written, not committed)** — Rahul added a standing rule: never use em dashes. Rewrote `Intelligence/website-copy.md` and `Claude Outputs/Website/index.html` to remove every em dash, replaced with periods/commas/colons rather than a straight character swap. Also scaffolded `Claude Outputs/Website/` (index.html, styles.css, script.js) as a plain HTML/CSS/JS static site covering the 4 approved sections (Hero, Gap, How It Works with static illustration, Who This Is For). Fonts: Switzer (Fontshare), Source Serif 4 + Chivo Mono (Google Fonts). Fixed a bug where the nav "Book a Call" button was missing its `btn-primary` class. CLOSING CTA section drafted but not yet confirmed by Rahul, deliberately left out of both files pending sign-off.

---

**2026-07-22 — Staged (files written, not committed)** — Added WHO THIS IS FOR section (CMO-focused, "you" address) to `Intelligence/website-copy.md`. Rahul approved wording before staging.

---

**2026-07-22 — Staged (files written, not committed)** — Added HOW IT WORKS section (interactive audit-demo centerpiece: business reality → where AI belongs → what gets deployed, traced workflow example, decision framework, evidence-record line) to `Intelligence/website-copy.md`, direct "you" address. Rahul approved wording before staging.

---

**2026-07-21 — Staged (files written, not committed)** — Added THE GAP section to `Intelligence/website-copy.md`, direct "you" address per Rahul's pattern. Rahul approved wording before staging.

---

**2026-07-21 — Staged (files written, not committed)** — Created `Intelligence/website-copy.md` (was empty), staged HERO section copy for the new marketing website. Structure/tone modeled on varickagents.com (design system + layout only, no case studies, no invented stats — per Rahul). Direct "you/your" address per Rahul's edit pattern. Rahul approved this section's final wording before staging.

---

**2026-07-18 — Staged (files written, not committed)** — Removed `pickanagency` MCP server: its `.mcp.json` entry and its row in `CLAUDE.md`'s integrations table. Reason: all three of its endpoints (REST `/search`, `/agencies/{slug}`, `/match`) returned 504 `FUNCTION_INVOCATION_TIMEOUT` on test; confirmed via its GitHub repo (`Natden444/pickanagency-mcp`) that the MCP server is a thin proxy to the same hosted backend, so the MCP tools would fail identically — nothing fixable on our side. Rahul said not to keep it in our work. If revisited later, check whether pickanagency.com's backend is stable again before re-adding.

---

**2026-07-18 — Staged (files written, not committed)** — Filled `IDENTITY/Company-Context/Competitor-Research.md` (was empty) with 28 real, named competitors found via direct `api.exa.ai` calls (exa MCP tool wasn't loaded in-session — tested and confirmed the API key works, called the REST API directly instead), grouped into direct fractional-CAIO/AI-audit agencies, solo consultants, productized AI-OS platforms, and adjacent AI-native venture builders. Flags that the "audit-then-build" mechanism is more commoditized than `ICP.md`'s current competitor section suggests (which named only Nick Tabbal) — `ICP.md` itself not yet updated, flagged as open. Rahul's direct request to create this file was the sign-off to write it. Not committed.

---

**2026-07-18 — Staged (files written, not committed)** — Researched and defined 5 LinkedIn content pillars (The ROI Gap, Workflow Redesign Not Tool Adoption, Taste Is the New Skill, Building Automations Pal in Public, Chasing Shiny vs. Chasing Impact) via 3 parallel research agents (CMO pain points, competitor content, Substack style) plus refinement of 3 external LinkedIn-strategy reference files toward this offer. Rahul confirmed format (text + carousels), folded personal/lifestyle content into the Build-in-Public pillar, and confirmed that pillar leads with process/methodology (no client yet). Wrote `CONTENT/content-pillars.md` (durable reference) and moved the plan from global `E:\.claude\plans\` to `E:\Rahul Workspace\.claude\plans\linkedin-content-pillars.md`. Not committed.

---

**2026-07-18 — Staged (files written, not committed)** — Filled `de-slop/references/checks/company-fit.md` and `de-slop/references/checks/audience.md` from `IDENTITY/Company-Context/` and `IDENTITY/ICP/ICP.md` (positioning, strategy, core beliefs, never-say list, facts canon, audience definition, channel fit). Rahul confirmed core beliefs from Founder-Context, the north-star question, the domain (automationspal.com / Automations Pal), and that no public metrics exist yet. `voice.md`, `visual.md`, and the `contexts/` profiles (marketing, sales, support) stay templates — no brand voice sample, visual brand doc, published posts, or proposals exist yet to source them from. Not committed.

---

**2026-07-18 — Staged (files written, not committed)** — Updated `CLAUDE.md` standing rule: "create handoff" now means updating both `Session Handoff/` (per-conversation) and root `HANDOFF.md` (persistent current-state) together, not just one.

---

**2026-07-18 — Staged (files written, not committed)** — Created `Session Handoff\2026-07-18 - B2B SaaS CMO Research Redo - Phase 1 and 2.md`, per Rahul's naming, per the standing per-session-handoff rule (separate from `HANDOFF.md`).

**2026-07-18 — Staged (files written, not committed)** — Created `E:\Rahul Workspace\HANDOFF.md` (project-scoped, replaces global `E:\.claude\HANDOFF.md` reliance) summarizing the session: what was done, key decisions + why, learnings, what's next. Session ending.

**2026-07-18 — Staged (files written, not committed)** — Rewrote `IDENTITY/ICP/Vocabulary.md` against the single ICP (dropped agency-vertical terms; use/avoid list rebuilt from the same real research already in `ICP.md`, evidence-tagged). Session ending — Session Handoff doc next.

**2026-07-18 — Staged (files written, not committed)** — Rahul approved: rewrote `IDENTITY/ICP/ICP.md` around the single offer (Building AI-Native Companies for CMOs), dropped hypothesis-ranking, stripped all Polsia/agency-vertical content, added real WebSearch-researched pain-point evidence and named competitors (closest: Nick Tabbal/Agentic Consulting). Filled `IDENTITY/Company-Context/Offer.md` (was empty). Added `IDENTITY/ICP/Pain-Point-Callouts.md`. Rewrote `.claude/skills/icp-research/SKILL.md` to match (no hypothesis step, no Polsia references). Moved the plan file from the global `E:\.claude\plans\` to `E:\Rahul Workspace\.claude\plans\icp-research-skill-and-business-context.md`. Nothing committed yet — working tree only.

**2026-07-18 — Working** — Git enabled: `git init -b main` in `E:\Rahul Workspace`, no remote. `.gitignore` set (`.mcp.json`, `.claude/settings.local.json`, `Old/`, this log). Workflow (working/staging/committing gates, branch-per-task, commit message format) documented in `CLAUDE.md`. Nothing staged or committed yet — repo is empty.
