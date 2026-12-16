import sys, os, subprocess, glob, json
import cv2, imagehash
from PIL import Image
vid, out = sys.argv[1], sys.argv[2]
raw = out + "/_raw"; os.makedirs(raw, exist_ok=True)
if not os.path.exists(raw+"/.done"):
  subprocess.run(["ffmpeg","-v","error","-i",vid,"-vf","select='gt(scene,0.25)',scale=1280:-2","-fps_mode","vfr","-q:v","3",raw+"/f_%05d.jpg"],check=True); open(raw+"/.done","w").close()
files = sorted(glob.glob(raw+"/*.jpg"))
cas = cv2.CascadeClassifier(cv2.data.haarcascades+"haarcascade_frontalface_default.xml")
kept=[]; hashes=[]; dup=face=0
for f in files:
    im = Image.open(f); h = imagehash.phash(im)
    if any(h-x <= 6 for x in hashes): dup+=1; os.remove(f); continue
    hashes.append(h)
    g = cv2.cvtColor(cv2.imread(f), cv2.COLOR_BGR2GRAY)
    fs = cas.detectMultiScale(g,1.1,5,minSize=(60,60))
    area = max([w*hh for (_,_,w,hh) in fs], default=0)/ (g.shape[0]*g.shape[1])
    if area > 0.04: face+=1; os.remove(f); continue
    kept.append(f)
for f in kept: os.replace(f, out+"/"+os.path.basename(f))
print(json.dumps({"video":os.path.basename(vid),"scene_frames":len(files),"removed_duplicates":dup,"removed_talking_head":face,"kept":len(kept)}))
