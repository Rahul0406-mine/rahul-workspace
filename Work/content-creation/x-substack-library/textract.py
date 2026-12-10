#!/usr/bin/env python3
"""Tavily extract for chosen urls; saves full text to articles/<id>.md and the raw response to raw/. Usage: textract.py file.json score_key threshold"""
import sys, os, json, re, hashlib, datetime, urllib.request
L = os.path.dirname(os.path.abspath(__file__))
src, thr = sys.argv[1], float(sys.argv[2])
d = json.load(open(src))
rows = d["b2b-sales-agency"] if isinstance(d, dict) else d
rows = [r for r in rows if r.get("score_in_topic", r.get("score", 0)) >= thr]
key = os.environ["TAVILY_API_KEY"]
urls = [r["url"] for r in rows]
meta = {r["url"]: r for r in rows}
print(len(urls), "to extract")
for i in range(0, len(urls), 5):
    b = urls[i:i+5]
    req = urllib.request.Request("https://api.tavily.com/extract", json.dumps({"urls": b, "format": "markdown", "extract_depth": "advanced"}).encode(),
        {"Authorization": "Bearer " + key, "Content-Type": "application/json"})
    r = json.load(urllib.request.urlopen(req, timeout=120))
    h = hashlib.sha1("".join(b).encode()).hexdigest()[:10]
    json.dump({"when": datetime.datetime.now().isoformat(timespec="seconds"), "urls": b, "response": r}, open(f"{L}/raw/extract-{h}.json", "w"))
    for x in r.get("results", []):
        m = meta.get(x["url"], {}); hid = hashlib.sha1(x["url"].encode()).hexdigest()[:10]
        open(f"{L}/articles/{hid}.md", "w").write(f"# {m.get('title')}\n\nurl: {x['url']}\nwriter: {m.get('handle') or m.get('writer')}\nreposts: {m.get('reposts')}  bookmarks: {m.get('bookmarks')}  likes: {m.get('likes')}  views: {m.get('views')}\n\n---\n\n{x['raw_content']}\n")
        open(f"{L}/extracted.jsonl", "a").write(json.dumps({"url": x["url"], "file": f"articles/{hid}.md", "words": len(x["raw_content"].split()), "title": m.get("title")}) + "\n")
    print("ok", len(r.get("results", [])), "failed", [f["url"] for f in r.get("failed_results", [])])
