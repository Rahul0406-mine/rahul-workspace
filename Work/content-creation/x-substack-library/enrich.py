#!/usr/bin/env python3
"""Enrich Substack article urls in index.jsonl with likes, comments, words via the public post API. Logs raw JSON. Resumable."""
import json, os, re, time, random, urllib.request, hashlib, datetime
L = os.path.dirname(os.path.abspath(__file__))
rows = [json.loads(l) for l in open(f"{L}/index.jsonl")]
done = set()
if os.path.exists(f"{L}/enriched.jsonl"):
    done = {json.loads(l)["url"] for l in open(f"{L}/enriched.jsonl")}
urls = []
for r in rows:
    if r["type"] == "search-result" and "/p/" in r["url"] and r["url"] not in done and r["url"] not in urls:
        urls.append(r["url"])
print(len(urls), "to enrich")
for u in urls:
    m = re.match(r"https?://open\.substack\.com/pub/([^/]+)/p/([^/?#]+)", u)
    if m: host, slug = f"{m[1]}.substack.com", m[2]
    else:
        m = re.match(r"https?://([^/]+)/p/([^/?#]+)", u)
        if not m: continue
        host, slug = m[1], m[2]
    api = f"https://{host}/api/v1/posts/{slug}"
    out = {"url": u, "api": api, "when": datetime.datetime.now().isoformat(timespec="seconds")}
    try:
        req = urllib.request.Request(api, headers={"User-Agent": "Mozilla/5.0"})
        d = json.load(urllib.request.urlopen(req, timeout=30))
        h = hashlib.sha1(u.encode()).hexdigest()[:10]
        json.dump(d, open(f"{L}/raw/post-{h}.json", "w"))
        out.update(ok=True, raw_file=f"raw/post-{h}.json", title=d.get("title"), date=d.get("post_date"),
            likes=d.get("reaction_count"), comments=d.get("comment_count"), words=d.get("wordcount"),
            paywall=d.get("audience"), subtitle=d.get("subtitle"), writer=(d.get("publishedBylines") or [{}])[0].get("name"),
            pub=d.get("publication_id"), type=d.get("type"))
    except Exception as e:
        out.update(ok=False, error=str(e)[:120])
    open(f"{L}/enriched.jsonl", "a").write(json.dumps(out) + "\n")
    time.sleep(random.uniform(1.5, 3.5))
