#!/usr/bin/env python3
"""Store linked Wikimedia pictures in the repo. Safe to run again: finished ones are skipped. --dry lists only."""
import json,pathlib,re,sys,time,urllib.request as U
R=pathlib.Path(__file__).resolve().parent.parent
KEEP=set("""monet klimt hokusai vermeer leonardo-notebooks munch schiele mondrian kandinsky klee hilma-af-klint beardsley bruegel arcimboldo oil-impasto acrylic ink-wash colored-pencil ballpoint-pen gesture-drawing etching-aquatint chalkboard silhouette kintsugi sumi-e rinpa-gold-screen chinese-ink-landscape blue-white-porcelain mosaic stained-glass fresco greek-vase""".split())
# graffiti-lettering and aboriginal-dot stay linked: the photo is free, the unnamed painter's work may not be
BIG={'vermeer','mosaic','etching-aquatint','fresco'} # texture work needs the detail
def tries(i,u):
    if '/thumb/' not in u:return [u]
    orig=u.replace('//thumb.','//upload.').replace('/thumb/','/').rsplit('/',1)[0]
    w=[3840,1920]if i in BIG else[1920]
    o=[re.sub(r'\d+px-',f'{n}px-',u)for n in w]
    return o+([]if orig.lower().endswith(('.tif','.tiff'))else[orig])+[u]
def get(u):
    for n in range(4):
        try:
            b=U.urlopen(U.Request(u,headers={'User-Agent':'style-library-script/1.0'}),timeout=90).read()
            k='.jpg'if b[:3]==b'\xff\xd8\xff'else'.png'if b[:8]==b'\x89PNG\r\n\x1a\n'else None
            return (b,k)if k and len(b)<25e6 else None
        except Exception as e:
            if getattr(e,'code',0)in(429,503)and n<3:time.sleep(30*(n+1));continue
            return None
ok=bad=size=0
for f in sorted((R/'entries').glob('art*.json')):
    L=json.load(open(f));ch=False
    for e in L:
        if e['id']not in KEEP:continue
        for n,x in enumerate(e.get('examples',[]),1):
            u=x.get('url','')
            if 'wikimedia.org'not in u:continue
            if '--dry'in sys.argv:print(e['id'],n,*tries(e['id'],u),sep='\n  ');ok+=1;continue
            for t in tries(e['id'],u):
                r=get(t);time.sleep(2)
                if r:break
            if not r:bad+=1;print('FAILED',e['id'],n,u);continue
            p=f"images/art/{e['id']}-real-{n}{r[1]}"
            if (R/p).exists():p=f"images/art/{e['id']}-wikimedia-{n}{r[1]}"
            (R/p).write_bytes(r[0]);x['file']=p;x['storedFrom']=t;del x['url'];ch=True
            ok+=1;size+=len(r[0]);print('ok',p,len(r[0])//1024,'KB')
    if ch:f.write_text('[\n'+',\n'.join(json.dumps(e,ensure_ascii=False,separators=(',',':'))for e in L)+'\n]\n')
print(f'{ok} done, {bad} failed, {size/1e6:.0f} MB')
