# Round 4: plugging Jev into Claude Code, never-use list, claim checks

NotebookLM (913 words, 59 citations, 13 sources), file `answers/round-4-integration.md`. The first try, with five questions in the long conversation, failed with a server error after 10 minutes; a shorter three-question prompt in a fresh conversation worked.

## jev-router (builder)

- Plugs in as a local proxy: Claude Code's traffic goes through it by setting `ANTHROPIC_BASE_URL`. Adds "Jev Router" to the `/model` picker and a status line showing the pick (for example "haiku p=0.98").
- Routes each turn to Haiku, Sonnet, Opus, or Fable (Fable off unless switched on).
- **Publishes no measured saving or misroute rate** (not in sources).
- Problems: prompt text leaves the machine; some request fields had to be rewritten or stripped; picking a model could overwrite Claude Code's default setting.
- **Fit for us: poor.** Decision 79 makes Opus the main model and rules out Fable. A router that sends turns to Haiku or Sonnet works against that, and it touches every request.

## jev-for-all (builder)

- Claude Code plugin; calls Jev through OpenRouter on the first prompt of a session and sets a tier (light Haiku, standard Sonnet, heavy Sonnet).
- Measured: 35 percent cheaper (0.658 versus 1.014 dollars on 12 coding tasks against always Sonnet), 37 percent fewer input tokens in lean mode, about 3.4 percent misroutes (2 of 58 sent too cheap).
- Problems: tier locked on the first prompt even when the session grows harder; skill hints raised cost 50 to 70 percent and were switched off; lean mode turns off all skills and servers; about 0.5 second delay; prompts leave the machine.

## jev-belay (builder): the best fit for our hooks

- A Claude Code `Stop` hook. Switches: shadow (`JEV_BELAY_SHADOW=1`, logs what it would block), threshold (`JEV_BELAY_THRESHOLD`, default 0.70), log (`JEV_BELAY_LOG=1`, writes JSONL with 4 question scores, file counts, checks run and passed, delay, cost, verdict).
- Caps: 1 block per prompt, none within 60 seconds of the last, 3 per session.
- Cost: 0.00005 dollars a check (one call, 4 questions, about 1,222 tokens). Only 17.7 percent of stops reach Jev; code settles the rest for free. 1,000 checks cost 0.05 dollars.

## Never use Jev for (documented)

1. Writing anything: text, code, replies, summaries.
2. Math and counting.
3. Date order, date math, time windows.
4. Closeness of numbers, colors, raw code.
5. Multi-step reasoning.
6. Doing math across different answers (yes or no, choice and score values are not on one scale).
7. Adversarial text without strict criteria.
8. Large unfiltered states.
9. Sole authority over an action; Jev is a hint or a check that code validates.

Applied to us: the radar digest, lead tables, post drafts and rewrites stay with Claude or code; post ages, counts, and date windows stay in code; raw article dumps must be filtered before Jev sees them; rule enforcement needs code around Jev.

## Claim checks

| Claim | Where it comes from | Verdict |
| --- | --- | --- |
| "100 times cheaper" | TypeSafe's own use-case page ("100x cheaper means you can process giant datasets"), no comparison model named | **Marketing, depends on the comparison.** Measured gaps: 274 times cheaper than Claude Fable and 45 times cheaper than Gemini Flash (a builder's code review benchmark), but only **1.4 times** cheaper than DeepSeek Flash on ticket routing (0.018 versus 0.026 dollars per 1,000, devx lab). Against small fast models the gap nearly closes; speed (385 versus 1,732 ms) is the bigger win there. |
| "37 percent token cut" | jev-for-all, lean mode, 12 coding tasks | **True for that setup only.** One builder, 12 tasks, lean mode switches off skills. Not a general number. |
| "0.80 thresholds" | foreman uses 0.80 for needs_human, off_track, worker_stuck; documented bands put "act" above 0.8 | **Common, not universal.** jev-belay uses 0.70, jev-for-all 0.30. Each gate's threshold must come from its own labeled cases. |
| "Calibrated probabilities" | TypeSafe docs | **Partly.** Brier 0.148 on a public test set (guessing scores 0.189); our 16 questions scored 0.083; devx lab cites confidence 1.00 on 86 percent of answers; jev-for-all saw 0.59 average confidence at chance accuracy. Measure before trusting on judgments. |
