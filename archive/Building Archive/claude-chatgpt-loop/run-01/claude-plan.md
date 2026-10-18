# Plan: Jev title filter, shadow mode

Claude's plan for run 1 of the loop. Written and sealed before reading ChatGPT's plan; revealed at the reveal stage.

## Goal, output, done

- **Goal:** measure whether Jev can narrow the titles the job search scripts keep down to the three target titles (DEC-093), without changing any digest yet.
- **Output (all in `Building/jev-title-filter/`, with `placement.yaml`):**
  - `titles.csv`: real titles with Rahul's labels and a tuning or held-out column.
  - `question.yaml`: the one Jev Choice question, with its options and the cut-off.
  - `title_judge.py`: one function, `judge(titles) -> list of results`, with cache and regex fallback.
  - Shadow hooks in copies of `radar.py`, `watchlist.py`, `gtmpulse.py`, `leads.py`.
  - `shadow-log.jsonl`: one line per title judged.
  - `scorecard.md`: held-out score against the regex, for Rahul.
- **Done when:** the held-out set is scored once with frozen settings; shadow code runs for two weeks with zero change to any digest; Rahul has reviewed every disagreement between Jev and the regex; going live is a separate decision.

## Verified facts

- The scripts keep titles with a broad regex: `GTM = r"\bgtm\b|go[- ]to[- ]market"` at `radar.py:29` and `leads.py:44`. `watchlist.py:58` and `gtmpulse.py:24,32` take it as a parameter. So GTM Manager, GTM Strategist and GTM Recruiter all pass today. That over-keeping is what Jev narrows.
- `leads.py:45-46` `ROLE` keeps `gtm lead`, which DEC-093 rules out.
- Choice returns `choice`, `probabilities` (sum 1) and `confidence` (`.jev/docs/primitives/choice.md`, Response structure). Questions in one request run in parallel (same page, "ask more than one question per call").
- Wording moves probabilities but barely changes ranking, so the cut-off is tuned in code (`Jev Testing/question_design/jev_question_design_report.md`).
- The staged `Building/paperclip-ideas/` files change `radar.py`, `leads.py` and `gates.py`; live files unchanged since staging (that chat's `state.yaml`).
- Only one digest exists (`Work/job-radar/digests/2026-10-06.md`), so real titles are scarce.

## Steps

1. **Place the paperclip files first.** Diff live against staged for `radar.py`, `leads.py`, `gates.py`; if live is unchanged, Rahul says "place them". Why first: the shadow hooks must be written on top of the final files, not on files about to be replaced.
2. **Title rule fix.** Drop `gtm lead` from `ROLE` in `leads.py`; update the role line in `.claude/docs/job-hunt.md` to DEC-093. Rahul confirms Senior, Lead and Staff GTM Engineer count before this step.
3. **Collect real titles.** Pull every title the broad regex kept from the digest, `leads.py` output, the GTM Pulse rows and live ATS boards on the watchlist; add regex-dropped titles containing "engineer" (DEC-094). Target 150 or more, deduplicated by lowercased title. If fewer than 100 real titles exist, run the scripts in collect-only mode for a week before step 4.
4. **Blind labels.** Rahul labels every title (target, other GTM job, not a job) without seeing any Jev or regex answer. Random split: 60 percent tuning, 40 percent held-out. The held-out half is frozen and never opened during tuning (PARK-030).
5. **One question.** One Choice, state = the title plus company name only, three options: `target` (GTM Engineer, Founding GTM Engineer, Head of GTM, with seniority words), `other_gtm` (any other GTM role), `not_job` (posts, articles, headlines). Tune wording and the `target` cut-off on the tuning half only. Score once on held-out against the regex. Record cost per title.
6. **Shadow code.** `title_judge.py` judges every regex-kept title plus a 10 percent sample of dropped "engineer" titles, in one request per batch; cache by lowercased title so a title is judged once; on any error or timeout, fall back to the regex result and log the error. Hooks only log; the digest stays the regex output. Goes through `gates.py` for a daily call cap.
7. **Two weeks shadow.** Rahul reviews each disagreement weekly; each one is labelled and added to a new held-out set, never to tuning.
8. **Go-live decision** is a separate plan, only if held-out accuracy beats the regex and no target title was dropped.

## Assumed

- Enough real titles exist or can be collected in a week (checked in step 3).
- Company name in the state helps more than it confuses (tested on the tuning half: with and without).
- `gates.py` can take a Jev cap the same way it takes the Exa cap.

## Not in this plan

Building anything before Rahul approves; changing digests; the other PARK-025 builds; any git action.
