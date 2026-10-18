# Round 3: our workspace mapped, small data, many files, failure handling

NotebookLM follow-up (987 words, 69 citations, 18 sources), file `answers/round-3-workspace-map.md`, plus one experiment.

Jev's check: all eight points mapped (0.83), smallest set given (0.92), shadow time given (0.97), numbers for many items (0.97), fail rule (0.92). It never said "not in sources" (0.08).

## Map of our judgment points

| Point | Who | Question type | Closest pattern |
| --- | --- | --- | --- |
| Sort a request (query or task, scope) | Jev | choice | intent routing, ticket triage |
| Keep or drop a job title | Jev | yes or no | lead triage (and our own 13 of 14 test) |
| Same job from two boards? | Jev | yes or no per pair | entity alignment cookbook |
| Real hiring post or commentary? | Jev | yes or no or choice | inquiry triage |
| Score a draft per de-slop row | Jev plus code | score or yes or no per row | composite scoring, semantic lint; code checks the sources exist |
| Pick which of 430 files to read | code then Jev | shortlist by search, then Jev reranks | rerank and skill suggestion cookbooks |
| New decision contradicts an old one? | code then Jev | search finds candidates, yes or no per pair | RAG passage filter, citation check |
| Wrap up a chat? | code | timer, optional yes or no "ready to finish" | foreman |

**Caution:** NotebookLM cited our own Workspace brief for the title filter result. Our numbers come back as if they were outside evidence. Any claim cited only to "Workspace brief" is ours, not a confirmation.

## Small data

- Smallest labeled sets in sources: 60 filings, 72 to 81 passages, 100 labeled stops. With 100, an accuracy curve is usable but each threshold step is noisy.
- jev-belay has a shadow switch: the whole pipeline runs and logs, nothing is blocked. Advice: **one week of shadow mode on real traffic**, then block only if accuracy holds and wrong blocks stay under a set budget (example: under 2 percent).
- For us: 30 to 50 labeled cases per gate is below what sources use. Plan for shadow mode longer than a week, or label more from the shadow logs.

## Picking from many items

- Choice takes up to 255 options but accuracy falls to chance past 31 to 60.
- Two stages: code shortlists 12 to 30 (keyword search or embeddings), Jev scores each candidate. Legal passages test: top-1 from 5 to 18 percent, top-10 from 38 to 62 percent; 1,200 calls over 40 queries cost 0.0645 dollars.
- Skill suggestion, skim then rerank over 182 skills: wrong loads from 16.8 to 7.3 percent, needless loads from 9.8 to 4.0 percent.
- Tree walk with choice at each level (keep the top 3 each step) beat greedy picking 4 of 4 to 2 of 4 (tiny test).

## Failure handling

- **Fail open** on timeouts, network errors, rate limits, missing key, bad response: a gate that blocks by accident costs more trust than one that misses a case (jev-belay, jev-router).
- **Fail closed** only when Jev returns a valid, high probability of real risk (injection above 0.70, destructive write, policy break).
- **Uncertain band** (about 0.30 to 0.70, or choice top below 0.60): neither act nor block; hand to Claude or the human. In support and moderation tests, requiring top probability 0.60 and sending the rest to review gave 99.2 percent agreement.
- **Our edge:** our safety gates (LinkedIn, X and Exa caps, damaged ledger) are code and fail closed by design (decision 89). That stays. Jev gates are quality gates and fail open.

## Experiment: Jev as the front man's input sort (measured)

12 realistic owner messages, labeled by Claude: query or task, and scope (job hunt, content, workspace, off scope).

| State given to Jev | Query or task | Scope | Wrong but confident (0.6 or more) | Sent to Claude (below 0.6) |
| --- | --- | --- | --- | --- |
| Project definitions only | 12 of 12 | 10 of 12 | 1 ("start the jev research" to job hunt at 0.92) | 1 |
| Project definitions plus HANDOFF task list | 12 of 12 | 9 of 12 | **0** | 3 (all three misses, at 0.32 to 0.48) |

- Query or task is easy: 12 of 12 both times, nearly all at confidence 1.00.
- Scope depends on workspace names ("jev research", "X lock") that only make sense with the task list. Without it Jev made one confident mistake; with it every miss fell below 0.6 and would go to Claude.
- **Takeaway:** the front man works with a threshold of 0.6 and the current task list in the state: 9 of 12 sorted alone, all right; 3 handed to Claude. Cost for 24 calls: under 0.003 dollars.
