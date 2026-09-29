# Refine de-slop's Voice check using the 20-Questions voice answers

## Context

`E:\Rahul Workspace\.claude\skills\de-slop\references\checks\voice.md` and `references\contexts\marketing.md` (the LinkedIn/content profile) are both still **placeholder templates** — `status: template`, every field a bracketed generic example (`[your mantra]`, `[Mode one]`, etc.). The de-slop skill's Company Slop Check always tries to fire the Voice check for any copy, but right now it has nothing real to grade against — it's checking output against a fill-in-the-blank form, not Rahul's actual voice. `company-fit.md` and `Positioning-and-POV.md` cover strategy/positioning, not voice mechanics (tone, modes, banned words, tells, signature phrases) — so this is a real gap, not duplicated work.

Rahul answered 17 of the 20 questions from `20-Questions-For-Voice.md` in `Linkedin-Voice-20-Questions.md` (Standards Q3-4 and Creative Work Q3-4 are blank/unanswered). Those answers are exactly the raw material `voice.md`'s own header says it should be distilled from ("your Context/brand doc... and your 1:1 voice sample"). This plan turns those answers into the two real files so de-slop's Voice check can actually grade something meaningful, instead of silently passing against placeholder brackets.

Per Rahul's answer to the gap-handling question: draft from what's actually there; leave the 4 unanswered items marked open/not-yet-defined rather than inventing content for them (matches the project's "never invent from thin air" rule).

## What the answers give us (mapped to voice.md's sections)

- **Tone / archetype**: fact-first, anti-sugarcoat, anti-hype, anti-guru. Comfortable admitting "no progress in 3 years" and past depression/insecurity — vulnerability is not hidden, it's part of the credibility. Personal life otherwise stays hidden; only business capability is shown.
- **Core mantra candidates**: "only situations and choices, then results or consequences to face" (repeated twice — Voice Q1 and Q4, strongest signal). "AI is a rocket — useless if you don't know how to steer it" (Permission Q1). "System, not a pipeline" (Edge Q3).
- **Banned / off-voice tells**: sugarcoating facts to make people comfortable (explicitly rejected, with the governing-board story as the receipt); manufactured motivation/hype; guru-with-no-struggle-admission energy (he explicitly describes losing his own voice by chasing viral-creator tone — this is a direct real-world instance of the tell already listed generically in `voice.md` section 7); posting driven by algorithm/trends instead of "what I actually did".
- **Signature stance / content engine**: "posting is just sharing what you do" (Voice Q3) — a natural check against overproduced posts. "B2B can never be saturated, you're competing with average people, not everyone" (Edge Q2). "Run a system not a pipeline, no 'ask before doing anything' hierarchy" (Edge Q3).
- **Bold-claims rule**: already matches voice.md section 4's built-in requirement (claims need a receipt or nuance) — his own claims in the answers are consistently backed by a specific personal story, which is the pattern to encode.
- **Open / not yet defined**: Standards Q3-4, Creative Work Q3-4 — mark explicitly open in both files, do not fabricate.

## Implementation

1. **Rewrite `references/checks/voice.md`**, replacing every bracketed placeholder with real content derived from the mapping above:
   - Section 1 (identity/archetype/mantra/tone attributes)
   - Section 2 (voice modes — likely: blunt-fact mode, self-aware/vulnerable-honesty mode, systems-thinking mode — with rough mix, drawn from the answers, not invented ratios beyond what's reasonably inferable; flag mix as approximate)
   - Section 4 (language rules, bold-claims-need-receipts rule already has direct support)
   - Section 5 (signature phrases — the three mantra candidates above)
   - Section 6 (banned list — sugarcoating, manufactured hype/motivation, fake urgency)
   - Section 7 (off-voice tells — guru energy with no struggle admission is now a *sourced* tell, not generic)
   - Update frontmatter: `status: active`, `last-refreshed` to today's date, `source:` pointing at `Linkedin-Voice-20-Questions.md`.
   - Leave anything not supported by the answers (e.g. precise mode percentages, full register-by-channel table beyond LinkedIn) marked as open rather than guessed.

2. **Rewrite `references/contexts/marketing.md`** (the profile that fires for LinkedIn posts):
   - When this fires: LinkedIn build-in-public posts (per company-fit.md, LinkedIn is the sole live channel).
   - Register: fact-first, anti-hype, personal-story-as-receipt, per the answers.
   - Format/hook: derive from Voice Q3 ("posting is sharing what you did") and Edge Q4 (losing voice by chasing viral templates) — the check should flag posts that read like generic viral-format content instead of a real thing he did.
   - On-profile / off-profile examples: leave as open/template-marked if no real published post exists yet to paste in (do not invent a fake example).
   - Update frontmatter similarly (`status: active` where filled, otherwise keep `template` and note what's still missing).

3. **Do not touch** `company-fit.md`, `visual.md`, `audience.md`, `sales.md`, `support.md` — out of scope, no new material for those from these two files.

4. Follow the project's git workflow gates: this is the **Working** stage right now (draft in chat / plan only). Actual file edits happen only after Rahul reviews the drafted content and says to stage it; commit is a separate later approval.

## Verification

- No code/tests to run (this is a skill's reference content, not code).
- Sanity check: after drafting, re-read the finished `voice.md` and `marketing.md` against a real or hypothetical LinkedIn post idea and confirm the check would actually produce a specific Aligned/Drift/Misaligned call instead of falling back to "check my own bracketed placeholder" — if it still can't render a real judgment, the draft isn't finished.
- Have Rahul confirm the mantra candidate and mode breakdown feel right before marking `status: active` — these are judgment calls compressed from raw, sometimes-contradictory answers, not settled facts.
