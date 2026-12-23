# Attachment C to taste handoff-00: files the rules cite

Verbatim copies of the files named below, made by script on 2026-12-20. Each file starts with a line `===== FILE: <path> (<branch or commit>) =====`. Nothing inside a file was changed unless a note says so.

===== FILE: Work/content-creation/voice-and-audience.md (branch audit/handoffs-2026-12-20) =====

# Voice and audience

Filled by Rahul on 2026-11-11 (who, takeaway, topics, avoid). Claude filled the blank sections from 22 Handy voice transcripts (2026-11-05 and 2026-11-06, about 4,300 words) and the de-slop and anti-ai word lists. Rahul reviews and corrects the Claude parts.

## Who I write for

GTM nerds first, then startup founders. People who experiment, always look for a better way to do things and enjoy trying new things. Not people who play safe.

## What I want them to take away

Two things. They copy something I did (a method, a setup, a file). And it starts a conversation about what I am doing.

Behind it is the cycle I want to stay in: build, create, share, review. It makes the work better as time goes on.

## How I sound

Claude's reading of the 22 transcripts. Spoken, direct, explains by example, thinks out loud.

- Says "let's say" and then walks through a concrete case, step by step.
- Says what he will not do before what he will: "we will not just shoot in the air and hope it lands on the target."
- Clear about his role: understands and strategizes, AI executes. Says he gains the knowledge first.
- Gives rules for himself: "don't worry about X", "take my answers as final", "note that point."
- Practical and plain about limits: free plans only, no fixed time, no pretending a tool is something it is not.
- Thinks in outcomes and layers: a project is named by its outcome, then topics, then sub tags.

Rule for posts (Rahul, 2026-11-11): keep the rhythm and the words, smooth the speech slips. Posts must sound interesting to read, with the same words.

### Speech habits to smooth, not to copy into posts

Counts from the 22 transcripts (4,330 words):

- "actually" 64 times, "like" 62, "okay" 56, "so" 71, "thing" 70, "I mean" 15, "completely" 14, "stuff" 13, "basically" 8, "particular" 8, "etc" 7. Most of these can be cut with no loss.
- Restarts: starts a sentence, stops, starts again ("I mean, like", "or rather", "sorry, note that point").
- Chains of sentences joined by "and" or "okay" into one very long sentence.
- Repeats the same point twice in different words (he says it is on purpose in a master document, but in a post it is cut to one).
- Phrases to trim: "we can actually", "that is the thing", "when it comes to", "will be very helpful", "so that means".
- Grammar: "I am having", "is based on the", dropped articles, tense mix. Fix quietly.

## Words I use

Claude's list from the transcripts, to review. Plain words, concrete nouns.

- Working words: project, outcome, layer, tags, space, task, plan, workflow, tool, free plan, knowledge, idea, next, agent, access, source of truth.
- Names of real things I use: Clay, Twenty, Tavily, Composio, Colanode, Obsidian, Super Productivity, Handy, Claude, Orca, Excalidraw.
- Phrases that are mine: "let's say", "don't worry about", "the thing is", "the next thing", "free plan", "built it myself", "my own view".
- Contractions where I speak: don't, let's, it's.

## Provisional words to avoid

Proposed by Claude from the anti-ai and de-slop lists, Rahul strikes or adds. Absence from 22 task-directed transcripts does not establish words Rahul never uses. Treat this as an editable preference proposal, not a finding about his entire voice.

- delve, leverage, utilize, harness, foster, navigate (as in "navigate complexities"), unlock, elevate, empower, streamline, showcase, underscore
- tapestry, landscape (figurative), realm, ecosystem (figurative), paradigm, synergy, journey (figurative), game-changing, groundbreaking, seamless, robust, pivotal, crucial, cutting-edge, transformative
- "in today's fast-paced world", "it's important to note", "at its core", "let's dive in", "here's the kicker", "furthermore", "moreover", "in conclusion"
- "not only X but also Y" and "it's not just X, it's Y"
- Guru words: "10x", "secret", "hack", "game plan", "master"
- Em dashes, anywhere (workspace rule)

## Sentences of mine that sound like me

Pulled from the transcripts, lightly cut. Use these as the tuning fork.

- "I am sharing something from my knowledge, from my experience, from my perspective, that the other person can also see."
- "It's not like we will just shoot in the air and wish that it will land on the target."
- "I may not be the executor, but I can understand, I can strategize around my understanding, and AI is the executor."
- "A project might take a few hours, some take a few days, and some a few minutes. I will not spend 15 days on the same project."
- "Don't name a project by its identity. Name it by its outcome."
- "We will not sort things after we have done a bunch of stuff. We sort them as we work."
- "If there is a tool and it has a free plan, I use the free plan."
- "We will not portray it as Clay. We say clearly that this is not Clay, it is an open source thing and we are experimenting."

## Topics I write about

GTM space, AI, and my mistakes. My own mistakes only, each one with the fix, or asked as a question where I want suggestions.

## Topics I avoid

Generalist advice, guru talk, and anything from someone who did not do it themselves. Rule: no post without a thing I built or tried myself.


===== FILE: .claude/skills/anti-ai/references/tells.md (branch audit/handoffs-2026-12-20) =====

# The tell checklist (audit reference)

Condensed from the AI Writing Wiki (50-source synthesis + contributed research). Each entry: what to spot → how to fix. Count every hit during the audit; the total is the AI-Feel Score. One hit means nothing — clustering is the signal — but the rewrite should still clear almost all of them, because you're being read by people who now know these patterns.

## 1. Constructions (highest-value kills)

