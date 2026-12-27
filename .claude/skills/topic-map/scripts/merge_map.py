#!/usr/bin/env python3
"""Merge one extraction file into the topic map and render it. Local files only."""
import argparse, json, pathlib, re, sys

FIXED = "## FIXED (only Rahul changes this section)"

LINKS = {  # type: (how the "from" topic reads, how the "to" topic reads)
    "step-before": ("comes before", "comes after"), "part-of": ("is part of", "includes"),
    "tool-for": ("is a tool for", "is done with"), "shapes": ("shapes", "is shaped by"),
    "supports": ("is used as proof for", "is backed by"), "contrasts-with": ("is set against", "is set against"),
    "unknown": ("link not explained", "link not explained")}
KINDS = ("result", "advice", "method", "explanation", "product", "prediction", "opinion", "unknown")
INTERESTS = ("own-offer", "partner")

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
        if it["type"] == "claim" and it.setdefault("kind", "unknown") not in KINDS:
            errors.append(f"item {i}: kind must be one of {', '.join(KINDS)}")
    links = list(ex.get("links", []))
    for i, ln in enumerate(links, 1):
        if ln.get("type") not in LINKS or not ln.get("from") or not ln.get("to") or key(ln["from"]) == key(ln["to"]):
            errors.append(f"link {i}: needs from, to (two different topics) and type ({', '.join(LINKS)})")
        elif ln["type"] == "unknown":
            ln["reason"] = ln["where"] = ln["quote"] = None
        else:
            ln["where"] = locate(script, ln.get("quote", ""))
            if not ln.get("reason") or not ln["where"]:
                errors.append(f"link {i}: needs a reason and a quote that is in {src['file']}")

    bank = pathlib.Path(a.bank)
    data_file, page = bank / "topic-map.json", bank / "topic-map.md"
    data = json.loads(data_file.read_text(encoding="utf-8")) if data_file.exists() else {"sources": {}, "topics": {}}
    interests = {}
    for n in ex.get("interests", []):
        other = data["sources"].get(n.get("seen_in"), {}).get("interests", {}).get(n.get("name"))
        where = other["where"] if other else locate(script, n.get("quote", ""))
        if n.get("kind") not in INTERESTS or not n.get("name") or not where or (n.get("seen_in") and not other):
            errors.append(f"interest {n.get('name')}: needs a kind ({', '.join(INTERESTS)}) and a quote in the script, or seen_in")
        else:
            interests[n["name"]] = {"kind": n["kind"], "seen_in": n.get("seen_in") or src["id"], "where": where}
    for i, it in enumerate(ex["items"], 1):
        if it.setdefault("interest", "unknown") != "unknown" and it["interest"] not in interests:
            errors.append(f"item {i}: interest '{it['interest']}' is not in this extraction's interests")
    if errors:
        sys.exit("Nothing written.\n" + "\n".join(errors))

    bank.mkdir(parents=True, exist_ok=True)
    topics = data["topics"]

    # Banks made before links had types hold plain source ids; read those as unknown links.
    for tid, t in topics.items():
        for other, by in t["related"].items():
            t["related"][other] = [x if isinstance(x, dict) else {"source": x, "type": "unknown", "from": min(tid, other),
                                   "to": max(tid, other), "reason": None, "quote": None, "where": None} for x in by]

    # Drop what this source added before, so a rerun replaces it.
    for t in topics.values():
        t["items"] = [x for x in t["items"] if x["source"] != src["id"]]
        for other, by in list(t["related"].items()):
            t["related"][other] = [x for x in by if x["source"] != src["id"]]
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

    def relate(x, y, ln=None):
        """Store the link on both topics. A plain `related` name has no known type; a typed link replaces it."""
        if x == y:
            return
        ln = ln or {"type": "unknown", "reason": None, "quote": None, "where": None}
        rec = {"source": src["id"], "type": ln["type"], "from": x, "to": y,
               "reason": ln["reason"], "quote": ln["quote"], "where": ln["where"]}
        for one, two in ((x, y), (y, x)):
            by = topics[one]["related"].setdefault(two, [])
            old = [b for b in by if b["source"] == src["id"]]
            if not old:
                by.append(dict(rec))
            elif old[0]["type"] == "unknown" and rec["type"] != "unknown":
                by[by.index(old[0])] = dict(rec)

    for t in ex.get("topics", []):
        tid = touch(t["name"])
        have = {key(x) for x in topics[tid]["aliases"]} | {tid}
        topics[tid]["aliases"] += [x for x in [t["name"], *t.get("aliases", [])] if key(x) not in have]
        for other in t.get("related", []):
            relate(tid, touch(other))
    for ln in links:
        relate(touch(ln["from"]), touch(ln["to"]), ln)
    for it in ex["items"]:
        tid = touch(it["topic"])
        kind = {"kind": it["kind"]} if it["type"] == "claim" else {}
        topics[tid]["items"].append({"type": it["type"], **kind, "interest": it["interest"], "text": it["text"], "quote": it["quote"],
                                     "where": it["where"], "source": src["id"]})

    for tid in [t for t, v in topics.items() if not v["sources"]]:
        del topics[tid]
    for t in topics.values():
        t["related"] = {k: v for k, v in t["related"].items() if k in topics}
    if any(src["id"] in t["sources"] for t in topics.values()):
        data["sources"][src["id"]] = {k: src.get(k) for k in ("title", "speaker", "file", "link")}
        data["sources"][src["id"]]["interests"] = interests
    else:
        data["sources"].pop(src["id"], None)

    fixed = f"{FIXED}\nNone yet.\n"
    if page.exists():
        old = page.read_text(encoding="utf-8")
        if FIXED in old:
            fixed = old[old.index(FIXED):]
    out = ["# GTM topic map", "", "Rendered from topic-map.json. Claims are the speaker's, not checked facts.",
           "The word in brackets after claim is its kind. \"Sells\" means the speaker gains from it; no such note means unknown, not that there is no interest.", ""]
    for tid, t in sorted(topics.items(), key=lambda kv: (-len(kv[1]["sources"]), kv[0])):
        out += [f"## {t['name']}", "", f"Sources: {len(t['sources'])}"]
        if t["aliases"]:
            out.append(f"Also called: {', '.join(t['aliases'])}")
        if t["related"]:
            out += ["", "Links:"]
            for other in sorted(t["related"]):
                for ln in t["related"][other]:
                    verb = LINKS[ln["type"]][0 if ln["from"] == tid else 1]
                    why = f" {ln['reason']} [{ln['source']}; {ln['where']}]" if ln["reason"] else f" [{ln['source']}]"
                    out.append(f"- {verb}: {topics[other]['name']}.{why}")
            out += ["", "Items:"]
        if not t["related"]:
            out.append("")
        for it in t["items"]:
            s = data["sources"][it["source"]]
            who = f"{s['speaker']} says: " if it["type"] == "claim" else ""
            label = f"claim ({it.get('kind', 'unknown')})" if it["type"] == "claim" else it["type"]
            n = s.get("interests", {}).get(it.get("interest"))
            sells = f" Sells: {it['interest']} ({n['kind']})." if n else ""
            out.append(f"- {label}: {who}{it['text']}{sells} [{it['source']}; {it['where']}]")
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
