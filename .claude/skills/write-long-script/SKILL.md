---
name: write-long-script
description: Write a full script for a long GTM YouTube video from a topic, using the writing study, the idea bank and Rahul's own records. Use when Rahul asks to write a video script or turn a picked topic into a script.
---

# Write a long video script

## FIXED (only Rahul changes this section)
None yet.

## Read first
- The topic (from pick-topic) and `Work/content-creation/script-system/own-work.md`.
- `Work/content-creation/script-system/writing-study/writing-guide.md`, solo patterns.
- `.claude/skills/de-slop/references/checks/voice.md`.

## Steps, in order
1. **Topic brief.** Viewer, their question, what they already believe, the ideas used (ids, read with `pick-topic/scripts/topics.py --ideas`), disagreements that survived reading, the proof records.
2. **Spine question.** One sentence. The whole video answers it and nothing else.
3. **Promise.** What the viewer gets by the end. Only what the script delivers.
4. **Section plan.** 4 to 7 sections between hook and ending: job, the viewer's question it answers, ids and records used, and the link into the next (question, problem, result to explain, or callback; never a bare switch). Plan where the late payoff lands.
5. **Full script.** About 150 spoken words a minute (8 to 12 minutes is 1200 to 1800 words). One spoken sentence per line, under a `## <section>` heading.
6. **Source list, separate from the script.** One row per fact: script line, idea id or own record id. A sentence with a fact and no source is cut or marked.
7. **Check** with sentiment-analysis mode B (long): weak hook, flat stretches, more than 120 seconds without a re-hook, no CTA. The thresholds are Claude's defaults.
8. **One round of fixes**, then report what is still open. Run `script-system/scripts/check_quotes.py` if the transcripts are on this computer.

## Rahul's voice
- Cleaned-up spoken Rahul: simple spoken English, short and medium sentences, first person, blunt, admits what he did not do.
- Few fillers, only "okay", "right?", "actually", not more than about one a minute.
- Never the "It's not X. It's Y." shape. No em dashes. No hype words. Strong words only if Rahul adds them.
- Do not open with credentials, a greeting, "in this video" or a subscribe ask.
- Say "a creator" or name them when using their idea. Never copy their sentences.

## Never
- Use, name or search for Rahul's earlier lead generation business. (Rahul, Dec 25: keep it out.) Proof comes from the records in own-work.md only.
- Invent a result, number, client, story or reaction. Write `[RAHUL: what is needed here]` instead.
- Claim anything kept viewers watching: there is no watch time.
- Publish or send anything. Rahul judges the draft.

## Output
`Work/content-creation/drafts/<date>-<short-name>/`: `script.md` (public repo: keep it out of git), `plan.md` (brief, spine, promise, sections), `sources.md`, `check.md`, `other-topics.md`.
