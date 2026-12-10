#!/usr/bin/env python3
"""Broad Substack: leaderboard publications in Business, Technology and their subcategories, then each publication's top posts by Substack's own top sort. Logs raw; resumable."""
import json, os, time, random, urllib.request, datetime
L = os.path.dirname(os.path.abspath(__file__))
H = {"User-Agent": "Mozilla/5.0"}
def get(u):
    return json.load(urllib.request.urlopen(urllib.request.Request(u, headers=H), timeout=30))
cats = {62: "Business", 76753: "Marketing", 76751: "Entrepreneurship", 76752: "Leadership", 76755: "Productivity", 76750: "Career Development", 4: "Technology", 76964: "Artificial Intelligence", 76970: "Software"}
pubs = {}
pf = f"{L}/ss-publications.json"
if os.path.exists(pf): pubs = json.load(open(pf))
else:
    for cid, name in cats.items():
        for pg in range(3):
            try: d = get(f"https://substack.com/api/v1/category/public/{cid}/all?page={pg}")
            except Exception as e: print("cat fail", cid, pg, e); continue
            json.dump(d, open(f"{L}/raw/sscat-{cid}-{pg}.json", "w"))
            for i, p in enumerate(d.get("publications", [])):
                k = p["subdomain"]
                e = pubs.setdefault(k, {"name": p["name"], "base_url": p["base_url"], "author": p.get("author_name"), "ranking": p.get("rankingDetail"), "cats": []})
                e["cats"].append(f"{name}#{pg*25+i+1}")
            time.sleep(random.uniform(1, 2))
    json.dump(pubs, open(pf, "w"), indent=1)
print(len(pubs), "publications")
done = set()
of = f"{L}/ss-top-posts.jsonl"
if os.path.exists(of): done = {json.loads(l)["pub"] for l in open(of)}
for k, p in pubs.items():
    if k in done: continue
    try:
        d = get(f"https://{k}.substack.com/api/v1/archive?sort=top&limit=12")
        posts = d.get("posts", []) if isinstance(d, dict) else d
    except Exception as e:
        open(of, "a").write(json.dumps({"pub": k, "error": str(e)[:100]}) + "\n"); time.sleep(2); continue
    json.dump(d, open(f"{L}/raw/sstop-{k}.json", "w"))
    for r in posts:
        open(of, "a").write(json.dumps({"pub": k, "pub_name": p["name"], "ranking": p["ranking"], "cats": p["cats"], "url": r.get("canonical_url"), "title": r.get("title"),
            "date": r.get("post_date"), "likes": r.get("reaction_count"), "comments": r.get("comment_count"), "restacks": r.get("restacks"),
            "words": r.get("wordcount"), "audience": r.get("audience"), "raw_file": f"raw/sstop-{k}.json"}) + "\n")
    time.sleep(random.uniform(1.5, 3))
print("done")
