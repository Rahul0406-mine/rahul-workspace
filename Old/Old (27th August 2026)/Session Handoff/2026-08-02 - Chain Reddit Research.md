# Chain Reddit Research — 2026-08-02

Full session narrative. See `HANDOFF.md` (project root) for the tight current-state summary; this is the detailed per-session record.

## 1. Obsidian as Notion-clone / second brain — feasibility and setup

- Answered Rahul's opening questions on whether a RAG system or Obsidian-based second brain is needed. Verdict: no real RAG needed at current/near-term scale — grep/Read over plain markdown already works; Obsidian's value is structuring for Rahul's own navigation (frontmatter, MOCs, Bases/Kanban views), not retrieval speed for me.
- Scaffolded `Dream 100/` — `_MOC.md`, `_Template-ICP.md`, `_Template-System.md`, `ICPs/`, `Systems/` — the vault structure for studying target companies/people and the automation systems built for them.
- Confirmed this project's vault root doubles as the Obsidian vault (`.obsidian/` already present at `E:\Rahul Workspace\`), separate from the off-limits `E:\Obsidian\`.
- Walked through the full installed plugin list (47 plugins), flagged direct duplicates (icon-folder vs iconic, multi-column-markdown vs columns), redundant-with-core options (Templater vs core Templates, Dataview not installed but Bases already core-enabled), and confirmed TaskNotes + Periodic Notes are NOT duplicates (different jobs — task tracking vs. calendar journaling). Rahul trimmed the plugin list based on this; re-verified afterward (Kanban now enabled, duplicates resolved).

## 2. Vibe transcription app detour (resolved, then fully reversed)

- Investigated the `Vibe` desktop app (thewh1teagle/vibe) after it crashed mid-transcription — traced the crash via GitHub source to `sona` (its whisper.cpp sidecar), root-caused to either a corrupt partial model download or a GPU/VRAM allocation failure on the machine's NVIDIA MX350 (2GB VRAM, likely culprit).
- Decided to bypass the GUI entirely: installed whisper.cpp (CPU-only build) + confirmed yt-dlp/ffmpeg already present via WinGet. Ran a real end-to-end test (yt-dlp → ffmpeg → whisper-cli) transcribing a real YouTube video successfully.
- Per Rahul's later request, fully removed the whisper.cpp installation (`E:\Tools\whisper.cpp\`) and killed the running process — yt-dlp kept since it was pre-existing. No transcript ended up saved (`Transcript Notes/` stayed empty), and this was explicitly **not** to be written into any handoff — noted here only because the full narrative needs it, no further action expected.

## 3. Reddit research — topic-based (Sources/)

