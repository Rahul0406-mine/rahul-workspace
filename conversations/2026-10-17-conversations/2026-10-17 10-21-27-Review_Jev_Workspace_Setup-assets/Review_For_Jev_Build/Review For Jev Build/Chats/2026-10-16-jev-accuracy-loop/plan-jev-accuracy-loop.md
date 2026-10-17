# Plan: Jev accuracy loop

What this is for: a repeatable loop that makes the two Jev tools (jev-router model picker, jev-rules doc picker) more accurate on Rahul's real prompts. Test offline, compare before and after, place only what wins. Parked idea 41.

## Context

On 2026-10-16 the tools were tested on 24 labelled prompts (`Building/jev-tools-fix/results.md`):
- jev-router picked the right model on 8 of 24, too cheap on 15. Its Jev question is written for coding ("cheapest model that can complete this coding request") and Rahul's prompts are mostly research, judgment and writing.
- jev-rules got 20 of 24, then 23 to 24 after the sharper pointer files (placed today). One prompt flips between runs near the 0.6 cut-off.
- 24 prompts is too few to tune on and also judge on. There is no held-out set yet.

Rules this plan keeps: the live jev-router is not changed before the 2026-10-23 review (decision 113). Winning router variants are staged as evidence for that review. Doc picker changes are staged and go live only when Rahul says "place them".

## Prior art (copied, not invented)

- Our own Jev phrasing rules version 2 (`Jev Testing/question_design/jev_question_design_report.md`, section 5): one judgment per question; structured option definitions (includes, excludes, one example); state in JSON with fields named by path in backticks; cut-offs tuned on labelled cases, never assumed; an unsure band around each cut-off; keep every raw reply; a held-out set labelled before any run and scored once.
- Typesafe cookbook "Classification using confidence" (`.jev/docs/cookbooks/classification_using_confidence.md`): read the answer's confidence and fall back to a safer label below a cut-off. For us: below the cut-off, use Sonnet rather than Haiku.
- Replay method from 0x7067/claude-jev `eval/replay.py` (parked idea 40): build test cases from past prompts in `~/.claude/projects/E--Workspace/*.jsonl` (79 transcripts).
- The existing runners `Building/jev-tools-fix/tests/run-model-router.mjs` and `run-doc-picker.mjs`, reused as they are. They already call jev-router's own `askJev` and `decide`, and jev-rules' own `run`.

## Output and where it goes

Everything in `Building/jev-accuracy-loop/` with a `placement.yaml`:
- `cases/tuning.json`: the 24 current cases plus about 16 new ones, used for tuning.
- `cases/held-out.json`: about 30 new real prompts, labelled before any variant runs and scored once at the end.
- `harvest.py`: pulls new prompts from the past-chat transcripts and from `~/.jev-rules.log` and `~/.jev-claude.log`, removes ones already in a set, and writes `cases/candidates.json` for labelling.
- `run-router-variant.mjs`: the same calls as jev-router, but takes the question and state from a variant file. The live router is not touched.
- `variants/router/*.json` and `variants/docs/*` (pointer folder plus cut-off).
- `results/<date>-<variant>.json` (every raw Jev reply kept) and `report.md` (a before and after table for Rahul).
- `loop.yaml`: the weekly loop as steps: harvest, label, Rahul checks labels, run, compare, stage the winner.

## Steps

1. **Harvest and label.** Write `harvest.py` and pull candidates from the transcripts. Take only Rahul's typed prompts: skip slash commands, tool results and hook text. Pick about 46 that are unlike each other. Claude labels each with a model tier, the docs it needs, docs that are fine either way, and a reason, in the same format as `test-set.json`. Split them: 16 go to tuning, 30 go to held-out.
2. **Rahul checks the labels.** Rahul reviews a short table of the held-out labels and the 24 old labels, and overrules any. The held-out score waits on this; tuning does not.
3. **Baselines.** Run the as-is router and as-is doc picker on tuning and held-out. Doc picker: three runs each, because results flip. These are the "before" numbers.
4. **Router variants, one change at a time, scored on tuning:**
   - Variant 1: the question rewritten for Rahul's task kinds (research, judgment, writing, file work, coding), with structured includes, excludes and one example per model.
   - Variant 2: Variant 1 plus workspace context in the JSON state (who Rahul is, what each model does well on his tasks).
   - Variant 3: Variant 2 plus a confidence fallback: below a cut-off tuned on the tuning set, pick Sonnet.
   - Score: right, too cheap and too strong. Too cheap counts as worse, because a weak answer costs a redo.
5. **Doc picker variants:** cut-off at 0.5 and 0.55 (set through the `JEV_RULES_THRESHOLD` setting, no code change), and example prompts added to the pointer descriptions for the two near-cut-off cases. Three runs each.
6. **Held-out, once.** Run the best router variant and the best doc picker variant on held-out, next to the baselines from step 3.
7. **Report and grade.** Write `report.md` with a before and after table on tuning and held-out, the cost in Jev requests and time per prompt, and what to stage. Grade it against "done" below.
8. **Stage.** Doc picker winner: pointer files and, if a cut-off wins, one settings line in user `settings.json` (outside the workspace, so it needs Rahul's yes). Router winner: a written proposal for the 2026-10-23 review, not applied.

## Done means

- `cases/tuning.json` and `cases/held-out.json` exist, and Rahul has checked the held-out labels.
- Baseline and best-variant scores for both tools on both sets are in `report.md`, with every raw reply saved.
- A variant is called a win only if it beats the baseline on held-out, not only on tuning.
- `harvest.py` and `loop.yaml` let the loop run again next week without replanning.
- Nothing live has changed except what Rahul places.

## Assumptions (Rahul can overrule)

- **Per-chat Jev log: replaced by `harvest.py`.** The two Jev logs and the transcripts already hold the prompt and the pick, so no new hook. The open question from the last chat closes this way.
- **Jev API usage:** about 600 requests in all (70 cases times about 8 runs). Claude Code usage is small: the scripts run the requests, not the chat.
- **Weekly run:** done by hand from `loop.yaml` for now. Adding it to `/week-check` is parked.

## Files read or reused

- `Building/jev-tools-fix/tests/` (runners, `test-set.json`)
- jev-router `src/router.mjs`, `src/config.mjs`, `src/policy.mjs` (npm global, read only)
- jev-rules 0.5.0 `hooks/lib/run.mjs`, `config.mjs` (plugin cache, read only)
- `Jev Testing/question_design/jev_question_design_report.md`, `.jev/docs/cookbooks/classification_using_confidence.md`, `.jev/docs/patterns/confidence-routing.md`

## Verification

- Before any variant, the variant runner run with the as-is question reproduces the as-is runner's picks on the 24 cases (same picks, give or take Jev's run-to-run noise).
- Every results file has one row per case and holds the raw reply.
- Held-out is scored once. Its file is never read while tuning.
