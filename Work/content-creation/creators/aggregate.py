import json,glob,collections,statistics as st,sys
R='/home/rahulk/Work/Workspace/'
def num(s):
    s=str(s).lower().replace(',','').replace('+','').replace('followers','').replace('views','').strip()
    if not s: return 0
    m=1
    if s.endswith('k'): m=1000; s=s[:-1]
    elif s.endswith('m'): m=1000000; s=s[:-1]
    try: return float(s)*m
    except: return 0
# Taplio
T={}
files=glob.glob(R+'.machine/chats/2026-12-09-taplio-segment-verification/taplio-log/viral/*.json')+glob.glob(R+'.machine/chats/2026-12-09-taplio-segment-verification/taplio-log/leadmagnet/*.json')+glob.glob(R+'.machine/chats/2026-12-09-taplio-segment-verification/taplio-log/leadmagnet-fail/*.json')+glob.glob(R+'.machine/chats/2026-12-09-taplio-post-analysis/taplio-log-top/t*.json')
seen=set()
for f in files:
    try:d=json.load(open(f))
    except: continue
    L=d if isinstance(d,list) else d.get('posts',[])
    grp=f.split('/')[-2]
    for p in L:
        if not isinstance(p,dict) or not p.get('author'): continue
        k=(p['author'],p.get('url') or p.get('text','')[:80])
        if k in seen: continue
        seen.add(k)
        a=T.setdefault(p['author'],{'platform':'linkedin','name':p['author'],'followers':num(p.get('followers')),'headline':p.get('headline'),'posts':[],'groups':set()})
        a['posts'].append({'likes':num(p.get('likes')),'comments':num(p.get('comments')),'url':p.get('url'),'text':(p.get('text') or '')[:120]})
        a['groups'].add(grp)
for a in T.values(): a['groups']=sorted(a['groups'])
json.dump(list(T.values()),open(R+'Work/content-creation/creators/taplio-authors.json','w'),indent=1)
print('taplio authors',len(T),'posts',sum(len(a['posts']) for a in T.values()))
print(collections.Counter(len(a['posts']) for a in T.values()).most_common(8))
# X
X={}
for l in open(R+'Work/content-creation/x-substack-library/xarticles.jsonl'):
    p=json.loads(l); h=(p.get('handle') or '').lower()
    if not h: continue
    a=X.setdefault(h,{'platform':'x','name':p.get('writer'),'handle':p['handle'],'articles':[],'segments':set()})
    a['articles'].append({k:p.get(k) for k in('url','title','likes','bookmarks','views','reposts','replies','query','date')})
    a['segments'].add(p.get('segment')); a['segments'].add(p.get('query'))
for a in X.values(): a['segments']=sorted(s for s in a['segments'] if s)
json.dump(list(X.values()),open(R+'Work/content-creation/creators/x-authors.json','w'),indent=1)
print('x authors',len(X),'articles',sum(len(a['articles']) for a in X.values()))
print(collections.Counter(len(a['articles']) for a in X.values()).most_common(6))
vs=sorted((max(num(x['views']) for x in a['articles']) for a in X.values()),reverse=True); print('x max views pctl',vs[0],vs[len(vs)//10],vs[len(vs)//4],vs[len(vs)//2])
# Substack
P=json.load(open(R+'Work/content-creation/x-substack-library/ss-publications.json'))
S={}
for l in open(R+'Work/content-creation/x-substack-library/ss-top-posts.jsonl'):
    p=json.loads(l); s=S.setdefault(p['pub'],{'platform':'substack','pub':p['pub'],'name':p['pub_name'],'posts':[]})
    s['posts'].append({k:p.get(k) for k in('url','title','date','likes','comments','restacks','words')})
for k,s in S.items():
    s.update({kk:vv for kk,vv in P.get(k,{}).items() if kk in('author','base_url','ranking','cats')})
json.dump(list(S.values()),open(R+'Work/content-creation/creators/substack-pubs.json','w'),indent=1)
print('substack pubs',len(S),'posts',sum(len(s['posts']) for s in S.values()))
