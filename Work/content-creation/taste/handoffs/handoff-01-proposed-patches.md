# Proposed exact patches for handoff-01

These are patches for the repository session to apply. They have not been applied to the private repository. Do not edit any `## FIXED` section.

## B02: remove unsourced script lines and add provenance gate

**File:** `Work/content-creation/taste/tests/2026-12-20-skill-test.md`

**Before:**
> So they use it, and they remember who gave it to them.

**After:** delete this line. There is no source for the promised memory/brand effect in Rahul's speech or a pipeline result.

**Before:**
> And I think anyone who uses AI to review their own work runs into this sooner or later.

**After:** delete this line. It generalises about other people without evidence.

**Before:**
> By the end, you'll have the handoff doc I use now, section by section.

**After:** delete this line. It is a borrowed NetworkChuck-style contract, not a line supported by Rahul's speech. If a viewer promise is needed, Rahul must supply or approve wording grounded in what the handoff actually contains.

**File:** `.claude/skills/write-like-rahul/SKILL.md`

**Before (Step 1):**
> Get the facts from a real source (his work record, a study note, his own message). No source, no script. Never invent results, clients or numbers.

**After:**
> Get the facts from a real source (his work record, a study note, his own message). No source, no script. Never invent results, clients or numbers. Before handover, trace every factual, evaluative or generalising sentence to Rahul's words or a named source. Mark connective wording written by Claude as Claude's. A sentence marked Claude must not introduce an unsupported result, audience claim, promise or generalisation.

**File:** `Work/content-creation/taste/writing-rules.md`

**Before (checklist ending):**
> - [ ] Claude's sentences are marked if the script mixes in his raw lines.

**After:**
> - [ ] Every factual, evaluative or generalising sentence has a source or is clearly marked as an unverified question for Rahul.
> - [ ] Claude's connective sentences are marked as Claude's and introduce no unsupported result, promise or generalisation.

## B03: add a diagnostic sentence-length check

**File:** `Work/content-creation/taste/writing-rules.md`

**Before (Do 7):**
> Sentence length: mixed, mostly medium. Median spoken sentence in Handy is about 21 words. Aim for 8 to 25, with an occasional long chain joined by "and then" or "so that means". Never chop into three-word fragments: the blind copy tests scored chopped "plain voice" 60 against 83.

**After:**
> Sentence length: mixed, mostly medium. Median spoken sentence in Handy is about 21 words. Use 8 to 25 words as a guide, with occasional longer chains joined by "and then" or "so that means". Never chop into three-word fragments. Before handover, report the script's median sentence length and compare its spread with Rahul's spoken sample. If nearly every sentence is short or the median is materially below his sample, check whether the writing has been over-compressed. Do not pad sentences just to hit a number; read them aloud and revise only where the rhythm sounds unlike him. The blind copy tests scored chopped "plain voice" 60 against 83.

**Add to the checklist:**
> - [ ] Sentence-length median and spread checked against the roughly 21-word spoken median; no padding added to satisfy a metric.

## B05: include the personal-brand long-form findings and mark short-form scope

**File:** `Work/content-creation/taste/long-form.md`

**Before (Sources paragraph):**
> On branch `content/emotion-analysis-2026-12-20`: `emotion-analysis/short-vs-long.md`, `hooks.md`, `retention-patterns.md` (27 long videos, 9,166 tagged lines, from AI LABS 7, NetworkChuck 7, Andres Vidoza 5, Jordan Pulmano 4, Tim Yakubson 4). On branch `content/shorts-library-2026-12-20`: `references/long-form/creators/*.md`, `references/long-form/iterations/README.md`, `references/copywriting-learnings.md`, `references/handoff-copywriting-2026-12-19.md`. All scores are AI judges, not viewers.

**After:**
> On branch `content/emotion-analysis-2026-12-20`, commit `588e573`: `emotion-analysis/short-vs-long.md`, `hooks.md`, `retention-patterns.md` (27 long videos, 9,166 tagged lines, from AI LABS 7, NetworkChuck 7, Andres Vidoza 5, Jordan Pulmano 4, Tim Yakubson 4), plus `emotion-analysis/personal-brand/README.md`, `openings.md`, `retention-patterns.md` and `personal-brand-vs-creator-long.md` (11 personal-brand videos, 12,093 tagged lines). On branch `content/shorts-library-2026-12-20`, commit `a92091f`: `references/long-form/creators/*.md`, `references/long-form/iterations/README.md`, `references/copywriting-learnings.md`, `references/handoff-copywriting-2026-12-19.md`. These are separate datasets; do not combine their averages. All scores are AI judges, not viewers.

