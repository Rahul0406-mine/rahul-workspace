# ChatGPT reply 1: title variant research and plan

Saved from Rahul's copy of the reply in the ChatGPT chat "Ask Planning Questions", 2026-10-13. Link icons removed; text unchanged.

The research suggests we should distinguish alternative names for the same job from related jobs that are not your target.

- Worth investigating as title variants: Go-to-Market Engineer, GTM & Revenue Engineer, and Marketing Engineer. Public job descriptions use these labels for work that can overlap with GTM engineering. (Sources: LinkedIn +1)
- Keep excluded under your current decision: Growth Engineer, RevOps, and Revenue Engineer. These can involve adjacent work, but the titles do not reliably identify the specific job you want. (Sources: Cleanlist +2)

My recommendation is to keep the three approved targets unchanged for now. We should record these alternative titles as candidates for a future decision, not silently expand the filter. In particular, Marketing Engineer deserves a closer look because it may be another name for substantially the same role. (Source: David Arnoux)

## Next: Jev title filter plan

Status: Planning only. No code changes or live placement.

### Goal

Use Jev to judge job titles collected by the four job-search scripts, with the objective of retaining only Rahul's three approved target roles. The initial implementation runs in shadow mode: Jev's judgments are logged but never affect the digest. (Verified: `decisions.jsonl`, DEC-093 and DEC-094, lines 93 to 94.)

### Output

- A separate implementation plan under `Building/jev-title-filter/`.
- A title-labeling policy and dataset plan.
- A proposed Jev question, evaluation approach, logging design, and rollout criteria.
- A record of alternative title names to review later.

### Done means

- All four scripts are covered.
- Only the three approved roles count as targets under the labeling policy.
- The sample of regex-dropped titles containing `engineer` measures potential missed roles.
- Tuning and held-out evaluation use separate data.
- Jev cannot change the digest during shadow mode.
- Staged Paperclip changes are accounted for, without being placed live before your approval.

(Verified: `brief.yaml`, `task.scope_decided` and `known_constraints`; `parked.jsonl`, PARK-030.)

### Steps

1. Review the current and staged code. Compare the live scripts against `Building/paperclip-ideas/`, identify the intended placement dependencies, and wait for your approval before moving staged changes into the live workspace. (Verified: `Building/paperclip-ideas/placement.yaml`, lines 1 to 16.)
2. Align existing title rules. Plan to remove `gtm lead` from the leads regex and align `.claude/docs/job-hunt.md` with DEC-093. The current live regex includes `gtm lead`. (Verified: `Work/job-radar/leads.py`, lines 45 to 46; `.claude/docs/job-hunt.md`, line 7.)
3. Define and label the dataset. Collect real titles from existing digests and leads, add a small sample of regex-dropped titles containing `engineer`, and have you label them without seeing Jev's predictions. Keep the held-out set separate from tuning. (Verified: `parked.jsonl`, PARK-030; `chats/2026-10-13-jev-report-and-title-filter/state.yaml`, lines 14 to 16.)
4. Design Jev's judgment. Use one three-answer Choice question: target job, other GTM job, or not a job. Define the criteria from the approved title policy. Jev's documented Choice format supports named criteria; the precise question and criteria remain to be designed. (Verified: `.jev/docs/introduction/quickstart.md`, lines 63 to 93; `.jev/docs/primitives/choice.md`.)
5. Plan the shadow integration. Build under `Building/jev-title-filter/`, cover `radar.py`, `leads.py`, `watchlist.py`, and `gtmpulse.py`, and specify logging, caching, error handling, and regex fallback. The existing state file proposes one log line per title. (Verified: `chats/2026-10-13-jev-report-and-title-filter/state.yaml`, lines 16 to 18.)
6. Evaluate before any live decision. Tune only on the tuning split, evaluate once on held-out data, run shadow mode for two weeks, and review disagreements. Any change that lets Jev affect the digest requires a separate decision. (Verified: `parked.jsonl`, PARK-030; `decisions.jsonl`, DEC-094.)

### Files touched or reviewed

| File or location | Planned action |
| --- | --- |
| `Building/jev-title-filter/` | New plan and, later, shadow implementation |
| `Work/job-radar/radar.py` | Review and planned integration |
| `Work/job-radar/leads.py` | Review regex and planned integration |
| `Work/job-radar/watchlist.py` | Review and planned integration |
| `Work/job-radar/gtmpulse.py` | Review and planned integration |
| `Work/job-radar/gates.py` | Review placement dependencies |
| `Building/paperclip-ideas/` | Compare staged changes; do not place without approval |
| `.claude/docs/job-hunt.md` | Align documented target policy |
| `Jev Testing/` | Keep title labels separate from the support-triage experiment |
| `decisions.jsonl` | Preserve DEC-093 and DEC-094 unless a reasoned change is approved |

### Verified versus assumed

- Verified: The target policy, shadow-mode requirement, dropped-title sampling rule, staged-file constraint, and held-out-data requirement are recorded in the workspace.
- Verified: The live leads regex currently includes `gtm lead`.
- Assumed: The existing digest and lead records contain enough diverse real titles to create a useful labeled dataset. This must be checked before setting the final sample size.
- Assumed: One Choice question will be sufficient. It should be evaluated against the labeled data before accepting the design.
- Not yet verified: The final logging schema, cache behavior, error fallback details, and acceptance thresholds. These must be specified in the implementation plan, not invented as existing Jev capabilities.

One outstanding operational issue also needs attention: the state file records an exposed TypeSafe API key that should be rotated before the new integration uses it. (Verified: `chats/2026-10-13-jev-report-and-title-filter/state.yaml`, line 22.)
