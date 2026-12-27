#!/usr/bin/env python3
"""Build private reading packets from joined lines (join.py). Output holds script text: never commit it.
Usage: pack.py JOINDIR OUTDIR full|passages ID...   Views come from the video list on the youtube-video-list branch."""
import sys, csv, io, pathlib, subprocess, re
REPO = pathlib.Path(__file__).resolve().parents[4]
def show(p):
    return list(csv.DictReader(io.StringIO(subprocess.run(["git", "-C", str(REPO), "show", "bc24959b:" + p], capture_output=True, text=True, check=True).stdout)))
YA = "Work/content-creation/idea-bank/youtube-analysis/"
VID = {r["video_id"]: r for r in show(YA + "video-list.csv")}
MED = {r["handle"]: r["median_views_past_year"] for r in show(YA + "video-list-summary.csv")}
ST = {r["video_id"]: r for r in csv.DictReader(open(REPO / "Work/content-creation/idea-bank/queue/status.csv", encoding="utf-8"))}
def sec(t):
    s = 0
    for x in t.split(":"): s = s * 60 + int(x)
    return s
def mmss(s): return "%d:%02d" % divmod(s, 60)

join, out, mode = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2]), sys.argv[3]
out.mkdir(parents=True, exist_ok=True)
for v in sys.argv[4:]:
    rows = [l.split("\t") for l in (join / f"{v}.tsv").read_text(encoding="utf-8").splitlines()]
    end = sec(rows[-1][1])
    if mode == "full": keep = set(range(len(rows)))
    else:
        keep = set()
        for i, r in enumerate(rows):
            t = sec(r[1])
            if t <= 90 or t >= end - 60: keep.add(i)
            elif r[3].startswith(("Hook", "Re-hook")) or r[2].startswith(("Pivot:new topic", "Reverse")) or re.search("open loop|tease", r[4]):
                keep.update(range(max(0, i - 2), min(len(rows), i + 3)))
    a, b = VID.get(v, {}), ST.get(v, {})
    head = [f"id: {v}", f"title: {a.get('title') or b.get('title', '?')}", f"channel: {b.get('channel') or a.get('handle', '?')}",
            f"length: {mmss(end)}", f"views: {a.get('views', 'not in the video list')}", f"channel median views, past year: {MED.get(a.get('handle'), 'unknown')}",
            f"lines: {len(rows)}, shown: {len(keep)} ({mode})", "columns: line|time|" + ("move|function|devices|intensity|text" if mode == "full" else "function|text (function only on the lines that were picked)")]
    body, last = [], -1
    for i in sorted(keep):
        if i != last + 1: body.append("...")
        r = rows[i]; last = i
        if mode == "full": body.append("|".join([r[0], mmss(sec(r[1])), r[2], r[3], "" if r[4] == "-" else r[4], r[5], r[6]]))
        else:
            pick = r[3].startswith(("Hook", "Re-hook")) or r[2].startswith(("Pivot:new topic", "Reverse")) or re.search("open loop|tease", r[4])
            body.append("|".join([r[0], mmss(sec(r[1])), r[3] if pick else "", r[6]]))
    (out / f"{v}.txt").write_text("\n".join(head + [""] + body) + "\n", encoding="utf-8")
