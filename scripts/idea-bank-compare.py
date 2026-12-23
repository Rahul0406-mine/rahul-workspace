#!/usr/bin/env python3
"""Lay two results of the same video side by side: what the new one lost, and what each cost in tokens. No calls to Claude.

  idea-bank-compare.py VIDEOID OLD_TREE NEW_TREE [--local FOLDER] [--out FILE]

A tree is a folder that holds Work/condensed and Work/content-creation. --local is the queue folder with VIDEOID/transcript.txt:
with it, a lost number is marked as said in the video or not. The report holds no script text.
Two runs of the same way also differ, so read each difference: lost, wrong, or only worded differently.
"""
import argparse, collections, csv, importlib.util, json, math, pathlib, re, sys

spec = importlib.util.spec_from_file_location("queue_script", pathlib.Path(__file__).resolve().with_name("idea-bank-queue.py"))
sys.dont_write_bytecode = True; Q = importlib.util.module_from_spec(spec); spec.loader.exec_module(Q)
GROUPS = (("Condense", ("1-condense",)), ("Second check of the condensed file", ("1-check",)), ("Names and numbers", ("2-",)), ("Points and topics", ("3-",)), ("Comparing with the bank", ("4-",)), ("Emotion tags", ("5-",)))
strip = lambda t: re.sub(Q.TS, " ", re.sub(r"\[[^\]]*\]", " ", t))
times = lambda t: [Q.secs(x) for x in re.findall(Q.TS, t)]
values = lambda t: {(v, m): w for v, m, _, w in Q.numbers(Q.bare(strip(t)))[0] if w.lower() != "one"}
show = lambda t, n=150: t if len(t) <= n else t[:n].rsplit(" ", 1)[0] + " ..."


def rows(path): return list(csv.DictReader(open(path, encoding="utf-8"))) if path.exists() else []


def read(tree, vid):
    b = tree / "Work/content-creation/idea-bank"; src = json.loads((b / "topic-map.json").read_text(encoding="utf-8"))["sources"].get(vid)
    if not src: sys.exit(f"{vid} is not in the topic map of {tree}")
    text = (tree / src["file"]).read_text(encoding="utf-8")
    return dict(lines=list(Q.body_lines(text)[0].values()), points=[p for p in json.loads((b / "queue/points-bank.json").read_text(encoding="utf-8")) if p["video"] == vid],
                names=[r for r in rows(b / "queue/name-check.csv") if r["video_id"] == vid], usage=[r for r in rows(b / "queue/usage.csv") if r["video_id"] == vid],
                tags=[l.rstrip("\n").split("\t") for l in open(tree / f"Work/content-creation/emotion-analysis/tags/{vid}.tsv", encoding="utf-8")][1:])


def lost(old, new, names, said):
    """Numbers, names and moments of the old texts that no new text holds, each with the old text it stood in."""
    have, low, T = set().union(*map(values, new)), " ".join(new).lower(), [x for t in new for x in times(t)]; N, M, S = [], [], []
    for t in old:
        N += [(w, t, "" if said is None else "said in the video" if v in said else "not found in the script of the video") for (v, m), w in values(t).items() if (v, m) not in have]
        M += [(n, t, "") for n in names if n in strip(t) and n.lower() not in low]
        if (x := times(t)) and not any(abs(a - b) <= 15 for a in x for b in T): S.append((Q.clock(x[0]), t, ""))
    return N, M, S


