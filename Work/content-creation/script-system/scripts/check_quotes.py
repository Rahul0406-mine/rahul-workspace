#!/usr/bin/env python3
"""Fail if any file repeats 8 or more words in a row from a video, or holds a local path or token.
Usage: check_quotes.py JOINDIR FILE..."""
import sys, re, pathlib
W = lambda s: re.findall(r"[a-z0-9']+", s.lower().replace("’", "'"))
join = pathlib.Path(sys.argv[1]); grams = {}
for f in join.glob("*.tsv"):
    w = W(" ".join(l.split("\t")[6] for l in f.read_text(encoding="utf-8").splitlines()))
    for i in range(len(w) - 7): grams[tuple(w[i:i+8])] = f.stem
if not grams: sys.exit("no transcripts in " + str(join))
bad = 0
for p in sys.argv[2:]:
    t = pathlib.Path(p).read_text(encoding="utf-8"); w = W(t); i = 0
    while i < len(w) - 7:
        v = grams.get(tuple(w[i:i+8]))
        if v: print(p, v, "|", " ".join(w[i:i+8])); bad += 1; i += 8
        else: i += 1
    for m in re.finditer(r"(/home/\w+|~/Work|/tmp/|ghp_\w+|sk-[A-Za-z0-9]{20})", t): print(p, "PATH/TOKEN", m[0]); bad += 1
print("problems:", bad); sys.exit(1 if bad else 0)
