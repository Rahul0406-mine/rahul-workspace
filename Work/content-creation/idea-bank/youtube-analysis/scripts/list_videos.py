#!/usr/bin/env python3
"""List the long videos of each channel in creators.csv: titles, rough dates, views, lengths.

Metadata lists only. Never captions, thumbnails or video files. No login, no cookies.

  list_videos.py pull  --creators creators.csv --raw DIR     one channel at a time, resumable
  list_videos.py exact --ids ids.txt --save exact-full.json    exact date, length and views, one video at a time
  list_videos.py build --creators creators.csv --raw DIR --out DIR [--exact exact.json]
"""
import argparse, csv, datetime as dt, json, pathlib, random, statistics, subprocess, sys, time

TABS = {"videos": "Videos", "streams": "Live"}
BLOCK = ("429", "too many requests", "not a bot", "sign in to confirm", "http error 403", "captcha")
STEPS = (300, 1500, 5000)          # list this many, go deeper only when needed
LONG, SHORT_LONG = 180, 480        # over 3 minutes; 3 to 8 minutes is counted apart
KEEP_DAYS, MIN_LONG = 730, 20      # rows kept: under 2 years, or the newest 20 long videos
DAY = 86400

def rows(path):
    return list(csv.DictReader(open(path, encoding="utf-8")))

def ytdlp(url, end):
    cmd = ["yt-dlp", "--ignore-config", "--no-update", "--flat-playlist", "--no-cookies",
           "--no-cookies-from-browser", "--sleep-requests", "1.5", "--retries", "1",
           "--extractor-retries", "0", "--extractor-args", "youtubetab:approximate_date",
           "-I", f"1:{end}", "-J", url]
    try:
        r = subprocess.run(cmd, text=True, capture_output=True, timeout=900)
    except subprocess.TimeoutExpired:
        return None, "timed out"
    err = " ".join(l for l in r.stderr.splitlines() if l.startswith("ERROR"))[:300]
    try:
        data = json.loads(r.stdout)
    except ValueError:
        data = None
    return data, err

def pull_tab(base, tab, now):
    for end in STEPS:
        data, err = ytdlp(f"{base}/{tab}", end)
        low = err.lower()
        if any(b in low for b in BLOCK):
            return {"state": "blocked", "error": err}
        if "does not have a" in low and "tab" in low:
            return {"state": "no tab", "entries": []}
        if err or not data:
            return {"state": "failed", "error": err or "no data"}
        ent = [e for e in data.get("entries") or [] if e]
        last = ent[-1].get("timestamp") if ent else None
        if len(ent) < end or (last and last < now - KEEP_DAYS * DAY):
            break
        time.sleep(random.uniform(5, 9))
    keys = ("id", "title", "duration", "view_count", "timestamp", "live_status", "availability")
    return {"state": "ok", "channel_id": data.get("channel_id"), "handle": data.get("uploader_id"),
            "listed": len(ent), "whole_tab": len(ent) < end,
            "entries": [{k: e.get(k) for k in keys} for e in ent]}