Used `opencli` (browser automation on Rahul's real logged-in session) for **occasional, human-scale reading**, explicitly not bulk/automated scraping — this distinction was discussed at length early on: Reddit's User Agreement bans "automated means" regardless of whether it's an API or a scripted browser, so the whole research method stayed scoped to reading like a human would (top posts, real threads, real comments), never systematic harvesting.

Notes written to `Sources/`:
- `reddit-socialmedia-ai-sentiment.md` — r/socialmedia, general AI sentiment (mostly negative/critical of AI slop, unprompted).
- `reddit-ai-marketing-agencies.md`, `reddit-managing-multiple-ai-tools.md`, `reddit-team-members-using-ai.md`, `reddit-problem-with-ai-cost.md`, `reddit-need-help-askmarketing.md` — Rahul's 4 original search questions plus a 5th ("need someone to help me with this"), run across r/marketing and r/AskMarketing.
- `reddit-em-dash-ai-tell.md` — 191-upvote thread, near-unanimous: marketers actively strip em-dashes because clients call it out as an AI tell. Directly validates the workspace's standing no-em-dash rule with real market evidence, not just internal taste.
- `reddit-ai-content-standards.md` — "the floor rose, the ceiling got harder to reach" — independent commenters converging on why de-slop/differentiation matters now.
- `reddit-marketers-replaced-by-ai.md` — a real consulting-firm owner's comment: "the competitive advantage isn't the tool, it's the system" — nearly Automations Pal's own thesis, said unprompted by a stranger.
- `reddit-claude-skills-marketing.md` — other practitioners independently building near-duplicates of this workspace's own architecture (an AI-tell-flagging Claude Skill, per-client "current-state + decision log" files).
- `reddit-chatgpt-citation-geo.md` — key tactical finding: LLMs treat specific subreddits as trusted sources per topic, pulling from only 3-5 per prompt — which subreddits matters more than post volume.
- `reddit-marketing-challenges-2026.md` — "bottleneck is decision clarity, not capacity" — three independent commenters converged on this, a sharper pitch angle than "we produce content faster."
- `reddit-b2bmarketing-4questions.md` — r/b2bmarketing pass, richest find: a GEO post citing real 2026 Semrush data — Reddit (11.29%) and LinkedIn (11.03%) are the two most-cited domains in AI-generated answers, ahead of Wikipedia; company websites don't crack the top 20.

## 4. Contributor chain-research (People/)

Took the highest-value commenters from the topic research and pulled their public post/comment history (`opencli reddit user-posts`/`user-comments` — same public-browsing scope as above, not bulk profiling) to see where else they're active:

- `People/kaancata.md` — **closest peer found**: a solo consultant running an "AI operating layer per client" business through Claude Code/Codex, posting across r/agency, r/gohighlevel, r/revops, r/ClaudeGTM, r/MarketingAutomation and more. Worth a slower read later — very close to Automations Pal's own model, independently arrived at.
- `People/nick-profound.md` — likely affiliated with "Profound" (a GEO-tracking product); mapped an entire GEO/AEO subreddit cluster (r/tryprofound, r/aeo, r/seogrowth, r/AISEOTricks, r/SEO_LLM, and more) that wasn't in the original tracked list at all.
- `People/binnyagarwal2411.md` — running live Reddit-for-AI-citation experiments for a real client, in public.
- `People/commissiondry8792-and-flintavenueamy.md`, `People/b2bmarketing-contributors.md` — thinner profiles, still logged.
- `People/_index-new-communities-found.md` — the actual payoff artifact: a clustered map of every new subreddit surfaced this way (GEO/AEO cluster, agency-ops/tooling cluster, Claude/AI-tool cluster, B2B-SaaS/sales cluster from the second chain-research round).

## 5. The LinkedIn post — "chain research" build-in-public

- First full draft covered too many findings at once; a full de-slop pass (8 checks, 3-subagent bundles) came back **Not ready** on Completeness — real lesson: anti-ai's discourse-fracture recipe (drop most points, fixate on ONE story, ≤160 words) directly fights a request to cover multiple findings. The two goals can't both be maximized in one short fractured post.
- Rewrote anchored on Rahul's actual real sequence of events that day (crashed transcription app → pivoted to reading Reddit → the em-dash/GEO discoveries), passed anti-ai's 14-point self-verify checklist honestly (flagged the two boxes that didn't fully check: word count slightly over ~160, no natural place for the "named dialogue" ingredient).
- Rahul then supplied his own raw Wispr Flow draft directly ("I found more subreddits using AI in 5 minutes than when I was using AI 2 days ago...") — corrected only clear dictation typos (memebers, hundered, communites, Bamm!!!I), left one ambiguous line ("surferd Reddit, Inc.") for Rahul to clarify rather than guessing, per the anti-ai interleave protocol's core rule: never paraphrase a human's own sentences.

## 6. The visual — Excalidraw diagram + HTML composite + 3 brand variants

- Built the diagram as a raw `.excalidraw` JSON file directly (no Obsidian GUI interaction needed) — iterated through 5 versions:
  1. Simple root → avatars → communities tree
  2. Scaled to 10+ scattered contributor dots — visually cluttered, no overlap-checking
  3. Added a center hub + real collision-avoidance placement (verified programmatically, zero overlaps)
  4. Same layout, top contributors recolored gold to visually separate "matters" from "just present"
  5. **Final structure**: redesigned left-to-right as a flow (community → contributors → community → contributors → community) per Rahul's own suggestion — solved the center-clutter problem entirely, reads as a clear step-by-step narrative instead of a tangled web
- Composited into an HTML square post (1080x1080) styled after a real reference carousel series (`Old/Post 1/`, permission granted this session) — Obsidian-style app window (title bar, traffic-light dots, sidebar) holding the exported diagram PNG, headline/subtext, OpenCLI + Reddit icon chips, dark terminal box, sparkle decorations.
- First full draft's de-slop pass caught a real blocker: the headline used a generic system-font fallback, contradicting real stored brand research (`IDENTITY/Company-Context/Visual-Taste-Research.md`, `Visual-Direction-Options.md`) that had already identified the right typefaces. Corner-radius and orange-vs-navy-accent also flagged as should-fix.
- Confirmed the stored visual research is genuinely useful (not just internal justification) — it's evidence-based (real `getComputedStyle` extraction from 7 named competitors, a 9-style Pinterest audit with real hex codes) and already names 3 concrete top options.
- Built all 3 as real variants: **A — Editorial Serif Authority** (Source Serif 4 + Inter Tight, navy/cream, matches current site), **B — Warm Earthy Editorial** (Fraunces + Work Sans, terracotta/olive, tree-branch doodles, zero competitors occupy this), **C — Swiss Minimalist Grid** (Archivo, strict black/white grid, zero competitors occupy this either).
- Rahul picked **C**. Confirmed and accepted the tradeoff that grayscale-filtering the diagram in this variant loses the gold/color contributor-highlight meaning — his explicit choice after being shown it plainly.
- Exported final PNG via **headless Chrome** (`chrome.exe --headless --screenshot --window-size=1080,1080 --force-device-scale-factor=2`) — 2160x2160, no Obsidian GUI or Puppeteer install needed. New known-good export method for future HTML-designed assets.

## What's Next

- Rahul's sign-off needed before publishing either the LinkedIn post text or the final PNG (standing draft-only rule).
- Open, lower-priority threads: 3 queued Reddit search terms not yet run, the newly-found GEO/AEO subreddit cluster not yet researched in depth, and the Notion-style CRM folders (`Content/`, `Outreach/`, `Library/`) still unscaffolded beyond `Dream 100/` and the `Sources/` research notes.
