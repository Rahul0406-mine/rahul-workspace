# Idea bank: where we are

Snapshot: 2026-12-24, about 19:40 India time. Written by Claude from the branches and pull requests below. The queue moves, so check the branch for newer commits.

## FIXED (only Rahul changes this section)
- "so update things in repo so chatgpt can see where we exactly are so things can move forward" (Rahul, Dec 24)

## Decided
- One knowledge base for two uses: content and GTM systems work. Rahul chose this on 2026-12-24 in a ChatGPT conversation.
- Claude is the only one who writes to the repo. ChatGPT audits and does not edit.

## Work so far
| Work | State | Where |
|---|---|---|
| First run, 3 videos | merged | main |
| 10-video test: topics, new or repeated, caption check | not merged, no pull request | [branch](https://github.com/Rahul0406-mine/rahul-workspace/tree/content/idea-bank-test-10-2026-12-23) |
| Full queue: 21 more videos finished, 5 compared against the bank, 16 not yet. Bank holds 34 sources and 77 topics | not merged, no pull request; includes the 10-video test | [branch](https://github.com/Rahul0406-mine/rahul-workspace/tree/content/idea-bank-queue-140/Work/content-creation/idea-bank) |
| Light queue: only adds points. 18 sources, 60 topics at the last push. A run was active at snapshot time | not merged, no pull request | [branch](https://github.com/Rahul0406-mine/rahul-workspace/tree/content/idea-bank-queue-light) |
| Plan for the YouTube creators | open | [pull request 17](https://github.com/Rahul0406-mine/rahul-workspace/pull/17) |
| YouTube creator list | open | [pull request 10](https://github.com/Rahul0406-mine/rahul-workspace/pull/10) |
| Instagram and X creator lists and pull tests | not merged, no pull request | [branch](https://github.com/Rahul0406-mine/rahul-workspace/tree/content/gtm-idea-bank-2026-12-22) |

## Files to read on the full queue branch
Under `Work/content-creation/idea-bank/`:
- `queue/status.csv`: each video, last step, compared or not
- `queue/report-first-5.md`: counts for the 5 compared videos
- `queue/label-rules.md`: rules for repeat, adds detail, disagrees, new, and important
- `youtube-analysis/test-10-report.md`
- `topic-map.md`

The map skill is `.claude/skills/topic-map/SKILL.md` on the same branch.

## Limits on what can be checked from GitHub
- Condensed scripts are in `Work/condensed/` on the queue branch. They are Claude's short lines, not the spoken words.
- Raw transcripts for the queue videos were not found in the repo. An extraction from condensed files is not independent of Claude.

## Not decided (suggestions only)
- Capture workflows (trigger, inputs, steps, tools, decisions, output, measurement, failure handling) where a video shows one. The topic map does not have these fields now; it has `step-before` links.
- Capture conditions, prerequisites and limits of advice. Partly covered: the "adds detail" label can record a condition.
- Evidence quality. Partly covered: claim kinds and the "shown" or "measured" test for important points.
- ChatGPT's role: independent second extraction, or audit only. Claude suggests a 3-video test of independent extraction first.
- Whether to add new fields before more videos are processed.
