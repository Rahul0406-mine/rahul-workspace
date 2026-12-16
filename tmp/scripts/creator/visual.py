import sys, os, csv, json, subprocess
import cv2, numpy as np
from concurrent.futures import ThreadPoolExecutor
from scenedetect import detect, AdaptiveDetector
cv2.setNumThreads(2)
vid, out = sys.argv[1], sys.argv[2]
if os.path.exists(out+"/.visual_done"): sys.exit()
for d in ("frames_1s","cut_windows"): os.makedirs(f"{out}/{d}", exist_ok=True)
scenes = detect(vid, AdaptiveDetector(min_scene_len=8))
shots = [(a.get_seconds(), b.get_seconds()) for a,b in scenes]
with open(out+"/cuts.csv","w") as f:
    w=csv.writer(f); w.writerow(["shot","start","end","length"])
    for i,(a,b) in enumerate(shots): w.writerow([i,round(a,3),round(b,3),round(b-a,3)])
cap=cv2.VideoCapture(vid); fps=cap.get(cv2.CAP_PROP_FPS)
want={}
for i,(a,_) in enumerate(shots[1:],1):
    c=round(a*fps)
    for n in range(c-int(.5*fps), c+int(.5*fps)+1): want.setdefault(n,i)
cas=cv2.CascadeClassifier(cv2.data.haarcascades+"haarcascade_frontalface_default.xml")
motion=[]; pend=None; n=0; sec=0; step=max(1,round(.25*fps))
while True:
    ok,fr=cap.read()
    if not ok: break
    if n in want:
        cv2.imwrite(f"{out}/cut_windows/c{want[n]:04d}_{n/fps:09.3f}.jpg", cv2.resize(fr,(480,270)), [1,75])
    if n==round(sec*fps):
        cv2.imwrite(f"{out}/frames_1s/{sec:05d}.jpg", fr, [1,82])
        g=cv2.cvtColor(cv2.resize(fr,(640,360)),cv2.COLOR_BGR2GRAY)
        pend=(sec,n+step,g); sec+=1
    if pend and n==pend[1]:
        s,_,a=pend; b=cv2.cvtColor(cv2.resize(fr,(640,360)),cv2.COLOR_BGR2GRAY)
        diff=float(cv2.absdiff(a,b).mean()); sc=1.0; tx=ty=0.0; inl=0.0
        p=cv2.goodFeaturesToTrack(a,200,.01,8)
        if p is not None:
            q,st,_=cv2.calcOpticalFlowPyrLK(a,b,p,None)
            gp,gq=p[st==1],q[st==1]
            if len(gp)>10:
                M,mask=cv2.estimateAffinePartial2D(gp,gq)
                if M is not None:
                    sc=float(np.hypot(M[0,0],M[1,0])); tx,ty=float(M[0,2]),float(M[1,2]); inl=float(mask.mean())
        motion.append([s,round(diff,2),round(sc,4),round(tx,1),round(ty,1),round(inl,2)]); pend=None
    n+=1
def per(s):
    p=f"{out}/frames_1s/{s:05d}.jpg"; im=cv2.imread(p)
    g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY); H,W=g.shape
    fs=cas.detectMultiScale(g,1.15,5,minSize=(50,50))
    face=max(fs,key=lambda r:r[2]*r[3]) if len(fs) else None
    small=cv2.resize(im,(96,54)).reshape(-1,3).astype(np.float32)
    cv2.setRNGSeed(1)
    _,lab,cen=cv2.kmeans(small,5,None,(3,10,1.0),2,cv2.KMEANS_PP_CENTERS)
    cnt=np.bincount(lab.ravel(),minlength=5)
    pal=[("#%02x%02x%02x"%(int(c[2]),int(c[1]),int(c[0])), round(float(k)/len(small),3)) for k,c in sorted(zip(cnt,cen),key=lambda x:-x[0])]
    r=subprocess.run(["tesseract",p,"stdout","--psm","11","tsv"],capture_output=True,text=True,env={**os.environ,"OMP_THREAD_LIMIT":"1"})
    words=[]
    for line in r.stdout.splitlines()[1:]:
        c=line.split("\t")
        if len(c)==12 and float(c[10])>70 and len(c[11].strip())>1:
            words.append([c[11],int(c[6]),int(c[7]),int(c[8]),int(c[9])])
    return s,(None if face is None else [int(v) for v in face]),pal,words
with ThreadPoolExecutor(3) as ex: res=list(ex.map(per,range(sec)))
json.dump({s:w for s,_,_,w in res}, open(out+"/ocr.json","w"))
with open(out+"/palette.csv","w") as f:
    w=csv.writer(f); w.writerow(["sec"]+[f"{k}{i}" for i in range(1,6) for k in ("hex","share")])
    for s,_,pal,_ in res: w.writerow([s]+[v for c in pal for v in c])
faces={s:(f[2]*f[3]/(1280*720) if f else 0) for s,f,_,_ in res}
boxes={s:f for s,f,_,_ in res}
with open(out+"/motion.csv","w") as f:
    w=csv.writer(f); w.writerow(["sec","diff","scale_250ms","tx","ty","inliers","face_area","face_box","words"])
    nw={s:len(x) for s,_,_,x in res}
    for m in motion: w.writerow(m+[round(faces.get(m[0],0),4), json.dumps(boxes.get(m[0])), nw.get(m[0],0)])
open(out+"/.visual_done","w").close()
print(os.path.basename(out),"shots",len(shots),"secs",sec,flush=True)