**Add after the existing "Opening" rules:**
> **Opening evidence from the personal-brand set:** its 11 long videos use a mix of curiosity gaps (10 tagged openings), outcome promises (8), story drop-ins (6), number promises (5), bold claims (4), contrarian openings (4), call-outs (3), cold opens (3), questions (2) and result-first openings (2). These are frequency counts, not quality scores. Keep the existing moment-first preference because the separate opening rewrite test favoured it; treat story, curiosity and outcome promises as additional structures to consider when the real footage supports them. Do not claim this personal-brand count proves one hook is better.

**Add in the Middle, after current rule 6:**
> **Use claim/teaching runs as alternatives to demo-first runs.** In the personal-brand set, frequent function sequences include Teach → Proof → Proof (132 runs across 11 videos), Claim → Proof → Proof (94), and Proof → Proof → Claim (85). These are options for ordering a section: explain a point, show evidence, then add another proof or state what the evidence means. Keep the evidence real and write the transitions in Rahul's words. This is a pattern count, not a mandatory template or proof of audience retention.

**Add a short note under the question rule:**
> The personal-brand long-form set has a similar direct-you share to the creator-long set (15.2% versus 15.5%). This does not override Rahul's own preference for I/we and colleague-like questions; use direct-you only where it fits his own wording.

**File:** `Work/content-creation/taste/short-form.md`

**Before (Sources paragraph ending):**
> On branch `content/shorts-library-2026-12-20`: `references/playbook.md`, `references/copywriting-learnings.md`. All scores in those files are AI judges, not viewers.

**After:**
> On branch `content/shorts-library-2026-12-20`, commit `a92091f`: `references/playbook.md`, `references/copywriting-learnings.md`. The personal-brand comparison in `content/emotion-analysis-2026-12-20` is a set of 11 long videos, not short-form videos, so it is not evidence for these short-form rules. All scores in the cited playbooks are AI judges, not viewers.

## B06: make unmerged-branch citations reproducible

**Files:** `Work/content-creation/taste/voice-profile.md`, `short-form.md`, `long-form.md`.

**Before (voice-profile source references):**
> From `emotion-analysis/short-vs-long.md` and `references/playbook.md` (branch content/emotion-analysis-2026-12-20).

**After:**
> From `Work/content-creation/emotion-analysis/short-vs-long.md` and `Work/content-creation/references/playbook.md` on branch `content/emotion-analysis-2026-12-20`, commit `588e573`. These references are available only when that branch's files are present in the checkout.

**Before (short-form Sources paragraph):**
> On branch `content/emotion-analysis-2026-12-20`: `emotion-analysis/short-vs-long.md`, `hooks.md`, `retention-patterns.md` (36 shorts, 501 tagged lines, from Greg Isenberg 16, Nate Herk 13, Nick Saraev 5, Harry Long 2). On branch `content/shorts-library-2026-12-20`: `references/playbook.md`, `references/copywriting-learnings.md`. All scores in those files are AI judges, not viewers.

**After:**
> On branch `content/emotion-analysis-2026-12-20`, commit `588e573`: `Work/content-creation/emotion-analysis/short-vs-long.md`, `hooks.md`, `retention-patterns.md` (36 shorts, 501 tagged lines, from Greg Isenberg 16, Nate Herk 13, Nick Saraev 5, Harry Long 2). On branch `content/shorts-library-2026-12-20`, commit `a92091f`: `references/playbook.md`, `references/copywriting-learnings.md`. These citations resolve only when the named branch files are merged or otherwise present in the checkout. All scores are AI judges, not viewers.

Apply the same branch + commit + availability qualification to every source reference in `long-form.md` and `voice-profile.md`. Do not state that a file is on main until it has actually merged.

## B07: correct stale review status

**File:** `Work/content-creation/taste/README.md`

**Before:**
> Status: draft v1, Dec 20, 2026. Nothing here has been reviewed by Rahul yet.

**After:**
> Status: draft v1, Dec 20, 2026. Rahul has answered the five voice questions and supplied the anti-ai/de-slop and GTM-pipeline requirements recorded below. The taste rules and example scripts have not yet been reviewed or approved as a whole, and no script has been read aloud by Rahul.

**File:** `Work/content-creation/taste/examples.md`