| Tell | Spot it | Fix |
|---|---|---|
| Negative parallelism | "It's not X — it's Y" / "not just X, but Y" / "Not X. Not Y. Just Z." / "The question isn't X…" | Say Y directly. Or make the contrast concrete and asymmetric ("It's not that I'm cheap — the restaurant had too many forks" works; symmetrical abstractions don't). |
| Rule of three | "fast, reliable, and scalable"; triads in consecutive sentences | Keep the best item. Or two. Or four with one oddly specific. |
| Rhetorical Q&A | "The result? Devastating." "Why? Because…" | State it. If a question stays, it must be one the reader was actually asking. |
| Copula dodge | serves as, stands as, marks, represents, functions as, boasts | "is", "has". Plain copulas are human. |
| Participial tail | "…, highlighting the importance of…", "…, underscoring its role" | Delete, or promote to a real claim with support. |
| False range | "from X to Y" over items that form no spectrum | Name the actual items or cut. |
| Hedge stack | "it's important to note", "while X, consider Y", "arguably", "on both sides" | Commit to the author's position. Max one earned hedge per piece. |
| Vague authority | "experts argue", "studies show", "observers note" | Name the source, or own the claim ("I think"), or cut. |
| False suspense | "Here's the kicker", "here's where it gets interesting", "the best part?" | Deliver the content; delete the drumroll. |
| Analogy reflex | "Think of it as a highway for data" | Keep only if the analogy is genuinely clearer than the thing itself. |
| Invented concept labels | "the supervision paradox", "workload creep" (coined compound posing as established) | Describe the thing in plain words. |
| Inspirational pivot | concrete topic swerves to "what this means for humanity" | End on the concrete instead. |
| Grandiosity | "pivotal moment", "enduring legacy", "define the next era" | Scale claims down to what the facts support. Mundane is credible. |
| Anaphora abuse | same sentence-opener repeated in a row | Vary — unless the repetition is a deliberate, single rhetorical moment. |
| Dead metaphor flogging | one metaphor reused 5+ times | Use it once. Then move on. |

## 2. Punctuation & formatting

- **Em dashes** — the most famous tell. AI: 20+ per piece; humans: 2–3. Target ≤1. Watch the double-hyphen (--) variant too; the compulsive mid-sentence pivot is the tell, not the glyph.
- **Bold-first bullets** ("**Security:** …") — almost no human does this unprompted. Merge into prose or use plain bullets of uneven length.
- **Emoji bullets / ✅ / 🧠 / 🔹 / decorative →** — strip (unless the author's established voice genuinely uses one, sparingly).
- **Title Case Headings / colon-split titles** ("The Power of X: Why Y Works") — sentence case; retitle from the content's most specific detail.
- **Curly quotes pasted into plain-text contexts** — normalize to whatever the destination uses.
- **Semicolons** — model-dependent tell in both directions; when in doubt use a period. Parentheses with a human aside inside are a *positive* human marker.
- **Oxford comma** — AI uses it 100% of the time. Dropping it occasionally in casual registers is a legitimate humanity-pass move.
- **Markdown residue** — `**`, `##`, `[text](url)` in contexts that don't render markdown: remove.

## 3. Structure & rhythm

- **Low burstiness** — uniform 15–20-word sentences, rectangular paragraphs. Fix: force spread (≤6-word sentence AND 25+-word sentence; uneven paragraphs; one single-line paragraph max).
- **Fractal summaries** — previews and recaps at every level ("In this section we'll… / …as we've seen"). Delete all of them.
- **Signposted conclusion** — "In conclusion / In summary / Overall," + restatement + uplift ("Despite challenges… the future is bright"). Delete; end on the last concrete point.
- **Pep-talk ending** — "As we move forward, embracing X will be key." Delete on sight.
- **Prompt echo** — text that restates the assignment ("This essay will explore…"). Delete.
- **Listicle in a trenchcoat** — "The first reason is… The second reason is…" Merge into flowing argument.
- **One-point dilution** — the same idea restated in new clothes. Cut to the single strongest statement.
- **Uniform staccato** — chains of same-shaped short sentences ("X is A. X is B. X is C.") — combine into one sentence with a list, or vary the frames.

## 4. Content & voice

- **No concrete imagery** — the picture test: if the first three sentences evoke nothing visible, inject a specific (thing, place, number, name).
- **Proper-noun avoidance** — generic "a client", "a tool", "a city" → name it (or placeholder-and-flag). Also: AI character names cluster on Emily/Sarah — if the text names invented people, pick unlikelier names.
- **Narrative clichés** (AI fiction/anecdote register) — "couldn't help but feel", "heart pounding", "a sense of peace washed over", "found solace in", "unwavering", "the human spirit", "from that day on", "a testament to", "little did I know". Replace with the specific sensation or cut.
- **Performed earnestness** — text that narrates its own helpfulness ("I hope this helps clarify"). Delete.
- **Uniform positivity** — everything upbeat, certain, achievement-toned (measured: certainty +111–152%, positive emotion +69–133% vs human). Let something be annoying, unresolved, or mildly negative — human texts carry friction.
- **Both-sidesing** — every claim auto-balanced by its counterpoint. Commit.
- **Suspiciously tidy anecdotes** — stories that serve the argument with perfect efficiency. Add one irrelevant detail; real stories have tangents.
- **Register scrubbing** — no contractions, no slang, no colloquialisms. Restore the ones the author's voice would use.

## 5. Smoking guns (instant kills, always)

Leaked scaffolding ("Certainly! Here's…", "I hope this helps", "let me know if…"), self-reference ("as an AI language model", knowledge-cutoff notes), placeholder text ("[insert example]"), `utm_source=chatgpt.com` in URLs, hallucinated-looking citations, "best regards" sign-offs in non-email contexts.

## 6. Tells vs. detectors (they are not the same target)

Everything in this file is a **reader-facing** tell — what makes a human who knows the patterns think "a machine wrote this." Statistical detectors (Pangram, GPTZero, Originality.ai) do **not** score these. They're supervised classifiers trained on model outputs, and they detect the token-level fingerprint of the generating model, which is invariant to the surface fixes here.

Tested 2026-07-22 against Pangram v3.3.2: the same anecdote rewritten eight ways (punchy, rambling, sloppy-texting, notes-with-file-paths, literary, typo-noise, minimum-length) scored **100% AI, High Confidence every time** — no gradient. A 2008 human blog scored 100% human. Takeaways for this wiki:

- Fixing every tell in this file makes text pass a **human**, not a **classifier**. Keep the two goals separate and never conflate a clean tell-audit with "detector-proof."
- The clipped LinkedIn-anecdote cadence this file's "burstiness" advice can push toward is itself now a reader-tell *and* is overrepresented in classifier training data. Short punchy fragments are not a safe default.
- Length is not the lever, and neither is style mimicry — an AI rewrite imitating a specific human's fractured idiolect (run-ons, "it's just mathematic"-style errors, self-contradiction) still scored 100% AI. Eleven styled pure-AI rewrites failed in total.
- **Mixing works (second battery, same day):** a genuinely hand-written base draft absorbed AI-inserted sentences up to ~45% of total words and still scored 100% Human — *if* every AI sentence sat between verbatim human sentences. A ~70% AI version with one contiguous AI block scored 100% AI. Recipe in SKILL.md ("The interleave protocol"): human base draft verbatim (typos intact — they're signal), AI adds between the lines, ratio ≤ ~40%, never two AI sentences in a row, human opening kept.
- **Discourse fracture works, barely (third battery):** the 12th pure-AI attempt scored 100% Human when the text was broken at the *discourse* level — one meandering specific story instead of an argument, meta self-interruption ("i was going to write something structured here but"), a self-corrected fact left visible ("february, or march. february."), repetition-as-anger ("one. per week."), doubled punctuation, unquoted dialogue, closing self-contradiction. The same register without the composed-live artifacts (an ESL-flavored essay, one topic per sentence) failed — the classifier keys on planned-text dynamics, not sentence mess. Full recipe in SKILL.md ("The discourse fracture"); 3/3 once the craft constraints were added, but treat as boundary-riding and always re-test — this pattern is what detectors will train on next.
- **Craft is a detector tell even inside mess (controlled A/B):** a 251-word rant with all 8 fracture ingredients scored 100% AI because it *performed* — punchline fragments ("free. zero furniture."), staged week-by-week progression, a rhetorical pivot, a moral sentence, a callback ending. The same story flattened to 144 words of dull complaint scored 100% Human. For detectors: no punchlines, no essay skeleton in disguise, ≤ ~160 words. Well-written mess is still machine-written.
- **Coverage and entity-density are planning fingerprints (second A/B):** a fracture that converted every point of the source essay into a story beat, introducing a new named specific almost every sentence, scored 100% AI despite passing all other checks. The same incident with half the points abandoned and ~4 entities re-hit repeatedly scored 100% Human. Rants fixate and dwell; essays cover and establish. Drop points, repeat details.
- Character-hacks (zero-width/homoglyph injection) also move scores but corrupt the text and are out of scope for a writing skill.

## 7. What NOT to do

- Don't thesaurus-swap into weirdness — "humanizer" word salad is its own tell.
- Don't scatter random typos — errors must look like casualness, not carelessness, and only in registers that tolerate them.
- Don't scrub personality along with the tells — a flat, tell-free text is still AI-shaped. Voice in, patterns out.
- Don't invent real-sounding facts, statistics, or quotes; use flagged placeholders instead.
- Don't shrink every long sentence — humans write long sentences; they just don't write *only* 18-word ones.


===== FILE: .claude/skills/anti-ai/references/wordbank.md (branch audit/handoffs-2026-12-20) =====

# Word banks (lexicon reference)

Tier 1 must go to zero. Tier 2 items survive only when they're genuinely the right word (literal use, term of art) — never in clusters. The swap principle: prefer the word you'd say out loud, and prefer a concrete noun from the text's own world over any synonym.

## Tier 1 — kill on sight

**Verbs:** delve · leverage · underscore · harness · foster · navigate (figurative) · utilize · facilitate · streamline · bolster · illuminate · showcase · embark · elevate · empower · unleash · unlock (figurative) · uncover · optimize · garner · resonate · revolutionize · shed light on · synthesize · elucidate · transcend · reimagine · intertwine · entwine · grapple with · espouse · exemplify · underpin

**Nouns:** tapestry · landscape (figurative) · realm · ecosystem (figurative) · paradigm · synergy · testament · beacon · journey (figurative) · interplay · intricacies · symphony (figurative) · kaleidoscope · tempest · whimsy · quest (figurative) · roadmap (figurative) · endeavor · myriad · plethora · advancements · trajectory (figurative)

**Adjectives/adverbs:** pivotal · crucial · seamless(ly) · robust · vibrant · intricate · meticulous(ly) · nuanced · cutting-edge · transformative · game-changing · groundbreaking · unparalleled · invaluable · multifaceted · commendable · indelible · poignant · profound(ly) · relentless(ly) · tireless(ly) · unwavering · unyielding · timeless · ever-evolving · fast-paced

**Stock phrases:** in today's fast-paced world/landscape · it's important to note · it is worth noting · plays a pivotal/crucial role in · stands as a testament to · rich tapestry/history/heritage · navigate the complexities of · in conclusion · in summary · overall, (as an opener) · ultimately, (as a conclusion opener) · at its core · that being said · a key takeaway · paving the way for · valuable insights (into) · deeper understanding of · shed light on · when it comes to · not only… but also · here's the kicker/the thing/the best part · I hope this email finds you well · look no further · dive/deep-dive into · let's explore/unpack/break down · furthermore · moreover · additionally (sentence-initial)

**Narrative clichés:** couldn't help but feel/wonder · heart pounding · a sense of X washed over · found solace in · the human spirit · from that day (on/forward) · little did I/we know · a stark reminder · a cautionary tale · knew that (he/she/they) had to · felt a (newfound) sense of purpose · what lay ahead · turn of events · thick with (tension) · stumbled upon · nestled (in/between) · bustling · enigmatic · captivating · glimpse into

## Tier 2 — allowed alone, banned in clusters

comprehensive · significant(ly) · essential · critical · key (adjective) · dynamic · innovative · powerful · notable/notably · vital · vast · rich (figurative) · deep/deeper (figurative) · explore · enhance · ensure · foster · highlight · reveal · engage · embrace (figurative) · insights · perspective · framework · approach · strategy · challenges · opportunities · potential · impact(ful) · quietly/quiet (figurative "quiet confidence") · genuinely · truly · remarkably · arguably · generally speaking · typically · thought-provoking · well-being · resilience · perseverance · dedication · commitment to · high-quality · step-by-step · sustainable/sustainability

Rule of thumb: two tier-2 words in one sentence, or five in one piece, counts as a cluster — replace until under.

## Swap table (defaults — always prefer a concrete specific over these)

| Flagged | Say instead |
|---|---|
| leverage / utilize | use |
| delve into / dive into | look at, dig into, get into |
| pivotal / crucial | big, key, the one that matters |
| seamless | smooth, painless, or describe what didn't break |
| robust | solid, sturdy, hard to break |
| navigate (complexities) | deal with, figure out, handle |
| foster | build, grow, help |
| facilitate | help, run, make easier |
| streamline | simplify, cut steps |
| underscore / highlight | show, point at, "which is the point:" |
| showcase | show |
| harness | use, put to work |
| optimize | tune, tighten, improve |
| empower | let, give X the ability to |
| landscape / realm / space | field, market, area — or name the actual field |
| tapestry / interplay | mix, back-and-forth |
| testament to | proof of, "you can tell because" |
| journey | process, the last six months, what happened |
| myriad / plethora | a lot of, dozens of, (a number) |
| transformative / game-changing | (state what actually changed, with a number) |
| comprehensive | full, complete, everything-included |
| furthermore / moreover / additionally | also, and, plus — or just start the sentence |
| in conclusion / in summary | (delete; end on the last concrete point) |
| valuable insights | what I learned, the useful part |
| deeper understanding | (name the specific thing now understood) |
| it's important to note | (delete; if it's important, the sentence shows it) |

## Human markers to add (the positive list)

Contractions (it's, don't, we've, you're) · a number with texture ($43, 11 months, 4:30am, v2) · a named thing (brand, tool, street, person) · a parenthetical aside with attitude · "I think" / "honestly" / "to be fair" used once · a sentence starting with And, But, or Because · one single-sentence paragraph · a mild complaint or unresolved edge · an irrelevant-but-true detail in any anecdote · a dropped Oxford comma (casual registers) · a question the reader was genuinely asking · uneven list items · a plain "is" where AI would write "serves as"


===== FILE: .claude/skills/de-slop/SKILL.md (branch audit/handoffs-2026-12-20) =====

---
name: de-slop
description: Verify a finished output against universal slop and voice standards before it ships. Flags AI slop, false facts, off-voice writing, and readability problems in a single scorecard table, each row naming what is off, the source standard, and a suggestion. It detects and suggests only; it never edits, rewrites, or applies fixes to the output. Use only when the user invokes de-slop by name.
allowed-tools: Read, Grep, Glob, Bash, Task
---

# De-Slop

The quality gate for AI output across a business. Run it on any finished output before it goes out and it checks against two standards:

1. **Universal Slop Check** (AI writing tells, made-up facts, contradictions, leftover junk, unreadable writing)
2. **Company Slop Check** (voice, visual brand, strategy and facts, whether it did the job it was asked to do)

It renders one scorecard table: every fired check, what is off, the source standard, and a suggestion. It detects and suggests. **It never edits, rewrites, or applies fixes to the output.** The human (or another skill) owns the actual edit.

This is a scope guardrail about *ownership of the fix, not the size of the suggestion.* The skill can and should flag big, fundamental problems and suggest large changes when something is deeply wrong. It just never makes the change itself.

It never invents problems, and a clean pass is a normal result. Each check has its own standard file. Load a check's file only when that check fires. Do not preload everything.

## Inputs

The output to check (in the chat, or a file or folder path). If it was pasted with no context, ask only what you cannot infer: is it external or internal, and roughly what is it. Otherwise infer and print your read at the top so a wrong assumption is visible.

## Procedure

1. Classify the output (Step A).
2. Decide which checks fire (Step B).
3. Grade the fired checks in bundles of three, at most three subagents running at once, each on Sonnet (Step C). The orchestrator does not grade.
4. Collect the results and set the verdict (Step D).
5. Render the verdict title + scorecard table, in the locked format (Step E). Do not rewrite the output.
6. Append the run to `Work/content-creation/de-slop-log.md` (Step F).

## Step A. Classify

- Modality: copy, visual, or both. Copy is any words meant to be read. Visual is any designed surface (thumbnail, slide, deck, image, the look of a page).
- Audience: external, internal, or personal.
- Context profile: pick the one file in `references/contexts/` that matches the output (marketing, support, sales, and more over time). If none matches, note it and skip the profile.

## Step B. Which checks fire

Each check reads its own file. A check that does not fire is marked skipped with the reason, never passed.

Universal Slop Check (no company setup, runs on any copy):

| Check | Fires when | File |
|---|---|---|
| AI writing tells | copy present | `references/checks/ai-writing.md` |
| Factual accuracy | any factual claim present | `references/checks/factual-accuracy.md` |
| Consistency | always | `references/checks/consistency.md` |
| Artifacts | always | `references/checks/artifacts.md` |
| Readability | copy or doc | `references/checks/readability.md` |

Company Slop Check:

| Check | Fires when | File |
|---|---|---|
| Voice | copy present | `references/checks/voice.md` plus the matching `contexts/` profile |
| Visual | visual present | `references/checks/visual.md` |
| Company fit | RETIRED 2026-09-24, never fires. Graded the dropped company and offer. Rebuild only if a real offer exists again. | none (old file archived in `Old/Old (24th September 2026)/`) |
| Completeness | only if a clear ask is in the context | no file, grade against the ask itself |

## Step C. Grade the fired checks in bundles of three

Group the fired checks into bundles of up to three, in the order they appear in Step B. Spawn one subagent per bundle with the Task tool, **at most three subagents running at once** (a fourth bundle waits for a slot), **each on the Sonnet model** (this is review, not generation). The orchestrator never grades.

Each subagent grades its three checks independently: it reads each check's own standard file and judges that check on its own, never letting one check's verdict color another. Per-check isolation is the point. It stops any single pass from rationalizing the output as fine.

```
You grade exactly these checks, independently, one at a time: <CHECK 1>, <CHECK 2>, <CHECK 3>.
For each, read ONLY its standard file (and the matching references/contexts/ profile if that check says to), then grade that check alone. Do not blend checks. Do not check anything outside your assigned three.

Standard files:
- <CHECK 1>: <FILE 1>
- <CHECK 2>: <FILE 2>
- <CHECK 3>: <FILE 3>

Output under review:
<the exact output, or the file path / image to read>
The ask (only if Completeness is one of your checks):
<the request the output must satisfy, or "none provided">

For each of your three checks, return:
- check:  <name>
- status: Aligned, Drift, Misaligned, or Skipped (with a reason)
- source: the specific governing doc, not a generic tag (e.g. brand.md / voice.md for Voice; organization.md / strategy.md / icp.md for Company fit; the standard name for universal checks; "the ask" for Completeness)
- findings: for every Drift or Misaligned, a block with:
    Quote:  the exact span from the output, or the located visual element
    Breaks: the rule it breaks, quoted from the standard file
    Suggestion: for the MECHANICAL checks (AI writing tells, Artifacts, Readability) quote the exact offending span so the user sees precisely what to touch. For the JUDGMENT checks (Factual accuracy, Consistency, Voice, Company fit, Completeness, Visual) give generic, awareness-level advice on the kind of problem. Never a full rewrite of the output.
    Severity: blocker, should-fix, or polish

Rules: grade each check only against its own file. Do not invent findings. A clean
Aligned is correct and common. If you cannot give Quote + Breaks + Suggestion, it is
not a finding, drop it. You detect and suggest only. Never rewrite or edit the output.
```

## Step D. Severity and the verdict

Severity per finding:

- blocker: off-strategy, a false claim about the company, a hard guardrail break in outward copy, or the output failing the job it was asked to do.
- should-fix: real, fixable, not fundamental.
- polish: cosmetic, optional.

Set one verdict, which becomes the big title in Step E:

- `# ✅ Good to go` — every fired check Aligned, or only polish findings.
- `# ✅⚠️ Good to go, with a few things you might want to fix` — real drift or should-fix findings, nothing fundamentally off (no blocker).
- `# ❌ Not ready` — any blocker.

A per-row status maps the same way: ✅ Good to go (Aligned / polish), ⚠️ Might wanna fix (drift / should-fix), ❌ Not ready (blocker).

## Step E. Render the verdict and scorecard

Render in the locked format defined in `references/output-format.md`. Read that file and match it exactly. The shape:

1. The big verdict title (`#` heading), one of the three states from Step D.
2. One short line summarizing the situation (optional on a fully clean run).
3. One table, every fired check shown (greens included), columns in this order: **Check · Status · What's off · Source · Suggestion**.

```
# <verdict title>

<one short summary line>

| Check | Status | What's off | Source | Suggestion |
|-------|--------|-----------|--------|-----------|
| <name> | <✅/⚠️/❌ + words> | <short, or — if green> | <specific governing doc> | <suggestion, or — if green> |
| ... |
```

Rules for the render:

- **Source** names the specific governing doc, not a generic tag (see the mapping in `references/output-format.md`).
- **Suggestion** is tiered: the mechanical checks (AI writing tells, Artifacts, Readability) quote the exact offending span; the judgment checks give generic awareness-level advice. Never a rewrite.
- Show every fired check as its own row, greens included, with `—` in What's off / Suggestion.
- No header box, no "improved version," no numbered "suggested changes" list, no apply prompt. The skill never edits or rewrites the output.
- A suggestion can be large when the problem is fundamental. The limit is that the skill never makes the change, not that the change must be small.

## Step F. Log the run

Append one entry to `Work/content-creation/de-slop-log.md` (create it if missing): date, person (from the active profile), what the output was, the verdict, and each finding (check, source, severity). One line of context plus the findings. Do not paste the whole output.

## Hard rules

- Every finding rests on an exact quote and the rule it breaks. No vibes. "Feels off" is not a finding.
- **The skill detects and suggests. It never edits, rewrites, or applies fixes to the output.** It produces a scorecard and suggestions; the human (or another skill) owns the edit. This is the core scope guardrail.
- The scope limit is on *ownership of the fix, not the size of the suggestion.* Flag big, fundamental problems and suggest large changes when warranted. Just never make the change.
- Render in the locked format in `references/output-format.md`: a big verdict title, then one scorecard table. No improved version, no suggested-changes list, no apply prompt.
- Source always names the specific governing doc, not a generic tag.
- Never invent findings to look thorough. Good to go is a real, common, correct result.
- If a check's file will not load, mark that check Skipped with the reason. A silent pass is a lie.
- No em dashes anywhere you write.

## Where the standard comes from

The Company Slop Check files (`voice.md`, `visual.md`, `company-fit.md`, and the `contexts/` profiles) are generated from the company's Context docs by the companion adapter skill. They are static. Re-run the adapter to refresh them. Each carries a `last-refreshed` date. The Universal Slop Check files are universal and do not depend on the company.


===== FILE: .claude/skills/de-slop/references/checks/voice.md (branch audit/handoffs-2026-12-20) =====

---

type: check
layer: 2-company
status: active
last-refreshed: 2026-07-21
source: distilled from Linkedin-Voice-20-Questions.md (answers to 20-Questions-For-Voice.md, itself Matt Gray / Founder OS's "Authenticity Audit"), plus Rahul's first real LinkedIn post draft (2026-07-21, "officially unemployed" post). Re-run when new answers/samples come in.
------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

# Check: voice

Does it sound like Rahul, in the right register for where it lives. Not whether it's true (Factual accuracy covers that; the old Company fit check is retired) and not how it looks (Visual). Also load `references/contexts/marketing.md` for LinkedIn posts.

**Note (2026-08-27):** this file still applies as-is — it describes Rahul's personal voice, not a company. The "Automations Pal" business it was partly cross-referenced against is dropped; Rahul now posts as an individual studying AI-native GTM in public, not a service business. Nothing in the voice model itself (archetype, modes, banned words, tells) needed to change for that.

## 1. Voice identity

The voice is "the realist who tells you the uncomfortable truth, including about himself." The core tension: hard-won bluntness about how business/industry actually works, paired with open, undefended honesty about his own stalled progress and past insecurity.

- Archetype: The Realist / The Systems Builder. Mindset: only situations and choices exist, then results to enjoy or consequences to face — no inherent good/bad.
- Mantra (confirmed canon by Rahul, 2026-07-21): "There's no good or bad, only situations, and the choice you make in them."
- Must feel like: talking to someone who tells you what he actually thinks, including when it's unflattering to himself — not someone selling you a result.
- Tone attributes: blunt, fact-first, unhurried, self-aware, systems-minded, anti-hype, quietly stubborn.
- Underneath it: real ambition (success and freedom on his own terms) that almost never surfaces directly in content — it shows up sideways, through the frustration and the systems-talk, not as a stated goal. Don't manufacture a goals-and-dreams post out of this; it stays mostly private by his own design (Voice Q1: personal life stays behind walls).

## 2. Voice modes and their mix

Three modes, approximate — no fixed ratio confirmed yet, treat as directional:

| Mode                    | Share | Sounds like                                                                                                                                                                                                                  |
| ----------------------- | ----- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Blunt-fact              | \~40% | "I speak facts rather than sugarcoating... I'll tell them things that make them uncomfortable rather than making them feel good with lies." Opens most points.                                                               |
| Self-aware / vulnerable | \~30% | "I have to say I made 0 progress compared to what I was prior to those 3 years." / "So here I am. A lazy idiot with the brain of a dreamer." Carries the credibility — a claim sits next to an admitted failure or struggle. |
| Systems / mechanism     | \~30% | "In a pipeline, work goes from one place to another... in a system, people do their individual work and then everything comes together in one place." Closes with how it actually works, not just a stated feeling.          |

A single piece: open with a blunt stated belief or fact, carry the middle with a specific personal receipt (a real story, not an abstraction), close with the mechanism or the stance. All mode-1 with no receipt reads as guru energy (section 7).

## 3. Register by channel

| Channel                                | Register                                                                         | Sign-off       |
| -------------------------------------- | -------------------------------------------------------------------------------- | -------------- |
| LinkedIn (external, sole live channel) | Blunt opinion or fact + one specific personal receipt, no hype, no hard-sell CTA | None confirmed |
| Newsletter / email                     | Not yet live — open                                                              | Open           |
| Internal docs / SOPs                   | N/A, solo founder                                                                | None           |
| 1:1 DM / reply                         | Not yet sampled — open, no rule invented                                         | Open           |

Real-sample note (from the first LinkedIn post draft, 2026-07-21): short stanzas, one blank line between beats, on LinkedIn. Sentences run short-to-medium, not the long run-on setup seen in the raw interview answers — the interview answers are raw material, not the shipped cadence. The shipped cadence is closer to spoken beats than to the essay-length voice-memo transcript.

## 4. Language rules

- Complexity mix: plain, first person, no jargon unless naming a real mechanism ("system not pipeline," "audit then build").
- Complex ideas framed through a lived story or concrete analogy (the "AI is a rocket" line, the Tikka/IIT Kharagpur shared-reality example), not abstraction alone.
- Sentence rhythm: raw source material runs long and unpunctuated; the shipped post is shorter, stanza-broken, one beat per line or two. Editing for shipping means breaking the run-on into beats, not smoothing away the bluntness or the self-deprecation.
- Conversational markers: direct first-person stance-taking ("What I believe is simple," "So I thought," "I don't like"). Not audience-directed questions as a hook (section 7) — a mid-post pivot question ("What's next?") used as a stage-turn is fine, a question used as the opening hook is not.
- Word preferences: "situations," "choice," "consequences," "system," "compound," "steer." Avoid softening a claim into a maybe when he means it as flat fact.
- Claims dropped plainly, backed by a specific personal story, never dressed up (real research over invented specifics).
- Bold claims get receipts or nuance. Every claim in the source answers and the first post pairs with a specific incident (the exam, the governing board, the three years of "no progress," the unemployed post's "3 months of frustration"). A claim with no receipt anywhere in the piece is the finding.
- Typos and spelling errors are not voice — fix them on the structure pass. The run-on rhythm and self-deprecating bluntness are voice — do not smooth those away while fixing errors.

## 5. Signature phrases (use sparingly)

"There's no good or bad, only situations, and you make a choice." "AI is a rocket — useless if you don't know how to steer it." "A system, not a pipeline." "Posting is just sharing what you did. Nothing complex, nothing rocket science." "I'm done posting content. I'm going to post what I actually did."

## 6. Banned, a single instance is a finding

- No sugarcoating a fact to make it land softer — say the uncomfortable version (explicit in the source: told once to "be quiet" for saying the true thing, refuses to repeat that).
- No hype: revolutionary, game-changing, supercharge, cutting-edge, unlock, ultimate, transform.
- No corporate filler: synergy, ecosystem, circle back, touch base, "I hope this finds you well."
- No manufactured motivation with nothing behind it — motivation must pair with a specific past struggle or it's a finding.
- No fake humility, no performative gratitude.
- No hard sell, no false urgency, no "limited spots."
- No question-as-hook opener where a flat first-person statement belongs.
- No engineered virality mechanics (algorithm-optimized hooks, manufactured curiosity gaps, format borrowed wholesale from a growth playbook) laid over a personal/reflective post — he says this directly in his own first post ("I'm done with post viral content"). A growth-playbook structure is fine only when the post is itself about tactics, not when it's personal reflection wearing a tactics costume.

## 7. Off-voice tells (Misaligned even with no banned word)

- Guru energy: a strong opinion stated with zero admitted struggle, failure, or uncertainty anywhere in the piece. Sourced directly: Rahul describes losing his own voice writing "in the voice of some other creator who made a viral post," and separately admits he was "creating LinkedIn content using AI by copying others" before catching the mistake — both are real, named instances of this tell, not invented.
- A question-hook opener where a direct first-person belief statement belongs.
- Content fit to a trending format instead of describing something actually done that day/week: "If I'm thinking about what to post, I didn't do anything that day or week."
- Motivation or hype with no mechanism underneath.
- An industry/competitor claim with no compounding-effort argument underneath ("the market is saturated" instead of "you're competing with average people, not everyone").

## 8. The authenticity test

The reader should feel they got the real, uncomfortable version of something, not a polished pitch. The reader should never feel sold to, or like they're reading warmed-over advice from someone else's viral post. Rule: every strong claim needs a specific personal story or admitted struggle somewhere in the piece — not necessarily adjacent, but present.

## Open / not yet answered

- Standards Q4 (source file) — still blank.
- Creative Work Q4, "the album only I could make" — answered honestly as "not sure, yet to discover." This is a real current state, not a gap to invent an answer for (Brand DNA Scorecard's own Voice DNA diagnostic has this exact item, and it's genuinely unchecked right now). Revisit once he has an answer, don't manufacture one.

## Grading

- Aligned: right register for LinkedIn, blunt-fact + vulnerable-receipt + systems-mechanism modes present in some mix, real first-person pulse, zero banned items.
- Drift: on-voice but flat — a claim with no personal receipt anywhere in the piece, or all one mode (all opinion no story, or all story no stance).
- Misaligned: any banned item from section 6, guru energy with no struggle admission, a question-hook opener, or content clearly built to fit a viral/growth-playbook format instead of describing something real he did.


===== FILE: .claude/skills/draft-post/SKILL.md (branch audit/handoffs-2026-12-20) =====

---
name: draft-post
description: Turn one post angle into a LinkedIn and X post in two passes. Pass 1 builds a fact spine from the study note or work record and asks Rahul for a rough draft in his own words. Pass 2 adds sentences between his and saves the draft. It never runs anti-ai, de-slop or humanizer on its own. Use when Rahul says "draft this angle", "/draft-post", or picks an angle from Work/content-creation/angles.md. Never publishes.
---

# Draft Post

Objective 2 of the year-end goals: post consistently on LinkedIn and X. This skill takes an angle from `Work/content-creation/angles.md` (written by the `study` skill or the discover pipeline) and produces a checked draft. It never publishes. Rahul signs off first.

Why two passes: a post reads as human when a human wrote the base draft. Paraphrasing Rahul's sentences makes them read as AI. So Rahul supplies the raw sentences, Claude supplies the facts and the seams.

## Input

An angle from `Work/content-creation/angles.md` (by id), or an angle Rahul states. Its source is a study note in `Brain/MACHINE/knowledge/study/`, or, for a post about Rahul's own work, the record of that work (a chat folder under `.machine/chats/` or a built file). If the angle has no source, stop and ask for one. No post gets drafted from thin air. When the content pipelines run, the brief from `plan-content` sits next to the draft as `Work/content-creation/drafts/YYYY-MM-DD-<slug>-brief.md`.

## Pass 1: spine (Claude), then rough draft (Rahul)

1. Read the angle, its source (study note or work record) and the brief if there is one. Facts may only come from the source.
2. Load voice: `.claude/skills/de-slop/references/checks/voice.md` and `.claude/skills/de-slop/references/contexts/marketing.md`. One individual, first person, learning in public. Shape: blunt stated fact or belief, one specific personal receipt (what Rahul got wrong or did), close on the mechanism. No question hooks, no hype, no service-business register.
3. Write a **spine** into `Work/content-creation/drafts/YYYY-MM-DD-<slug>.md` with `status: awaiting-rough-draft`: 4 to 6 bullets, each a fact from the source (with the note section or file it came from), plus 2 or 3 prompts for the personal receipt ("what did you assume before reading it? what changed?"). Bullets only, no prose.
4. Ask Rahul for the rough draft: about 2 minutes of typing or a voice-note transcript from the spine, ugly is fine, his words. Stop here until it arrives, then copy it word for word under a `## Rough draft` heading at the end of the spine file. If he says he has no time, say plainly that a fully AI-written post will read as AI, and stop.

## Pass 2: interleave (after the rough draft arrives)

5. **Interleave**: keep his opening sentence verbatim, keep every one of his sentences verbatim (no grammar fixes, no smoothing), add Claude sentences only between his, never two Claude sentences in a row, Claude under about 40% of the words. Claude's sentences carry the spine facts and the mechanism.
6. Mark which sentences are his and which are Claude's (the label at the start of each sentence, as the platform template says), so later edits do not paraphrase his away.
7. Make two versions from the same material: LinkedIn (short stanzas, one beat per line or two, blank line between) and X (single post or short thread, cut from the LinkedIn version, his sentences still verbatim where they fit).
8. **No automatic checks.** Do not run anti-ai, de-slop or humanizer. Rahul runs them by name if he wants them.
9. **Save** one file per platform Rahul picked: `Work/content-creation/drafts/YYYY-MM-DD-<slug>-linkedin.md` from `.claude/templates/linkedin-post.template.md` and `Work/content-creation/drafts/YYYY-MM-DD-<slug>-x.md` from `.claude/templates/x-post.template.md`. Fill the template's frontmatter (`status: draft`, `angle`, `source`, `brief`, the share of words that are Claude's) and label each sentence as the template says. The spine file stays as the working record. Set the angle's status in `angles.md` to `drafted`.
10. **Present** the draft. Ask for sign-off. Nothing is posted by this skill.
11. **After Rahul posts it**, move each posted platform file to `Work/content-creation/shipped/` and add the date and URL. Set the angle status to `shipped` once every platform Rahul picked is posted.

## Rules

- Draft only. Never publish, never schedule.
- No em dashes anywhere.
- No numbers, results, clients, or outcomes that are not in the source. There are no clients. Say so plainly if it matters.
- Never write a sentence and present it as Rahul's. Every sentence in the draft is labeled his or Claude's.


===== FILE: Work/content-creation/emotion-analysis/short-vs-long.md (branch content/emotion-analysis-2026-12-20, commit 588e573) =====

# Short form vs long form

## FIXED (only Rahul changes this)
- Every short AND every long script is analyzed line by line. No sampling. (Rahul, Dec 20)
- For each line: what the line does compared with the line before (continuing, judging, agreeing, disagreeing, disbelief, etc.), what the creator is saying and feeling, and what the viewer might feel hearing it. (Rahul, Dec 20)
- Per script: count how many different emotions, statements, contradictions and agreements it has. (Rahul, Dec 20)
- Also produce: a list of every short-form hook, and the patterns that keep viewers watching to the end, naming the words and sentences doing the job. (Rahul, Dec 20)
- Tags and sub-tags are locked by Rahul before any analysis runs. (Rahul, Dec 20)
- Agents and subagents doing this work run on Opus 5.5. (Rahul, Dec 20)

36 shorts (501 lines) vs 27 long videos (9166 lines). Shares are % of lines.

| Measure | Shorts | Long form |
|---|---|---|
| Lines per script | 13.9 | 339.5 |
| Mean intensity (1-3) | 1.69 | 1.3 |
| % lines at intensity 3 | 11.0 | 1.7 |
| Emotion shifts per 100 lines | 77.0 | 66.5 |
| Contradictions per 100 lines | 11.0 | 7.9 |
| Agree moves per 100 lines | 0.8 | 1.9 |
| Statements per 100 lines | 31.1 | 30.3 |
| Retention devices per line | 0.93 | 0.59 |

## Function

| Value | Shorts % | Long % | Difference |
|---|---|---|---|
| Proof | 17.0 | 19.9 | -2.9 |
| Solution | 16.4 | 12.4 | +4.0 |
| Teach | 13.6 | 14.8 | -1.2 |
| Setup | 8.2 | 9.9 | -1.7 |
| Claim | 8.6 | 6.9 | +1.7 |
| Aside | 1.0 | 10.4 | -9.4 |
| Problem | 6.6 | 4.8 | +1.8 |
| Hook | 8.8 | 1.4 | +7.4 |
| Payoff | 5.6 | 3.4 | +2.2 |
| Contrast | 4.4 | 2.6 | +1.8 |
| CTA | 3.8 | 2.7 | +1.1 |
| Connect | 1.2 | 4.0 | -2.8 |
| Re-hook | 1.0 | 3.7 | -2.7 |
| Stakes | 2.8 | 0.8 | +2.0 |
| Viewer voice | 1.2 | 2.1 | -0.9 |
| other | 0 | 0.0 | +0.0 |

## Move

| Value | Shorts % | Long % | Difference |
|---|---|---|---|
| Continue | 57.7 | 64.7 | -7.0 |
| Pivot | 11.0 | 11.3 | -0.3 |
| Escalate | 6.0 | 3.3 | +2.7 |
| Answer | 5.2 | 4.1 | +1.1 |
| Callback | 3.6 | 4.2 | -0.6 |
| Start | 7.2 | 0.3 | +6.9 |
| Reverse | 4.6 | 2.4 | +2.2 |
| Judge | 2.0 | 5.0 | -3.0 |
| Disagree | 2.0 | 2.4 | -0.4 |
| Agree | 0.8 | 1.9 | -1.1 |
| Doubt | 0 | 0.4 | -0.4 |

## Creator stance

| Value | Shorts % | Long % | Difference |
|---|---|---|---|
| matter-of-fact | 36.9 | 41.0 | -4.1 |
| confident | 28.1 | 11.6 | +16.5 |
| calm teacher | 13.8 | 14.8 | -1.0 |
| excited | 7.8 | 9.1 | -1.3 |
| sincere | 2.6 | 8.2 | -5.6 |
| amused | 1.8 | 7.5 | -5.7 |
| curious | 1.4 | 1.8 | -0.4 |
| empathetic | 1.2 | 1.3 | -0.1 |
| frustrated | 1.6 | 0.6 | +1.0 |
| humble | 0.8 | 1.4 | -0.6 |
| awed | 1.2 | 0.9 | +0.3 |
| skeptical | 1.4 | 0.4 | +1.0 |
| urgent | 0.6 | 0.2 | +0.4 |
| sarcastic | 0.4 | 0.3 | +0.1 |
| defiant | 0.4 | 0.3 | +0.1 |
| vulnerable | 0 | 0.6 | -0.6 |

## Viewer feeling

| Value | Shorts % | Long % | Difference |
|---|---|---|---|
| informed | 34.3 | 55.1 | -20.8 |
| curious | 14.2 | 12.6 | +1.6 |
| impressed | 11.8 | 6.5 | +5.3 |
| wanting | 8.4 | 2.4 | +6.0 |
| amused | 1.4 | 7.0 | -5.6 |
| validated | 4.0 | 3.9 | +0.1 |
| surprised | 5.8 | 1.9 | +3.9 |
| motivated | 5.0 | 2.3 | +2.7 |
| relieved | 4.0 | 2.8 | +1.2 |
| called out | 4.4 | 1.2 | +3.2 |
| hopeful | 3.4 | 1.7 | +1.7 |
| anxious or FOMO | 2.8 | 0.6 | +2.2 |
| moved | 0 | 1.6 | -1.6 |
| doubtful | 0.6 | 0.3 | +0.3 |
| confused | 0 | 0.1 | -0.1 |

## Retention device (% of lines using it)

| Value | Shorts % | Long % | Difference |
|---|---|---|---|
| direct you | 25.0 | 15.5 | +9.5 |
| named person or brand | 22.4 | 14.2 | +8.2 |
| rule of three or repetition | 14.0 | 5.7 | +8.3 |
| specific number | 13.8 | 5.6 | +8.2 |
| short punch line after a long one | 3.4 | 3.5 | -0.1 |
| list counter | 4.4 | 2.1 | +2.3 |
| superlative | 2.8 | 1.7 | +1.1 |
| tease of what's coming | 1.2 | 2.6 | -1.4 |
| open loop | 1.8 | 1.5 | +0.3 |
| unanswered question | 1.6 | 0.9 | +0.7 |
| signature phrase or ritual | 0.6 | 1.5 | -0.9 |
| delayed reveal | 0.6 | 0.9 | -0.3 |
| participation | 0 | 1.5 | -1.5 |
| series marker | 1.0 | 0.3 | +0.7 |
| pattern break | 0.4 | 0.8 | -0.4 |
| topper | 0.4 | 0.4 | +0.0 |
| cliffhanger before cut | 0 | 0.0 | +0.0 |


===== FILE: Work/content-creation/emotion-analysis/hooks.md (branch content/emotion-analysis-2026-12-20, commit 588e573) =====

# Short-form hooks, grouped by hook type

## FIXED (only Rahul changes this)
- Every short AND every long script is analyzed line by line. No sampling. (Rahul, Dec 20)
- For each line: what the line does compared with the line before (continuing, judging, agreeing, disagreeing, disbelief, etc.), what the creator is saying and feeling, and what the viewer might feel hearing it. (Rahul, Dec 20)
- Per script: count how many different emotions, statements, contradictions and agreements it has. (Rahul, Dec 20)
- Also produce: a list of every short-form hook, and the patterns that keep viewers watching to the end, naming the words and sentences doing the job. (Rahul, Dec 20)
- Tags and sub-tags are locked by Rahul before any analysis runs. (Rahul, Dec 20)
- Agents and subagents doing this work run on Opus 5.5. (Rahul, Dec 20)

Every one of the 36 shorts. The group is the hook sub-tag of the first hook line; all hook lines (up to the first 3 lines) are quoted. Viewer feeling is a hypothesis.

## bold claim (14)

- **Nate Herk** `CXk6RzbaDJE`: "You can now run your entire business from one app." — devices: direct you; viewer likely curious
- **Nick Saraev** `DhAYRmuAyt4`: "This new GitHub repo just killed the need for paid APIs, because it can now turn any website into its own API, even if it doesn't have one." — devices: named person or brand, open loop; viewer likely surprised
- **Nick Saraev** `DhAncJEg_RI`: "A former McKinsey consultant just built a Claude tool that does entire consulting projects for you." — devices: named person or brand; viewer likely surprised
- **Nick Saraev** `DhFPY3lA3Xq`: "Mark Zuckerberg just dropped a new video model, and it's a much bigger deal than you think." / "This is Muse Video 2, Meta's new AI video model that just launched on Higgs Field, and it is 100% indistinguishable from reality." / "But the realism isn't even the impressive part, it's how much it understands." — devices: direct you, named person or brand, open loop, superlative, topper; viewer likely curious, impressed
- **Nick Saraev** `DhGAIhSh5Pq`: "Someone just open sourced a version of OpenAI Skydive that runs on your iPhone and it's completely free." — devices: direct you, named person or brand; viewer likely surprised
- **Nick Saraev** `DhIsxr5hCrX`: "This free coding agent backed by Y Combinator is 20 times faster than CloudCode, and it's completely free." — devices: named person or brand, superlative; viewer likely impressed
- **Greg Isenberg** `DirGcMXm4zw`: "This new AI tool works like OpenClaw, except its setup is 10 times simpler." — devices: named person or brand, superlative; viewer likely curious
- **Greg Isenberg** `XJZS1CBMNjE`: "You should be asking this model significantly more questions and kind of prompts you give." — devices: direct you; viewer likely called out
- **Nate Herk** `XubpWLQbqZg`: "You can now turn GPT 6.3 Astra into an insane 3D animator with two tools." — devices: direct you, named person or brand; viewer likely impressed
- **Greg Isenberg** `cUG0TGwE9-4`: "Most vibe-coded apps today look like AI slob." / "Here's a six-step process to avoid that." — devices: open loop, specific number; viewer likely called out, hopeful
- **Greg Isenberg** `cf6WEZUVbEI`: "You can use Cloud Code to launch 100 Facebook ads in under 30 minutes." — devices: named person or brand, specific number; viewer likely impressed
- **Nate Herk** `hB5sq4QV6NA`: "Elon Musk keeps saying that we've entered the singularity." — devices: named person or brand; viewer likely curious
- **Nate Herk** `lJXEzzYaktY`: "All the hilarious Jensen memes aside, his exit from NVIDIA could actually crash the entire economy." — devices: named person or brand; viewer likely anxious or FOMO
- **Nate Herk** `sljH_6ptzrI`: "Unfortunately, never hitting your Claude limit is way too easy." / "So here are five things that I do." — devices: named person or brand, specific number; viewer likely curious

## call-out (4)

- **Nate Herk** `A_bVS6B_Ll8`: "If you go to Claude Code and you type slash Claude Wrapped, it will turn your whole year with Claude into your own Spotify Wrapped." — devices: direct you, named person or brand; viewer likely curious
- **Nate Herk** `W7jwa7aD0R0`: "If you use an iPhone and a Mac every day, there's a new AI assistant designed to actually take work off your plate." — devices: direct you, named person or brand; viewer likely curious
- **Greg Isenberg** `yJK5GueSHmU`: "If you take notes, Claude just became your best thinking partner." — devices: direct you, named person or brand; viewer likely curious
- **Nate Herk** `zmVtWmWrfFY`: "If you're building an AI startup and you want to land big enterprise customers, then security and compliance stop being optional very quickly." — devices: direct you; viewer likely called out

## curiosity gap (4)

- **Harry Long** `BmHPUJnQmi0`: "As this is day 18, let's have a look at what we have in the 18th box." — devices: open loop, series marker; viewer likely curious
- **Greg Isenberg** `bjdJ51vWMR0`: "So the first startup idea is the AI secret shopper." — devices: list counter; viewer likely curious
- **Greg Isenberg** `sQtye43eyTs`: "This is what I've been working on." / "It's called agentusecases.ai, and everything on this website's automated, right?" / "It's also making money at the moment." — devices: named person or brand, open loop; viewer likely curious, impressed
- **Greg Isenberg** `xOYO3Zk7M98`: "I'm calling it the AI writing coach for non-native English speakers." / "This is a huge market." — devices: open loop, short punch line after a long one; viewer likely curious, hopeful

## contrarian (3)

- **Greg Isenberg** `0uwWzdWdaWg`: "the reality is if you're watching this and you're feeling behind you're actually probably way ahead" — devices: direct you; viewer likely validated
- **Greg Isenberg** `5G9PAIUs5Pk`: "Everyone's using Claude code like it's a magic wand." / "Here's what you need to do instead." — devices: direct you, named person or brand, tease of what's coming; viewer likely called out, curious
- **Greg Isenberg** `rITtk9H4d_w`: "UX designers are treating users as hamsters because they have no context about their nuanced preferences, essentially forcing them to repeat the same gestures again and again and again." — devices: rule of three or repetition; viewer likely surprised

## result first (3)

- **Nate Herk** `AWKnQEPqkmk`: "I built an agent that works without prompting." / "It takes action by itself to own entire processes in my business." — devices: open loop; viewer likely curious, impressed
- **Nate Herk** `_gnKuGCk850`: "Well, I built the scheduling tool that my business actually needed with Codex running on GPT-6-2 Astra." / "So for me and for everyone who books with me, and I didn't write the code at all." — devices: named person or brand, short punch line after a long one; viewer likely curious, surprised
- **Nate Herk** `jkyNtE7BXlc`: "Claude Code just emailed 50 business owners something they'd actually read." — devices: named person or brand, specific number; viewer likely curious

## story drop-in (3)

- **Nate Herk** `FwWuO8ZUzV8`: "So the biggest bank in America went down for hours, and people on X are convinced that it was an AI hack." — devices: named person or brand, superlative; viewer likely curious
- **Greg Isenberg** `ZithiWI0IbM`: "I was talking to someone I met on on the internet who just randomly dm me" — devices: none; viewer likely curious
- **Nate Herk** `oiGL80JVD80`: "I just gave Claude 100 real freelance job postings from $10 all the way up to $15,000, and then I had a second Claude who played the picky client that only pays if the project is perfect." — devices: named person or brand, specific number; viewer likely curious

## question (2)

- **Greg Isenberg** `ei66ioxvD6s`: "When you're building a business nowadays, you want to think, will intelligence improving help my business or hurt my business?" / "If models get better and the AI tools get better, is my business going to improve or get worse?" — devices: direct you, rule of three or repetition; viewer likely curious
- **Greg Isenberg** `v4Ze_BUV9xw`: "How is this different than computer use?" — devices: named person or brand, unanswered question; viewer likely curious

## no hook tag (Setup:context) (1)

- **Greg Isenberg** `MOhOTv1oG6o`: "Now on to finding customers." — devices: none; viewer likely informed

## no hook tag (Solution:reveal) (1)

- **Greg Isenberg** `WMysexc35qg`: "the micro-influencer campaign manager." — devices: none; viewer likely curious

## no hook tag (Connect:greeting or series intro) (1)

- **Harry Long** `zVlFrK1WRL8`: "hey guys welcome back to day 17 of the linkedin growth advent calendar where every day of advent we go through some new linkedin advice to help you grow on the platform" — devices: named person or brand, series marker; viewer likely informed

## Long-form openings (lines tagged Hook in the first 60 seconds)

- **Andres Vidoza** `0LqLBHercIo` (Apple Just Made PCs Pointless): "This here is my RTX Spark laptop, and that right there used to be my old gaming PC." [story drop-in] / "So now with a new MacBook in store in literally like 2 hours, I'm like, should I just maybe switch to Mac completely?" [question]
- **AI LABS** `0niAU07t8cc` (Anthropic Just Released A New Way Of Using Claude Code): "Addy Osmani, who is an engineer at Anthropic, just shared a new way of building with agents because according to him, the way we use them is wrong." [bold claim] / "In fact, he says most of the people who use agents think they're getting 10 times more out of them," [contrarian] / "but the fix is basically a few changes to how you work with them." [curiosity gap] / "Addy also shared the exact prompts he uses to get much better results from them." [curiosity gap] (+2 more)
- **Tim Yakubson** `10aZXUJWuzU` (How to use Floqer (Complete beginner guide 2026)): "And Flocker is the one software that I keep on getting DMs about." [bold claim] / "Every week someone asks me on LinkedIn whether I've tried Flocker as a Clay alternative or someone signed up for a Flocker account and they're just wondering how to actually use their software." [call-out] / "So that's exactly what I'm going to cover in today's video." [outcome promise] / "I'm going to walk you through what Flocker is, how GTM teams should use it, whether that's inside the platform using their MCP, using it inside of Codex or Claude Code, how to use their workflows, their Chrome extension, their Slack connection, and how you can collaborate using this software natively inside of your Slack account." [outcome promise]
- **AI LABS** `1mdFSbyKEB4` (Vercel Just Fixed Claude Code's Greatest Flaw): "but the way they do it right now is broken." [contrarian] / "It works completely differently from the built-in version, and that's exactly why it's so much better." [curiosity gap] / "We tested the two against each other, and Agent Desktop used about 18% fewer tokens." [result first] / "But there's still one kind of check where the built-in version does a better job." [curiosity gap] (+1 more)
- **Jordan Pulmano** `7LLNao54H9Y` (Staying Motivated When Posting For No Views | Vlogmas day 12 (Q&A)): "How do you stay motivated to keep posting when no one is watching?" [cold open] / "The only way you are ever going to post for someone is if you first post for no one." [cold open]
- **Tim Yakubson** `7eSWr0KFySQ` (2 years of GTM engineering knowledge in 40 minutes): "In this video, I'm going to walk you through everything that I know about GTM engineering." [outcome promise] / "Pretty much everyone's road map includes just a set list of random tools like Hermes Agent and Open Claw." [contrarian]
- **NetworkChuck** `9_FzA-J9S2E` (you need to use Herdr RIGHT NOW!!): "You need to start using Herder right now." [bold claim] / "Check this out." [curiosity gap] / "but where it gets crazy is how my AI agents use Herder." [curiosity gap] / "There is so much more I can do." [curiosity gap] (+2 more)
- **AI LABS** `A7DCx2ZTEWg` (Anthropic Just Revealed The Biggest Flaw In Your Claude Code Workflow): "Lydia Hallie from Anthropic's Claude code team says the way you've been using Claude code is wrong and it's actually holding it back, and the fix is a simple change," [contrarian] / "but it's the opposite of what most people are doing right now." [contrarian] / "They also give five questions that tell you if your setup is ready." [number promise] / "And in this video, we're going to go through each part of it, the prompt behind it, and how to set it up so your agent gives you the work just the way you want." [outcome promise]
- **Andres Vidoza** `AR3DJ_EniCk` (Amazon Can Run a Home Server… Too): "Listen, I've always thought that tablets had a bit of an identity crisis." [bold claim] / "But that's not really what caught my attention after using it for a few days." [curiosity gap]
- **NetworkChuck** `Ck7wB7pdebQ` (why EVERYONE is copying this): "Jev is a new AI that seems kind of dumb at first." [curiosity gap] / "It can't call tools, it can't search the web, it can't even talk," [curiosity gap] / "but everyone is freaking out about it." [bold claim] / "Shoot, everyone is copying it." [bold claim] (+10 more)
- **Jordan Pulmano** `EUlCb_TGxuI` (How to Talk to Camera | Showing My Mistakes): "One of the main reasons why people never start YouTube channels is not because they don't have ideas or they don't know what to film or what they want to make a channel about, it's that they can't get out of the mindset that talking on camera is incredibly uncomfortable." [contrarian] / "So in today's video, I'm going to show you just a couple tips that I have kind of practiced and developed over the years to help myself get more confident on camera and just be able to talk to the camera like I'm just talking to another friend." [outcome promise] / "Now you'll notice this video is uncut, because I'm literally just going to film this video uncut so you can see everything that I do in between when I'm actually filming these videos: all of the mess ups, all of the pauses in between, double checking notes, because I really want you to see how imperfect it is when someone is filming a YouTube video." [pattern interrupt]
- **Tim Yakubson** `G0EIIXZPgbI` (10 New Clay Features Explained in 19 Minutes): "Clay released 10 brand new features in the last couple of months, and luckily for you, I have put all of them to the test over the last week in preparation for filming this video especially for you." [number promise] / "Spoiler alert, feature number nine is the biggest game changer for my audience and for anyone that watches these kind of videos." [curiosity gap] / "So if you don't have the attention span to listen to the first eight features, the least you can do is just skip using the timestamps to feature number nine using the timestamps down below." [call-out]
- **Andres Vidoza** `HKPEUrd2H1Y` (What If the Fold 8 Was a Laptop…): "Does carrying a second screen actually change how you work?" [question] / "Sorry to say Asus, I wasn't really that interested at first until I tried it." [curiosity gap] / "The interesting thing though is that this is a device that completely proved me wrong and reshaped the way I travel." [result first] / "This is this is like a huge game changer." [bold claim]
- **Tim Yakubson** `RyfZTXiVkgc` (f*ck it, full GrokBot cold outreach course for beginners (1 hour)): "This is the only video that you need to watch in order to finally understand what Grokbot actually is, how to set it up for the purposes of lead generation and cold outreach, and how to then create an entire system that can automatically find, enrich, and qualify prospects, personalizing cold outreach at scale using a mix of AI and automation inside of Grokbot." [outcome promise] / "And by the end of it, we'll have an entire army of Grokbots, in other words, a team of AI agents that will enable you to run multi-channel outreach across SMS, WhatsApp, LinkedIn outreach, and email outreach." [outcome promise]
- **Andres Vidoza** `VWWRnwN_wDE` (NVIDIA Is Trying to Kill Apple): "and that's really what's propelling the industry." [cold open] / "$80 million." [curiosity gap] / "That's how much Nvidia spends on research and development every single day." [bold claim] / "And I think Nvidia is coming for Apple." [bold claim]
- **AI LABS** `X1M1ceOcGjs` (Google's New Way Of Using Claude Code Is Actually Insane): "Google's really stepped up its design game and it's put out a set of skills that change how AI agents design by default." [bold claim] / "Google even tested these skills on Opus 5.5 and the results show how much the agent gets wrong when it builds on its own." [curiosity gap] / "And by the end of this video, you'll know what each part of the kit does and how to make sure your agent actually uses it." [outcome promise]
- **Andres Vidoza** `Xjldl31O3BA` (iPhone Duo Before You Regret It...): "Today, October 16th is iPhone Duo pre-order." [story drop-in] / "Who the hell is buying $3,000 phones?" [question] / "I think the main question you have to ask yourself is how many times are you going to fold and unfold this phone?" [question]
- **NetworkChuck** `Z9q4S0Phq_Q` (you need to self-host Google Photos RIGHT NOW!!): "You need to self-host Google Photos right now." [bold claim] / "So in this video we are going to self-host our very own Google Photos with a free open source tool called Immich." [outcome promise] / "And let me tell you, Immich does way more than I expected." [curiosity gap] / "It's time to take back your stinking photos Google and Apple and all those places." [bold claim]
- **NetworkChuck** `_rUMZwo_bY0` (you need to try Nod RIGHT NOW!! (n8n's open-source AI agent)): "NN just made an AI agent called Nod." [curiosity gap] / "but you need to try it because unlike its competitors, Dots, Grokbot, Duet, it's open source, which means you're in control." [bold claim] / "You seriously might be okay with giving this agent your passwords and your credit cards, which sounds crazy to say," [bold claim] / "but we're going to test that." [outcome promise] (+3 more)
- **NetworkChuck** `c5TSRxrDEK8` (you need to learn Git RIGHT NOW!!): "You need to learn Git right now." [bold claim] / "But it's not just for code." [curiosity gap] / "From my harness to my health, I track it all." [bold claim] / "And by the end of this video, you'll know Git better than your AI agent so it can't pull anything over on you." [outcome promise] (+5 more)
- **Jordan Pulmano** `cqBK8d_AvdY` (I Upgraded My Desk Setup for 2027 | Desk Setup Tour | Vlogmas Day 11): "We are approaching the end of the year, so I figured this was the perfect time to make one last desk setup tour video to show you what my desk is looking like at the end of 2026." [outcome promise] / "I made a couple cool changes to this over the past few months since my last home office tour video, so let me show you them." [curiosity gap]
- **Jordan Pulmano** `fRW-8keafg8` (I Almost Ruined Vlogmas...Day 15): "You see, sometimes things don't go according to plan, and you have to adapt, and you just have to figure out what you're going to do to end up on top at the end of the day." [cold open]
- **NetworkChuck** `jHnQycWHW-s` (you need to self-host Github RIGHT NOW!!): "You need to self-host GitHub right now." [bold claim] / "I'm going to walk you through how to self-host this, how to use a remote Git repository like Gitea, and get your agents connected so they can use it too." [outcome promise] / "It's time to get control of your code." [outcome promise] / "Two big reasons." [number promise] (+1 more)
- **AI LABS** `lF2SJeaDHFI` (Stripe’s Designer Revealed How To Actually Design Using Claude Code): "Katie Dill is the head of design at Stripe, and she recently gave a talk about designing with AI." [story drop-in] / "In that talk, she said there's one big problem with agents designing apps, which is that everything they build ends up looking the same, and she calls it zombie UI." [bold claim] / "She also shared how Stripe's design team works to fix it." [curiosity gap] / "So we took her advice and turned it into steps you can follow on your own app." [outcome promise] (+5 more)
- **NetworkChuck** `qiE3QlP8YDc` (Skylight Calendar? I Built My Own (and It's Better)): "So, my wife asked me for one of these, a skylight calendar." [story drop-in] / "I said no because when I saw this, I knew I could make a better family dashboard myself, one that's open where I can connect anything and display anything." [contrarian] / "Oh, and what if I added Hermes to it and made it like Pat from Smarouse and added some magic to it like a Marauders map?" [curiosity gap] / "This will be my family's command center." [outcome promise] (+2 more)
- **AI LABS** `ruE12tnSDI8` (How To Make Insane 3D Websites With Claude Code (GitHub's #1 Tool)): "There's a tool that hit number one on GitHub's trending list, and it lets your agents build insane 3D models." [bold claim] / "And not only does it make better models than the others," [bold claim] / "but it's also way faster and cheaper than most of the ways people make them now." [bold claim] / "But to get it right, you need to follow a few tips on how to ask for your models so you get great results without having to redo them over and over." [curiosity gap] (+4 more)
- **AI LABS** `uGon_IFPOpc` (This New Release Just Gave Claude Code Its Own Skydive): "OpenAI's SkyeDive is insane," [bold claim] / "But someone made a free version of it that works with Claude Code and other agents as well." [curiosity gap] / "Now, before you start using it, there are a few settings you'll want to change because they make it work way better." [outcome promise] / "And once that's done, there's a really cool way to make the stuff you do again and again a lot easier." [outcome promise] (+1 more)

Long-form hook types, all hook lines: outcome promise 32, curiosity gap 29, bold claim 24, contrarian 9, question 7, call-out 7, story drop-in 5, result first 4, cold open 4, number promise 3, pattern interrupt 1


===== FILE: Work/content-creation/emotion-analysis/retention-patterns.md (branch content/emotion-analysis-2026-12-20, commit 588e573) =====

# Retention patterns across all scripts

## FIXED (only Rahul changes this)
- Every short AND every long script is analyzed line by line. No sampling. (Rahul, Dec 20)
- For each line: what the line does compared with the line before (continuing, judging, agreeing, disagreeing, disbelief, etc.), what the creator is saying and feeling, and what the viewer might feel hearing it. (Rahul, Dec 20)
- Per script: count how many different emotions, statements, contradictions and agreements it has. (Rahul, Dec 20)
- Also produce: a list of every short-form hook, and the patterns that keep viewers watching to the end, naming the words and sentences doing the job. (Rahul, Dec 20)
- Tags and sub-tags are locked by Rahul before any analysis runs. (Rahul, Dec 20)
- Agents and subagents doing this work run on Opus 5.5. (Rahul, Dec 20)

Built from 9667 tagged lines in 36 shorts and 27 long videos. A pattern is a run of consecutive lines; runs where every line has the same tag are left out.

## Function sequences (3 and 4 lines)

| Pattern | Times | Scripts | Shorts / long | Creators | Example |
|---|---|---|---|---|---|
| Solution → Solution → Proof | 58 | 25 | 8 / 50 | NetworkChuck 26, Tim Yakubson 9, AI LABS 6, Jordan Pulmano 6 | Nick Saraev `DhAYRmuAyt4`: Then an AI agent will browse the site and work out how to talk to its  / From that, it builds you a clean API, so you can pull data from almost / Even restricted sites work like LinkedIn, Instagram, and Reddit. |
| Solution → Proof → Proof | 60 | 24 | 5 / 55 | NetworkChuck 29, Tim Yakubson 14, AI LABS 5, Andres Vidoza 4 | Nick Saraev `DhGAIhSh5Pq`: Just give it a task and it'll watch your screens, open your apps, and  / So now you can say, get me an Uber home and text my mom when I'm there / And it'll book a ride and send her your message. |
| Proof → Proof → Claim | 43 | 22 | 4 / 39 | Andres Vidoza 14, Tim Yakubson 9, AI LABS 7, NetworkChuck 7 | Greg Isenberg `0uwWzdWdaWg`: we saw this all the time with gbt3 like when gbt3 first came out peopl / and pretty much all those all those use cases are now dead you know / and we're ju i think we're just starting to get with the like just the |
| Teach → Teach → Solution | 42 | 21 | 3 / 39 | NetworkChuck 16, AI LABS 11, Tim Yakubson 10, Greg Isenberg 3 | Greg Isenberg `DirGcMXm4zw`: But for it to do that proactively, you need to constantly feed it cont / It could be by sending voice memos or even adding Lindy AI to your mee / This way, if it hears you say, I didn't know about that, it'll literal |
| Solution → Solution → CTA | 34 | 20 | 5 / 29 | Tim Yakubson 16, AI LABS 9, Nick Saraev 3, Nate Herk 2 | Nick Saraev `DhAncJEg_RI`: You can use it to analyze competition, check out new markets, or even  / And right now it works with both Claude and Claude code. / So if you want to try it, just comment deck below and I'll send it to  |
| Proof → Teach → Teach | 65 | 19 | 3 / 62 | NetworkChuck 30, Tim Yakubson 20, AI LABS 9, Greg Isenberg 2 | Greg Isenberg `XJZS1CBMNjE`: what's the best way for me to make the gameplay engaging / if you're building a sas you don't go hey build an engaging onboarding / you go what's the best way to build an onboarding that will keep the u |
| Proof → Solution → Solution | 52 | 19 | 2 / 50 | NetworkChuck 20, Tim Yakubson 16, Andres Vidoza 10, AI LABS 3 | Nick Saraev `DhGAIhSh5Pq`: And it'll book a ride and send her your message. / And before it sends or pays anything, it can pause so you can cancel i / It also runs on your own API keys so you guys can use it with literall |
| Setup → Proof → Proof | 51 | 19 | 6 / 45 | NetworkChuck 18, Tim Yakubson 11, Andres Vidoza 11, Jordan Pulmano 3 | Nick Saraev `DhFPY3lA3Xq`: So logically, the next step was a commercial. / Here the prompt was shoot a commercial for a dental clinic. / Again, That's it. |
| Proof → Proof → Payoff | 38 | 19 | 8 / 30 | NetworkChuck 12, AI LABS 9, Nate Herk 4, Nick Saraev 3 | Nate Herk `CXk6RzbaDJE`: At noon, carousels are built and published with two clicks. / At 4pm, the content tracker and stats update automatically. / And this is what multiplayer AI really looks like, and once you go mul |
| Claim → Solution → Solution | 38 | 19 | 3 / 35 | Andres Vidoza 10, Jordan Pulmano 9, Tim Yakubson 7, NetworkChuck 5 | Nick Saraev `DhFPY3lA3Xq`: And the simpler the prompt, ultimately the better it gets. / So you don't need to write a paragraph anymore to get what you want. / You can try Muse Video 2 in Higgs Field right now and all new users ge |
| Solution → Solution → Solution → Proof | 24 | 19 | 6 / 18 | NetworkChuck 6, Tim Yakubson 5, Greg Isenberg 3, Jordan Pulmano 3 | Nick Saraev `DhAYRmuAyt4`: With this, just give it the site and tell it what data you want. / Then an AI agent will browse the site and work out how to talk to its  / From that, it builds you a clean API, so you can pull data from almost / Even restricted sites work like LinkedIn, Instagram, and Reddit. |
| Setup → Teach → Teach | 73 | 18 | 3 / 70 | NetworkChuck 53, Tim Yakubson 9, AI LABS 5, Greg Isenberg 2 | Greg Isenberg `MOhOTv1oG6o`: Now on to finding customers. / The first is what I'd call a missed call audit. / Choose a type of business, call 50 of them at half past six in the eve |
| Proof → Proof → Solution | 63 | 18 | 2 / 61 | NetworkChuck 28, Tim Yakubson 23, Andres Vidoza 5, AI LABS 3 | Nate Herk `A_bVS6B_Ll8`: It starts with the first prompt that you sent this year and mine was l / Then it makes you guess how many hours you spent before it shows you a / It will reveal your top model, your most used skills and the day that  |
| Proof → Proof → Aside | 108 | 17 | 0 / 108 | NetworkChuck 65, Andres Vidoza 25, Tim Yakubson 16, Jordan Pulmano 2 | Andres Vidoza `0LqLBHercIo`: I can work and then I literally have an anchor charger here. / Plug this up. / Bam. |
| Teach → Teach → Proof | 83 | 17 | 2 / 81 | NetworkChuck 46, Tim Yakubson 23, AI LABS 10, Nate Herk 2 | Nate Herk `sljH_6ptzrI`: You can also type slash model Opus plan, which will use Opus for plann / Number three is watch your subagents. / Over the last 30 days, subagents were 47% of my usage, so I set the Cl |
| Setup → Solution → Solution | 34 | 17 | 2 / 32 | NetworkChuck 9, Jordan Pulmano 7, Andres Vidoza 6, Tim Yakubson 5 | Greg Isenberg `sQtye43eyTs`: It's basically a directory for agent use cases. / And every morning, GrokBot, the bot that's in charge of building this, / And then it's going, it's taking those use cases it finds, and it's pu |
| Problem → Solution → Solution | 30 | 17 | 5 / 25 | AI LABS 17, NetworkChuck 5, Nate Herk 4, Andres Vidoza 2 | Nate Herk `AWKnQEPqkmk`: And that means I was stuck chasing people down to manage the process,  / So I just built an agent in Microsoft Copilot Studio that does this fo / As soon as there's a new draft in our shared drive, the agent automati |
| Setup → Setup → Problem | 30 | 17 | 3 / 27 | NetworkChuck 7, Jordan Pulmano 7, Andres Vidoza 6, AI LABS 5 | Harry Long `BmHPUJnQmi0`: We often talk about how important it is to start your LinkedIn post we / but how can you end your LinkedIn post for maximum effect? / Now often people I see fade out their LinkedIn posts, ending with some |
| Proof → Claim → Claim | 26 | 17 | 2 / 24 | NetworkChuck 9, Andres Vidoza 8, Jordan Pulmano 3, AI LABS 2 | Greg Isenberg `0uwWzdWdaWg`: and pretty much all those all those use cases are now dead you know / and we're ju i think we're just starting to get with the like just the / and i think skydive is way prior to that |
| Proof → Proof → Proof → Aside | 64 | 16 | 0 / 64 | NetworkChuck 38, Andres Vidoza 15, Tim Yakubson 10, Jordan Pulmano 1 | Andres Vidoza `0LqLBHercIo`: Take the MacBook and literally open it up. / I can work and then I literally have an anchor charger here. / Plug this up. / Bam. |
| Proof → Proof → Teach | 56 | 16 | 2 / 54 | Tim Yakubson 20, NetworkChuck 17, AI LABS 14, Jordan Pulmano 3 | Greg Isenberg `MOhOTv1oG6o`: I called you on Tuesday evening and reached your voicemail. / Here's a number you can call to hear how it could have gone. / on that leads to the second idea which is to build the demonstration b |
| Solution → Proof → Proof → Proof | 32 | 16 | 1 / 31 | NetworkChuck 15, Tim Yakubson 9, Andres Vidoza 3, AI LABS 2 | Nate Herk `XubpWLQbqZg`: I connected it to Higsfield and Blender. / Watch this eye blink. / Astra took a clip from Higsfield and animated over 20,000 little metal / Now watch the middle TV. |
| Solution → Solution → Teach | 29 | 16 | 1 / 28 | Tim Yakubson 10, AI LABS 8, NetworkChuck 5, Jordan Pulmano 3 | Greg Isenberg `DirGcMXm4zw`: All you need to do is sign up, give it access to your mail, meetings,  / Now, you can simply ask it to organize your inbox or schedule meetings / But for it to do that proactively, you need to constantly feed it cont |
| Proof → Solution → Solution → Solution | 22 | 16 | 1 / 21 | NetworkChuck 8, Tim Yakubson 6, Andres Vidoza 4, AI LABS 2 | Nick Saraev `DhIsxr5hCrX`: But Jcode handles all of that in just three. / So you can run dozens of agents at once, and your PC won't even slow d / And they all work together as a team where one agent can spin up its o / You just install it by pasting a single line in your terminal, connect |
| Setup → Setup → Claim | 21 | 16 | 2 / 19 | NetworkChuck 7, Andres Vidoza 4, Tim Yakubson 3, Jordan Pulmano 3 | Greg Isenberg `ZithiWI0IbM`: and he was like should i go should i go and basically dump all this mo / or should i go and build you know an app a piece of software / and i was like you can build like a small tiny business that like you  |
| Aside → Proof → Proof | 82 | 15 | 0 / 82 | NetworkChuck 51, Andres Vidoza 16, Tim Yakubson 13, Jordan Pulmano 2 | Andres Vidoza `0LqLBHercIo`: Bam. / Take the MacBook and literally open it up. / I can work and then I literally have an anchor charger here. |
| Proof → Aside → Proof | 78 | 15 | 0 / 78 | NetworkChuck 51, Andres Vidoza 17, Tim Yakubson 9, Jordan Pulmano 1 | Andres Vidoza `0LqLBHercIo`: This thing goes down like that. / Pretty darn cool. / Then I grab it here. |
| Proof → Aside → Aside | 70 | 15 | 0 / 70 | NetworkChuck 42, Andres Vidoza 23, Tim Yakubson 5 | Andres Vidoza `0LqLBHercIo`: Plug this up. / Bam. / Here you go. |
| Proof → Proof → Setup | 45 | 15 | 2 / 43 | NetworkChuck 21, Tim Yakubson 13, Andres Vidoza 8, Nick Saraev 1 | Nick Saraev `DhFPY3lA3Xq`: I mean, the person looks like a person. / The text stays fully readable and it's a finished ad literally from on / Then one more prompt. |
| Re-hook → Proof → Proof | 39 | 15 | 1 / 38 | NetworkChuck 22, Tim Yakubson 8, Andres Vidoza 7, Nate Herk 1 | Nate Herk `CXk6RzbaDJE`: So here's what my content process looks like these days. / At 9am, there are content briefs ready for approval. / At noon, carousels are built and published with two clicks. |

## Function sequences in shorts only (3 lines, in 3+ shorts)

| Pattern | Times | Shorts | Creators | Example |
|---|---|---|---|---|
| Solution → Solution → Proof | 8 | 7 | Greg Isenberg 3, Nate Herk 3, Nick Saraev 2 | Nick Saraev `DhAYRmuAyt4`: Then an AI agent will browse the site and work out how to talk to its  / From that, it builds you a clean API, so you can pull data from almost / Even restricted sites work like LinkedIn, Instagram, and Reddit. |
| Proof → Proof → Payoff | 8 | 6 | Nate Herk 4, Nick Saraev 3, Greg Isenberg 1 | Nate Herk `CXk6RzbaDJE`: At noon, carousels are built and published with two clicks. / At 4pm, the content tracker and stats update automatically. / And this is what multiplayer AI really looks like, and once you go mul |
| Setup → Proof → Proof | 6 | 5 | Nick Saraev 2, Nate Herk 2, Greg Isenberg 2 | Nick Saraev `DhFPY3lA3Xq`: So logically, the next step was a commercial. / Here the prompt was shoot a commercial for a dental clinic. / Again, That's it. |
| Problem → Solution → Solution | 5 | 5 | Nate Herk 4, Nick Saraev 1 | Nate Herk `AWKnQEPqkmk`: And that means I was stuck chasing people down to manage the process,  / So I just built an agent in Microsoft Copilot Studio that does this fo / As soon as there's a new draft in our shared drive, the agent automati |
| Solution → Solution → CTA | 5 | 5 | Nick Saraev 3, Nate Herk 2 | Nick Saraev `DhAncJEg_RI`: You can use it to analyze competition, check out new markets, or even  / And right now it works with both Claude and Claude code. / So if you want to try it, just comment deck below and I'll send it to  |
| Solution → Proof → Proof | 5 | 5 | Nate Herk 3, Nick Saraev 1, Greg Isenberg 1 | Nick Saraev `DhGAIhSh5Pq`: Just give it a task and it'll watch your screens, open your apps, and  / So now you can say, get me an Uber home and text my mom when I'm there / And it'll book a ride and send her your message. |
| Hook → Proof → Proof | 4 | 4 | Nate Herk 2, Greg Isenberg 1, Nick Saraev 1 | Greg Isenberg `0uwWzdWdaWg`: the reality is if you're watching this and you're feeling behind you'r / we saw this all the time with gbt3 like when gbt3 first came out peopl / and pretty much all those all those use cases are now dead you know |
| Proof → Proof → Claim | 4 | 4 | Nate Herk 3, Greg Isenberg 1 | Greg Isenberg `0uwWzdWdaWg`: we saw this all the time with gbt3 like when gbt3 first came out peopl / and pretty much all those all those use cases are now dead you know / and we're ju i think we're just starting to get with the like just the |
| Hook → Setup → Setup | 4 | 4 | Greg Isenberg 2, Harry Long 1, Nate Herk 1 | Harry Long `BmHPUJnQmi0`: As this is day 18, let's have a look at what we have in the 18th box. / Tip number 18 of the month is how to end your LinkedIn post. / We often talk about how important it is to start your LinkedIn post we |
| Problem → Problem → Contrast | 4 | 4 | Greg Isenberg 3, Nate Herk 1 | Nate Herk `CXk6RzbaDJE`: And as the team grew, so did the amount of chaos. / Everything felt like it was held together with digital duct tape, pray / But now, everything is in one workspace. |
| Hook → Solution → Solution | 4 | 4 | Nick Saraev 2, Greg Isenberg 1, Nate Herk 1 | Nick Saraev `DhAncJEg_RI`: A former McKinsey consultant just built a Claude tool that does entire / It's called Hire Your MCK, and he put the full source code on GitHub t / Just give Claude a business problem, and it'll research the market usi |
| Teach → Claim → Teach | 3 | 3 | Greg Isenberg 2, Harry Long 1 | Greg Isenberg `0uwWzdWdaWg`: find the things that inspire you that make you feel creative and you'r / because what you're starting to do is is trace the map of capabilities / and then you can take the step of like okay now where do i apply it |
| Hook → Problem → Problem | 3 | 3 | Nate Herk 2, Greg Isenberg 1 | Nate Herk `AWKnQEPqkmk`: It takes action by itself to own entire processes in my business. / The first thing that I gave it was my biggest headache as we've grown, / There's different teams, different partners, and then legal and compli |
| Setup → Setup → Problem | 3 | 3 | Harry Long 1, Greg Isenberg 1, Nate Herk 1 | Harry Long `BmHPUJnQmi0`: We often talk about how important it is to start your LinkedIn post we / but how can you end your LinkedIn post for maximum effect? / Now often people I see fade out their LinkedIn posts, ending with some |
| Problem → Contrast → Solution | 3 | 3 | Greg Isenberg 2, Nate Herk 1 | Nate Herk `CXk6RzbaDJE`: Everything felt like it was held together with digital duct tape, pray / But now, everything is in one workspace. / Both the team and all of our agents. |
| Proof → Payoff → Claim | 3 | 3 | Nick Saraev 1, Nate Herk 1, Greg Isenberg 1 | Nick Saraev `DhFPY3lA3Xq`: The crew, the camera, the lights. / Nobody filmed any of this, which is insane. / This thing plays chess. |
| Claim → Solution → Solution | 3 | 3 | Nick Saraev 1, Greg Isenberg 1, Nate Herk 1 | Nick Saraev `DhFPY3lA3Xq`: And the simpler the prompt, ultimately the better it gets. / So you don't need to write a paragraph anymore to get what you want. / You can try Muse Video 2 in Higgs Field right now and all new users ge |
| Teach → Teach → Solution | 3 | 3 | Greg Isenberg 3 | Greg Isenberg `DirGcMXm4zw`: But for it to do that proactively, you need to constantly feed it cont / It could be by sending voice memos or even adding Lindy AI to your mee / This way, if it hears you say, I didn't know about that, it'll literal |
| Setup → Teach → Teach | 3 | 3 | Greg Isenberg 2, Harry Long 1 | Greg Isenberg `MOhOTv1oG6o`: Now on to finding customers. / The first is what I'd call a missed call audit. / Choose a type of business, call 50 of them at half past six in the eve |
| Proof → Teach → Teach | 3 | 3 | Greg Isenberg 2, Nate Herk 1 | Greg Isenberg `XJZS1CBMNjE`: what's the best way for me to make the gameplay engaging / if you're building a sas you don't go hey build an engaging onboarding / you go what's the best way to build an onboarding that will keep the u |
| Setup → Setup → Proof | 3 | 3 | Greg Isenberg 2, Nate Herk 1 | Greg Isenberg `bjdJ51vWMR0`: but it's where a company pays a person to phone each location pretendi / and then they fill in the scorecard / did anyone pick up how long did it take did they offer an appointment |
| Hook → Teach → Teach | 3 | 3 | Greg Isenberg 2, Nate Herk 1 | Greg Isenberg `cUG0TGwE9-4`: Here's a six-step process to avoid that. / First, build the ugly prototype in Google AI Studio with zero prompts  / Only once you get the logic and the functionality right, you start def |

## Move + function sequences (3 lines)

| Pattern | Times | Scripts | Creators | Example |
|---|---|---|---|---|
| Pivot+Solution → Continue+Solution → Continue+Solution | 24 | 17 | Tim Yakubson 7, NetworkChuck 5, Jordan Pulmano 4 | Nick Saraev `DhAYRmuAyt4`: With this, just give it the site and tell it what data you w / Then an AI agent will browse the site and work out how to ta / From that, it builds you a clean API, so you can pull data f |
| Continue+Proof → Continue+Proof → Judge+Aside | 37 | 14 | NetworkChuck 22, Andres Vidoza 11, Jordan Pulmano 2 | Jordan Pulmano `7LLNao54H9Y`: The benefit of buying this, right, as I'm doing this vlogmas / I've been using the Pro LED screen a lot versus my larger mo / It looks awesome. |
| Continue+Solution → Continue+Solution → Pivot+CTA | 15 | 14 | AI LABS 6, Tim Yakubson 3, Nick Saraev 2 | Nick Saraev `DhAncJEg_RI`: You can use it to analyze competition, check out new markets / And right now it works with both Claude and Claude code. / So if you want to try it, just comment deck below and I'll s |
| Answer+Proof → Continue+Proof → Continue+Proof | 23 | 13 | NetworkChuck 10, Tim Yakubson 5, Andres Vidoza 3 | Nate Herk `CXk6RzbaDJE`: At 9am, there are content briefs ready for approval. / At noon, carousels are built and published with two clicks. / At 4pm, the content tracker and stats update automatically. |
| Continue+Proof → Continue+Proof → Escalate+Proof | 13 | 13 | AI LABS 4, NetworkChuck 3, Tim Yakubson 2 | Nate Herk `lJXEzzYaktY`: It promised $105 billion for an open AI data center. / So when Jensen left, NVIDIA's stock dropped to about 4%. / But the companies renting out its chips actually fell up to  |
| Continue+Proof → Continue+Proof → Answer+Proof | 21 | 12 | NetworkChuck 9, Tim Yakubson 5, Andres Vidoza 4 | Nate Herk `XubpWLQbqZg`: As we pull back, that whale swims across all 15 screens, eve / See those colors behind the horse? / Each one's a different frame of the same gallop. |
| Pivot+Proof → Continue+Proof → Continue+Proof | 29 | 11 | Tim Yakubson 15, NetworkChuck 7, Andres Vidoza 4 | Nate Herk `XubpWLQbqZg`: Watch this eye blink. / Astra took a clip from Higsfield and animated over 20,000 li / Now watch the middle TV. |
| Answer+Solution → Continue+Solution → Continue+Solution | 15 | 11 | AI LABS 7, NetworkChuck 3, Jordan Pulmano 2 | Nate Herk `W7jwa7aD0R0`: Tell NA to organize the files for you while you get on with  / And then there's NA Wand. / You can point at whatever is already on your screen. |
| Continue+Solution → Continue+Solution → Escalate+Solution | 12 | 11 | NetworkChuck 6, AI LABS 4, Andres Vidoza 1 | Andres Vidoza `0LqLBHercIo`: It it's factory calibrated. / It hits 2,000 nits and not just in HDR. / Everyday SDR content gets that brightness too apparently. |
| Continue+Proof → Escalate+Proof → Continue+Proof | 12 | 11 | AI LABS 3, NetworkChuck 3, Andres Vidoza 3 | AI LABS `1mdFSbyKEB4`: It also found that turning on reminders took two clicks beca / It even checked the app's own records for the calendar and f / At the end, it gave us a full report of everything it found. |
| Pivot+Teach → Continue+Teach → Continue+Teach | 27 | 10 | NetworkChuck 16, Tim Yakubson 8, AI LABS 2 | Tim Yakubson `10aZXUJWuzU`: So, before you jump into Flokar or before you start experime / What do we want Flokar to do with that input? / And what does success look like? |
| Continue+Proof → Answer+Proof → Continue+Proof | 21 | 10 | NetworkChuck 13, Tim Yakubson 5, Nate Herk 1 | Nate Herk `XubpWLQbqZg`: See those colors behind the horse? / Each one's a different frame of the same gallop. / And the sun inside this watch is a Higsfield clip. |
| Continue+Proof → Judge+Aside → Continue+Aside | 18 | 10 | NetworkChuck 10, Andres Vidoza 5, Tim Yakubson 3 | Tim Yakubson `10aZXUJWuzU`: For example, for me, a big game changer has been connecting  / Voila. / That have been done. |
| Judge+Aside → Continue+Proof → Continue+Proof | 16 | 10 | NetworkChuck 8, Andres Vidoza 6, Jordan Pulmano 1 | NetworkChuck `9_FzA-J9S2E`: Which is just so sick. / And while I'm jumping around, I'll launch a few more agents  / See, there they go. |
| Answer+Teach → Continue+Teach → Continue+Teach | 14 | 10 | NetworkChuck 7, Greg Isenberg 3, Jordan Pulmano 2 | Greg Isenberg `WMysexc35qg`: You use AI to identify and vet these micro-influencers based / And then you create basically an agent that automates outrea / You can manage content approval workflows and posting schedu |
| Pivot+Setup → Continue+Setup → Continue+Setup | 14 | 10 | Jordan Pulmano 5, Andres Vidoza 4, NetworkChuck 4 | Andres Vidoza `0LqLBHercIo`: Everything else, guys, that comes in the box, by the way, is / A 70 W charger for this one, cable, papers, papers sort of a / So now this here is like a full piece of cardboard. |
| Continue+Proof → Judge+Aside → Continue+Proof | 16 | 9 | Andres Vidoza 8, NetworkChuck 7, Jordan Pulmano 1 | Andres Vidoza `0LqLBHercIo`: This thing goes down like that. / Pretty darn cool. / Then I grab it here. |
| Continue+Solution → Continue+Solution → Judge+Aside | 13 | 8 | Andres Vidoza 6, NetworkChuck 5, Jordan Pulmano 2 | Andres Vidoza `0LqLBHercIo`: Keyboard, trackpad, and port layout haven't changed. / Oh, and this new tandem OLED Pro LED XDR has a new dynamic i / It's it's very clean. |
| Continue+Setup → Continue+Setup → Pivot+Setup | 9 | 8 | Jordan Pulmano 4, Greg Isenberg 1, AI LABS 1 | Greg Isenberg `WMysexc35qg`: So this is about streamlining the process of running a micro / In micro-influencer, I'm talking less than 8,000 followers. / So how does it work? |
| Continue+Proof → Continue+Proof → Judge+Claim | 9 | 8 | Andres Vidoza 4, Tim Yakubson 3, AI LABS 2 | AI LABS `1mdFSbyKEB4`: After that, it went into the documents folder through the sy / Next, it tested the lecture recording by blocking the mic fi / And Claude checked the rest really carefully. |
| Pivot+Connect → Continue+Connect → Continue+Connect | 10 | 7 | NetworkChuck 9, Jordan Pulmano 1 | Jordan Pulmano `7LLNao54H9Y`: I hope you all enjoyed this little Q&A video. / I hope you got a little value, a little entertainment out of / But that's going to be it for this one. |
| Judge+Aside → Continue+Solution → Continue+Solution | 9 | 7 | NetworkChuck 5, Andres Vidoza 3, Jordan Pulmano 1 | Andres Vidoza `0LqLBHercIo`: Absolutely insane. / So technically, MacBook Pro connects to this that lives in t / And then all my footage lives right here in my Linux server  |
| Continue+Proof → Pivot+Teach → Continue+Teach | 9 | 7 | Tim Yakubson 4, NetworkChuck 3, AI LABS 1 | Tim Yakubson `10aZXUJWuzU`: So for example, I could tag flow and say, can you pull all t / And by the way, in order for this to work, we need to head o / And then add to Slack. |
| Continue+Connect → Continue+Connect → Pivot+Connect | 8 | 7 | NetworkChuck 7, Jordan Pulmano 1 | NetworkChuck `9_FzA-J9S2E`: Give them a peace. / Give them optimism. / I have adopted the idea, the mentality of relentless optimis |
| Continue+Proof → Continue+Proof → Answer+Payoff | 7 | 7 | Nate Herk 2, Nick Saraev 1, Tim Yakubson 1 | Nick Saraev `DhFPY3lA3Xq`: This prompt was literally streets of Tokyo in the 1970s, tha / And it came back with the film grain, the 70s clothes, and e / None of that was in the prompt, it just knew. |

## Whole-short skeletons (order in which the main functions first appear: Hook, Problem, Solution, Teach, Proof, Contrast, Payoff, CTA)

| Skeleton | Shorts | Which |
|---|---|---|
| Hook → Proof → Problem → Teach → Payoff | 1 | Greg Isenberg 0uwWzdWdaWg |
| Hook → Problem → Teach → Solution → Contrast | 1 | Greg Isenberg 5G9PAIUs5Pk |
| Hook → Problem → Solution → Contrast → Payoff → CTA | 1 | Nate Herk AWKnQEPqkmk |
| Hook → Proof → Solution → CTA | 1 | Nate Herk A_bVS6B_Ll8 |
| Hook → Problem → Teach → Contrast → Proof → Payoff → CTA | 1 | Harry Long BmHPUJnQmi0 |
| Hook → Problem → Contrast → Solution → Proof → Payoff → CTA | 1 | Nate Herk CXk6RzbaDJE |
| Hook → Solution → Problem → Proof → CTA | 1 | Nick Saraev DhAYRmuAyt4 |
| Hook → Solution → CTA | 1 | Nick Saraev DhAncJEg_RI |
| Hook → Proof → Payoff → Solution → Contrast → CTA | 1 | Nick Saraev DhFPY3lA3Xq |
| Hook → Solution → Proof → Problem → CTA | 1 | Nick Saraev DhGAIhSh5Pq |
| Hook → Proof → Contrast → Solution → CTA | 1 | Nick Saraev DhIsxr5hCrX |
| Hook → Solution → Teach | 1 | Greg Isenberg DirGcMXm4zw |
| Hook → Proof → Payoff → Problem → CTA | 1 | Nate Herk FwWuO8ZUzV8 |
| Teach → Solution → Proof → Payoff | 1 | Greg Isenberg MOhOTv1oG6o |
| Hook → Solution → Problem → Contrast → Payoff | 1 | Nate Herk W7jwa7aD0R0 |
| Solution → Teach | 1 | Greg Isenberg WMysexc35qg |
| Hook → Proof → Contrast → Payoff → Teach | 1 | Greg Isenberg XJZS1CBMNjE |
| Hook → Solution → Proof → Payoff → CTA | 1 | Nate Herk XubpWLQbqZg |
| Hook → Proof → Problem → Payoff | 1 | Greg Isenberg ZithiWI0IbM |
| Hook → Solution → Problem → Proof → Payoff → Contrast → CTA | 1 | Nate Herk _gnKuGCk850 |
| Hook → Problem → Proof → Contrast → Solution → Teach | 1 | Greg Isenberg bjdJ51vWMR0 |
| Hook → Teach | 1 | Greg Isenberg cUG0TGwE9-4 |
| Hook → Teach → Solution | 1 | Greg Isenberg cf6WEZUVbEI |
| Hook → Proof → Contrast → Payoff | 1 | Greg Isenberg ei66ioxvD6s |
| Hook → Proof → CTA | 1 | Nate Herk hB5sq4QV6NA |
| Hook → Problem → Solution → Proof → CTA | 1 | Nate Herk jkyNtE7BXlc |
| Hook → Contrast → Proof → Problem → Teach → Solution → CTA | 1 | Nate Herk lJXEzzYaktY |
| Hook → Proof → Problem → Payoff → CTA | 1 | Nate Herk oiGL80JVD80 |
| Hook → Problem → Contrast → Proof | 1 | Greg Isenberg rITtk9H4d_w |
| Hook → Proof → Solution → Payoff | 1 | Greg Isenberg sQtye43eyTs |
| Hook → Teach → Proof → Solution → CTA | 1 | Nate Herk sljH_6ptzrI |
| Hook → Contrast → Proof → Problem → Solution → Payoff | 1 | Greg Isenberg v4Ze_BUV9xw |
| Hook → Problem → Solution → Proof → Contrast → Payoff | 1 | Greg Isenberg xOYO3Zk7M98 |
| Hook → Teach → Solution → Proof → Payoff | 1 | Greg Isenberg yJK5GueSHmU |
| Teach → Payoff | 1 | Harry Long zVlFrK1WRL8 |
| Hook → Problem → Solution → Proof → Contrast → CTA | 1 | Nate Herk zmVtWmWrfFY |

How shorts end (last function): CTA 17, Payoff 8, Teach 4, Connect 2, Solution 2, Stakes 1, Aside 1, Proof 1
CTA types in shorts: comment keyword 12, comment 3, link 2, soft CTA 1, share 1

## Words that recur at turns, re-hooks and payoffs

Opening words of lines whose move is a turn (Disagree, Doubt, Reverse, Pivot, Escalate, Answer, Callback) or whose function is Re-hook, Contrast or Payoff. Shown when used 8+ times by 3+ creators.

| Phrase | Times | Creators | Mostly at |
|---|---|---|---|
| "but i" | 50 | 5 (Andres Vidoza, Greg Isenberg, Jordan Pulmano, NetworkChuck, Tim Yakubson) | Reverse 15, Disagree 14, Pivot 8 |
| "but the" | 32 | 6 (AI LABS, Andres Vidoza, Jordan Pulmano, Nate Herk, NetworkChuck, Nick Saraev) | Reverse 15, Disagree 8, Escalate 6 |
| "and by the" | 30 | 3 (AI LABS, NetworkChuck, Tim Yakubson) | Pivot 23, Callback 3, Escalate 2 |
| "but it" | 29 | 6 (AI LABS, Andres Vidoza, Jordan Pulmano, Nate Herk, NetworkChuck, Tim Yakubson) | Reverse 19, Disagree 6, Escalate 2 |
| "but it's" | 29 | 5 (AI LABS, Andres Vidoza, Jordan Pulmano, NetworkChuck, Tim Yakubson) | Reverse 11, Disagree 10, Escalate 3 |
| "and that's" | 23 | 7 (AI LABS, Andres Vidoza, Greg Isenberg, Jordan Pulmano, Nate Herk, NetworkChuck, Tim Yakubson) | Payoff 8, Pivot 5, Callback 4 |
| "and this" | 20 | 4 (Andres Vidoza, Nate Herk, NetworkChuck, Tim Yakubson) | Pivot 6, Escalate 5, Re-hook 3 |
| "but if" | 19 | 6 (AI LABS, Andres Vidoza, Greg Isenberg, Jordan Pulmano, NetworkChuck, Tim Yakubson) | Disagree 7, Reverse 6, Pivot 4 |
| "so if" | 18 | 7 (AI LABS, Andres Vidoza, Jordan Pulmano, Nate Herk, NetworkChuck, Nick Saraev, Tim Yakubson) | Pivot 9, Callback 8, Escalate 1 |
| "and in" | 18 | 3 (AI LABS, NetworkChuck, Tim Yakubson) | Pivot 11, Callback 4, Escalate 3 |
| "but now" | 17 | 6 (AI LABS, Andres Vidoza, Greg Isenberg, Jordan Pulmano, Nate Herk, NetworkChuck) | Reverse 8, Pivot 5, Disagree 2 |
| "now i" | 16 | 4 (Andres Vidoza, Jordan Pulmano, NetworkChuck, Tim Yakubson) | Pivot 10, Answer 1, Escalate 1 |
| "by the way" | 16 | 3 (Andres Vidoza, NetworkChuck, Tim Yakubson) | Pivot 14, Callback 1, Escalate 1 |
| "but before we" | 15 | 3 (AI LABS, Jordan Pulmano, NetworkChuck) | Pivot 15 |
| "i think" | 15 | 3 (Andres Vidoza, Jordan Pulmano, NetworkChuck) | Pivot 4, Escalate 2, Disagree 2 |
| "so for" | 14 | 6 (AI LABS, Andres Vidoza, Jordan Pulmano, Nate Herk, NetworkChuck, Tim Yakubson) | Pivot 7, Answer 2, Re-hook 2 |
| "it's not" | 13 | 5 (Andres Vidoza, Harry Long, Jordan Pulmano, NetworkChuck, Nick Saraev) | Contrast 7, Disagree 3, Answer 1 |
| "but this" | 13 | 4 (Andres Vidoza, Greg Isenberg, Jordan Pulmano, NetworkChuck) | Escalate 4, Answer 3, Reverse 3 |
| "but you" | 13 | 3 (AI LABS, Andres Vidoza, NetworkChuck) | Reverse 6, Pivot 2, Disagree 2 |
| "and now" | 12 | 5 (AI LABS, Greg Isenberg, Jordan Pulmano, NetworkChuck, Tim Yakubson) | Pivot 5, Callback 4, Escalate 1 |
| "and if" | 12 | 5 (AI LABS, Andres Vidoza, Nate Herk, NetworkChuck, Tim Yakubson) | Pivot 6, Escalate 3, Callback 2 |
| "but i'm" | 12 | 4 (Andres Vidoza, Jordan Pulmano, NetworkChuck, Tim Yakubson) | Disagree 5, Reverse 2, Pivot 2 |
| "i'm going to" | 12 | 3 (Jordan Pulmano, NetworkChuck, Tim Yakubson) | Pivot 7, Answer 3, Re-hook 1 |
| "and that" | 11 | 5 (AI LABS, Andres Vidoza, Nate Herk, NetworkChuck, Tim Yakubson) | Answer 5, Escalate 3, Pivot 2 |
| "so if you" | 11 | 6 (Andres Vidoza, Jordan Pulmano, Nate Herk, NetworkChuck, Nick Saraev, Tim Yakubson) | Pivot 9, Callback 2 |
| "let me" | 11 | 5 (Andres Vidoza, Harry Long, Jordan Pulmano, NetworkChuck, Tim Yakubson) | Pivot 7, Re-hook 4 |
| "but for" | 11 | 5 (AI LABS, Andres Vidoza, Greg Isenberg, NetworkChuck, Tim Yakubson) | Disagree 4, Pivot 3, Callback 2 |
| "so now" | 11 | 5 (AI LABS, Andres Vidoza, Jordan Pulmano, Nate Herk, NetworkChuck) | Payoff 3, Pivot 3, Escalate 2 |
| "but in" | 11 | 5 (AI LABS, Jordan Pulmano, Nate Herk, NetworkChuck, Tim Yakubson) | Pivot 4, Reverse 3, Disagree 3 |
| "now let's" | 11 | 3 (Jordan Pulmano, NetworkChuck, Tim Yakubson) | Pivot 11 |
| "but if you" | 10 | 6 (AI LABS, Andres Vidoza, Greg Isenberg, Jordan Pulmano, NetworkChuck, Tim Yakubson) | Reverse 4, Disagree 3, Pivot 3 |
| "i don't" | 10 | 3 (Andres Vidoza, Jordan Pulmano, NetworkChuck) | Pivot 3, Doubt 3, Reverse 2 |
| "and this is" | 9 | 3 (Andres Vidoza, Nate Herk, NetworkChuck) | Escalate 3, Re-hook 2, Pivot 1 |
| "it's a" | 9 | 3 (Jordan Pulmano, NetworkChuck, Nick Saraev) | Escalate 2, Contrast 2, Disagree 2 |
| "and you" | 9 | 4 (Andres Vidoza, Greg Isenberg, NetworkChuck, Tim Yakubson) | Pivot 3, Callback 2, Escalate 2 |
| "and it's" | 9 | 3 (Andres Vidoza, Greg Isenberg, NetworkChuck) | Pivot 3, Escalate 2, Disagree 1 |
| "but then" | 9 | 6 (AI LABS, Andres Vidoza, Jordan Pulmano, Nate Herk, NetworkChuck, Tim Yakubson) | Reverse 4, Pivot 2, Escalate 1 |
| "now this" | 9 | 3 (Andres Vidoza, Jordan Pulmano, NetworkChuck) | Pivot 6, Callback 1, Re-hook 1 |
| "i mean" | 9 | 3 (Andres Vidoza, NetworkChuck, Tim Yakubson) | Answer 3, Callback 2, Disagree 2 |
| "so that's" | 9 | 3 (Jordan Pulmano, NetworkChuck, Tim Yakubson) | Callback 6, Answer 1, Pivot 1 |

## Retention devices

All lines: direct you 1549, named person or brand 1416, rule of three or repetition 596, specific number 582, short punch line after a long one 341, tease of what's coming 244, list counter 212, superlative 172, open loop 150, participation 141, signature phrase or ritual 136, unanswered question 89, delayed reveal 84, pattern break 72, topper 37, series marker 28, cliffhanger before cut 2

| Creator | Top devices |
|---|---|
| AI LABS | direct you 240, named person or brand 232, specific number 90, list counter 67, short punch line after a long one 39, rule of three or repetition 36 |
| Andres Vidoza | named person or brand 265, direct you 183, specific number 139, rule of three or repetition 86, short punch line after a long one 59, open loop 29 |
| Greg Isenberg | direct you 53, named person or brand 38, rule of three or repetition 35, specific number 23, list counter 15, superlative 6 |
| Harry Long | direct you 9, series marker 5, rule of three or repetition 4, specific number 4, signature phrase or ritual 3, list counter 2 |
| Jordan Pulmano | direct you 142, named person or brand 74, specific number 60, rule of three or repetition 54, short punch line after a long one 29, superlative 21 |
| Nate Herk | named person or brand 56, direct you 42, specific number 36, rule of three or repetition 23, superlative 5, short punch line after a long one 5 |
| NetworkChuck | direct you 597, named person or brand 429, rule of three or repetition 246, short punch line after a long one 156, participation 125, signature phrase or ritual 119 |
| Nick Saraev | direct you 21, named person or brand 17, rule of three or repetition 8, specific number 6, short punch line after a long one 5, open loop 2 |
| Tim Yakubson | named person or brand 304, direct you 262, specific number 129, rule of three or repetition 104, list counter 69, tease of what's coming 49 |


===== FILE: Work/content-creation/emotion-analysis/personal-brand/README.md (branch content/emotion-analysis-2026-12-20, commit 588e573) =====

# Personal-brand set: line-by-line emotion and rhetoric analysis (Dec 20)

## FIXED (only Rahul changes this)
- Every short AND every long script is analyzed line by line. No sampling. (Rahul, Dec 20)
- For each line: what the line does compared with the line before (continuing, judging, agreeing, disagreeing, disbelief, etc.), what the creator is saying and feeling, and what the viewer might feel hearing it. (Rahul, Dec 20)
- Per script: count how many different emotions, statements, contradictions and agreements it has. (Rahul, Dec 20)
- Also produce: a list of every short-form hook, and the patterns that keep viewers watching to the end, naming the words and sentences doing the job. (Rahul, Dec 20)
- Tags and sub-tags are locked by Rahul before any analysis runs. (Rahul, Dec 20)
- Agents and subagents doing this work run on Opus 5.5. (Rahul, Dec 20)

## What this set is
11 YouTube videos on personal branding from 8 creators (Work/content-creation/brand-library/ on main), kept separate from the 63 creator reference scripts. None of the 11 had been tagged before (checked by video id).

## Coverage
- 11 of 11 videos tagged, 12,093 lines (11,803 input lines; taggers split some run-on captions into a/b parts).
- Lines were built from the raw caption files (brand-library/raw/*.json3) so each line has its own timestamp. `[>>]` marks a speaker change in the captions; in the two interviews (Chris Do on The Nathan Barry Show, Matt Gray) the note column names the speaker.
- Every tagged file was checked by script against its input lines: every line present, text unchanged. 46 lines use `other` (see other-notes.md).
- Tag list: the locked v1 (../tag-system-v1.md), unchanged.
- Models: chunks 1 to 20 (Alex Hormozi, Diandra Escobar profile video, Caleb Ralston parts 1 to 17) ran on Opus 5.5 at normal effort. Chunks 21 to 51 ran on Opus 5.5 at medium effort, after Rahul asked for Sonnet 5.5 at medium effort; Sonnet was not offered for subagents in this session.
- Agree counts in the two interviews are inflated by listener backchannels ("Yeah", "Mhm"), which have no tag of their own.

## Files
- `scripts/long-form/`: one file per video (counts, opening, emotion curve, full line table).
- `openings.md`, `retention-patterns.md`, `personal-brand-vs-creator-long.md`, `other-notes.md`.
- `raw/`: tagged TSV chunks as written by the taggers. `lines/`: the input lines.

## All videos
| Creator | Video | Lines | Agree | Contradictions | Statements | Stances | Feelings | Emotion shifts |
|---|---|---|---|---|---|---|---|---|
| Albert Olgaard | [How to Build a Personal Brand with AI (Full Course)](scripts/long-form/albert-olgaard-rEE6zz0BfI8.md) | 3144 | 46 | 192 | 1362 | 16 | 15 | 1863 |
| Alex Hormozi | [How I Would Build a Personal Brand in 2027](scripts/long-form/alex-hormozi-5rOIS7GHD5Y.md) | 239 | 8 | 23 | 121 | 12 | 12 | 187 |
| Caleb Ralston | [How to Build a Personal Brand (Full Course)](scripts/long-form/caleb-ralston-Ch4Sl0POBhU.md) | 4749 | 136 | 489 | 1923 | 16 | 14 | 3341 |
| Chris Do (The Nathan Barry Show) | [How to Build an Unforgettable Personal Brand](scripts/long-form/chris-do-the-nathan-barry-show-uAsAs8MoW9U.md) | 1237 | 193 | 139 | 452 | 16 | 15 | 967 |
| Dan Koe | [How To Build A Better Personal Brand Than 99% Of People](scripts/long-form/dan-koe-HA6XxtGNOm0.md) | 318 | 4 | 40 | 106 | 14 | 14 | 224 |
| Diandra Escobar | [Optimize your LinkedIn profile](scripts/long-form/diandra-escobar-Bkx6G_4zX6M.md) | 372 | 3 | 37 | 137 | 9 | 12 | 266 |
| Diandra Escobar | [131 viral LinkedIn hooks](scripts/long-form/diandra-escobar-Zc4E_K48v48.md) | 278 | 4 | 25 | 98 | 11 | 13 | 220 |
| Diandra Escobar | [Growing on LinkedIn fast in 2026](scripts/long-form/diandra-escobar-_ZFncQNrOhw.md) | 294 | 3 | 27 | 102 | 14 | 14 | 229 |
| Diandra Escobar | [Growing on LinkedIn really is this simple](scripts/long-form/diandra-escobar-vXNrzWe5cNI.md) | 306 | 0 | 39 | 153 | 12 | 13 | 247 |
| Joanna Wiebe | [The Psychology of Building a Personal Brand People Beg To Buy From](scripts/long-form/joanna-wiebe-G4jMW7zapoQ.md) | 180 | 1 | 23 | 87 | 9 | 13 | 143 |
| Matt Gray | [If You Only Watch One Personal Brand Video Before 2027](scripts/long-form/matt-gray-j_WEwjmzCIU.md) | 976 | 183 | 92 | 385 | 14 | 13 | 729 |


===== FILE: Work/content-creation/emotion-analysis/personal-brand/openings.md (branch content/emotion-analysis-2026-12-20, commit 588e573) =====

# Personal-brand set: openings (lines tagged Hook in the first 60 seconds)

## FIXED (only Rahul changes this)
- Every short AND every long script is analyzed line by line. No sampling. (Rahul, Dec 20)
- For each line: what the line does compared with the line before (continuing, judging, agreeing, disagreeing, disbelief, etc.), what the creator is saying and feeling, and what the viewer might feel hearing it. (Rahul, Dec 20)
- Per script: count how many different emotions, statements, contradictions and agreements it has. (Rahul, Dec 20)
- Also produce: a list of every short-form hook, and the patterns that keep viewers watching to the end, naming the words and sentences doing the job. (Rahul, Dec 20)
- Tags and sub-tags are locked by Rahul before any analysis runs. (Rahul, Dec 20)
- Agents and subagents doing this work run on Opus 5.5. (Rahul, Dec 20)

## Alex Hormozi: How I Would Build a Personal Brand in 2027 (`5rOIS7GHD5Y`)

- "In a world of AI, building a personal brand is one of the most valuable things that you can do." [bold claim; devices: direct you, superlative; viewer likely curious]
- "So in this video, I want to show you three stages that I went through in building a personal brand and how you can do the same." [number promise; devices: specific number, direct you; viewer likely hopeful]

## Diandra Escobar: Optimize your LinkedIn profile (`Bkx6G_4zX6M`)

- "Can you change two things on your LinkedIn profile?" [question; devices: direct you, specific number; viewer likely curious]
- "Never touch your content and more than triple your reach." [bold claim; devices: specific number, direct you; viewer likely surprised]
- "Well, a consultant with 20,000 followers that followed my advice did." [result first; devices: specific number; viewer likely impressed]
- "And these are just two fields out of an entire profile." [curiosity gap; devices: open loop; viewer likely curious]
- "And by the end of this video, we are covering every single section." [outcome promise; devices: tease of what's coming, superlative; viewer likely curious]
- "Photo, banner, headline, about, featured, your custom button, a move inside your services section almost nobody makes, a trick for your work history experience basically no one uses, and stuff you're not getting from another LinkedIn video." [curiosity gap; devices: tease of what's coming, open loop; viewer likely curious]
- "Five fields the algorithm reads before it shows your post to anyone." [number promise; devices: specific number, tease of what's coming; viewer likely curious]

## Caleb Ralston: How to Build a Personal Brand (Full Course) (`Ch4Sl0POBhU`)

- "Right now, you're on one of two paths." [curiosity gap; devices: direct you, open loop; viewer likely curious]
- "If you're on path number one right now, this course is going to get you onto path number two and save you years and hundreds of thousands of dollars worth of mistakes." [outcome promise; devices: direct you; viewer likely hopeful]
- "And if you have identified that you're on path number two, odds are you've probably hit a ceiling that you have not been able to break through." [call-out; devices: direct you; viewer likely called out]
- "This course is going to help you smash through that ceiling and actually hit the scale that you've been wanting." [outcome promise; devices: direct you; viewer likely hopeful]

## Joanna Wiebe: The Psychology of Building a Personal Brand People Beg To Buy From (`G4jMW7zapoQ`)

- "If you want to build a personal brand that gets millions of followers and makes you real money, you need to master the psychology of creating content." [call-out; devices: direct you; viewer likely called out]
- "So, these are the six principles that'll help you build a personal brand so strong and stand out in any industry." [number promise; devices: specific number, direct you; viewer likely curious]

## Dan Koe: How To Build A Better Personal Brand Than 99% Of People (`HA6XxtGNOm0`)

- "I never thought that I was going to have a personal brand." [story drop-in; devices: none; viewer likely curious]
- "But that wasn't the end." [curiosity gap; devices: open loop; viewer likely curious]

## Diandra Escobar: 131 viral LinkedIn hooks (`Zc4E_K48v48`)

- "I've been writing LinkedIn hooks for 3 years for my own post, for clients, for founders paying us thousands a month to get this right." [bold claim; devices: specific number; viewer likely curious]
- "And after studying 131 hooks from 21 creators who are actually growing on this platform today, right now, not in 2022, I realized there are only five formats that consistently earn the see more click today." [number promise; devices: specific number, superlative; viewer likely curious]
- "I'm going to show you the five formats, why they work, and then I'll demo the skill live so you can see exactly what it gives you and how to use it." [outcome promise; devices: tease of what's coming, rule of three or repetition; viewer likely curious]

## Diandra Escobar: Growing on LinkedIn fast in 2026 (`_ZFncQNrOhw`)

- "Give me 20 minutes, and I'll show you how to dominate LinkedIn in 2026." [outcome promise; devices: specific number, direct you; viewer likely curious]
- "And I'm going to do it differently than every other LinkedIn video you've probably seen." [contrarian; devices: direct you; viewer likely curious]
- "No list of steps." [pattern interrupt; devices: short punch line after a long one; viewer likely surprised]
- "Instead, I'm going to show you the exact journey your next client would take from never hearing your name to actually sending you a DM." [outcome promise; devices: direct you, open loop; viewer likely curious]
- "Every touch point in order, because once you see LinkedIn from their side, the whole platform stops being confusing." [outcome promise; devices: direct you; viewer likely hopeful]
- "But before we actually go and follow that stranger, you need to understand why they wouldn't care about you yet." [curiosity gap; devices: open loop, direct you; viewer likely curious]
- "Because one thought I really want to insert inside your brain is no one cares about you." [bold claim; devices: direct you; viewer likely surprised]

## Matt Gray: If You Only Watch One Personal Brand Video Before 2027 (`j_WEwjmzCIU`)

- "I feel like there's a lot of creators that don't really make money." [cold open; devices: open loop; viewer likely curious]
- "[>>] I think the first thing is to not view yourself like a creator." [cold open; devices: none; viewer likely curious]
- "In Hong Kong, I caught up with my great friend Daniel Daylen." [story drop-in; devices: named person or brand; viewer likely curious]

## Albert Olgaard: How to Build a Personal Brand with AI (Full Course) (`rEE6zz0BfI8`)

- "I saw Kylie Jenner become a billionaire when she was 20." [story drop-in; devices: named person or brand, specific number; viewer likely curious]
- "[>>] We don't even live in social media anymore." [contrarian; devices: pattern break; viewer likely surprised]
- "I started a Tik Tok account." [story drop-in; devices: none; viewer likely curious]
- "There's one thing that's proven to not be replaced by AI on social media." [curiosity gap; devices: open loop; viewer likely curious]

## Chris Do (The Nathan Barry Show): How to Build an Unforgettable Personal Brand (`uAsAs8MoW9U`)

- "Personal brand is about who you are, understanding your voice in this world, your values, and being able to communicate that." [cold open; devices: none; viewer likely curious]
- "It's devoid of you trying to make money." [contrarian; devices: short punch line after a long one; viewer likely surprised]
- "[>>] If you want to develop your personal brand, you need to know what your keyword is, what you want to be associated with." [call-out; devices: direct you; viewer likely called out]
- "The vast majority of people who speak about personal brand, the 99.9% of them, I'd argue they're not working on their personal brand at all." [contrarian; devices: superlative, specific number; viewer likely surprised]
- "[>>] What are they working on?" [curiosity gap; devices: unanswered question; viewer likely curious]
- "[>>] Do you feel like you know who you are, your identity?" [question; devices: direct you; viewer likely curious]
- "[>>] Can we get real vulnerable?" [curiosity gap; devices: none; viewer likely curious]
- "[>>] Halfway through this episode, he actually turns the interview around and he starts coaching me." [curiosity gap; devices: tease of what's coming; viewer likely curious]
- "[>>] I'm asking the questions now." [story drop-in; devices: short punch line after a long one; viewer likely amused]
- "[>>] I want to write in your notebook and I want to map some of this in case something comes out." [story drop-in; devices: tease of what's coming; viewer likely curious]
- "[>>] This was one of the most special episodes I've ever recorded on this show, and it's because of how Chris shows up and the things that he teaches for you to change how you show up as a creator." [outcome promise; devices: superlative, direct you; viewer likely hopeful]

## Diandra Escobar: Growing on LinkedIn really is this simple (`vXNrzWe5cNI`)

- "Every post that went viral for our clients this year was written for people who had never heard of that." [result first; devices: superlative; viewer likely curious]
- "Same move every time, and it's so simple." [curiosity gap; devices: open loop; viewer likely curious]
- "It's kind of annoying, and six words are responsible for it." [number promise; devices: specific number, open loop; viewer likely curious]

Hook types across all opening lines: curiosity gap 10, outcome promise 8, story drop-in 6, number promise 5, bold claim 4, contrarian 4, call-out 3, cold open 3, question 2, result first 2, pattern interrupt 1


===== FILE: Work/content-creation/emotion-analysis/personal-brand/retention-patterns.md (branch content/emotion-analysis-2026-12-20, commit 588e573) =====

# Personal-brand set: retention patterns

## FIXED (only Rahul changes this)
- Every short AND every long script is analyzed line by line. No sampling. (Rahul, Dec 20)
- For each line: what the line does compared with the line before (continuing, judging, agreeing, disagreeing, disbelief, etc.), what the creator is saying and feeling, and what the viewer might feel hearing it. (Rahul, Dec 20)
- Per script: count how many different emotions, statements, contradictions and agreements it has. (Rahul, Dec 20)
- Also produce: a list of every short-form hook, and the patterns that keep viewers watching to the end, naming the words and sentences doing the job. (Rahul, Dec 20)
- Tags and sub-tags are locked by Rahul before any analysis runs. (Rahul, Dec 20)
- Agents and subagents doing this work run on Opus 5.5. (Rahul, Dec 20)

12093 tagged lines in 11 videos from 8 creators.

## Function runs (3 and 4 lines, in 4+ videos)

| Pattern | Times | Videos | Creators | Example |
|---|---|---|---|---|
| Teach → Proof → Proof | 132 | 11 | Caleb Ralston 54, Albert Olgaard 47, Diandra Escobar 21, Dan Koe 3 | Alex Hormozi `5rOIS7GHD5Y`: And there's two ways to win uh in terms of doing this, which / So, if I make content that's let's let's say I'm in the in t / If I go on a hundred dates and then I make a video about tho |
| Claim → Proof → Proof | 94 | 11 | Caleb Ralston 39, Albert Olgaard 20, Diandra Escobar 18, Joanna Wiebe 4 | Alex Hormozi `5rOIS7GHD5Y`: And if you buy a product, it doesn't matter how good the mar / My favorite example of this is like if you go to a movie, yo / You might think, "Oh, that trailer was interesting." And the |
| Proof → Proof → Claim | 85 | 11 | Caleb Ralston 33, Albert Olgaard 22, Diandra Escobar 12, Chris Do (The Nathan Barry Show) 6 | Alex Hormozi `5rOIS7GHD5Y`: So, if I make content that's let's let's say I'm in the in t / If I go on a hundred dates and then I make a video about tho / And so, if you think about what humans want out of content i |
| Setup → Proof → Proof | 75 | 11 | Caleb Ralston 33, Albert Olgaard 13, Diandra Escobar 10, Chris Do (The Nathan Barry Show) 8 | Alex Hormozi `5rOIS7GHD5Y`: Now, if I say black tank, black turtleneck and jeans and New / Steve Jobs, right? / If I say red S on your chest, I can just give you that and y |
| Proof → Claim → Claim | 75 | 11 | Caleb Ralston 33, Albert Olgaard 18, Diandra Escobar 8, Chris Do (The Nathan Barry Show) 6 | Alex Hormozi `5rOIS7GHD5Y`: Like they're they're like Coca-Cola. / They're general popular. / They're technically bigger than Coca-Cola, |
| Claim → Claim → Teach | 72 | 11 | Caleb Ralston 43, Albert Olgaard 12, Diandra Escobar 9, Matt Gray 3 | Alex Hormozi `5rOIS7GHD5Y`: And what I think is really interesting, I'd say for me as a  / That's the thing. / It's like you have to kind of like set the date, make the sh |
| Claim → Claim → Proof | 69 | 11 | Caleb Ralston 26, Albert Olgaard 13, Chris Do (The Nathan Barry Show) 10, Diandra Escobar 7 | Alex Hormozi `5rOIS7GHD5Y`: The thing that we all feel like we don't have enough of is t / And so people will buy with their attention for things that  / Like why did, um, CliffNotes, uh, boom back in the day which |
| Teach → Claim → Claim | 66 | 11 | Caleb Ralston 37, Albert Olgaard 11, Diandra Escobar 9, Alex Hormozi 2 | Alex Hormozi `5rOIS7GHD5Y`: And so you have to have these belt moments. / And what I think is really interesting, I'd say for me as a  / That's the thing. |
| Proof → Proof → Proof → Claim | 52 | 11 | Albert Olgaard 17, Caleb Ralston 16, Diandra Escobar 6, Chris Do (The Nathan Barry Show) 6 | Alex Hormozi `5rOIS7GHD5Y`: And so just think of them these pairings over and I have pai / So much so that there are Halloween costumes of flannels and / Because I've made the association so strong that people are  / But like fundamentally, like there's nothing really inherent |
| Contrast → Proof → Proof | 37 | 11 | Caleb Ralston 18, Diandra Escobar 7, Chris Do (The Nathan Barry Show) 6, Dan Koe 2 | Alex Hormozi `5rOIS7GHD5Y`: but it's just associating you with something else. / So if you appear on a podcast with someone, you have a minor / If that podcast person becomes your co-host, it's a stronger |
| Claim → Teach → Teach | 102 | 10 | Caleb Ralston 63, Diandra Escobar 19, Albert Olgaard 12, Joanna Wiebe 3 | Alex Hormozi `5rOIS7GHD5Y`: Because no one cares about your opinion until they know it's / And so you have to back up your talk with your walk. / And so think do demonstration. |
| Proof → Proof → Payoff | 98 | 10 | Caleb Ralston 46, Albert Olgaard 25, Diandra Escobar 9, Matt Gray 6 | Alex Hormozi `5rOIS7GHD5Y`: My favorite example of this is like if you go to a movie, yo / You might think, "Oh, that trailer was interesting." And the / Uh you will just care what you think. |
| Teach → Teach → Claim | 82 | 10 | Caleb Ralston 47, Albert Olgaard 14, Diandra Escobar 12, Joanna Wiebe 4 | Alex Hormozi `5rOIS7GHD5Y`: Number one, do epic in terms of volume or a quality outcome. / So big accomplishment or lots of work that you can show your / And that becomes your initial concept. |
| Setup → Proof → Proof → Proof | 48 | 10 | Caleb Ralston 18, Albert Olgaard 10, Chris Do (The Nathan Barry Show) 7, Diandra Escobar 5 | Alex Hormozi `5rOIS7GHD5Y`: And so, let me give you a couple examples of this. / Apple, you know, and Steve Jobs famously did these big big h / Like those were these huge events, these brand moments of th / Uh Elon is famous for doing these these big uh you know Tesl |
| Setup → Claim → Claim | 47 | 10 | Caleb Ralston 18, Albert Olgaard 11, Chris Do (The Nathan Barry Show) 6, Diandra Escobar 5 | Alex Hormozi `5rOIS7GHD5Y`: Right now, let me give you one more example of of a bad way  / And to be clear, some all these brands I'm talking about hav / And it's only apparent that made a mistake because of how st |
| Claim → Teach → Teach → Teach | 44 | 10 | Caleb Ralston 25, Diandra Escobar 7, Albert Olgaard 7, Joanna Wiebe 2 | Alex Hormozi `5rOIS7GHD5Y`: Because no one cares about your opinion until they know it's / And so you have to back up your talk with your walk. / And so think do demonstration. / And there's two ways to win uh in terms of doing this, which |
| Proof → Proof → Teach | 77 | 9 | Albert Olgaard 28, Caleb Ralston 27, Diandra Escobar 15, Joanna Wiebe 3 | Diandra Escobar `Bkx6G_4zX6M`: A client paying us $20,000 a month found me through it. / That same consultant I mentioned earlier got a prospect thro / So, write for it. |
| Teach → Proof → Proof → Proof | 71 | 9 | Caleb Ralston 31, Albert Olgaard 27, Diandra Escobar 9, Dan Koe 2 | Alex Hormozi `5rOIS7GHD5Y`: You have to fight newer, hungrier challenges to defend the b / Like somebody can't just win the UFC and then say, "I've won / They've got to stay in the title spot and let people take sh / And so a couple like one of my favorite examples obviously l |
| Proof → Proof → Proof → Payoff | 71 | 9 | Caleb Ralston 34, Albert Olgaard 15, Diandra Escobar 6, Matt Gray 6 | Alex Hormozi `5rOIS7GHD5Y`: Uh Elon is famous for doing these these big uh you know Tesl / We do our you know, we did the book launches, we did the lau / This that was kind of my first big brand moment, if you will / And so each of these things are brand moments that are aspir |
| Teach → Claim → Teach | 50 | 9 | Caleb Ralston 26, Albert Olgaard 13, Diandra Escobar 6, Dan Koe 2 | Alex Hormozi `5rOIS7GHD5Y`: So big accomplishment or lots of work that you can show your / And that becomes your initial concept. / Then we continue with this loop by associating with the stuf |
| Proof → Proof → Setup | 49 | 9 | Caleb Ralston 23, Albert Olgaard 13, Diandra Escobar 7, Alex Hormozi 2 | Alex Hormozi `5rOIS7GHD5Y`: Um anyways, um but Apple made an ad purely with the human to / but the idea was that was very wellreceived. / And so if you think about Apple, like they're so big now tha |
| Proof → Payoff → Proof | 29 | 9 | Albert Olgaard 12, Caleb Ralston 8, Diandra Escobar 4, Alex Hormozi 1 | Alex Hormozi `5rOIS7GHD5Y`: This that was kind of my first big brand moment, if you will / And so each of these things are brand moments that are aspir / Um, OpenAI and uh and Claude when they when they go make the |
| Proof → Claim → Proof | 28 | 9 | Caleb Ralston 9, Diandra Escobar 7, Albert Olgaard 6, Chris Do (The Nathan Barry Show) 3 | Alex Hormozi `5rOIS7GHD5Y`: They made a super strong association with UFC. / And so for their demographic, UFC uh was a great pairing for / And so then they saw some recovery and they kind of became a |
| Claim → Claim → Claim → Proof | 23 | 9 | Caleb Ralston 8, Albert Olgaard 7, Diandra Escobar 2, Chris Do (The Nathan Barry Show) 2 | Alex Hormozi `5rOIS7GHD5Y`: They want to bargain for their time. / The thing that we all feel like we don't have enough of is t / And so people will buy with their attention for things that  / Like why did, um, CliffNotes, uh, boom back in the day which |
| Proof → Proof → Payoff → Proof | 23 | 9 | Albert Olgaard 10, Caleb Ralston 5, Diandra Escobar 3, Alex Hormozi 1 | Alex Hormozi `5rOIS7GHD5Y`: We do our you know, we did the book launches, we did the lau / This that was kind of my first big brand moment, if you will / And so each of these things are brand moments that are aspir / Um, OpenAI and uh and Claude when they when they go make the |
| Setup → Problem → Problem | 20 | 9 | Caleb Ralston 7, Diandra Escobar 5, Albert Olgaard 3, Chris Do (The Nathan Barry Show) 2 | Alex Hormozi `5rOIS7GHD5Y`: They're not trying to be polar on any side of the of the of  / But AI is a very polarizing issue because so many people are / And so by associating themselves because people would tell t |
| Setup → Teach → Proof | 20 | 9 | Albert Olgaard 7, Caleb Ralston 6, Diandra Escobar 3, Alex Hormozi 1 | Alex Hormozi `5rOIS7GHD5Y`: And so what does a big brand do to stay a big brand? / You have to fight newer, hungrier challenges to defend the b / Like somebody can't just win the UFC and then say, "I've won |
| Teach → Teach → Proof | 107 | 8 | Caleb Ralston 48, Albert Olgaard 41, Diandra Escobar 13, Dan Koe 3 | Alex Hormozi `5rOIS7GHD5Y`: And so think do demonstration. / And there's two ways to win uh in terms of doing this, which / So, if I make content that's let's let's say I'm in the in t |
| Proof → Teach → Teach | 76 | 8 | Caleb Ralston 31, Albert Olgaard 31, Diandra Escobar 7, Joanna Wiebe 3 | Alex Hormozi `5rOIS7GHD5Y`: So business owners want to make money, uh, girls want to get / We associate with those things and we associate with the peo / And we do that pairing over and over and over again. |
| Setup → Teach → Teach | 57 | 8 | Caleb Ralston 29, Albert Olgaard 16, Diandra Escobar 9, Alex Hormozi 2 | Alex Hormozi `5rOIS7GHD5Y`: And so one is your brand and the other is the thing that you / And so what you do to do that is you figure out who your ava / Ideally a market that is growing, that is in pain, has a pro |

## Words at the start of turning lines (15+ times, 4+ creators)

| Phrase | Times | Creators |
|---|---|---|
| "and so" | 117 | 4 |
| "but i" | 62 | 6 |
| "but if" | 43 | 7 |
| "but what" | 30 | 5 |
| "but you" | 30 | 6 |
| "i think" | 27 | 5 |
| "and if" | 26 | 5 |
| "and this" | 25 | 7 |
| "but the" | 25 | 4 |
| "but it" | 25 | 5 |
| "so what" | 25 | 4 |
| "but it's" | 21 | 5 |
| "now the" | 21 | 4 |
| "and what" | 18 | 5 |
| "but they" | 18 | 8 |
| "but if you" | 17 | 5 |
| "but then" | 17 | 5 |
| "and if you" | 16 | 5 |
| "and that's" | 16 | 5 |
| "so if" | 15 | 5 |
| "so the" | 15 | 5 |

## Retention devices (% of lines)

direct you 15.2, specific number 8.6, rule of three or repetition 8.6, named person or brand 6.9, short punch line after a long one 4.9, list counter 2.9, superlative 2.6, tease of what's coming 2.3, unanswered question 1.1, open loop 1.1, delayed reveal 0.6, participation 0.4, pattern break 0.4, signature phrase or ritual 0.3, topper 0.3, series marker 0.0, cliffhanger before cut 0.0


===== FILE: Work/content-creation/emotion-analysis/personal-brand/personal-brand-vs-creator-long.md (branch content/emotion-analysis-2026-12-20, commit 588e573) =====

# Personal-brand set against the creator long-form set

## FIXED (only Rahul changes this)
- Every short AND every long script is analyzed line by line. No sampling. (Rahul, Dec 20)
- For each line: what the line does compared with the line before (continuing, judging, agreeing, disagreeing, disbelief, etc.), what the creator is saying and feeling, and what the viewer might feel hearing it. (Rahul, Dec 20)
- Per script: count how many different emotions, statements, contradictions and agreements it has. (Rahul, Dec 20)
- Also produce: a list of every short-form hook, and the patterns that keep viewers watching to the end, naming the words and sentences doing the job. (Rahul, Dec 20)
- Tags and sub-tags are locked by Rahul before any analysis runs. (Rahul, Dec 20)
- Agents and subagents doing this work run on Opus 5.5. (Rahul, Dec 20)

Personal-brand: 11 videos, 12093 lines. Creator long form (first run): 27 videos, 9166 lines. Shares are % of lines.

| Measure | Personal brand | Creator long form |
|---|---|---|
| Lines per video | 1099.4 | 339.5 |
| Mean intensity (1-3) | 1.38 | 1.3 |
| % lines at intensity 3 | 2.5 | 1.7 |
| Emotion shifts per 100 lines | 69.6 | 66.5 |
| Contradictions per 100 lines | 9.3 | 7.9 |
| Agree lines per 100 lines | 4.8 | 1.9 |
| Statements per 100 lines | 40.7 | 30.3 |
| Retention devices per line | 0.56 | 0.59 |

## Function

| Value | Personal brand % | Creator long % | Difference |
|---|---|---|---|
| Proof | 21.7 | 19.9 | +1.8 |
| Teach | 17.0 | 14.8 | +2.2 |
| Claim | 13.9 | 6.9 | +7.0 |
| Aside | 8.3 | 10.4 | -2.1 |
| Setup | 8.1 | 9.9 | -1.8 |
| Solution | 4.3 | 12.4 | -8.1 |
| Problem | 4.6 | 4.8 | -0.2 |
| Payoff | 5.1 | 3.4 | +1.7 |
| Connect | 3.0 | 4.0 | -1.0 |
| Re-hook | 3.2 | 3.7 | -0.5 |
| Contrast | 4.2 | 2.6 | +1.6 |
| Viewer voice | 2.6 | 2.1 | +0.5 |
| Stakes | 2.6 | 0.8 | +1.8 |
| CTA | 0.6 | 2.7 | -2.1 |
| Hook | 0.4 | 1.4 | -1.0 |
| other | 0.4 | 0.0 | +0.4 |

## Move

| Value | Personal brand % | Creator long % | Difference |
|---|---|---|---|
| Continue | 64.3 | 64.7 | -0.4 |
| Pivot | 7.3 | 11.3 | -4.0 |
| Escalate | 5.7 | 3.3 | +2.4 |
| Callback | 4.8 | 4.2 | +0.6 |
| Judge | 4.0 | 5.0 | -1.0 |
| Answer | 3.8 | 4.1 | -0.3 |
| Agree | 4.8 | 1.9 | +2.9 |
| Reverse | 2.8 | 2.4 | +0.4 |
| Disagree | 2.0 | 2.4 | -0.4 |
| Doubt | 0.3 | 0.4 | -0.1 |
| Start | 0.1 | 0.3 | -0.2 |
| other | 0.0 | 0 | +0.0 |

## Creator stance

| Value | Personal brand % | Creator long % | Difference |
|---|---|---|---|
| matter-of-fact | 29.9 | 41.0 | -11.1 |
| calm teacher | 20.6 | 14.8 | +5.8 |
| confident | 23.7 | 11.6 | +12.1 |
| sincere | 7.6 | 8.2 | -0.6 |
| excited | 3.5 | 9.1 | -5.6 |
| amused | 4.7 | 7.5 | -2.8 |
| empathetic | 2.5 | 1.3 | +1.2 |
| curious | 1.6 | 1.8 | -0.2 |
| humble | 1.2 | 1.4 | -0.2 |
| vulnerable | 1.7 | 0.6 | +1.1 |
| awed | 0.7 | 0.9 | -0.2 |
| frustrated | 0.4 | 0.6 | -0.2 |
| sarcastic | 0.6 | 0.3 | +0.3 |
| defiant | 0.5 | 0.3 | +0.2 |
| urgent | 0.5 | 0.2 | +0.3 |
| skeptical | 0.3 | 0.4 | -0.1 |

## Viewer feeling

| Value | Personal brand % | Creator long % | Difference |
|---|---|---|---|
| informed | 54.5 | 55.1 | -0.6 |
| curious | 11.6 | 12.6 | -1.0 |
| amused | 5.2 | 7.0 | -1.8 |
| impressed | 4.2 | 6.5 | -2.3 |
| validated | 5.4 | 3.9 | +1.5 |
| motivated | 3.1 | 2.3 | +0.8 |
| surprised | 3.1 | 1.9 | +1.2 |
| called out | 3.3 | 1.2 | +2.1 |
| hopeful | 2.7 | 1.7 | +1.0 |
| relieved | 1.6 | 2.8 | -1.2 |
| wanting | 1.9 | 2.4 | -0.5 |
| moved | 1.9 | 1.6 | +0.3 |
| anxious or FOMO | 1.3 | 0.6 | +0.7 |
| doubtful | 0.2 | 0.3 | -0.1 |
| confused | 0.1 | 0.1 | +0.0 |
| defensive | 0.0 | 0 | +0.0 |

## Retention device

| Value | Personal brand % | Creator long % | Difference |
|---|---|---|---|
| direct you | 15.2 | 15.5 | -0.3 |
| named person or brand | 6.9 | 14.2 | -7.3 |
| rule of three or repetition | 8.6 | 5.7 | +2.9 |
| specific number | 8.6 | 5.6 | +3.0 |
| short punch line after a long one | 4.9 | 3.5 | +1.4 |
| list counter | 2.9 | 2.1 | +0.8 |
| tease of what's coming | 2.3 | 2.6 | -0.3 |
| superlative | 2.6 | 1.7 | +0.9 |
| open loop | 1.1 | 1.5 | -0.4 |
| unanswered question | 1.1 | 0.9 | +0.2 |
| participation | 0.4 | 1.5 | -1.1 |
| signature phrase or ritual | 0.3 | 1.5 | -1.2 |
| delayed reveal | 0.6 | 0.9 | -0.3 |
| pattern break | 0.4 | 0.8 | -0.4 |
| topper | 0.3 | 0.4 | -0.1 |
| series marker | 0.0 | 0.3 | -0.3 |
| cliffhanger before cut | 0.0 | 0.0 | +0.0 |


===== FILE: Work/content-creation/references/playbook.md (branch content/shorts-library-2026-12-20, commit a92091f) =====

# Short-form playbook

What the four creators share, from 36 videos: Greg Isenberg 16, Nate Herk 13, Nick Saraev 5, Harry Long 2. Details: [Greg](creators/greg-isenberg.md), [Nate](creators/nate-herk.md), [Nick](creators/nick-saraev.md), [Harry](creators/harry-long.md). Harry rests on two videos, so treat his pattern as thin.

## Script

### 1. The first sentence carries the whole promise
No warm-up, except Harry's series greeting.

| Hook move | Example (0 s) |
|---|---|
| Capability: "You can now..." | "You can now run your entire business from one app." (Nate, `CXk6RzbaDJE`) |
| Someone just made it | "This new GitHub repo just killed the need for paid APIs" (Nick, `DhAYRmuAyt4`) |
| I did it | "I built an agent that works without prompting." (Nate, `AWKnQEPqkmk`) |
| Common mistake | "Everyone's using Claude code like it's a magic wand." (Greg, `5G9PAIUs5Pk`) |
| If you are this person | "If you take notes, Claude just became your best thinking partner." (Greg, `yJK5GueSHmU`) |
| Reverse a fear | "feeling behind you're actually probably way ahead" (Greg, `0uwWzdWdaWg`) |

### 2. Plain words, concrete nouns
- "You" is the subject or the target of most lines.
- Jargon is allowed only as a proper name (a tool), followed by what it does.
- Images over abstractions: "digital duct tape" (Nate, 13 s), "like it's a magic wand" (Greg), users as "hamsters" (Greg), "it was the bank" (Nate, 4 s), "It's a director." (Nick, 45 s).

### 3. Numbers do the persuading
- Pairs: 3.5 s against 19 ms (Nick, 9 s); $75 against under $1 (Greg, 47 s).
- Own results: $1,800 in a month (Greg, 9 s); 61 of 100 jobs paid (Nate, 42 s); 650 hours (Nate, 12 s).

### 4. Visible steps and hinges
- Order words: First, Next, Finally; Number one to five.
- Turn words that reopen attention: "Here's what you need to do instead", "But ... isn't even the impressive part", "here's the part that...", "So how does it work?", "Normally... With this...".

### 5. One honest limit makes the claim believable
- "which is not a lot" (Greg, 12 s)
- "nobody has actually confirmed that's what broke Chase" (Nate, 38 s)
- "nobody has shown that publicly yet" (Nate, 45 s)
- "Setting it up takes a bit more than just downloading an app." (Nick, 24 s)
- The laggy page and dead buttons on the first build (Nate, 29 s)
- "if it can't find reliable data, it'll tell you what's missing" (Nick, 18 s)

### 6. The ending is one thing
- Comment a keyword: 13 of 36 (Nick 5, Nate 8).
- Greg mostly ends on the payoff with no ask.
- Others: link or download, a question, "send this to someone", "see you tomorrow".

## Visual

1. **The picture shows the noun being said, at the moment it is said.** Drawing (Greg), interface card (Nate), demo clip (Nick), mock post (Harry). This is the strongest shared habit.
2. **One key word gets the colour.** Highlighter swipe (Greg), italic serif or coloured block (Nate), blue box (Nick), gold banner (Harry).
3. **Two type voices.** A heavy sans or marker for the line, plus a serif or handwritten accent (Greg's serif template, Nate, Nick).
4. **Short captions built word by word**, 1 to 5 words, in a fixed place.
5. **A label that stays or returns**: Greg's question and footer, Nick's title, Harry's day banner.
6. **Flat designed background** (paper, cream, grid) rather than a room, with the face in a box. Exceptions: Nate's close-up room shots, Harry's desk, Greg's talking-head pair.
7. **Constant small change, not necessarily cuts.** Greg's doodle videos have no hard cuts; Nate's `W7jwa7aD0R0` has 35.

## Sound
- Voice first everywhere. Where there is a sound bed it sits well under the voice.
- Nate and Nick mostly master near -14 LUFS. Greg varies. Harry is much quieter (about -25).
- Effects on cuts are not a habit: only a minority of sound rises line up with cuts.
- No track names in any video's metadata.

## Speed and length
| Creator | Words per minute | Length |
|---|---|---|
| Nick | 247 to 296 | 31 to 61 s |
| Nate | 220 to 285 | 33 to 76 s |
| Harry | 213 to 234 | 72 to 88 s |
| Greg | 149 to 221 | 41 to 154 s |

## A script frame for Rahul
Use only for work he has actually done (rule in `.claude/docs/content-creation.md`).

1. **Hook (0 to 3 s):** "I built X that does Y." or "Most people do X. It fails because Y."
2. **Pain (3 to 10 s):** one real moment, with a number.
3. **Build or steps (10 to 35 s):** three moves, each a verb and a reason. Show each on screen.
4. **Proof (35 to 45 s):** real output, one real number.
5. **Limit (one line):** what it does not do yet.
6. **End:** one ask, or the payoff line.

The closest model for go-to-market work is `jkyNtE7BXlc` (outbound campaign): result, what most people do, one real email, reuse.

His own visual version: one background, two fonts, one accent colour, a picture for every noun.

## Do not copy
- Unverified superlatives ("100% indistinguishable", "killed the need").
- Comment-bait with nothing real behind the keyword.
- Sponsor scripts dressed as personal finds.

## Method limits
- Transcripts are Whisper speech recognition, not platform captions, so names are sometimes misheard.
- Visual-change counts miss thin-line drawing changes.
- "Music bed" is inferred from sound separation, not identified.
- View counts were not compared: these show what the creators do, not what performs best.
- Claims inside the videos were not fact-checked.


===== FILE: Work/content-creation/references/long-form/playbook.md (branch content/shorts-library-2026-12-20, commit a92091f) =====

# Long-form playbook: write long, keep them watching

From 27 videos, 5 channels. These are patterns observed in the videos, not tested against retention data (we have no watch-time graphs). Short-form companion: [shorts folder](../shorts/) (its playbook comes from the separate shorts study and was not written yet at this point).

## The one rule
A long video is one question with a chain of smaller ones. Length is fine while something is unanswered.

## Main patterns
1. **Stakes before topic.** A problem, a risk or a person asking: not "today we cover X".
2. **The first 30 to 45 seconds do four jobs:** what is wrong or possible, why you, proof, what you will get.
3. **One spine question,** asked early, answered late.
4. **A small loop every 1 to 3 minutes,** always paid. Forms: "I'll show you why in a second", a held-back favourite, a test still to run, a confessed problem, the viewer's objection.
5. **Demo, then definition.**
6. **Each section ends by creating the next** (broke, so fix; answer, so next question).
7. **Loose words, tight order.** The natural feel is thinking out loud on a fixed set of beats.
8. **Honesty holds people:** "I wasn't interested at first", "it's not for me", "it did worse here".
9. **Cut hard at the start, then let real action run.**
10. **End by answering the opening,** then one ask and the next video.

## Script sheet (write beats, not sentences)
| Block | Time | Write down |
|---|---|---|
| Cold open | 0:00 to 0:15 | the problem in one breath; show it |
| Contract | 0:15 to 0:45 | what you will test, the thing you got wrong or will reveal later |
| Why care | 0:45 to 2:00 | cost of leaving it as is |
| Sections (4 to 6) | 2 to 4 min each | viewer's question, try it, result, what broke |
| Midpoint | about half | the risky test or "my favourite part" |
| Honest turn | about 75% | where it fails, who should not use it |
| Verdict | last 1 to 2 min | answer the opening question in one line |
| Close | 20 seconds | one question to viewers, next video |

## Re-hook lines to adapt (say them your way)
- "I'll show you why in a second."
- "This worked. The next part did not."
- "You're probably thinking: why not just use X?"
- "Before the result, guess what happens."
- "The last one is the reason I made this."

## Sounding unscripted
- Card with 6 to 8 beats. No full script.
- Say the doubt, the surprise and the mistake out loud; keep them in the edit.
- React first, explain second.
- Short sentence after a long one.
- Practice: one uncut take a day, then watch it back (Jordan Pulmano's method).

## Which model when
| Making | Copy |
|---|---|
| Screen-only demo, no face | [AI LABS](creators/ai-labs-faceless.md) |
| You using a tool on a real problem | [Vidoza](creators/andres-vidoza.md) order and honesty |
| Teaching a tool step by step | [NetworkChuck](creators/networkchuck.md) questions and countdowns |
| GTM topic | [Tim](creators/tim-yakubson.md) content, with the above on top |

## First use: a GTM demo (hypothetical outline)
1. Cold open: "I gave my AI 183 jobs to grade. The grades followed the slot, not the job." (From Rahul's own recorded mistake in his video topic notes; check the number before filming.)
2. Contract: "I'll show why, the rule that fixed it, and whether the fix held."
3. Sections: the run, the odd pattern, the cause, the fix, the re-run.
4. Honest turn: what it still gets wrong.
5. Verdict: the one rule a viewer can copy.

## Do not
- Open with credentials.
- Invite viewers to skip to the good part.
- Leave a loading bar silent.
- End on "I guess we'll see".
- Fake surprise or a result.


===== FILE: Work/content-creation/references/copywriting-learnings.md (branch content/shorts-library-2026-12-20, commit a92091f) =====

# Copywriting learnings for the script agent

Updated 2026-12-19. All scores are from AI models judging text blind (two judges per test unless said). No viewer, watch-time or click data. Treat every rule as a default to test, not a fact.

## Long-form (openings, two rounds, five creator topics)

| Rule | Evidence (mean of 100) | Confidence |
|---|---|---|
| Open inside a moment: something visible happening, then the stakes | Base rewrite 83.5 round one, 84.3 round two; first in all 10 judge-topic pairs of round two | Medium. Same text in both rounds, written first and most polished |
| Finished result is the next best first line | 78.9 | Medium |
| Do not open on a list of tests or rules | 63.0, lowest structured opening | Medium |
| Verdict first only costs points; if used, hold back a concrete catch | Verdict with concrete catch 75.6, vague catch 72.4, moment opening 84.3 | Medium that moment beats verdict, low that concrete beats vague (one judge saw no gap) |
| Numbered list or decision frame makes no difference to the opening | 76.1 list, 75.3 decision, written with equal care | Medium. Reverses round one |
| Plain words are not a voice; do not chop sentences | Chopped plain voice 60.3 against 83.5 | Medium for that imitation only |
| Never open on the raw original habits: greeting, subscribe ask, credentials, "in this video" | Originals 47.1, and 54.7 after cleaning captions | Medium |

Untested: whether a decision frame holds viewers better across a whole list video. The one test (82 against 39) used a flat list plan and is not evidence.

## Short-form (8 scripts from 4 creators, one change each)

| Version | Mean | Beats the original (of 16 judge-topic pairs) |
|---|---|---|
| Voice and word choice only | 75.1 | 10 |
| First lines swapped to a moment | 74.1 | 6 |
| Original, cleaned | 73.8 | - |
| First lines swapped to the finished result | 70.2 | 5 |
| Order or structure changed | 67.5 | 2 |
| Creator's strongest pattern inverted | 24.9 | 0 |

| Rule | Evidence | Confidence |
|---|---|---|
| Keep the creator's order: payoff early, steps in sequence. Do not hold the catch to the end | Reordered scripts lost on hold, 15.2 to 12.5 | Medium |
| Spend the edit on voice: person-to-person, specific words, varied sentences | Voice and rhythm up, total beats original in 10 of 16 | Low to medium, the gain is about 1 point |
| Swap in a moment opening only when the original first line is weak | Hook 16.5 to 18.3 but voice fell. Helped Greg Isenberg (73 to 76) and Harry Long (64 to 75), hurt Nate Herk (80 to 74) and Nick Saraev (77 to 72) | Low, two scripts per creator |
| Do not break the core pattern (the per-creator inversion) | 24.9 | High that the judges see it, though inversions were written to fail |

Untested: moment opening and plain-voice body together.

## Corrected rubrics

| Part | Openings | Full long plan | Short script |
|---|---|---|---|
| Pull or hook | 25 | 20 | 25 |
| Clarity | 10 | - | - |
| Tension or hold | - | 25 | 20 |
| Voice | 25 | 20 | 20 |
| Rhythm | 20 | 15 | 15 |
| Word choice | 20 | 15 | 15 |
| Ending or ask | - | 5 | 5 |

Use it blind: versions shuffled, original cleaned the same way and mixed in, judge is not the writer, two judges.

## Picking a structure

| You have | Long-form | Short-form |
|---|---|---|
| Something visibly going wrong or working | Open on it, then the stakes | Open on it |
| Only a finished thing | Show it, then what it cost to get | Lead with the result, then the steps in order |
| A verdict | Give it only with a concrete catch still to come | Give it, then the reason, no teaser |
| A list | Announce it or reframe it, either works; write the items well | State the count, run the items in order |
| A strong original first line | Keep it | Keep it |

## Mistakes, never repeat

1. Scoring rewrites with a checklist drawn from the same videos.
2. Grading my own writing.
3. Whole-video cut averages hide the edit style; read by section.
4. Counting questions from auto captions without punctuation.
5. Passing on claims from source videos unverified.
6. Calling a source wrong from model memory: Addy Osmani did join Anthropic (September 2026). Search before correcting. Lauren Tan at Grok is still unverified.
7. Opening with credentials.
8. Comparing raw caption transcripts against clean rewrites.
9. Testing "Rahul's voice" without a sample of Rahul.
10. Writing one variant flatter than the other: list against decision read 39 against 82, then 76 against 75 when written with equal care.
11. Drawing a rule from one judge and one round.
12. Briefing subagents to write outside the folder their guard allows. Have them write to scratch space and move the files from the main session.

