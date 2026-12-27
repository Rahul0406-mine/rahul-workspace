import csv,re,random,statistics as st,sys,datetime as dt
D=sys.argv[1]; OUT=sys.argv[2]; SEED=20261223
r=list(csv.DictReader(open(D+'/video-list.csv')))
L=[x for x in r if x['length_seconds'] and int(x['length_seconds'])>180 and x['date']]
by={x['video_id']:x for x in L}
PULL=dt.date(2026,12,22); YEAR='2025-12-23'
def od(x): return dt.date.fromisoformat(x['date'])
OFF=re.compile(r"become a|hired|hiring expert|cohort|community|course promo|best business to start|roadmap|founder story|claygency|clay agency|wtf is|schedule their day|nobody tells you about go-to",re.I)
def chan(h): return [x for x in L if x['handle'].lower()=='@'+h.lower() and x['views'] and int(x['views'])>0]
def score(x,pool):
    o=[y for y in pool if y is not x and (PULL-od(y)).days>=14]
    o.sort(key=lambda y:abs((od(y)-od(x)).days)); o=o[:20]
    return int(x['views'])/st.median([int(y['views']) for y in o])
rows=[]
def add(ch,vid,kind,why,s=None): rows.append((ch,by[vid],kind,why,s))
GAP={'ericnowoslawski':('hxolLxHiydg','Buying signals: no topic for them in the bank yet'),
'hlibstorchak':('PoxkR7EM4bM','Cold calling as a method: not in the bank yet'),
'Tim-Yakubson':('15GFesOeaTo','CRM and RevOps for GTM engineers: not in the bank yet'),
'Cbwritescopy':('7FppYpXc1Ug','Personal video outreach: not in the bank yet')}
NAME={'ericnowoslawski':'Eric Nowoslawski','hlibstorchak':'Hlib Storchak','Tim-Yakubson':'Tim Yakubson','Cbwritescopy':'Christian Bonnier'}
rng=random.Random(SEED)
for h in GAP:
    pool=[x for x in chan(h) if not OFF.search(x['title'])]
    c=[(score(x,pool),x) for x in pool if x['date']>=YEAR and (PULL-od(x)).days>=14 and x['video_id']!=GAP[h][0]]
    c.sort(key=lambda t:-t[0])
    print(h,len(pool),'scored',len(c)); 
    for s,x in c[:6]: print('   top %.1f'%s,x['video_id'],int(x['length_seconds'])//60,x['views'],x['title'][:80])
    a=sorted([(s,x) for s,x in c if .75<=s<=1.25],key=lambda t:t[1]['video_id'])
    s,x=c[0]; add(NAME[h],x['video_id'],'standout','%.1f times its usual views'%s,s)
    s2,x2=rng.choice(a); print('   avg pool',len(a),x2['title']); add(NAME[h],x2['video_id'],'average','%.2f times its usual views, drawn at random from %d'%(s2,len(a)),s2)
    v,w=GAP[h]; add(NAME[h],v,'gap',w)
T=[('Cody Schneider','paF4J941uqg','topic','GTM engineering with Claude Code; his most viewed GTM video'),
('Cody Schneider','9jAun-5IxZE','gap','LinkedIn messages at scale: not in the bank yet'),
('Cody Schneider','9HRGNf_mCNM','ordinary','Sales and marketing operations in code'),
('The Signal','DtiKujg-gfc','overlap','Eric Nowoslawski is a guest, so repeats should show up'),
('The Signal','-mVPsYn50Qk','topic','Three operators on how to organize AI systems for GTM'),
('The Signal','83IkZW-7lfM','ordinary','Who does what: RevOps or GTM engineering'),
('Exit Five','Wnwr4UOdpjQ','gap','Positioning and launches: not in the bank yet'),
('Exit Five','WuV2WHc8y2E','topic','Learning from won and lost deals'),
('Exit Five','tkut7TKkfhA','ordinary','Choosing accounts and using AI for outbound'),
('RevOps Co-op','F1U-YNM3zoA','topic','Which outbound sales numbers matter'),
('RevOps Co-op','D7Pt3XxQ9yg','gap','Sales forecasts: not in the bank yet'),
('RevOps Co-op','ymCtzvMKpg0','ordinary','Why CRMs fail'),
('Deepline','xcmKswWJSY0','topic','A customer shows how its outbound runs'),
('Deepline','C-7NljdnSR0','topic','A customer shows its GTM data pipeline'),
('Deepline','xCYFsBpmmnA','gap','Account scoring by fit, timing and signals: not in the bank yet'),
('Smartlead','sUH08HB6Fog','topic','How an agency runs many clients with few people'),
('Smartlead','EWSGECVxbCc','overlap','Email setup at scale: tests repeats with the bank'),
('Smartlead','Q83JJIRbMFU','ordinary','Testing GTM ideas like a trial')]
for c,v,k,w in T: add(c,v,k,w)
assert len(rows)==30 and len({x[1]['video_id'] for x in rows})==30 and all(x[1]['date']>=YEAR for x in rows)
with open(OUT,'w',newline='') as f:
    w=csv.writer(f); w.writerow('channel,video_id,title,link,minutes,views,approx_date,kind,reason,score'.split(','))
    for c,x,k,why,s in rows: w.writerow([c,x['video_id'],x['title'],x['link'],round(int(x['length_seconds'])/60),x['views'],x['date'],k,why,'' if s is None else round(s,2)])
print(sum(int(x[1]['length_seconds']) for x in rows)/3600,'hours')
