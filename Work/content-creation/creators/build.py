import json,re,unicodedata,collections
from existing import E_ROWS
R='/home/rahulk/Work/Workspace/'
def norm(s):
    s=unicodedata.normalize('NFKD',s or '').encode('ascii','ignore').decode().lower()
    return re.sub(r'[^a-z0-9]','',s)
def num(s):
    s=str(s).lower().replace(',','').strip(); m=1
    if s.endswith('k'): m=1e3;s=s[:-1]
    elif s.endswith('m'): m=1e6;s=s[:-1]
    try:return float(s)*m
    except:return 0
T=json.load(open('taplio-authors.json'));X=json.load(open('x-authors.json'));S=json.load(open('substack-pubs.json'))
SEARCH=[json.loads(l) for l in open(R+'Work/content-creation/x-substack-library/index.jsonl')]
# ---- selection tests (stated before counting) ----
# LinkedIn: one logged post with >=1,000 likes, or >=2 logged posts with >=100 likes.
# X: one Article with >=1,000,000 views, or an Article with >=100,000 views that surfaced in a segment-pain search.
# Substack: >=2 top posts with >=500 likes among the logged top posts, or the publication surfaced in a segment-pain search.
SEGMAP={'new-buyers':'new-buyers','sell-without-founder':'selling-stops','cannot-take-more-clients':'capacity','lose-clients':'losing-clients','segment-pains':'segment-search','broad-b2b':'broad'}
rows=[]; byname={}; byhandle={}
for n,pl,h,v,lists,pur,note in E_ROWS:
    if pur.strip() in('format','broad') and n!='Dan Koe': h=''
    r={'name':n,'platforms':pl,'handle':h,'verdict_earlier':v,'earlier_lists':lists.split(),'purpose':pur.split(),'note':note,'segments':[],'numbers':{},'sources':['earlier list'],'origin':'earlier'}
    rows.append(r); byname[norm(n)]=r
    if h: byhandle[h.lower()]=r
ALIAS={'lennysnewsletter':'Lenny Rachitsky','oneusefulthing':'Ethan Mollick'}
def merge_or_new(key_name,handle,platform,new):
    key_name=ALIAS.get(norm(key_name)) or key_name
    r=byname.get(norm(key_name)) or (byhandle.get(handle.lower()) if handle else None)
    if r:
        if platform not in r['platforms']: r['platforms'].append(platform)
        if handle and not r['handle']: r['handle']=handle
        r['numbers'].update(new['numbers']); r['segments']=sorted(set(r['segments'])|set(new['segments']))
        r['sources']=sorted(set(r['sources'])|set(new['sources'])); r['purpose']=sorted(set(r['purpose'])|set(new['purpose']))
        r['origin']='earlier+logs'; return 'merged'
    r={'name':key_name,'platforms':[platform],'handle':handle,'verdict_earlier':'','earlier_lists':[],'purpose':new['purpose'],'note':new.get('note',''),'segments':new['segments'],'numbers':new['numbers'],'sources':new['sources'],'origin':'logs'}
    rows.append(r); byname[norm(key_name)]=r
    if handle: byhandle[handle.lower()]=r
    return 'new'
cnt=collections.Counter()
# LinkedIn
for a in T:
    L=sorted(p['likes'] for p in a['posts'])
    ok=(L[-1]>=1000) or sum(l>=100 for l in L)>=2
    if not ok: cnt['li-fail']+=1; continue
    seg=[]; pur=[]
    if 'taplio-log-top' in a['groups']: pur.append('format')
    if 'leadmagnet' in a['groups'] or 'leadmagnet-fail' in a['groups']: pur.append('lead-magnet'); seg.append('lead-magnet-search')
    if 'viral' in a['groups']: seg.append('founder-verification-search'); pur.append('founder-audience')
    best=max(a['posts'],key=lambda p:p['likes'])
    new={'purpose':pur or ['format'],'segments':seg,'numbers':{'li_followers':a['followers'],'li_posts_logged':len(a['posts']),'li_best_likes':best['likes'],'li_best_url':best['url']},'sources':['taplio-log ('+'+'.join(a['groups'])+')'],'note':(a.get('headline') or '')}
    cnt['li-'+merge_or_new(a['name'],'','linkedin',new)]+=1
