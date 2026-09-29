# Refining De-Slop Skill 1

Session date: 2026-07-18

## What Was Done

Refined the `de-slop/` skill's Company Slop Check files using the IDENTITY docs built in the prior session.

- Confirmed the skill's `company-fit.md`, `voice.md`, `audience.md`, and the `contexts/` profiles were still all placeholder templates — the skill was never actually usable against Automations Pal's real standards.
- Checked for the "companion adapter skill" referenced in `de-slop/SKILL.md` (meant to auto-generate these check files) — it doesn't exist in the repo. No adapter to run; filled the files by hand instead.
- Assessed what IDENTITY material now exists to source from: `Founder-Context.md`, `Positioning-and-POV.md`, `Offer.md`, `ICP.md`, `Vocabulary.md`, `Pain-Point-Callouts.md` — all present and substantive from the prior session's rebuild.
- Filled `de-slop/references/checks/company-fit.md` in full: positioning, strategy layer, core beliefs, never-say list, and a facts canon (offers/pricing, domain, team, metrics — most marked explicitly N/A rather than invented, since this is a solo pre-revenue founder with no public metrics or social proof yet).
- Filled `de-slop/references/checks/audience.md` in full from `ICP.md`.
- Left `voice.md`, `visual.md`, and all three `contexts/` profiles (marketing, sales, support) as templates — none of the source material they need exists yet (no brand voice sample, no visual brand doc, no published posts, no sent proposals).
- Both filled files staged (written to disk), not committed.
- Logged the staging in `.claude/WORKFLOW-LOG.md`.

## Key Decisions (and why)

- **Hand-fill instead of building the adapter skill first** — only one company profile exists to generate from (no reuse case yet), so building a generalized adapter would be premature abstraction. Filled the two ready check files directly.
- **Mark missing facts N/A explicitly, never invent** — team, metrics, social proof, legal entity, and founding date have no real values yet. Following the standing "real research over invented specifics" rule from the ICP rebuild, these are stated as open/N/A in the facts canon rather than left as template brackets or guessed at.
- **Voice/visual/contexts left untouched, not stubbed** — these need real source material (a voice sample, a visual brand doc, actual published posts, actual proposals) that doesn't exist yet. Filling them now would mean fabricating the very thing the skill exists to prevent (invented "voice" that isn't Rahul's).

## Answers Rahul Gave This Session

- Core beliefs: pull from Founder-Context.md (freedom over prestige, systems that compound, clarity over hustle; audit-not-train; real research over invented specifics; run lean; build in public honestly).
- North star question confirmed: "Does this show individual AI productivity becoming company-level ROI?"
- Domain: automationspal.com. Business name: Automations Pal. (First time either has been stated anywhere in the repo.)
- No public metrics exist yet — confirmed N/A rather than left open.

## Learnings

- The de-slop skill's own SKILL.md promises an adapter skill that was never built — worth remembering this is aspirational documentation, not a real dependency, next time de-slop needs updating.
- Company-fit facts canons for a pre-revenue solo founder will legitimately have several N/A sections (team, social proof, metrics) — that's correct output, not an incomplete job.

## What's Next

De-slop is now usable for company-fit and audience checks on any output. Still blocked, waiting on material Rahul needs to produce first (not on more digging):
- **voice.md** — needs a stated voice DNA + a real 1:1 message sample.
- **visual.md** — needs a visual brand doc.
- **contexts/marketing.md** — needs real published LinkedIn posts to distill from (blocked on goal #1 this month: start posting).
- **contexts/sales.md** — needs a real proposal/follow-up, good and weak examples (blocked on landing conversations).
- **contexts/support.md** — lowest priority, no clients yet.

Also still open from the prior session, unrelated to de-slop: the skill's location isn't under `.claude/skills/` so it doesn't show as invokable yet (unresolved, flagged again); nothing in the repo is committed to git; the reachability check for CMO/business-owner contacts hasn't been run; `Offer.md` pricing remains an untested anchor.
