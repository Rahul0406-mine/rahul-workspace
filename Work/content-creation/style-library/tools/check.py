#!/usr/bin/env python3
"""Check entries against the format. check.py [group ...] [--links]"""
import json,sys,re,pathlib,collections,concurrent.futures as cf
R=pathlib.Path(__file__).resolve().parent.parent;a=[x for x in sys.argv[1:]if x!='--links'];bad=[];seen={};urls=collections.defaultdict(list);rel=[];used=set()
LIC=re.compile(r'^(cc0|public domain|pd|cc[ -]by([ -]sa)?([ -]\d|$)|no restrictions|made for this library)',re.I)
for g in a or['art','photo','color','design','video']:
    fs=sorted(R.glob(f'entries/{g}*.json'))
    if not fs:bad.append(f'{g}: no file');continue
    n=ex=0
    for f in fs:
        for e in json.load(open(f)):
            i=e.get('id','?');n+=1;p=lambda m:bad.append(f'{g}/{i}: {m}')
            if i in seen:p('id already used in '+seen[i])
            seen[i]=g
            for k in('id','group','family','name','oneLine','usedWell','gtm','prompt','recipe'):
                if not isinstance(e.get(k),str)or len(e[k])<3:p('missing '+k)
            if e.get('group')!=g:p('group should be '+g)
            for k in('color','type','light','shape'):
                if not e.get('recognize',{}).get(k):p('missing recognize.'+k)
            ef=e.get('effort',{})
            if ef.get('score')not in(1,2,3,4,5)or not ef.get('why'):p('effort needs score 1-5 and why')
            for k,v in e.items():
                if k!='examples'and re.search('[\u2013\u2014]',json.dumps(v,ensure_ascii=False)):p('dash character in '+k)
            if 'FILL' in json.dumps(e):p('FILL left in')
            xs=e.get('examples',[]);ex+=len(xs)
            if not xs and e.get('noPicture'):pass # still in copyright: linked only, reason is given
            elif not 1<=len(xs)<=2:p(f'{len(xs)} examples, need 1 or 2')
            for x in xs:
                if x.get('url'): # free picture kept at its source, not stored here
                    if not re.match(r'https://(upload|thumb)\.wikimedia\.org/\S+$',x['url'])or x.get('file'):p('linked picture needs one direct Wikimedia url')
                elif not(R/x.get('file','none')).is_file():p('file missing '+str(x.get('file')))
                used.add(x.get('file'));used.update(u['file'] for u in x.get('uses',[]))
                for k in('kind','title','author','source','license','shows'):
                    if not x.get(k):p('example missing '+k)
                if x.get('kind')not in('real','made','approximation'):p('kind must be real, made or approximation')
                if not LIC.match(x.get('license','')):p('license '+x.get('license',''))
                if x.get('source','').startswith('http'):urls[x['source']].append(i)
            for l in e.get('links',[]):urls[l['url']].append(i)
            rel+=[(i,w)for w in e.get('related',[])]
    print(f'{g}: {n} entries, {ex} examples')
    for f in (R/'images'/g).iterdir():
        r=str(f.relative_to(R))
        if '/original-' in r:continue
        if r not in used and not(f.suffix=='.jpg' and r[:-4]+'.mp4' in used):bad.append('unused image '+r)
if not a:bad+=[f'{i}: related id not found {w}'for i,w in rel if w not in seen]
if '--links' in sys.argv:
    import requests
    def t(u):
        try:
            r=requests.get(u,timeout=25,stream=True,headers={'User-Agent':'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/140 Safari/537.36'});return u,r.status_code
        except Exception as e:return u,type(e).__name__
    with cf.ThreadPoolExecutor(6)as p:
        for u,c in p.map(t,urls):
            if c!=200:bad.append(f'link {c}: {u} ({", ".join(urls[u])})')
print('\n'.join(bad)or'ALL GOOD');sys.exit(bool(bad))
