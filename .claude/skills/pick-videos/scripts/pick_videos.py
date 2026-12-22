#!/usr/bin/env python3
"""Pick videos that beat a creator's own usual views. Reads local files only."""
import argparse, csv, datetime as dt, json, pathlib, statistics, sys

def first(row, *keys):
    for k in keys:
        if row.get(k) not in (None, "", "NA"):
            return row[k]
    return None

def seconds(v):
    if v is None:
        return None
    try:
        total = 0.0
        for part in str(v).split(":"):
            total = total * 60 + float(part)
        return total
    except ValueError:
        return None

def day(v):
    if v is None:
        return None
    s = str(v).strip()[:10]
    for fmt in ("%Y-%m-%d", "%Y%m%d"):
        try:
            return dt.datetime.strptime(s if "-" in s else s[:8], fmt).date()
        except ValueError:
            pass
    return None

def number(v):
    try:
        return int(float(str(v).replace(",", "")))
    except (TypeError, ValueError):
        return None

def load(path):
    p = pathlib.Path(path)
    if p.is_dir():
        return [r for f in sorted(p.rglob("*.info.json")) for r in load(f)]
    text = p.read_text(encoding="utf-8-sig")
    if p.suffix == ".csv":
        return list(csv.DictReader(text.splitlines()))
    if p.suffix in (".jsonl", ".ndjson"):
        return [json.loads(l) for l in text.splitlines() if l.strip()]
    data = json.loads(text)
    if isinstance(data, dict):
        data = data.get("entries") or data.get("videos") or [data]
    return data

def normalise(r):
    url = first(r, "webpage_url", "url", "link")
    length = seconds(first(r, "duration", "length", "seconds"))
    short = bool(url) and ("/shorts/" in url or "instagram.com/reel" in url)
    kind = "short" if short or (length is not None and length <= 180) else "long" if length is not None else "unknown length"
    return dict(creator=first(r, "creator", "channel", "uploader") or "unknown creator", kind=kind,
                title=str(first(r, "title") or "(no title)").replace("\n", " ").replace("|", "/"),
                url=url, views=number(first(r, "views", "view_count")),
                date=day(first(r, "date", "upload_date", "published")))

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("files", nargs="+")
    ap.add_argument("--top", type=int, default=3)
    ap.add_argument("--average", type=int, default=2)
    ap.add_argument("--min-score", type=float, default=1.5)
    ap.add_argument("--min-age-days", type=int, default=14)
    ap.add_argument("--window", type=int, default=20)
    ap.add_argument("--min-group", type=int, default=8)
    ap.add_argument("--asof", type=dt.date.fromisoformat, default=dt.date.today())
    ap.add_argument("--out")
    ap.add_argument("--urls")
    a = ap.parse_args()

    groups, skipped, young, seen = {}, [], [], set()
    for v in (normalise(r) for f in a.files for r in load(f)):
        if v["url"] and v["url"] in seen:
            continue
        seen.add(v["url"])
        missing = [k for k in ("url", "views", "date") if v[k] is None]
        if missing:
            skipped.append(f"{v['title']}: no {', '.join(missing)}")
        elif (a.asof - v["date"]).days < a.min_age_days:
            young.append(f"{v['title']} ({v['date']})")
        else:
            groups.setdefault((v["creator"], v["kind"]), []).append(v)

    lines = ["# Video picks", "", f"View counts judged as of {a.asof}. Score is views divided by the usual views of the videos published around the same time.", ""]
    urls = []
    for (creator, kind), vids in sorted(groups.items()):
        lines += [f"## {creator}, {kind} ({len(vids)} usable)", ""]
        if len(vids) < a.min_group:
            lines += [f"Too few to judge (need {a.min_group}). No picks.", ""]
            continue
        if len(vids) - 1 <= a.window:
            lines += [f"Only {len(vids)} videos, so each one is compared with all the others and age is not adjusted: older videos may score higher.", ""]
        vids.sort(key=lambda v: v["date"])
        for i, v in enumerate(vids):
            near = sorted((j for j in range(len(vids)) if j != i),
                          key=lambda j: abs((vids[j]["date"] - v["date"]).days))[:a.window]
            v["usual"] = statistics.median(vids[j]["views"] for j in near)
            v["n"] = len(near)
            v["score"] = v["views"] / v["usual"] if v["usual"] else 0
        top = [v for v in sorted(vids, key=lambda v: -v["score"]) if v["score"] >= a.min_score][:a.top]
        avg = sorted((v for v in vids if v not in top and 0.75 <= v["score"] <= 1.25),
                     key=lambda v: abs(v["score"] - 1))[:a.average]
        if not top:
            lines += [f"Nothing reached {a.min_score} times usual. No picks.", ""]
            continue
        lines += ["| Pick | Title | Date | Views | Why | Link |", "|---|---|---|---|---|---|"]
        for label, v in [("standout", v) for v in top] + [("average, to compare", v) for v in avg]:
            why = f"{v['score']:.1f} times usual ({v['usual']:,.0f}, median of {v['n']} nearby)"
            lines.append(f"| {label} | {v['title']} | {v['date']} | {v['views']:,} | {why} | {v['url']} |")
            urls.append(v["url"])
        lines.append("")
    for heading, items in (("Too new to judge", young), ("Skipped, data missing", skipped)):
        if items:
            lines += [f"## {heading}", ""] + [f"- {x}" for x in items] + [""]

    text = "\n".join(lines)
    if a.out:
        pathlib.Path(a.out).write_text(text, encoding="utf-8")
    else:
        sys.stdout.write(text)
    if a.urls:
        pathlib.Path(a.urls).write_text("".join(u + "\n" for u in urls), encoding="utf-8")
    print(f"{len(urls)} picked", file=sys.stderr)

if __name__ == "__main__":
    main()
