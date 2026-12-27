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
  "links": [{"from": "List building", "to": "Personalization", "type": "shapes", "reason": "one line on why, from the script", "quote": "words copied exactly from the condensed script"}],
  "interests": [{"name": "Tool X", "kind": "partner", "quote": "words copied exactly from the condensed script"}],
  "items": [{"type": "claim", "kind": "advice", "interest": "unknown", "topic": "Cold email deliverability", "text": "one line in plain words", "quote": "words copied exactly from the condensed script"}]
}
```

3. `type` is `claim`, `example` or `tool`. Every item needs a `quote` that is in the file: the script rejects the whole extraction otherwise.
4. A claim is what the speaker says, not a fact. Add no opinions.
5. Give every link a type, every claim a kind and every item an interest, using only the lists below. Where the script does not show it, write `unknown`. Never guess.
6. Merge:

```bash
python3 .claude/skills/topic-map/scripts/merge_map.py extraction.json
```

Add `--bank DIR` to write somewhere other than the real bank, for tests.

## Link types

A link has a direction and belongs to one source, so two sources can explain the same pair differently. A name in `related` with no entry in `links` is stored as `unknown`.

| Type | Use when the script shows that |
|---|---|
| `step-before` | `from` is done before `to` in the same process |
| `part-of` | `from` is one piece of `to` |
| `tool-for` | `from` is used to do `to` |
| `shapes` | `from` changes how good `to` is or what goes in it |
| `supports` | `from` is given as proof for `to` |
| `contrasts-with` | the speaker sets the two against each other |
| `unknown` | both topics come up, but the script does not say how they connect; no reason or quote |

## Claim kinds

| Kind | The speaker |
|---|---|
| `result` | reports an outcome or a performance figure, his own or in general |
| `advice` | says what to do or avoid |
| `method` | describes how he does it himself |
| `explanation` | says why or how something happens |
| `product` | says what a tool or product does, or how good it is |
| `prediction` | says what will happen or projects a number |
| `opinion` | judges or compares without giving evidence |
| `unknown` | cannot be told from the script |

## Commercial interest

List each thing the speaker gains from in `interests`, then name it in `interest` on every item that promotes it.

| Kind | Use when |
|---|---|
| `own-offer` | the speaker sells it: his service, community or course, or the channel his service runs on |
| `partner` | someone else sells it and the speaker gives a discount code, affiliate link or sponsor mention |

`interest` is `unknown` when the script shows neither. That does not mean there is none. If the evidence is in another video already in the bank, use `"seen_in": "<source id>"` instead of `quote`, and merge that video first.

## Output

- `Work/content-creation/idea-bank/topic-map.json`: the data.
- `Work/content-creation/idea-bank/topic-map.md`: rendered from it; do not edit by hand, except its FIXED section, which is kept.

Running the same source `id` again replaces what that source added. Topics match by name or alias, ignoring case and punctuation; if two names mean the same thing, add one as an alias of the other. "Where" is the heading and line number in the condensed script, not a video timestamp.
