---
name: pick-topic
description: Find a topic for a long article or video that Rahul has real proof for, and settle its title and promise before anything is written. Step 1 of the long pieces order. Use when Rahul asks what to write or film next, asks for topic ideas for a long piece, or says "pick topic" or "/pick-topic". Not for short posts (use study or draft-post).
---

# Pick a topic

## FIXED (only Rahul changes this section)
None yet.

Read `Work/content-creation/long-form/README.md` first: folders, headers and rules are there.

## In
His records, the idea bank, and his own idea if he gave one. His idea is always one of the three, unless it has no proof.

## Steps
1. **Records first.** Look for things he did, built, tested or got wrong. Start in `Work/gtm/runs/`, `Work/meta/`, `Work/job-hunt/job-postings/`, `Work/content-creation/` (`drafts/`, `runs/`, `idea-bank/`) and `Brain/MACHINE/knowledge/`; the list is a start, not a limit. `proof-of-work.md`, `angles.md` and `Work/content-creation/script-system/own-work.md` (until it is merged on `origin/content/script-system`) are leads, and their numbers may be old. Search first and open only what a candidate rests on. In handoffs read the header, the summary and the bug rows you need; skip chat logs.
2. **Check each number at its record,** in this order:
   - Look for a newer copy: `git fetch -q; for b in $(git branch -r | grep -v HEAD); do git log -1 --format="%cI $b" $b -- PATH; done | sort | tail -3`. Use the newest and name its branch. An unmerged record counts, and the candidate says that it isn't merged.
   - If the number is a label an AI gave, read about 15 rows. Any wrong ones: the idea is almost ready, and a hand check is missing.
   - If you count something yourself, write down what is in and what is out, read a sample of the matches for words with two meanings and page clutter, and save the script beside the candidate file.
3. **Sort the proof.** *Here*: opened and checked now. *Elsewhere*: named, but the file isn't here. *Said*: only his word. Only *here* can be a candidate. The rest is almost ready, with the one thing missing.
4. **Look at the bank** for what people already hear:
   ```bash
   python3 -I .claude/skills/pick-topic/scripts/bank.py topics
   python3 -I .claude/skills/pick-topic/scripts/bank.py search "two or three words"
   python3 -I .claude/skills/pick-topic/scripts/bank.py show ID ID
   python3 -I .claude/skills/pick-topic/scripts/bank.py disagree "topic"
   ```
   The bank holds what creators claim, never proof. Try three wordings, and never say "nobody talks about this" from a search. The disagreements are not all real: read both sides, count the voices on each and check that they mean the same situation. If the script says the bank is missing, tell Rahul and go on with the records alone.
5. **Write three candidates** with `template.md`. Drop one if the promise can't be said in one sentence or the record changes nothing people think or do. Rank by: it changes a decision, the proof is solid, he did part of it himself, many people have the question. A complete idea that loses is "next in line".
6. **Three titles each.** A title says what the reader gets, in plain words, and the record can keep it. No vague teasing, no number that isn't in the record, and no "I read", "I tested" or "I built" unless a record shows he did it.
7. **Save** to `<piece root>/_candidates/<date>.md`; for a second round that day add `-2`. The README says where the piece root is. In chat give, per candidate, the title, the promise and the main limit, then which one you'd take and why, and the almost ready list in one line each. Stop.
8. **On his choice,** write about ten titles for that one, keep the best three and let him pick. Then make the piece folder and `1-topic.md` with status `approved`, his words and the date. Next is `interview-me`.

## Rules
- His earlier business is never used, named or searched for.
- Never invent a record, a result or a reader's problem. If fewer than three hold up, show fewer.
- Say what AI did and what he did. An AI audit isn't his own finding until he has looked at it.
- **Marked internal.** If a record's FIXED section or handoff limits who may see it, quote that line on the candidate, mark it "needs his yes" and don't make it your first choice.
- **GTM results.** Read only the section "GTM results rule" in `.claude/skills/write-long/SKILL.md`. If it isn't clear whether a record falls under it, say so on the candidate and let him decide.
- Names of creators are for Rahul. The piece says "a common piece of advice" unless he wants to name someone.