def pull(a):
    raw = pathlib.Path(a.raw); raw.mkdir(parents=True, exist_ok=True)
    retried = stopped = False
    for n, c in enumerate(rows(a.creators), 1):
        f = raw / (c["handle"].lstrip("@") + ".json")
        if f.exists() and not any(t["state"] in ("blocked", "failed") for t in json.load(open(f))["tabs"].values()):
            continue
        rec = {"handle": c["handle"], "pulled": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"), "tabs": {}}
        for tab in TABS:
            if stopped:
                rec["tabs"][tab] = {"state": "blocked", "error": "not tried, YouTube blocked earlier"}; continue
            got = pull_tab(c["url"].rstrip("/"), tab, time.time())
            if got["state"] == "blocked" and not retried:
                retried = True
                print("BLOCKED, waiting 20 minutes, then one retry:", got["error"], flush=True)
                time.sleep(1200)
                got = pull_tab(c["url"].rstrip("/"), tab, time.time())
            if got["state"] == "blocked":
                stopped = True
                print("BLOCKED again, the rest is marked as failed", flush=True)
            rec["tabs"][tab] = got
            if not stopped: time.sleep(random.uniform(5, 9))
        json.dump(rec, open(f, "w"), ensure_ascii=False)
        print(n, c["handle"], {t: (v["state"], v.get("listed")) for t, v in rec["tabs"].items()}, flush=True)

def exact(a):
    save = pathlib.Path(a.save); got = json.load(open(save)) if save.exists() else {}
    for i in open(a.ids).read().split():
        if i in got: continue
        r = subprocess.run(["yt-dlp", "--ignore-config", "--no-update", "--no-cookies", "--no-cookies-from-browser",
            "--skip-download", "--ignore-no-formats-error", "--retries", "1", "--extractor-retries", "0", "--print",
            "%(.{id,title,upload_date,duration,view_count,availability,live_status})j", "https://www.youtube.com/watch?v=" + i],
            text=True, capture_output=True, timeout=300)
        if any(b in r.stderr.lower() for b in BLOCK):
            print("BLOCKED, stopping at", i, r.stderr[-250:]); break
        got[i] = json.loads(r.stdout) if r.stdout.strip() else {"error": r.stderr[-250:]}
        json.dump(got, open(save, "w"), ensure_ascii=False, indent=1)
        time.sleep(random.uniform(6, 10))
    print(len(got), "read")

def build(a):
    out, raw = pathlib.Path(a.out), pathlib.Path(a.raw)
    exact = json.load(open(a.exact)) if a.exact else {}
    creators, listing, summary, seen, dup = rows(a.creators), [], [], {}, 0
    for c in creators:
        f = raw / (c["handle"].lstrip("@") + ".json")
        rec = json.load(open(f)) if f.exists() else {"pulled": "", "tabs": {t: {"state": "failed", "error": "not pulled"} for t in TABS}}
        now = dt.datetime.fromisoformat(rec["pulled"]) if rec["pulled"] else None
        vids = []
        for tab, name in TABS.items():
            for e in rec["tabs"][tab].get("entries", []):
                if e["id"] in seen: dup += 1; continue
                seen[e["id"]] = 1
                x = exact.get(e["id"])
                # yt-dlp counts "1 year ago" back from the pull time rounded to the nearest day, so undo that rounding
                rounded = (now + dt.timedelta(hours=12)).date()
                day = dt.date.fromisoformat(x) if x else (now.date() - (rounded - dt.datetime.fromtimestamp(e["timestamp"], dt.timezone.utc).date()) if e["timestamp"] else None)
                vids.append({"handle": c["handle"], "video_id": e["id"], "title": e["title"], "link": "https://www.youtube.com/watch?v=" + e["id"],
                    "tab": name, "length_seconds": "" if e["duration"] is None else int(e["duration"]),
                    "views": "" if e["view_count"] is None else e["view_count"], "date": day or "",
                    "date_kind": "exact" if x else ("approximate" if day else ""), "pulled_at": rec["pulled"],
                    "note": ", ".join(v for v in (e.get("live_status"), e.get("availability")) if v and v not in ("was_live", "not_live", "public"))})
        age = lambda v: (now.date() - v["date"]).days if v["date"] else None
        vids.sort(key=lambda v: str(v["date"]), reverse=True)
        is_long = lambda v: v["length_seconds"] != "" and v["length_seconds"] > LONG
        newest_long = {v["video_id"] for v in [v for v in vids if is_long(v)][:MIN_LONG]}
        keep = [v for v in vids if age(v) is None or age(v) < KEEP_DAYS or v["video_id"] in newest_long]
        listing += keep
        year = [v for v in vids if is_long(v) and age(v) is not None and age(v) < 365]
        views = [v["views"] for v in year if v["views"] != ""]
        states = {t: rec["tabs"][t]["state"] for t in TABS}
        bad = [TABS[t] for t, s in states.items() if s in ("failed", "blocked")]
        est = c["past_year_uploads_rough"]
        summary.append({"handle": c["handle"], "name": c["name"],
            "status": "failed" if len(bad) == 2 else "part failed: " + bad[0] if bad else "empty" if not vids else "listed",
            "long_past_year": len(year) if len(bad) < 2 else "",
            "of_which_3_to_8_min": sum(v["length_seconds"] <= SHORT_LONG for v in year) if len(bad) < 2 else "",
            "of_which_live": sum(v["tab"] == "Live" for v in year) if len(bad) < 2 else "",
            "median_views_past_year": int(statistics.median(views)) if views else "",
            "newest_upload": vids[0]["date"] if vids else "", "newest_date_kind": vids[0]["date_kind"] if vids else "",
            "videos_seen": len(vids), "rows_in_list": len(keep),
            "no_length": sum(v["length_seconds"] == "" for v in vids), "no_date": sum(v["date"] == "" for v in vids),
            "estimate_past_year": est, "error": "; ".join(rec["tabs"][t].get("error", "") for t in TABS if rec["tabs"][t].get("error"))})
    for name, data in (("video-list.csv", listing), ("video-list-summary.csv", summary)):
        with open(out / name, "w", newline="", encoding="utf-8") as fh:
            w = csv.DictWriter(fh, fieldnames=list(data[0]), lineterminator="\n"); w.writeheader(); w.writerows(data)
    ids = [v["video_id"] for v in listing]
    assert len(ids) == len(set(ids)) and len(summary) == len(creators)
    print(len(listing), "rows,", len(summary), "channels,", dup, "repeats across tabs or channels dropped")

p = argparse.ArgumentParser(); s = p.add_subparsers(dest="cmd", required=True)
for n in ("pull", "build"):
    q = s.add_parser(n); q.add_argument("--creators", required=True); q.add_argument("--raw", required=True)
    if n == "build": q.add_argument("--out", required=True); q.add_argument("--exact")
q = s.add_parser("exact"); q.add_argument("--ids", required=True); q.add_argument("--save", required=True)
a = p.parse_args(); {"pull": pull, "exact": exact, "build": build}[a.cmd](a)