XQ={'feast or famine':'new-buyers','pipeline dried up':'new-buyers','hire a salesperson':'selling-stops','stop doing sales myself':'selling-stops','agency burnout':'capacity','agency capacity':'capacity','I am the bottleneck':'capacity','delegate delivery':'capacity','document your process':'capacity','productized service':'capacity','lost a client':'losing-clients','fired a client':'losing-clients','warning signs client':'losing-clients','client churn':'losing-clients','client reporting ROI':'losing-clients','retainer':'losing-clients'}
# X
segq=collections.defaultdict(set)
for a in X:
    segs=[s for s in a['segments'] if s in('segment-pains',)]
for a in X:
    mv=max(num(x['views']) for x in a['articles']); xs=sorted({XQ[q] for q in a['segments'] if q in XQ}); inseg=bool(xs)
    ok=mv>=1_000_000 or (mv>=100_000 and inseg)
    h=a['handle']
    pre=byhandle.get(h.lower())
    if not ok and not pre: cnt['x-fail']+=1; continue
    best=max(a['articles'],key=lambda x:num(x['views']))
    new={'purpose':['format'] if not inseg else ['format','founder-audience'],'segments':sorted(set(a['segments'])-{'segment-pains','broad-b2b'}) if False else (xs if inseg else ['broad']),'numbers':{'x_articles_logged':len(a['articles']),'x_best_views':mv,'x_best_bookmarks':num(best['bookmarks']),'x_best_url':best['url'],'x_best_title':best['title']},'sources':['x-substack-library/xarticles.jsonl'],'note':''}
    cnt['x-'+merge_or_new(a['name'] or h,h,'x',new)]+=1
# Substack
segpub=set()
for s in SEARCH:
    u=s.get('url','')
    m=re.match(r'https?://([^/.]+)\.substack\.com',u)
    if m and s.get('segment') in SEGMAP and s['segment'] not in('broad-b2b','format-checks'): segpub.add(m.group(1))
for s in S:
    big=sum((p['likes'] or 0)>=500 for p in s['posts'])
    ok=big>=2
    if not ok: cnt['ss-fail']+=1; continue
    best=max(s['posts'],key=lambda p:p['likes'] or 0)
    new={'purpose':['format'],'segments':['broad'],'numbers':{'ss_posts_logged':len(s['posts']),'ss_posts_500plus_likes':big,'ss_best_likes':best['likes'],'ss_best_url':best['url'],'ss_ranking':s.get('ranking'),'ss_cats':s.get('cats')},'sources':['x-substack-library/ss-top-posts.jsonl'],'note':s.get('author') or ''}
    cnt['ss-'+merge_or_new(s['name'],'','substack',new)]+=1
# Substack segment-search publications
seen=collections.Counter()
for s in SEARCH:
    m=re.match(r'https?://([^/.]+)\.substack\.com',s.get('url',''))
    if m and s.get('segment') in('new-buyers','sell-without-founder','cannot-take-more-clients','lose-clients'):
        seen[(m.group(1),SEGMAP[s['segment']])]+=1
pubs=collections.defaultdict(lambda:{'segs':set(),'titles':[]})
for s in SEARCH:
    m=re.match(r'https?://([^/.]+)\.substack\.com',s.get('url',''))
    if m and s.get('segment') in SEGMAP and s['segment'] not in('broad-b2b','format-checks'):
        pubs[m.group(1)]['segs'].add(SEGMAP[s['segment']]); pubs[m.group(1)]['titles'].append((s['title'],s['url'],s.get('score')))
for sub,v in pubs.items():
    best=max(v['titles'],key=lambda t:t[2] or 0)
    new={'purpose':['founder-audience'],'segments':sorted(v['segs']),'numbers':{'ss_segment_hits':len(v['titles']),'ss_best_hit_title':best[0],'ss_best_hit_url':best[1]},'sources':['x-substack-library/index.jsonl (segment searches)'],'note':'found by segment search; no reach numbers yet'}
    cnt['ssseg-'+merge_or_new(sub,'','substack',new)]+=1
for i,r in enumerate(rows,1): r['id']=f'C{i:03d}'
with open('creators.jsonl','w') as f:
    for r in rows: f.write(json.dumps(r,ensure_ascii=False)+'\n')
json.dump(rows,open('creators.json','w'),indent=1,ensure_ascii=False)
print(cnt); print(len(rows), collections.Counter(r['origin'] for r in rows))
