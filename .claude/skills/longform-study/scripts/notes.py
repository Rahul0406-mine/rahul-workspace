#!/usr/bin/env python3
"""Render videos/<creator>-<id>.md from media/<id>/pacing.json, transcript.txt and analysis.json (hand-written reads)."""
import json, re
from pathlib import Path

R = Path(__file__).resolve().parents[4] / "Work/content-creation/references/long-form"
A = json.loads((R / "analysis.json").read_text())
index = []
for i, a in A.items():
    m = R / "media" / i
    p = json.loads((m / "pacing.json").read_text())
    lines = (m / "transcript.txt").read_text().splitlines()
    sec = lambda l: int(l[1:3]) * 60 + int(l[4:6])
    opening = [l for l in lines if sec(l) < 35]
    slug = re.sub(r"\W+", "-", p["channel"].lower()).strip("-")
    name = f"{slug}-{i}.md"
    out = [f"# {p['title']}", "",
           f"{p['channel']} · {p['duration']} · {p['views']:,} views · https://youtu.be/{i} · uploaded {p['upload_date']}", "",
           "## Numbers",
           f"- {p['words_per_min']} words a minute; {p['cuts_per_min']} detected cuts a minute ({p['cuts_per_min_first_30s']} in the first 30s; by quarter {p['cuts_per_min_by_quarter']}); longest detected shot {p['longest_shot_s']}s.",
           "- Per minute: " + ", ".join(f"{k} {v}" for k, v in p["per_min"].items()) + ".",
           "", "## Opening, verbatim (auto captions)", *[f"> {l}  " for l in opening], "",
           "## Read", f"- **Promise:** {a['promise']}", f"- **Loops and re-hooks:** {a['loops']}",
           f"- **Spine:** {a['spine']}", f"- **Ending and calls to action:** {a['end']}", f"- **Steal:** {a['steal']}"]
    if a.get("weak"):
        out.append(f"- **Weak spot:** {a['weak']}")
    if p["chapters"]:
        out += ["", "## Chapters", *[f"- {c}" for c in p["chapters"]]]
    (R / "videos" / name).write_text("\n".join(out) + "\n")
    index.append((p["channel"], p["duration"], p["views"], p["words_per_min"], p["cuts_per_min"], p["title"], name))
index.sort(key=lambda x: (x[0], x[5]))
(R / "videos/INDEX.md").write_text("# Videos\n\n| Channel | Length | Views | Words/min | Cuts/min | Video |\n|---|---|---|---|---|---|\n" +
    "".join(f"| {c} | {d} | {v:,} | {w} | {k} | [{t.replace('|', '-')}]({n}) |\n" for c, d, v, w, k, t, n in index))
print(len(index), "notes")