**Before:**
> Status: draft v1, Dec 20, 2026. "Before" is the kind of line the analysed creators or AI writers produce. "After" is the same idea at the Cleaned level from `writing-rules.md`, built from his own phrasing. These are examples for tuning, not finished posts, and nothing here has been checked by Rahul yet.

**After:**
> Status: draft v1, Dec 20, 2026. "Before" is the kind of line the analysed creators or AI writers produce. "After" is the same idea at the Cleaned level from `writing-rules.md`, built from his own phrasing. These are examples for tuning, not finished posts. Rahul's five voice answers and later requirements have been incorporated into the taste work, but he has not yet reviewed or approved these examples as a set.

## B09: scope check-pass instructions without overriding draft-post

**File:** `.claude/skills/write-like-rahul/SKILL.md`

**Before (Load first item 5):**
> `Work/content-creation/taste/check-pass.md`: the anti-ai and de-slop pass every piece goes through, and where they clash with his voice.

**After:**
> `Work/content-creation/taste/check-pass.md`: the anti-ai and de-slop pass for scripts written with `write-short` and `write-long`, and where the checks clash with his voice. For LinkedIn and X posts, `draft-post` owns the workflow; do not add anti-ai or de-slop unless Rahul asks.

**Before (Step 5):**
> Run the checklist in `writing-rules.md`, then the check pass in `check-pass.md` (anti-ai reader-mode audit, then de-slop).

**After:**
> Run the checklist in `writing-rules.md`. For video scripts, run the check pass in `check-pass.md` (anti-ai reader-mode audit, then de-slop). For posts, follow `draft-post`'s own instructions; do not run those checks unless Rahul asks.

**Before (Step 6):**
> Mark which sentences are his (quoted or cleaned from his words) and which are Claude's, as `draft-post` does.

**After:**
> Mark which sentences are Rahul's (quoted or cleaned from his words) and which are Claude's. For posts, retain the attribution format required by `draft-post`.

## B10: add TR18 guard to shared skill body (do not edit its FIXED section)

**File:** `.claude/skills/write-like-rahul/SKILL.md`

**Before (after Step 1):**
> 2. Pick the level: raw, cleaned (default for scripts) or tight (shorts, X).

**After:**
> 2. For any claimed GTM result, use only work completed through the GTM pipeline (v2.1). Never use the older 120-company research as a GTM result. If no relevant pipeline work exists, stop and ask Rahul. A hypothetical may explain an idea but must never be presented as a result.
> 3. Pick the level: raw, cleaned (default for scripts) or tight (shorts, X).

Renumber the remaining steps. Do not insert TR18 into the `## FIXED` section; that section is owner-controlled.

## B11: make the three writing levels consistent with TR11

**File:** `Work/content-creation/taste/writing-rules.md`

**Before (Tight row):**
> | Tight | Shorts under 60 seconds | Cleaned, then one idea per section and fewer check-ins. Still his words. |

**After:**
> | Tight | Short posts or other non-script copy where Rahul asks for compression | A tighter edit of the source wording: one idea per section and fewer check-ins. Still his words. This is not a separate script level. Video scripts, including shorts, remain Cleaned under TR11. |

**File:** `.claude/skills/write-short/SKILL.md`

**Before (Step 4):**
> Write 12 to 16 lines, 110 to 160 words, on the frame in short-form.md. Cleaned level.

**After:**
> Write 12 to 16 lines, 110 to 160 words, on the frame in short-form.md. Cleaned level, as required for every video script by TR11. "Short" describes the video format, not a different writing level.

## B12: narrow the short-form number rule to the scope of TR18

**File:** `Work/content-creation/taste/short-form.md`

**Before (Rule 5 heading and opening):**
> **One number, only from GTM pipeline work.** A specific number sits in 13.8% of short lines. For a GTM result, the number must come from work done through the GTM pipeline (v2.1) and be quoted exactly as recorded.

**After:**
> **Use a real, sourced number where it helps.** A specific number sits in 13.8% of short lines. For a GTM result, the number must come from work done through the GTM pipeline (v2.1) and be quoted exactly as recorded. For a non-GTM topic, any factual number must come from a real source for that topic. If no sourced number helps the point, use none. Never invent one.

## B04: no text patch can substitute for the real voice test

No before/after patch. Keep B04 open until Rahul reads a script aloud or records the same idea unscripted for comparison. A repository session must not mark it fixed merely because the checklist has been expanded.
