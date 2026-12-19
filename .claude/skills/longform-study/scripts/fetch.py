#!/usr/bin/env python3
"""Fetch metadata, captions and a low-res video per YouTube id, then write timed transcript and pacing.

  python3 fetch.py ID [ID ...]
Writes references/long-form/media/<id>/ (gitignored): info.json, subs, video.mp4, transcript.txt, pacing.json
No browser cookies are ever used.
"""
import json, re, subprocess as sp, sys
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor

ROOT = Path(__file__).resolve().parents[4] / "Work/content-creation/references/long-form/media"


def run(*a):
    return sp.run([str(x) for x in a], capture_output=True, text=True, errors="ignore")


def ts(s):
    return f"{int(s)//60:02d}:{int(s)%60:02d}"


def one(i):
    d = ROOT / i
    d.mkdir(parents=True, exist_ok=True)
    url = f"https://www.youtube.com/watch?v={i}"
    base = ["yt-dlp", "--ignore-config", "--no-playlist", "--js-runtimes", "node"]
    if not (d / "video.mp4").exists():
        r = run(*base, "--write-info-json", "-f", "bv*[height<=240]/b[height<=360]",
                "--merge-output-format", "mp4", "-o", d / "video.%(ext)s", url)
        (d / "dl.log").write_text(r.stdout + r.stderr)
    if not (d / "video.info.json").exists():
        return i, "FAIL " + (d / "dl.log").read_text()[-300:]
    info = json.loads((d / "video.info.json").read_text())
    if not list(d.glob("*.json3")):
        lang = (info.get("language") or "en").split("-")[0]
        run(*base, "--skip-download", "--write-subs", "--write-auto-subs", "--sub-langs",
            f"{lang}-orig,{lang},en-orig,en", "--sub-format", "json3", "-o", d / "video.%(ext)s", url)
    subs = sorted(d.glob("*.json3"), key=lambda p: ("orig" not in p.name, p.name))
    words = []
    if subs:
        for e in json.loads(subs[0].read_text()).get("events", []):
            t0 = e.get("tStartMs", 0) / 1000
            for s in e.get("segs") or []:
                w = s.get("utf8", "").strip()
                if w:
                    words.append((t0 + s.get("tOffsetMs", 0) / 1000, w))
    lines, buf, start = [], [], 0
    for t, w in words:
        if not buf:
            start = t
        buf.append(w)
        if t - start > 8 or (re.search(r"[.?!]$", w) and t - start > 3):
            lines.append(f"[{ts(start)}] {' '.join(buf)}")
            buf = []
    if buf:
        lines.append(f"[{ts(start)}] {' '.join(buf)}")
    (d / "transcript.txt").write_text("\n".join(lines) + "\n")

    dur = info.get("duration") or 1
    v = d / "video.mp4"
    cuts = []
    if v.exists():
        r = run("ffmpeg", "-threads", "2", "-i", v, "-an", "-vf", "select='gt(scene,0.25)',showinfo", "-f", "null", "-")
        for t in map(float, re.findall(r"pts_time:([\d.]+)", r.stderr)):
            if t > 0.2 and (not cuts or t - cuts[-1] > 0.4):
                cuts.append(t)
    rate = lambda a, b: round(sum(a <= c < b for c in cuts) / (max(min(b, dur) - a, 1) / 60), 1)
    text = " ".join(w for _, w in words)
    low = text.lower()
    count = lambda p: round(len(re.findall(p, low)) / (dur / 60), 2)
    p = {
        "id": i, "title": info.get("title"), "channel": info.get("channel"), "upload_date": info.get("upload_date"),
        "duration": ts(dur), "views": info.get("view_count"), "likes": info.get("like_count"),
        "chapters": [f"{ts(c['start_time'])} {c['title']}" for c in info.get("chapters") or []],
        "captions": subs[0].name if subs else None,
        "words_per_min": round(len(text.split()) / (dur / 60)),
        "cuts_per_min": rate(0, dur), "cuts_per_min_first_30s": rate(0, 30),
        "cuts_per_min_by_quarter": [rate(dur * q / 4, dur * (q + 1) / 4) for q in range(4)],
        "longest_shot_s": round(max(b - a for a, b in zip([0, *cuts], [*cuts, dur]))),
        "per_min": {"you": count(r"\byou(r|'re)?\b"), "i": count(r"\bi('m|'ve|'ll)?\b"),
                    "questions": round(text.count("?") / (dur / 60), 2),
                    "filler": count(r"\b(um|uh|like|you know|i mean|okay|all right|right|so)\b"),
                    "but_so_now": count(r"\b(but|now|so here|here's)\b")},
    }
    (d / "pacing.json").write_text(json.dumps(p, indent=1))
    return i, f"ok {p['channel']} | {p['title']} | {p['duration']} | captions={p['captions']}"


with ThreadPoolExecutor(3) as ex:
    for i, r in ex.map(one, sys.argv[1:]):
        print(i, r, flush=True)
