import sys; sys.path.insert(0,'/home/user/w/build')
from build import *
import csv
def exname(i):
    m=MD[i];s=m['set']
    if s=='long': return [m['creator'],m['name'],'long video']
    if s=='short': return [m['creator'],m['name'],'short video']
    if s=='board':
        n=re.sub(r'^.*?_(light|dark)_','',m['name']).replace('-',' '); return [m['creator'],n,'board']
    t=re.sub(r'\s+',' ',m['name']).strip(); t=' '.join(t.split()[:7]); return [m['creator'],t+'…','LinkedIn post']
K=[]
for k in order:
    d=D[k]
    if d['n']==0: continue
    K.append(dict(i=k,l=d['lev'],f=d['fam'],n=d['name'],d=d['draw'],u=d['use'],m=d['mv'],p=d['parts'],c=d['n'],mv=d['moving'],by=[d['main'].get(x,0) for x in MAIN]+[d['posts']],o=d['others'],x=[exname(i) for i in d['ex']]))
NOT=[('Bands that split and join','p M8,14_C50,14_50,10_112,10_V30_C60,30_60,44_8,44_Z b5;p M8,46_C50,46_60,52_112,52_V70_C60,70_50,62_8,62_Z k5;p M8,44_C60,44_50,34_112,34_V48_C60,50_50,46_8,46_Z m','Shows how much flows where, such as leads by channel (Sankey)'),
('Boxes inside a box','r 10 8 56 40 0 b;r 68 8 42 24 0 k;r 68 34 42 14 0 m;r 10 50 34 22 0 m;r 46 50 34 22 0 b;r 82 50 28 22 0 k','Shows shares of many parts at once (treemap)'),
('Slope lines','l 24 10 24 70 g;l 96 10 96 70 g;l 24 20 96 48;l 24 40 96 24 o3;l 24 58 96 62;c 24 40 4 k;c 96 24 4 k','Before and after for many things together'),
('Range bar with two dots','l 20 22 90 22 g;l 40 22 78 22;c 40 22 5 b;c 78 22 5 k;l 20 42 100 42 g;l 30 42 60 42;c 30 42 5 b;c 60 42 5 k;l 20 62 100 62 g;l 54 62 96 62;c 54 62 5 b;c 96 62 5 k','Shows the gap between two values per row'),
('Overlapping circles','c 46 40 26 b5b;c 74 40 26 k5;t 60 44 both S','Shows what two groups share (Venn)'),
('Curly bracket','p M52,10_Q62,10_62,22_V32_Q62,40_72,40_Q62,40_62,48_V58_Q62,70_52,70;x 12 16 30;x 12 34 24;x 12 52 30;t 92 44 total L','Groups several lines under one label'),
('Band around a line','p M12,54_L40,40_L70,34_L108,8_V34_L70,50_L40,56_L12,66_Z b5;p M12,60_L40,48_L70,42_L108,20 o3','Shows how sure a number is'),
('Iceberg','p M60,8_L76,30_H42_Z k;l 6 32 114 32;p M34,36_H86_L96,54_L74,74_L44,70_L24,52_Z b','Small part seen, large part hidden. One of Nick\'s templates has this name, but it never stayed on screen')]
assert not any(n in [k['n'] for k in K] for n,_,_ in NOT)
S=dict(k=K,not_=[dict(n=a,d=b,u=c) for a,b,c in NOT],main=MAIN,st=stats,lv=[stats['lev'][1],stats['lev'][2],stats['lev'][3]])
S['st']['posters']=stats['creators']-5
t=open('page.html').read().replace('/*DATA*/',json.dumps(S,ensure_ascii=False,separators=(',',':')).replace('</','<\\/'))
core=set()
def walk(i):
    if i in core: return
    core.add(i); [walk(j) for j in D[i]['parts']]
[walk(k['i']) for k in K if k['l']==3]
CORE=sum(D[i]['lev']==1 for i in core); print('core',CORE)
for a,b in dict(CORE=CORE,REST=S['lv'][0]-CORE,TOTAL=sum(S['lv']),L1=S['lv'][0],L2=S['lv'][1],L3=S['lv'][2],USED=stats['used'],ALL=f"{stats['total']:,}",POSTERS=S['st']['posters']).items(): t=t.replace('{{'+a+'}}',str(b))
lt=re.findall(r'\{\{[A-Z0-9]+\}\}',t); assert not lt, lt
import os
os.makedirs('/home/user/w/out',exist_ok=True); open('/home/user/w/out/index.html','w').write(t); print(len(t),S['lv'],stats)
P='/mnt/project-files/graphic-elements/'
json.dump([dict(id=k,level=['part','group','whole infographic'][D[k]['lev']-1],family=D[k]['fam'],name=D[k]['name'],use=D[k]['use'],how_it_moves=D[k]['mv'],parts=D[k]['parts'],used_in=D[k]['usedin'],graphics=D[k]['n'],still=D[k]['still'],moving=D[k]['moving'],creators=D[k]['main'],linkedin_posts=D[k]['posts'],drawing=D[k]['draw']) for k in order if D[k]['n']],open(P+'elements.json','w'),ensure_ascii=False,indent=1)
w=csv.writer(open(P+'graphics-tagged.csv','w'));w.writerow(['id','source','creator','name','still_or_moving','elements_seen','status'])
for m in M:
    i=m['id'];st='counted' if i in use else 'only a photo' if i in none else 'same picture as '+dups[i] if i in dupset else 'no picture' if i in nopic else 'only a move or scene change'
    w.writerow([i,m['set'],m['creator'],m['name'],'moving' if m['move']=='motion' else 'still','; '.join(D[k]['name'] for k in order if i in use and k in use[i]),st])
