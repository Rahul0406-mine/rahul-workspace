#!/usr/bin/env python3
"""Merge one extraction file into the topic map and render it. Local files only."""
import argparse, json, pathlib, re, sys

FIXED = "## FIXED (only Rahul changes this section)"

def key(s):
    return " ".join(re.sub(r"[^\w]+", " ", s.lower()).split())

def flat(s):
    return " ".join(re.sub(r"[*_`]", "", s).split()).lower()

def locate(script, quote):
    """Return 'heading, line N' for the first line holding the quote."""
    want, heading = flat(quote), "top"
    if not want:
        return None
    for n, line in enumerate(script.splitlines(), 1):
        if line.startswith("#"):
            heading = line.lstrip("# ").strip()
        if want in flat(line):
            return f"{heading}, line {n}"
    return None

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("extraction")
    ap.add_argument("--bank", default="Work/content-creation/idea-bank")
    a = ap.parse_args()
    ex = json.loads(pathlib.Path(a.extraction).read_text(encoding="utf-8"))
    src = ex["source"]
    missing = [k for k in ("id", "title", "speaker", "file") if not src.get(k)]
    if missing:
        sys.exit(f"source is missing: {', '.join(missing)}")
    script = pathlib.Path(src["file"]).read_text(encoding="utf-8")

    errors = []
    for i, it in enumerate(ex["items"], 1):
        if it.get("type") not in ("claim", "example", "tool") or not it.get("topic") or not it.get("text"):
            errors.append(f"item {i}: needs type (claim, example, tool), topic and text")
            continue
        it["where"] = locate(script, it.get("quote", ""))
        if not it["where"]:
            errors.append(f"item {i}: quote not found in {src['file']}: {it.get('quote', '')!r}")
    if errors:
        sys.exit("Nothing written.\n" + "\n".join(errors))

    bank = pathlib.Path(a.bank)
    bank.mkdir(parents=True, exist_ok=True)
    data_file, page = bank / "topic-map.json", bank / "topic-map.md"
    data = json.loads(data_file.read_text(encoding="utf-8")) if data_file.exists() else {"sources": {}, "topics": {}}
    topics = data["topics"]

    # Drop what this source added before, so a rerun replaces it.
    for t in topics.values():
        t["items"] = [x for x in t["items"] if x["source"] != src["id"]]
        for other, by in list(t["related"].items()):
            t["related"][other] = [s for s in by if s != src["id"]]
            if not t["related"][other]:
                del t["related"][other]
        t["sources"] = [s for s in t["sources"] if s != src["id"]]

    def find(name):
        k = key(name)
        for tid, t in topics.items():
            if k == tid or k in (key(x) for x in t["aliases"]):
                return tid
        topics[k] = {"name": name, "aliases": [], "items": [], "related": {}, "sources": []}
        return k

    def touch(name):
        tid = find(name)
        if src["id"] not in topics[tid]["sources"]:
            topics[tid]["sources"].append(src["id"])
        return tid

    def relate(x, y):
        if x == y:
            return
        for one, two in ((x, y), (y, x)):
            by = topics[one]["related"].setdefault(two, [])
            if src["id"] not in by:
                by.append(src["id"])

    for t in ex.get("topics", []):
        tid = touch(t["name"])
        have = {key(x) for x in topics[tid]["aliases"]} | {tid}
        topics[tid]["aliases"] += [x for x in [t["name"], *t.get("aliases", [])] if key(x) not in have]
        for other in t.get("related", []):
            relate(tid, touch(other))
    for it in ex["items"]:
        tid = touch(it["topic"])
        topics[tid]["items"].append({"type": it["type"], "text": it["text"], "quote": it["quote"],
                                     "where": it["where"], "source": src["id"]})

    for tid in [t for t, v in topics.items() if not v["sources"]]:
        del topics[tid]
    for t in topics.values():
        t["related"] = {k: v for k, v in t["related"].items() if k in topics}
    data["sources"][src["id"]] = {k: src.get(k) for k in ("title", "speaker", "file", "link")}

    fixed = f"{FIXED}\nNone yet.\n"
    if page.exists():
        old = page.read_text(encoding="utf-8")
        if FIXED in old:
            fixed = old[old.index(FIXED):]
    out = ["# GTM topic map", "", "Rendered from topic-map.json. Claims are the speaker's, not checked facts.", ""]
    for tid, t in sorted(topics.items(), key=lambda kv: (-len(kv[1]["sources"]), kv[0])):
        out += [f"## {t['name']}", "", f"Sources: {len(t['sources'])}"]
        if t["aliases"]:
            out.append(f"Also called: {', '.join(t['aliases'])}")
        if t["related"]:
            out.append(f"Related: {', '.join(topics[r]['name'] for r in sorted(t['related']))}")
        out.append("")
        for it in t["items"]:
            s = data["sources"][it["source"]]
            who = f"{s['speaker']} says: " if it["type"] == "claim" else ""
            out.append(f"- {it['type']}: {who}{it['text']} [{it['source']}; {it['where']}]")
        out.append("")
    out += ["## Sources", ""]
    used = {s for t in topics.values() for s in t["sources"]}
    for sid, s in sorted(data["sources"].items()):
        if sid in used:
            out.append(f"- {sid}: {s['title']}, {s['speaker']}. {s.get('link') or s['file']}")
    out += ["", fixed.rstrip(), ""]

    data_file.write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    page.write_text("\n".join(out), encoding="utf-8")
    print(f"{len(ex['items'])} items from {src['id']}; {len(topics)} topics in {page}")

if __name__ == "__main__":
    main()
