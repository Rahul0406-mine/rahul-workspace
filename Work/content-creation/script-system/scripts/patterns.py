#!/usr/bin/env python3
"""Fill each section's share of time and count patterns across the study files.
Usage: patterns.py JOINDIR VIDEOSDIR OUT.md"""
import sys, re, pathlib, collections
join, vids, out = map(pathlib.Path, sys.argv[1:4])
def sec(t):
    s = 0
    for x in t.split(":"): s = s * 60 + int(x)
    return s
def cells(l): return [c.strip() for c in l.strip().strip("|").split("|")]
have = collections.defaultdict(dict); kind = {}; links = collections.Counter(); jobs = collections.defaultdict(list)
for f in sorted(vids.glob("*.md")):
    v = f.stem; txt = f.read_text(encoding="utf-8"); L = txt.splitlines()
    end = sec((join / f"{v}.tsv").read_text(encoding="utf-8").splitlines()[-1].split("\t")[1])
    meta = next(l for l in L if l.startswith(v + " |"))
    kind[v] = "interview" if re.search(r"\|\s*interview", meta) else "solo"
    part = None; rows = []
    for i, l in enumerate(L):
        if l.startswith("## "): part = l[3:].strip()
        elif l.startswith("|") and part == "Sections" and re.match(r"\|\s*\d", l): rows.append(i)
        elif l.startswith("|") and part == "Patterns":
            c = cells(l)
            if re.match(r"[OLTVWEX]-", c[0]): have[c[0].split()[0]][v] = c[1]
    starts = [sec(re.search(r"\d+(:\d\d)+", cells(L[i])[2])[0]) for i in rows]
    for n, i in enumerate(rows):
        c = cells(L[i])[:6]
        share = 100 * ((starts[n+1] if n+1 < len(starts) else end) - starts[n]) / end
        jobs[c[3].split(",")[0].split("/")[0].strip().lower()].append((v, share))
        L[i] = "| " + " | ".join(c + ["%d%%" % round(share)]) + " |"
    if rows:
        h = rows[0] - 2
        L[h] = "| " + " | ".join(cells(L[h])[:6] + ["share"]) + " |"; L[h+1] = "|" + "---|" * 7
    f.write_text("\n".join(L) + "\n", encoding="utf-8")
S = [v for v in kind if kind[v] == "solo"]; I = [v for v in kind if kind[v] == "interview"]
o = [f"# Pattern counts", "", f"{len(kind)} videos: {len(S)} solo, {len(I)} interview. Counts are made by patterns.py from each study file. No watch time exists, so a count says how often a creator does it, not that it works.",
     "", "## FIXED (only Rahul changes this section)", "None yet.", "", "| code | solo | of | interview | of | solo videos | interview videos |", "|" + "---|" * 7]
for c in sorted(have):
    s = [v for v in have[c] if v in S]; n = [v for v in have[c] if v in I]
    o.append(f"| {c} | {len(s)} | {len(S)} | {len(n)} | {len(I)} | {', '.join(s)} | {', '.join(n)} |")
o += ["", "## Share of time by section job", "", "| job | sections | videos | median share of a video |", "|---|---|---|---|"]
for j, x in sorted(jobs.items(), key=lambda k: -len(k[1])):
    per = collections.defaultdict(float)
    for v, s in x: per[v] += s
    m = sorted(per.values()); o.append(f"| {j} | {len(x)} | {len(per)} | {round(m[len(m)//2])}% |")
out.write_text("\n".join(o) + "\n", encoding="utf-8")
print(len(kind), len(S), len(I), {c: len(v) for c, v in have.items()})
