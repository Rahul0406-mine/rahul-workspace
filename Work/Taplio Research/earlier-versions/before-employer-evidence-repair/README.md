# Taplio Research

December 6 planning, collection and analysis in one folder. This is private working research, not a validated hiring or content strategy.

## Read in this order

1. [Results review and plan improvements](results-review-and-plan-improvements.md): what happened, what followed the plan, what did not, and what needs changing.
2. [Claude's post analysis](planning-and-analysis/research/post-analysis.md): descriptive patterns in the stored posts and their limits.
3. [Learning cards](planning-and-analysis/research/): the four hypothesis outcomes and call decisions.
4. [Employer customer profile](planning-and-analysis/maps/employers/customer-profile-v1.md): provisional customer-side map. A complete value map and fit table are still missing.
5. [Content fact spines](planning-and-analysis/content/fact-spines.md): raw inputs for Rahul's own draft. Apply the new review's corrections first.
6. [Creator shortlist](planning-and-analysis/creators/shortlist.md): eight preliminary example studies. Five-post depth and established creator qualification remain incomplete.

## Plans and reviews

- [Current amended foundation plan](planning-and-analysis/foundation-and-pipeline-plan.md).
- [First Codex review and alternative plan](planning-and-analysis/codex-review-and-alternative-plan.md).
- [Claude's operating plan](planning-and-analysis/research-operating-plan.md).
- [Query matrix](planning-and-analysis/queries.yaml).
- [Earlier plan versions](earlier-versions/): historical snapshots retained unchanged. These explain what changed; they are not competing live plans.
- [Available chat records and this chat's plans](chat-records/). These are reading copies. Authoritative session records remain under `.machine/chats/`.

## Results and supporting evidence

| Location | Contents |
| --- | --- |
| [Raw results](results/raw/) | Eighteen saved responses, including six early failures. |
| [Call ledger](results/calls.jsonl) | Eighteen attempts and one recorded cache hit at the time of this audit. |
| [Readable responses](results/readable/) | Full stored post texts and metadata for twelve successful searches. |
| [Chat clip](results/chats/) | Early generated chat output, with known missing provenance. |
| [Normalized observations](planning-and-analysis/evidence/normalized/records.jsonl) | 180 observations, including original post objects. |
| [Coding](planning-and-analysis/evidence/coded/codebook-v2/) | 172 coded post identities, pilot labels and corrections. |
| [Pilot check](planning-and-analysis/evidence/samples/pilot-blind-check.md) | Per-category disagreement and codebook changes. |
| [Verification results](verification-results.json) | Counts and preservation checks reproduced by Codex. |
| [Move manifest](move-manifest.json) | Old and new paths, before and after hashes, and path-only edits. |

The 180 observations represent 172 addresses, 157 exact texts and 134 author profile addresses. These are units of this selected dataset, not market counts.

## What remains elsewhere

Job postings and company evidence remain in `Work/job-hunt/`. Historical database, book, unrelated content, machine chat state and mandatory change-log copies stay in their owning locations. The two live tools remain at [taplio-search.py](../../.machine/scripts/taplio-search.py) and [taplio-normalize.py](../../.machine/scripts/taplio-normalize.py); their data paths now point here. The normalizer resolves its relative `raw_file` paths from `results/`.

Full old workspace paths in moved live plans and source notes were updated where necessary. Historical snapshots and conversation exports retain their original wording. Use the move manifest to resolve an old path found in them.

## Next work

First correct the employer proof-request analysis using already saved current descriptions. Then finish the offer inventory, value map and fit table around the existing Secfix case. Review the fact spines before drafting. No new calls are needed to begin those corrections. Rahul supplies his actual learning, angle, platform and rough wording; he publishes.
