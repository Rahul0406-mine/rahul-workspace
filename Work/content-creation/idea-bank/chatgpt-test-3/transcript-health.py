import re,glob,json,os,collections
G='/tmp/gs/'
FW=set("the a an and or but to of in is are was were you i it that this we they so for on with as at be have do not your my if what how can just like from there then because about our all their will would when he she his her them me us one out up no yes get go know going want".split())
batch={}
for p in glob.glob(G+'chatgpt/*/*.txt'): batch[os.path.basename(p)[:-4]]=p.split('/')[-2]
bank=json.load(open('/tmp/cmp/bank.json')); ours=collections.Counter(x['video'] for x in bank)
rows=[]
for p in glob.glob(G+'scripts/*.txt'):
    v=os.path.basename(p)[:-4]; t=open(p,encoding='utf-8').read(); j=json.load(open(p[:-4]+'.json')) if os.path.exists(p[:-4]+'.json') else {}
    segs=[(l[1:9],re.sub(r'^\[[\d:]+\]\s*','',l)) for l in t.splitlines() if l.startswith('[')]
    W=re.findall(r"[^\W\d_']+",t.lower()); n=len(W)
    # share of English function words per 40-word window; ~0.45 is normal English
    win=[W[i:i+40] for i in range(0,n-39,40)]
    foreign=sum(1 for w in win if sum(x in FW for x in w)/40<.18)
    # loops: same 4-word run 4+ times within 60 words
    loop=set()
    for i in range(0,n-60,20):
        c=collections.Counter(tuple(W[k:k+4]) for k in range(i,i+57))
        if c.most_common(1)[0][1]>=4: loop.add(i)
    nonasc=sum(ord(c)>0x24f for c in t)
    s=j.get('seconds') or 1; last=j.get('last_line_at','0:0:0'); ls=sum(int(x)*60**k for k,x in enumerate(reversed(last.split(':'))))
    rows.append((100*foreign/max(1,len(win)),len(loop),v,j.get('channel','')[:28],n,round(n/(s/60)),s-ls,nonasc,batch.get(v,'-'),ours.get(v,0)))
rows.sort(key=lambda r:-(r[0]+3*r[1]))
print(len(rows),'scripts | foreign% loops id channel words wpm gap_end nonlatin batch ourpoints')
for r in rows: 
    if r[0]>2 or r[1]>0 or r[5]<100 or r[6]>60 or r[7]>5: print('%.0f%%'%r[0],*r[1:])
print('median foreign',sorted(r[0] for r in rows)[len(rows)//2])
