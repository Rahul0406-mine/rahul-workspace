import sys, os, csv, glob, json, subprocess, imagehash
from PIL import Image
R="Work/diagrams/creator-analysis/raw"
for vid in sys.argv[1:]:
    d=f"{R}/{vid}"; m=list(csv.DictReader(open(d+"/motion.csv")))
    hs=[]; gfx=[]; cam=[]
    for r in m:
        f=f"{d}/frames_1s/{int(r['sec']):05d}.jpg"
        h=imagehash.phash(Image.open(f))
        if any(h-x<=10 for x in hs): continue
        hs.append(h)
        (cam if float(r["face_area"])>0.035 else gfx).append(f)
    def spread(l,n): return l if len(l)<=n else [l[int(i*len(l)/n)] for i in range(n)]
    pick=sorted(spread(gfx,40)+spread(cam,48-min(40,len(gfx))))
    subprocess.run([sys.executable,"-I","tmp/scripts/creator/sheet.py",f"tmp/sheets/v_{vid}.jpg","6","320",*pick],check=True)
    t=json.load(open(d+"/transcript.json")) if os.path.exists(d+"/transcript.json") else []
    print("==",vid,"distinct graphic",len(gfx),"cam",len(cam),"|"," ".join(s["text"] for s in t[:14])[:900])
