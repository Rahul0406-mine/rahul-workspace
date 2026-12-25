import json,re,collections,html
B='/home/user/w/build/';T='/home/user/w/tags/'
M=json.load(open('/home/user/w/manifest.json')); MD={m['id']:m for m in M}
# merges from tagging codes to final kinds
ALIAS={'img':'ph','hlt':'hl','swp':'hl','mk':'mk','sign2':'hw','row':'card','rr':'bx','cutS':'cut','slabred':'tag','avg':'av','tile':'card','tab':'tab','logos':'lg','ringarr':'rg','xx':'xx','pl':'pl','box':'bx','Wcanv':'Wflow','Wroad':'Wscene','Wmap':None,'ladder':'obj'}
D={};order=[]
for fn,lev in(('parts.txt',1),('groups.txt',2),('wholes.txt',3)):
    for l in open(B+fn):
        l=l.rstrip('\n')
        if not l or l[0] in '#=': continue
        f=l.split('|'); assert len(f)==(6 if lev==1 else 7),(len(f),l)
        assert f[0] not in D,f[0]
        D[f[0]]=dict(id=f[0],lev=lev,fam=f[1],name=f[2],draw=f[3],use=f[4],mv=f[5],parts=[p for p in (f[6].split() if lev>1 else [])]); order.append(f[0])
for d in D.values():
    d['parts']=['ph' if p=='img2' else p for p in d['parts']]
    for p in d['parts']: assert p in D,(d['id'],p)
    for p in d['parts']: assert D[p]['lev']<d['lev'],(d['id'],p)
tags={};none=set();moveonly=[];unk=collections.Counter()
for fn in('shorts','posts','boards','long'):
    for l in open(T+fn+'.txt'):
        t=l.split()
        if t[0]=='@NONE': none|=set(t[1:]);continue
        if t[0]=='@TWEET':
            for i in t[1:]: tags[i]=['Wpost','post','auth']
            continue
        tags[t[0]]=t[1:]
allid={m['id'] for m in M}
assert set(tags)|none==allid,(allid-set(tags)-none, set(tags)-allid)
dups=json.load(open('/home/user/w/dups.json'))
dupset=set(dups)
U={}
for i,ts in tags.items():
    out=set();mv=False
    for t in ts:
        if t=='MOVE': mv=True;continue
        t=ALIAS.get(t,t)
        if t is None: continue
        if t not in D: unk[t]+=1;continue
        out.add(t)
    U[i]=out
    if mv and not out: moveonly.append(i)
nopic=[i for i in U if not MD[i]['img']]
assert not unk,unk
empty=[i for i in U if not U[i] and i not in moveonly and i not in nopic]; assert not empty,empty
use={i:s for i,s in U.items() if s and i not in dupset}
# roll-up: a group always holds its required parts (groups.txt list); wholes are not rolled up
def close(s):
    s=set(s);ch=True
    while ch:
        ch=False
        for x in list(s):
            if D[x]['lev']==2:
                for p in D[x]['parts']:
                    if p not in s: s.add(p);ch=True
    return s
full={i:close(s) for i,s in use.items()}
MAIN=['Nick Saraev','Diandra Escobar','Harry Long','Nate Herk','Greg Isenberg']
for k,d in D.items():
    ids=[i for i in use if k in full[i]]; direct=[i for i in use if k in use[i]]
    d['n']=len(ids);d['direct']=len(direct)
    d['moving']=sum(MD[i]['move']=='motion' for i in ids);d['still']=d['n']-d['moving']
    c=collections.Counter(MD[i]['creator'] for i in ids)
    d['main']={x:c[x] for x in MAIN if c[x]}
    oth=[(a,b) for a,b in c.most_common() if a not in MAIN]; d['others']=len(oth); d['posts']=sum(b for a,b in oth); d['oth']=[a for a,b in oth[:4]]
    d['ids']=ids
    # examples: prefer direct; one per creator
    ex=[];seen=set()
    for i in sorted(direct or ids,key=lambda i:(len(use[i]))):
        if MD[i]['creator'] in seen: continue
        seen.add(MD[i]['creator']);ex.append(i)
        if len(ex)==3: break
    d['ex']=ex
    d['usedin']=[j for j in order if k in D[j]['parts']]
zero=[k for k in D if D[k]['n']==0]
stats=dict(total=len(M),nopic=len(nopic),photo=len(none-dupset),dup=len(dupset),moveonly=len([i for i in moveonly if i not in dupset]),used=len(use),
  lev={l:sum(d['lev']==l and d['n']>0 for d in D.values()) for l in(1,2,3)},
  sets={s:[sum(m['set']==s for m in M),sum(m['set']==s and m['id'] in use for m in M)] for s in('long','short','board','gtm','viral-broad')},
  creators=len({MD[i]['creator'] for i in use}))
if __name__=='__main__':
    print(stats); print('zero',zero)
    for l in(1,2,3): print(l,[(d['name'],d['n'],d['moving']) for d in sorted(D.values(),key=lambda d:-d['n']) if d['lev']==l])
    # claims about moving vs data
    for d in D.values():
        ns=d['mv'].startswith(('Not seen','Seen as a still','Still'))
        dm=sum(MD[i]['move']=='motion' for i in d['ids'] if d['id'] in use[i])
        if ns and dm: print('CHECK mv says still but moving',d['id'],[i for i in d['ids'] if d['id'] in use[i] and MD[i]['move']=='motion'])
        if not ns and not dm: print('CHECK mv says moves but none',d['id'],d['n'])
