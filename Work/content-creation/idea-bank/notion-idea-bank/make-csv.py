# python3 -I make-csv.py points-bank.json overlaps.json topic-map.json OUT.csv
import json,csv,re,sys,collections
P=json.load(open(sys.argv[1]));O=json.load(open(sys.argv[2]));T=json.load(open(sys.argv[3]))
V={}
for f in('/mnt/project-files/youtube-150/top-videos.csv','/mnt/project-files/youtube-test-picks/picks-test.csv'):
    for r in csv.DictReader(open(f)): V[r['video_id']]=(r['title'],r['channel'])
J={'bank-A':'xmaYkKmE0aM','bank-B':'xLgUmmygR2I','bank-C':'t2G1N1pS_dY'}
for v in J.values(): V[v]=(T['sources'][v]['title'],'Jayden Leilua')
BAD={'-dwof7n7ELE','DoPx2vGYkoA','NjNHNa1R_OM'}
by={p['id']:p for p in P}; G=collections.defaultdict(list); D=collections.defaultdict(list)
for i,g in enumerate(O['groups'],1):
    for x,r in g['points'].items(): G[x].append((i,g['question'],r,len({by[y]['voice'] for y in g['points'] if y in by})))
for d in O['disagreements']:
    a,b=d['points']
    for x,y in((a,b),(b,a)):
        if y in by: D[x].append(f"{by[y]['voice']}: {by[y]['text']} ({d['differs']})")
ts=re.compile(r'\s*\[(\d+(?::\d\d)+)[^\]]*\]')
n=collections.Counter()
with open(sys.argv[4],'w',newline='',encoding='utf-8-sig') as f:
    w=csv.writer(f); w.writerow('Idea,Topic,Speaker,Video,Channel,Link,Time,Question it answers,Overlap,Speakers on this question,Disagrees with,Check first,Point ID'.split(','))
    for p in P:
        v=J.get(p['video'],p['video']); m=ts.search(p['text']); t=m.group(1) if m else ''
        s=0
        for k in t.split(':') if t else []: s=s*60+int(k)
        if v in V: title,ch=V[v]; link=f'https://www.youtube.com/watch?v={v}'+(f'&t={s}s' if t else '')
        else: title,ch,link='','',''; n['no video '+v]+=1
        g=G.get(p['id'],[]); role='Alone' if not g else 'Main point' if g[0][2]=='lead' else 'Adds to the main point'
        w.writerow([p['text'],p['topic'],p['voice'],title,ch,link,t,' | '.join(x[1] for x in g),role,max((x[3] for x in g),default=1),' | '.join(D.get(p['id'],[])),'Script was from dubbed audio' if v in BAD else '',p['id']])
        n[role]+=1; n['no time']+=not t; n['bad']+=v in BAD
print(len(P),dict(n),'topics',len({p['topic'] for p in P}))
