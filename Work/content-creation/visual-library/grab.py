#!/usr/bin/env python3
"""Visual library grabber. One post at a time, random gap, pause every 20 posts.
usage: grab.py <posts.json> <outdir>   (posts.json = list of {url,author,likes,text,...})
Resumable: skips posts already in <outdir>/index.jsonl. Stops on login wall / block."""
import json, os, random, re, subprocess, sys, time

posts_file, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
idx_path = os.path.join(out, "index.jsonl")
done = set()
if os.path.exists(idx_path):
    done = {json.loads(l)["url"] for l in open(idx_path)}

JS = r"""(()=>{
const bad=/profile-|company-logo|background|ghost|logo/;
const imgs=[...document.querySelectorAll('img')].filter(i=>/media\.licdn\.com/.test(i.src)&&!bad.test(i.src)&&i.naturalWidth>=300&&i.clientWidth>=250);
const best=i=>{let c=[];(i.srcset||'').split(/,\s+(?=https)/).forEach(p=>{const m=p.trim().match(/^(\S+)\s+(\d+)w$/);if(m)c.push([+m[2],m[1]])});c.sort((a,b)=>b[0]-a[0]);return c.length?c[0][1]:i.currentSrc||i.src};
const vids=[...document.querySelectorAll('video')].map(v=>({src:v.currentSrc||v.src,poster:v.poster}));
const docs=!!document.querySelector('[class*=document-s], iframe[src*=document], [aria-label*=arousel], [data-test-id*=document]');
const login=/authwall|login|checkpoint/.test(location.href);
return JSON.stringify({href:location.href,login,imgs:[...new Set(imgs.map(best))],vids,docs,title:document.title});
})()"""

def sh(args, **kw):
    return subprocess.run(args, capture_output=True, text=True, **kw)

def dl(url, path):
    r = sh(["curl", "-s", "-L", "-o", path, "-w", "%{http_code}", "-A", "Mozilla/5.0", url])
    return r.stdout.strip() == "200" and os.path.getsize(path) > 1000

posts = json.load(open(posts_file))
n = 0
for p in posts:
    url = p["url"]
    if url in done:
        continue
    pid = url.rstrip("/").split(":")[-1]
    sh(["orca", "goto", "--url", url])
    time.sleep(7 + random.random() * 2)
    r = sh(["orca", "eval", "--expression", JS])
    line = next((l for l in r.stdout.splitlines() if l.startswith("{")), None)
    if not line:
        print("no result", url, r.stdout[-200:], flush=True)
        time.sleep(30)
        continue
    d = json.loads(line)
    if d["login"] or "Sign" in d["title"] and "Post" not in d["title"]:
        print("STOP login wall / block at", url, flush=True)
        sys.exit(2)
    files = []
    for i, u in enumerate(d["imgs"]):
        f = os.path.join(out, f"{pid}_{i + 1:02d}.jpg")
        if dl(u, f):
            files.append(os.path.basename(f))
    thumbs = []
    for i, v in enumerate(d["vids"]):
        if v.get("poster"):
            f = os.path.join(out, f"{pid}_poster{i + 1}.jpg")
            if dl(v["poster"], f):
                thumbs.append(os.path.basename(f))
    if files and len(files) > 1:
        fmt = "carousel-or-multi-image"
    elif files:
        fmt = "image"
    elif d["vids"]:
        fmt = "video"
    elif d["docs"]:
        fmt = "document-carousel"
    else:
        fmt = "text-only"
    shot = None
    if fmt in ("video", "document-carousel"):
        shot = f"{pid}_screen.png"
        r2 = sh(["orca", "screenshot", "--format", "png"])
        m = re.search(r"(/\S+\.png)", r2.stdout)
        if m and os.path.exists(m.group(1)):
            os.replace(m.group(1), os.path.join(out, shot))
        else:
            shot = None
    rec = {"url": url, "author": p.get("author"), "likes": p.get("likes"), "followers": p.get("followers"),
           "format": fmt, "files": files, "video_posters": thumbs, "screenshot": shot,
           "video_srcs": [v["src"][:200] for v in d["vids"]], "hook": (p.get("text") or "")[:120]}
    with open(idx_path, "a") as fh:
        fh.write(json.dumps(rec) + "\n")
    n += 1
    print(n, pid, fmt, len(files), flush=True)
    time.sleep(10 + random.random() * 6)
    if n % 20 == 0:
        time.sleep(120 + random.random() * 120)
print("DONE", flush=True)
