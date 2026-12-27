"""Checks one batch. Needs only Pillow and numpy.
  python check.py OUTPUT_FOLDER BATCH_NUMBER              names, sizes, versions.csv, and a phone sheet at 400 px wide
  python check.py contrast PICTURE x0 y0 x1 y1 "#RRGGBB"  worst contrast of a letter color on that spot
For contrast, use the picture BEFORE the words are put on it. Small text needs 4.5 or more, large numbers and headlines 3 or more."""
import sys,re,os,json,csv
import numpy as np
from PIL import Image,ImageDraw
HERE=os.path.dirname(os.path.abspath(__file__))
COLS='name,category,style id,style,file,method,source picture,artist,license,source link,picked for its category,made by,kept or dropped,why'.split(',')
BATCH={1:['lines','shapes','marks'],2:['text','figures','surface'],3:['boxes','groups','numbers'],4:['charts','connectors','screens']}
def lum(c): c=np.asarray(c,float)/255; c=np.where(c<=.03928,c/12.92,((c+.055)/1.055)**2.4); return c@np.array([.2126,.7152,.0722])
def contrast(f,box,h):
    a=lum(np.asarray(Image.open(f).convert('RGB').crop(box)).reshape(-1,3)); t=lum([int(h.lstrip('#')[i:i+2],16) for i in(0,2,4)]); r=(np.maximum(a,t)+.05)/(np.minimum(a,t)+.05); return float(np.percentile(r,5))
def sheet(files,out,w=400,cols=3):
    ims=[Image.open(f).convert('RGB') for f in files]; ims=[i.resize((w,round(i.height*w/i.width)),Image.LANCZOS) for i in ims]; rows=[list(zip(files,ims))[i:i+cols] for i in range(0,len(ims),cols)]
    S=Image.new('RGB',(cols*(w+12),sum(max(i.height for _,i in r)+24 for r in rows)),'white'); d=ImageDraw.Draw(S); y=0
    for r in rows:
        for j,(f,i) in enumerate(r): d.text((j*(w+12)+4,y+6),os.path.basename(f),fill='black'); S.paste(i,(j*(w+12),y+22))
        y+=max(i.height for _,i in r)+24
    S.save(out,quality=90)
def main(o,b):
    bad=[]; P=sorted(f for f in os.listdir(o) if f.endswith('.png'))
    if b==5:
        files=[]
        for n in '123':
            for k,s in(('post',(1080,1350)),('cover',(1920,1080))):
                m=[f for f in P if re.fullmatch(rf'set-{n}-[a-z0-9-]+-{k}\.png',f)]
                if len(m)!=1: bad.append(f'set {n} {k}: found {len(m)}, need 1'); continue
                if Image.open(os.path.join(o,m[0])).size!=s: bad.append(f'{m[0]}: must be {s[0]}x{s[1]}')
                files.append(m[0])
    else:
        W=json.load(open(os.path.join(HERE,'words.json'))); files=[]
        for k in BATCH[b]:
            m=[f for f in P if re.fullmatch(rf'{k}-[1-3]-[a-z0-9-]+\.png',f)]
            if not 2<=len(m)<=3: bad.append(f'{k}: found {len(m)} versions, need 2 or 3')
            if len({f.split('-')[1] for f in m})!=len(m): bad.append(f'{k}: a number is used twice')
            for f in m:
                if list(Image.open(os.path.join(o,f)).size)!=W[k]['canvas']: bad.append(f"{f}: must be {W[k]['canvas'][0]}x{W[k]['canvas'][1]}")
            files+=m
    x=[f for f in P if f not in files]
    if x: bad.append('names that do not fit the pattern: '+', '.join(x))
    if files: sheet([os.path.join(o,f) for f in files],os.path.join(o,f'phone-sheet-batch-{b}.jpg'),cols=2 if b==5 else 3)
    v=os.path.join(o,'versions.csv')
    if not os.path.exists(v): bad.append('versions.csv is missing')
    else:
        with open(v,newline='',encoding='utf-8-sig') as f: rd=csv.DictReader(f); T=list(rd); H=rd.fieldnames
        if H!=COLS: bad.append('versions.csv: the first line must be '+','.join(COLS))
        else:
            D=[f'dropped/{f}' for f in os.listdir(os.path.join(o,'dropped')) if f.endswith('.png')] if os.path.isdir(os.path.join(o,'dropped')) else []; L=[r['file'] for r in T]
            bad+=[f'versions.csv: no row for {f}' for f in files+D if f not in L]+[f'versions.csv: no such file {f}' for f in L if not os.path.exists(os.path.join(o,f))]+[f'versions.csv: double row for {f}' for f in sorted({f for f in L if L.count(f)>1})]
            for r in T:
                if r['kept or dropped']!=('dropped' if r['file'].startswith('dropped/') else 'kept'): bad.append(f"versions.csv: kept or dropped is wrong for {r['file']}")
                if r['made by'] not in('code','image tool','both'): bad.append(f"versions.csv: made by must be code, image tool or both for {r['file']}")
                if not r['why']: bad.append(f"versions.csv: why is empty for {r['file']}")
    if not os.path.exists(os.path.join(o,'REPORT.md')): bad.append('REPORT.md is missing')
    print('\n'.join(bad) if bad else f'OK, {len(files)} pictures. Now look at the phone sheet yourself.')
if __name__=='__main__':
    a=sys.argv[1:]
    if a and a[0]=='contrast': print(round(contrast(a[1],tuple(int(v) for v in a[2:6]),a[6]),2))
    else: main(a[0],int(a[1]))
