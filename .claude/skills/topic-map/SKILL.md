---
name: topic-map
description: Turn a condensed script into topics, claims, examples and tools, each with its source and place in the script, and merge them into the GTM idea bank as a linked topic map. Use when Rahul asks to add a transcript or script to the idea bank, map its topics, or says "topic map" or "/topic-map". Not for a single study note (use study) or for cutting a source down (use condense).
---

# Topic map

## FIXED (only Rahul changes this section)
- "ok build them but dont pull any yt videos yet" (Rahul, Dec 22)

## Input

The condense skill's output for one source. No condensed file yet: run `condense` on the transcript first. Fetch nothing.

## Steps

1. Read the whole condensed script and `Work/content-creation/idea-bank/topic-map.md` if it exists, so existing topic names are reused.
2. Write an extraction file (JSON) in the scratchpad:

```json
{
  "source": {"id": "short-unique-id", "title": "...", "speaker": "...", "file": "path to the condensed script", "link": "..."},
  "topics": [{"name": "Cold email deliverability", "aliases": ["inbox placement"], "related": ["List building"]}],
  "items": [{"type": "claim", "topic": "Cold email deliverability", "text": "one line in plain words", "quote": "words copied exactly from the condensed script"}]
}
```

3. `type` is `claim`, `example` or `tool`. Every item needs a `quote` that is in the file: the script rejects the whole extraction otherwise.
4. A claim is what the speaker says, not a fact. Add no opinions.
5. Merge:

```bash
python3 .claude/skills/topic-map/scripts/merge_map.py extraction.json
```

Add `--bank DIR` to write somewhere other than the real bank, for tests.

## Output

- `Work/content-creation/idea-bank/topic-map.json`: the data.
- `Work/content-creation/idea-bank/topic-map.md`: rendered from it; do not edit by hand, except its FIXED section, which is kept.

Running the same source `id` again replaces what that source added. Topics match by name or alias, ignoring case and punctuation; if two names mean the same thing, add one as an alias of the other. "Where" is the heading and line number in the condensed script, not a video timestamp.
