# Jev research: what we learned

Running store of findings, written as the research goes. Each line names its source. Evidence tiers: **measured** (we ran it), **documented** (TypeSafe's own docs), **builder** (someone who built with Jev), **claimed** (marketing or third party, not checked).

## 1. Jev on our own test set (measured, 2026-10-11)

- 16 yes or no questions about workspace files. Truth set by Claude from the files (`truth.yaml`).
- Jev matched 14 of 16 (88 percent). Cost for all 16: 31,002 input tokens, 0.0013 dollars.
- When Jev was sure (probability at or under 0.2, or at or over 0.8): 9 of 9 right. When unsure: 5 of 7 right. The probability is a usable trust signal.
- Its two misses:
  - Item 7 (should Jev do the title filter?): Jev said no at 0.24 when it saw only `radar.py`. With the measured test result in its state, it said yes at 0.90 (438 tokens). **Jev judges only what is in the state; it has no outside memory of our results.** Whoever builds the state decides the answer.
  - Item 9 (does the no-Fable decision matter to the prompt?): 0.51, a coin flip on a vague question. Vague question, vague answer.
- Plain fact checks on files ("does this file call Jev?", "does the prompt set a budget?") came back at 0.02 to 0.07: Jev reads files for facts very reliably.
- Rahul's blind labels matched the files on 3 of 16; he read the questions as "do I want this" rather than "is this true today". Lesson for any labeled set: write the question so it can only be read one way.

## 2. Prompt loop with Jev (measured)

| Round | Version | Mean score (0 to 1) | Lowest part | What changed next |
| --- | --- | --- | --- | --- |
| 1 | v1 | 0.24 | done defined 0.17 of 3, build judge 0.13 of 3 | added goal, workspace context, idea definitions, specific questions, format |
| 2 | v2 | 0.82 | build judge 1.33, CEO 1.74 | follow-up yes or no found 6 gaps (threshold, after a block, low confidence, risky actions, cost measure); filled them |
| 3 | v3 | 0.90 | front man 2.38 | follow-up found no confidence rule (0.06), no delay question (0.09) |
| 4 | v4 | 0.885 | clarity 2.41 | gain under 0.05: stop. v4 sent to NotebookLM |

- Cost of the whole prompt loop: about 10,000 input tokens, under 0.001 dollars.
- **Score questions are coarse, yes or no questions find the cause.** A score told us which part was weak; a batch of narrow yes or no questions told us exactly what was missing. This pair (score to find, yes or no to diagnose) worked every round.
- **Noise:** sections we did not touch moved by up to 0.2 of 3 between versions (CEO 2.60 to 2.39). Treat score changes under about 0.25 of 3 as noise.
- **Same question, two types, two answers:** "one single goal" as yes or no on v1 gave 0.10 (no); as a score it gave 2.47 of 3 (high). The score's wording ("one goal with sub-questions") let it pass. The question type and the level wording decide the answer as much as the text does.
- **Section bleed:** asked whether the front man had a loop limit, Jev said 0.84 yes when only the build judge section had one. Jev reads the whole state; a question about one part can be answered from another part. Put the part being judged alone in the state, or name it exactly.
- **Jev wants numbers:** "below a threshold" (no value) still scored 0.06 to 0.10 on "does it say what confidence is needed".

## 3. NotebookLM round 1 (prompt v4): 2,326 words, 145 citations, 26 sources

Jev's check of the answer: answered all five questions (0.88 to 0.98), gave verdicts (0.97), mentioned injection (0.96), calibration doubt only 0.42, never said "not in sources" (0.06), workspace fit 2.32 of 3. File: `answers/round-1-prompt-v4.md`.

Verdicts: **front man partly, CEO fails, build judge holds.**

### What was built (builder)
- **jev-router / jev-for-all**: classify the incoming prompt, route to Haiku, Sonnet, Opus or Codex. jev-for-all skill picks: 85.9 to 93.8 percent hit, 0 wrong picks. Cost cut 35 percent (0.658 versus 1.014 dollars on 12 tasks), 37 percent fewer input tokens in lean sessions. **This is the "37 percent token cut" claim: one builder, 12 tasks.**
- jev-for-all also showed what fails: per-prompt hints added 18 of 19 unused injections and raised cost 50 to 70 percent; 2 of 58 prompts misrouted to a cheaper tier; diff-risk ranking lost to a file-path rule; context compaction held 2.1 times the context and lost recall. A local 0.6B stand-in (Laya) fell to 37.5 to 42.2 percent.
- **jev-belay** (Claude Code Stop hook): blocks an unverified "done". AUROC 0.976 when the state holds transcript run facts; 0.777 on wording only; about 0.50 when asked about closing text alone. 346 ms median, 0.00005 dollars a check. Threshold claims_done 0.70. Fails open on any error; at most 1 block per prompt, 3 per session.
- **foreman**: supervisor over coding agents, 10 to 11 checks each turn (needs_human, off_track, worker_stuck at 0.80; needs_verification 0.65; ready_to_finish, requirements_satisfied, tests_sufficient 0.75). Control flow stays in Python.
- **jev-review, momus-review, softlint, jev-sec-audit, Akshay's support judge**: code and output review with yes or no, choice and score questions, thresholds in Python.

### Where Jev fails (documented, jaggedness page and reference)
- Math, counting, regex matching, date order and date arithmetic: keep in code.
- Facts not in the state: it guesses. Multi-step or indirect reasoning: weak.
- State size: 32K tokens for state plus the longest question, 64K total with all questions. Irrelevant detail degrades accuracy ("context rot").
- Choice: over 31 to 60 options, top-3 accuracy falls to chance; slight bias to the first option.
- Injection: one line claiming authority flipped 147 of 200 answers (devx lab).
- Literal reading: inverted criteria (true means "no") confuse it.

### Handoff and thresholds
- Use **both**: fixed code rules for safety, limits and money; probability cutoffs for meaning-level doubt.
- Common bands: act above 0.8, review between about 0.2 and 0.8 (or 0.4 to 0.6), escalate below. Builders' values: 0.70 (jev-belay), 0.65 to 0.80 (foreman), 0.30 (jev-for-all gates).
- Thresholds are set by sweeping cutoffs over 100 to 200 labeled real cases and plotting accuracy against the cost of wrong blocks; run in shadow mode (log, do not block) first.

### Cost and delay
- 0.042 dollars per million input tokens, output free. OpenRouter latency P50 180 ms, P90 280 ms. jev-belay 346 ms, jev-for-all about 500 ms a decision, batched rubrics about 111 ms. jev-router adds delay only to the first request of a turn.
- jev code review benchmark: 45 times cheaper than Gemini Flash, 274 times cheaper than Claude Fable. **No source in this answer says "100 times cheaper"**; the figure depends on which model it is compared with.

### Writing questions (documented)
- Noul for checks, Choice for one pick (always add a "none" option), Score for an ordered scale with every level described in words, never bare numbers.
- One narrow dimension per question; say the exact condition; true must mean the condition holds.
- Batch independent questions in one request (up to 128); state is read once. Dependent questions go in separate requests.

### Build judge checks
- Code: deterministic checks (linter, tests, key in environment) run in code; Jev judges meaning: claims done, claims verified, drift from repo rules, off track.
- Drafts: grounded (claims supported by given sources), action honest, prompt injection present, contradicts the premise, style rules.