def match(old, new):
    """For each old point: the share of its words, rare ones weighing more, that new points around the same moment hold (at most two together), and the best of them."""
    stem = Q.Search.stem; B = [set(stem(p["text"])) for p in old + new]; df = collections.Counter(x for b in B for x in b); w = lambda s: sum(math.log(1 + len(B) / df[x]) for x in s); out = []
    for k, p in enumerate(old):
        a, t = B[k], times(p["text"]); score = lambda b: w(a & b) / (w(a) or 1)
        C = sorted(((score(b), any(abs(x - y) <= 20 for x in t for y in times(q["text"])), b, q) for b, q in zip(B[len(old):], new)), key=lambda c: (c[0] + 0.15 * c[1]), reverse=True)
        near = [c for c in C if c[1]][:2]; both = score(set().union(*(c[2] for c in near))) if near else 0
        out.append((p, max(both, C[0][0] if C else 0), bool(near), C[0][3] if C else None, bool(C) and (both >= 0.5 or C[0][0] >= 0.6)))
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("video"); ap.add_argument("old", type=pathlib.Path); ap.add_argument("new", type=pathlib.Path); ap.add_argument("--local", type=pathlib.Path); ap.add_argument("--out", type=pathlib.Path); a = ap.parse_args()
    O, N, tb = read(a.old, a.video), read(a.new, a.video), Q.table; said = None
    if a.local and (a.local / a.video / "transcript.txt").exists(): Q.LOCAL = a.local; said = {v for v, *_ in Q.numbers(Q.spoken(a.video))[0]}
    names = sorted({r["written"] for r in O["names"] if r["kind"] in ("person", "company", "tool") and r["written"]}); short = []
    t = f"# Old against new: {a.video}\n\nCounted by a script. A difference is not yet a fault: two runs of the same way also differ. Read the lists and sort them into lost, wrong, or worded differently.\n\n## FIXED (only Rahul changes this section)\nNone yet.\n\n"
    for what, old, new in (("Condensed file", O["lines"], N["lines"]), ("Points", [p["text"] for p in O["points"]], [p["text"] for p in N["points"]])):
        L = lost(old, new, names, said); t += f"## {what}\n{len(old)} old, {len(new)} new. Missing in the new one: {len(L[0])} numbers, {len(L[1])} names, {len(L[2])} moments (nothing within 15 seconds).\n\n"
        short.append(f"{what}: {len(old)} old, {len(new)} new; missing {len(L[0])} numbers, {len(L[1])} names, {len(L[2])} moments")
        for kind, X in zip(("Number", "Name", "Moment"), L):
            if X: t += tb([kind, "Old text", "Note"], [[x, show(y), z] for x, y, z in X]) + "\n"
    M = match(O["points"], N["points"]); bad = [m for m in M if not m[4]]
    t += f"## Old points without a clear match\n{len(bad)} of {len(M)}. The share is how much of the old point's words the closest new points hold.\n\n" + (tb(["Old point", "Share", "Closest new point"], [[f"{p['id']}: {show(p['text'], 220)}", f"{s:.0%}", show(q["text"], 220) if q else "none"] for p, s, _, q, _ in bad]) if bad else "") + "\n"
    short.append(f"old points without a clear match: {len(bad)} of {len(M)}")
    c = lambda R, k: sum(r["status"] == k for r in R); t += "## Names, tools and numbers\n" + tb(["", "Rows", "Of them numbers", "Confirmed", "Corrected", "Not settled"], [[n, len(R["names"]), sum(r["kind"] == "number" for r in R["names"]), *(c(R["names"], k) for k in ("confirmed", "corrected", "not settled"))] for n, R in (("Old", O), ("New", N))]) + "\n"
    A, B = O["tags"], N["tags"]; t += "## Emotion tags\n"
    if [r[:2] for r in A] != [r[:2] for r in B]: t += f"The lines differ ({len(A)} old, {len(B)} new), so they cannot be laid side by side.\n\n"; short.append("emotion tags: the lines differ")
    else:
        H = ["Move", "Function", "Devices", "Stance", "Feeling", "Intensity"]; main_part = lambda x, k: x.split(":")[0] if k < 2 else x
        same = [sum(x[k + 2] == y[k + 2] for x, y in zip(A, B)) for k in range(6)]; first = [sum(main_part(x[k + 2], k) == main_part(y[k + 2], k) for x, y in zip(A, B)) for k in range(6)]; n = len(A) or 1; D = [(x, y) for x, y in zip(A, B) if x != y]
        t += f"{len(D)} of {len(A)} lines differ somewhere.\n\n" + tb(["Column", "Same", "Same main tag"], [[h, f"{same[k] / n:.0%}", f"{first[k] / n:.0%}"] for k, h in enumerate(H)]) + "\n"
        t += tb(["Line", "Time", "Old", "New"], [[x[0], x[1], "; ".join(u for u, v in zip(x[2:], y[2:]) if u != v), "; ".join(v for u, v in zip(x[2:], y[2:]) if u != v)] for x, y in D]) + "\n"; short.append("emotion tags the same: " + ", ".join(f"{h.lower()} {same[k] / n:.0%}" for k, h in enumerate(H)))
    num = lambda R, k: sum(int(r.get(k) or 0) for r in R); inn = lambda R: num(R, "input_tokens"); rec = lambda R: f"{num(R, 'cache_written_tokens'):,}" if R and all(r.get("cache_written_tokens") for r in R) else "not recorded" if R else "0"
    cells = lambda R: [len(R), f"{inn(R):,}", rec(R), f"{num(R, 'cached_input_tokens'):,}", f"{num(R, 'output_tokens'):,}"]; T = []
    for g, starts in GROUPS:
        for n, R in (("old", O["usage"]), ("new", N["usage"])): T.append([g, n, *cells([r for r in R if r["step"].startswith(starts)])])
    no4 = lambda R: [r for r in R if not r["step"].startswith("4-")]
    for g, f in (("All without comparing", no4), ("All", list)):
        for n, R in (("old", O["usage"]), ("new", N["usage"])): T.append([g, n, *cells(f(R))])
        x, y = f(O["usage"]), f(N["usage"]); cut = lambda p, q: f"{1 - q / p:.0%} less" if p else "no old figure"
        short.append(f"{g.lower()}: new input {inn(x):,} to {inn(y):,} ({cut(inn(x), inn(y))}), output {num(x, 'output_tokens'):,} to {num(y, 'output_tokens'):,} ({cut(num(x, 'output_tokens'), num(y, 'output_tokens'))}), read from the cache {num(x, 'cached_input_tokens'):,} to {num(y, 'cached_input_tokens'):,}")
    t += "## Tokens\nNew input includes what was written to the cache. Redone answers are counted with their step.\n\n" + tb(["Step", "", "Calls", "New input", "Of it written to the cache", "Read from the cache", "Output"], T)
    if a.out: a.out.write_text(t, encoding="utf-8"); print("\n".join(short) + f"\nfull comparison: {a.out}")
    else: print(t)


if __name__ == "__main__": main()
