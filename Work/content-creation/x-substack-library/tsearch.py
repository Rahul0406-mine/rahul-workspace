#!/usr/bin/env python3
"""Run Tavily searches, log every raw response and every result row. Usage: tsearch.py <segment> <pain> <domain|-> "query" ["query"...]"""
import sys, os, json, hashlib, datetime, urllib.request
L = os.path.dirname(os.path.abspath(__file__))
seg, pain, dom = sys.argv[1:4]
key = os.environ["TAVILY_API_KEY"]
for q in sys.argv[4:]:
    body = {"query": q, "search_depth": "basic", "max_results": 10, "include_raw_content": "markdown"}
    if dom != "-": body["include_domains"] = dom.split(",")
    req = urllib.request.Request("https://api.tavily.com/search", json.dumps(body).encode(),
        {"Authorization": "Bearer " + key, "Content-Type": "application/json"})
    r = json.load(urllib.request.urlopen(req, timeout=60))
    now = datetime.datetime.now().isoformat(timespec="seconds")
    h = hashlib.sha1((q + dom).encode()).hexdigest()[:10]
    json.dump({"query": q, "domains": dom, "when": now, "response": r}, open(f"{L}/raw/search-{h}.json", "w"), indent=1)
    with open(f"{L}/index.jsonl", "a") as f:
        for x in r.get("results", []):
            rc = x.get("raw_content") or ""
            f.write(json.dumps({"type": "search-result", "when": now, "query": q, "segment": seg, "pain": pain,
                "url": x["url"], "title": x.get("title"), "score": x.get("score"), "words": len(rc.split()),
                "raw_file": f"raw/search-{h}.json"}) + "\n")
    print(len(r.get("results", [])), "results:", q)
