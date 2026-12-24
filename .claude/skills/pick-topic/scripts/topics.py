#!/usr/bin/env python3
"""Candidate viewer questions from the idea bank, with plain counts. No scores.
Usage: topics.py [subject words]          list candidate questions
       topics.py --ideas ID ID ...        print those ideas in full
       topics.py --counts                 size of the bank"""
import sys, json, pathlib, collections
Q = pathlib.Path(__file__).resolve().parents[4] / "Work/content-creation/idea-bank/queue"
SKIP = {"-dwof7n7ELE", "DoPx2vGYkoA", "NjNHNa1R_OM"}
NOISE = {"Speaker background", "Creator business model"}
P = {p["id"]: p for p in json.loads((Q / "points-bank.json").read_text(encoding="utf-8")) if p["video"] not in SKIP}
O = json.loads((Q / "overlaps.json").read_text(encoding="utf-8"))
D = [d for d in O["disagreements"] if all(i in P for i in d["points"])]
voice = lambda ids: sorted({P[i]["voice"] for i in ids})
args = sys.argv[1:]
if args[:1] == ["--counts"]:
    print(f"ideas {len(P)} | videos {len({p['video'] for p in P.values()})} | creators {len(voice(P))} | question groups {len(O['groups'])} | listed disagreements {len(D)} (unchecked)")
elif args[:1] == ["--ideas"]:
    for i in args[1:]:
        p = P[i]; print(f"{i} | {p['voice']} | {p['topic']} | sells it: {'yes' if p['sells'] else 'no'} | {p['text']}")
else:
    words = [w.lower() for w in args]
    rows = []
    for g in O["groups"]:
        ids = [i for i in g["points"] if i in P]
        if len(ids) < 2 or all(P[i]["topic"] in NOISE for i in ids): continue
        hay = (g["question"] + " " + " ".join(P[i]["topic"] + " " + P[i]["text"] for i in ids)).lower()
        if words and not all(w[:6] in hay for w in words): continue
        dis = [d for d in D if set(d["points"]) & set(ids)]
        rows.append((len(voice(ids)), len(dis), g["question"], collections.Counter(P[i]["topic"] for i in ids).most_common(1)[0][0], ids, dis))
    # most creators first, then most listed disagreements; at most 3 questions per bank topic
    rows.sort(key=lambda r: (-r[0], -r[1], r[2])); per = collections.Counter(); n = 0
    for c, nd, q, t, ids, dis in rows:
        per[t] += 1
        if per[t] > 3 or c < 2: continue
        n += 1
        print(f"Q: {q}  [{t}] creators {c}: {', '.join(voice(ids))}")
        print("   ideas: " + " ".join(ids))
        for d in dis[:4]: print(f"   listed disagreement {d['points'][0]} / {d['points'][1]}: {d['differs']}")
        if n == (25 if words else 40): break
    print(f"{n} questions shown of {len(rows)} that match")
