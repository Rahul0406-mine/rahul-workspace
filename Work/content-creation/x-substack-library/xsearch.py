#!/usr/bin/env python3
"""X Articles collector on my own Orca tab (--page, never the active tab). Usage: xsearch.py <page-id> <segment> "query"... ; logs raw per query, rows in xarticles.jsonl (deduped by url, resumable)."""
import sys, os, json, time, random, subprocess, urllib.parse, hashlib, datetime, re
L = os.path.dirname(os.path.abspath(__file__))
page, seg = sys.argv[1:3]
JS = open(f"{L}/ext.js").read()
seen = set()
if os.path.exists(f"{L}/xarticles.jsonl"):
    seen = {json.loads(l)["url"] for l in open(f"{L}/xarticles.jsonl")}
def sh(a): return subprocess.run(a, capture_output=True, text=True, timeout=90).stdout
def num(m, w):
    x = re.search(r"([\d,]+) " + w, m or "")
    return int(x[1].replace(",", "")) if x else None
for q in sys.argv[3:]:
    full = q + " url:x.com/i/article min_faves:" + os.environ.get("MINFAVES", "30")
    U = "https://x.com/search?q=" + urllib.parse.quote(full) + "&src=typed_query&f=top"
    sh(["orca", "goto", "--url", U, "--page", page]); time.sleep(random.uniform(6, 9))
    got = {}
    for i in range(int(os.environ.get("SCROLLS", "4"))):
        out = sh(["orca", "eval", "--expression", JS, "--page", page, "--expect-url", U]).strip()
        try: items = json.loads(out)
        except Exception: items = []
        for it in items:
            if it["url"] and " Article" in it["text"]: got[it["url"]] = it
        sh(["orca", "eval", "--expression", "window.scrollBy(0, 2200)", "--page", page, "--expect-url", U])
        time.sleep(random.uniform(3, 6))
    now = datetime.datetime.now().isoformat(timespec="seconds")
    h = hashlib.sha1(q.encode()).hexdigest()[:10]
    json.dump({"query": full, "when": now, "items": list(got.values())}, open(f"{L}/raw/x-{h}.json", "w"), indent=1)
    new = 0
    for u, it in got.items():
        if u in seen: continue
        seen.add(u); new += 1
        m = it["metrics"]; t = it["text"].split("\n")
        k = t.index(" Article") if " Article" in t else 3
        row = {"type": "x-article", "when": now, "query": q, "segment": seg, "url": u.split("?")[0],
               "writer": t[0], "handle": t[1] if len(t) > 1 else None, "date": t[3] if len(t) > 3 else None,
               "title": t[k + 1] if len(t) > k + 1 else None, "replies": num(m, "repl"), "reposts": num(m, "repost"),
               "likes": num(m, "like"), "bookmarks": num(m, "bookmark"), "views": num(m, "view"), "raw_file": f"raw/x-{h}.json"}
        open(f"{L}/xarticles.jsonl", "a").write(json.dumps(row) + "\n")
    print(f"{len(got)} articles, {new} new: {q}", flush=True)
    time.sleep(random.uniform(8, 14))
