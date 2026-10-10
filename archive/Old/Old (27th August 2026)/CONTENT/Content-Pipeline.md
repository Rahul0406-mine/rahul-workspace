# Content Pipeline — Automations Pal

The checklist to run every post through, from raw signal to shipped. Assembled from `CONTENT/References/diandra-escobar-full.md` (the 5-step writing process, the 4-bucket system, formatting basics), adapted for a solo founder with no team/Notion infra. Read alongside `CONTENT/References/content-pillars.md` (the 5 pillars this must map to) and `CONTENT/Signal-Bank.md` (the real signals to pull from).

## Step 0: Where the raw material lives

- **Signals** (real pain/dream scenes, real stats): `CONTENT/Signal-Bank.md`
- **Pillars** (which of the 5 this post serves): `CONTENT/References/content-pillars.md`
- **Vocabulary** (use/avoid terms): `IDENTITY/ICP/Vocabulary.md`
- **Voice standard** (for the de-slop gate): `.claude/skills/de-slop/references/checks/voice.md`
- No Notion Kanban (Diandra's infra assumes a team; skip it). Instead: `Claude Outputs/Linekdin/Posts/Drafts.csv` tracks status per post (currently just a header, start using it — see Step 6).

## Step 1: Choose intent (before writing anything)

Pick one, and only one, primary bucket. Everything else follows from this:

| Bucket | % target | What it does | Maps to |
|---|---|---|---|
| Growth | 35% | Expands reach, gets discovered | Hot takes, newsjacking, namejacking on AI-ROI news |
| Authority | 35% | Builds trust, "this person can help me" | Frameworks, workflow breakdowns, stat-backed posts |
| Conversion | 20% | Asks for the business | Only once Growth/Authority have earned trust — none shipped yet, too early |
| Personal | 10% | Makes you memorable | Build-in-public, vulnerability, the honest-timeline posts |

Cross-reference against the 5 pillars (ROI Gap, Workflow Redesign, Taste, Building in Public, Chasing Shiny vs Impact) — each pillar leans toward specific buckets, already mapped in `content-pillars.md`.

## Step 2: Pick the signal

Pull one real signal from `Signal-Bank.md` (scene-specific, not a supporting stat, unless the post is explicitly a stat/framework Authority post). One signal per post. Don't blend three signals into one post, dilutes the hook.

## Step 3: Write the body first

Per Diandra: hook second, body first. Get the actual content down — the scene, the number, the framework, the example — before worrying about the opening line.

## Step 4: Mine the hook from what you wrote

Read the body back. Find the most surprising/specific/contrarian line. Move it to the top. A hook must do one of three things: create curiosity, challenge a belief, or promise specific value.

## Step 5: Formatting pass

- 2-3 lines max per paragraph (mobile-first)
- White space between every paragraph
- 7th-8th grade reading level, plain words
- **No em dashes, anywhere** (standing project rule)
- Read it out loud. If you wouldn't say it, rewrite it
- CTA matches the bucket: Growth = a question; Authority = "comment X for the framework"; Conversion = a direct link/DM ask (not used yet, no offer live); Personal = often no CTA at all

## Step 6: De-slop gate before it ships

Run the `de-slop` skill against the finished draft. For outward LinkedIn copy, the fired checks are: AI writing tells, Factual accuracy, Consistency, Artifacts, Readability, Voice, Company fit, Completeness (Visual only if there's an image/carousel). Fix every blocker before posting — should-fix and polish are judgment calls.

Log the run to `Intelligence/de-slop-log.md` (already the pattern in use).

## Step 7: Track status

Log every post in `Claude Outputs/Linekdin/Posts/Drafts.csv`. Minimum columns: `Date, Pillar, Bucket, Signal Source, Status (Draft/De-slopped/Posted), Post URL`. Update the moment status changes, not in a batch later.

## Honest timeline (per Diandra, don't skip this expectation)

Posts 1-20 are practice. Posts 21-40 is where voice actually settles. Momentum shows up around post 41+. Comment flywheel (30 min/day engaging on posts whose audience matches the CMO/business-owner ICP) matters more than posting volume for the first 90 days — this is separate from the writing pipeline above but runs in parallel, daily, before opening drafts.

---

*Working checklist. First real-world run: refining the 5 hooks pulled from `Signal-Bank.md` this session. Adjust this file if the process breaks somewhere in practice — it's meant to get sharper with use, not stay fixed.*
