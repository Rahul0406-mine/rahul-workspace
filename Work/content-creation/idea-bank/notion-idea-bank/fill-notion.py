"""Fill the Notion tables Videos and Ideas from the idea bank, through Notion's `ntn api`.
python3 fill-notion.py QUEUE_DIR CONDENSED_DIR TOPIC_MAP STATE.json [--dry] [--limit N] [--videos-only]
Safe to run again: STATE.json keeps the page id of every row already made. Prints counts only."""
import json,csv,re,sys,time,subprocess,collections,pathlib,threading
from concurrent.futures import ThreadPoolExecutor
a=[x for x in sys.argv[1:] if not x.startswith('--')]; dry='--dry' in sys.argv
limit=int(sys.argv[sys.argv.index('--limit')+1]) if '--limit' in sys.argv else None
Q,C=map(pathlib.Path,a[:2]); tm=json.load(open(a[2]))['sources']; S=pathlib.Path(a[3])
VID,IDEA='440c9add-1f96-8104-833a-000bac706868','440c9add-1f96-812a-adfc-000b4ddb4848'
J={'bank-A':'xmaYkKmE0aM','bank-B':'xLgUmmygR2I','bank-C':'t2G1N1pS_dY'}
BAD={'-dwof7n7ELE','DoPx2vGYkoA','NjNHNa1R_OM'}
P=json.load(open(Q/'points-bank.json')); O=json.load(open(Q/'overlaps.json')); by={p['id']:p for p in P}
status={r['video_id']:r for r in csv.DictReader(open(Q/'status.csv'))}
rt=lambda s:[{'text':{'content':s[i:i+2000]}} for i in range(0,len(s),2000)]
text=lambda s:{'rich_text':rt(s)}
sel=lambda s:{'select':{'name':s.replace(',',' ')[:100]} if s else None}
videos={}
for f in sorted(C.glob('*.md')):
    t=f.read_text(); m=re.search(r'watch\?v=([\w-]{11})',t); d=re.search(r'^What it is:\s*(.+)$',t,re.M)
    if not m or not d: continue
    v=m[1]; r=status.get(v,{}); src=re.search(r'^Source:\s*([^,\n]+)',t,re.M)
    videos[v]=dict(title=r.get('title') or tm.get(v,{}).get('title') or f.stem,creator=r.get('channel') or (src[1].strip() if src else ''),desc=d[1].strip(),
        minutes=round(int(r['seconds'])/60) if r.get('seconds','').isdigit() else None,body=re.sub(r'\A# .*\n+','',t))
G=collections.defaultdict(list); D=collections.defaultdict(list)
for g in O['groups']:
    n=len({by[y]['voice'] for y in g['points'] if y in by})
    for x,r in g['points'].items(): G[x].append((g['question'],r,n))
for d in O['disagreements']:
    x,y=d['points']
    for i,j in((x,y),(y,x)):
        if j in by: D[i].append(f"{by[j]['voice']}: {by[j]['text']} ({d['differs']})")
def video_body(v):
    r=videos[v]; p={'Title':{'title':rt(r['title'])},'Creator':text(r['creator']),'Description':text(r['desc']),'Link':{'url':'https://www.youtube.com/watch?v='+v},'Video ID':text(v)}
    if r['minutes']: p['Minutes']={'number':r['minutes']}
    if v in BAD: p['Check first']=text('Script was from dubbed audio')
    return {'parent':{'type':'data_source_id','data_source_id':VID},'properties':p,'markdown':r['body']}
def idea_body(p,pages):
    v=J.get(p['video'],p['video']); m=re.search(r'\[(\d+(?::\d\d)+)',p['text']); t=m[1] if m else ''; s=0
    for k in t.split(':') if t else []: s=s*60+int(k)
    g=G.get(p['id'],[]); role='Alone' if not g else 'Main point' if g[0][1]=='lead' else 'Adds to the main point'
    q={'Idea':{'title':rt(p['text'])},'Video':{'relation':[{'id':pages[v]}]},'Topic':sel(p['topic']),'Speaker':sel(p['voice']),
       'Question it answers':text(' | '.join(x[0] for x in g)),'Overlap':sel(role),'Speakers on this question':{'number':max((x[2] for x in g),default=1)},
       'Disagrees with':text('\n'.join(D.get(p['id'],[]))),'Watch':{'url':f'https://www.youtube.com/watch?v={v}'+(f'&t={s}s' if t else '')},'Time':text(t),'Point ID':text(p['id'])}
    if v in BAD: q['Check first']=text('Script was from dubbed audio')
    return {'parent':{'type':'data_source_id','data_source_id':IDEA},'properties':q}
state=json.loads(S.read_text()) if S.exists() else {'videos':{},'ideas':{}}
lock=threading.Lock(); nxt=[0.0]; failed=[]
def make(kind,key,body):
    for n in range(5):
        with lock: w=max(0,nxt[0]-time.time()); nxt[0]=max(nxt[0],time.time())+0.36
        time.sleep(w)
        r=subprocess.run([str(pathlib.Path.home()/'.local/bin/ntn'),'api','v1/pages','Notion-Version:2026-03-11','--data','@-'],input=json.dumps(body),capture_output=True,text=True)
        try: i=json.loads(r.stdout).get('id')
        except ValueError: i=None
        if i:
            with lock:
                state[kind][key]=i
                if len(state['ideas'])%25==0 or kind=='videos': S.write_text(json.dumps(state))
            return
        e=r.stdout+r.stderr
        if not re.search(r'\b429\b|rate.?limit|\b50[234]\b',e,re.I): break   # a timeout may have made the row: never repeat blindly
        time.sleep(3*2**n)
    failed.append((key,e[-300:]))
missing={J.get(p['video'],p['video']) for p in P}-set(videos)
if missing: sys.exit(f'no condensed script for {missing}')
print(len(videos),'videos,',len(P),'ideas,',len(state['videos']),'and',len(state['ideas']),'already made')
if dry:
    fake={v:'x' for v in videos}; b=[idea_body(p,fake) for p in P]
    print('longest idea',max(len(p['text']) for p in P),'| topics',len({p['topic'] for p in P}),'| speakers',len({p['voice'] for p in P}),'| no creator',[v for v in videos if not videos[v]['creator']],'| no minutes',sum(not r['minutes'] for r in videos.values()))
    print(json.dumps(video_body('xLgUmmygR2I'))[:900]); print(json.dumps(b[500])); sys.exit()
def run(kind,jobs):
    with ThreadPoolExecutor(3) as ex: list(ex.map(lambda j:make(kind,*j),jobs[:limit]))
    S.write_text(json.dumps(state)); print(kind,len(state[kind]),'made; failed',len(failed),failed[:3],flush=True)
    if failed: sys.exit(1)
run('videos',[(v,video_body(v)) for v in videos if v not in state['videos']])
if '--videos-only' in sys.argv: sys.exit()
run('ideas',[(p['id'],idea_body(p,state['videos'])) for p in P if p['id'] not in state['ideas'] and J.get(p['video'],p['video']) in state['videos']])
