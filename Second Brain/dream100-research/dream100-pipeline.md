# Dream 100 Pipeline — Build-in-Public 5-Stage Method

Status: **designed, not yet validated.** This is exactly what the Stage Zero research (`Second Brain/dream100-research/stage-zero-research/`) is testing — every track's `processed/track-N-findings.md` closes with a line saying whether it validates, contradicts, or leaves undecided the stages below.

## Why this pipeline exists

Dream 100 was reframed away from "sales pipeline toward a paying client" (dead, no offer exists) to a build-in-public portfolio play: research a real company, write a spec campaign for them, post it publicly. The audience is outbound agencies who might notice the work, not the tagged company. See root `CLAUDE.md`, "Pipeline / offers" and `HANDOFF.md` 2026-08-28 entry.

## The 5 stages

### 1. Pick

2-minute filter per candidate company. Hard gates:
- **Signal freshness** — something real and recent is true about them (funding, hiring, launch, complaint pattern), not stale firmographic data.
- **Public data depth** — enough public surface (site, job posts, reviews, socials) to actually research without guessing.

Track 2 of Stage Zero (industry cold-email-friendliness) feeds this stage directly — it should rule specific industries in or out before a candidate is even considered.

### 2. Research

Two frameworks combined, not one:

- **Jordan Crawford's tension heuristic** (full method in [[jordan-crowford]]): don't just profile the company — find 2-5 heuristics that imply *structural tension* (e.g. a ratio, a hiring pattern, a mismatch between what they say and what their job posts reveal). A tension signal is not a demographic filter; it implies something is actually happening inside the company that the outside world hasn't fully priced in yet.
- **Eric's deep-research protocol** — `growthenginenowoslawski/coldoutboundskills`'s research/onboarding process (see [[gtm-repo-landscape]] for the repo's full ranking and gaps). Used for its practical research checklist and list-building rigor, not for its campaign-strategy step (see Stage 3).

Every name/fact used downstream must trace back to something actually found here — no fabricated personalization. This is the same anti-fabrication bar [[gtm-repo-landscape]] found best-executed in `getaero-io/gtm-eng-skills`'s warm-intro threat model (identity collision, forged relationship strength) — borrow that rigor even though it's from a different repo's use case.

### 3. Angle

**One campaign, not fifteen.** This is a deliberate rejection of `coldoutboundskills`' own `campaign-strategy` skill, which is breadth-first (generates 15-25 campaign ideas ranging broad to niche). Jordan Crawford's method is depth-first instead: find the ONE best tension-based angle from Stage 2, commit to it, prove it. [[gtm-repo-landscape]] documents this exact tradeoff between the two repos' philosophies — this pipeline picks depth deliberately, not by default.

The angle must pass Jordan's quantification-gate question in spirit: if this were a real prospect, how confident could you be this company would actually benefit — not just "could this campaign technically apply to them."

### 4. Copy

Eric's `campaign-copywriting` QA/scoring rubric (word count, banned phrases, CTA effort, structural checks) — reused because it's a genuinely useful mechanical gate, not because it's sufficient.

**Known, documented gap, not yet patched**: [[gtm-repo-landscape]] flags that this rubric grades *craft* (does it look/read like good copy) but not *substance* (is this actually independently valuable information to the recipient, regardless of whether they'd buy anything). Jordan's "so what" test has to run as a second, separate pass — craft-QA alone will let a well-formatted but hollow campaign through. This gap is exactly what Track 1 of Stage Zero should stress-test: do the individual creators who get real traction pass a substance bar, or just a craft bar?

### 5. Post

- **Appreciation-framed, never a roast.** The company being written about isn't the audience and shouldn't be made to feel targeted or mocked.
- **Never fabricated.** Every claim in the post traces back to Stage 2's real research — same anti-fabrication bar carried through from research to publication.
- Runs through the standing `anti-ai` + `de-slop` gate before shipping, same as any other outward content (see root `CLAUDE.md`, Standing rules).

## Open risk this pipeline carries into Stage Zero

This whole 5-stage design was worked out in a single planning session and has never been tested against real outside examples. Stage Zero exists specifically to find out, before a real company gets picked, whether stages 3 and 4 in particular (depth-over-breadth angle selection, and the substance-gap in the copy QA step) actually hold up against what real individual creators and real agencies do.

## Links

- [[jordan-crowford]] — the tension-heuristic method this pipeline's Research and Angle stages are built on.
- [[gtm-repo-landscape]] — the 14-repo study this pipeline's Angle/Copy critique of `coldoutboundskills` comes from.
- `Second Brain/dream100-research/stage-zero-research/` — the active validation research for this pipeline.
