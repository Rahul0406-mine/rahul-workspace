#!/usr/bin/env python3
"""Find and add free-license images. Only public domain, CC0, CC BY and CC BY-SA pass.
  find.py search "query" [--from commons|openverse] [-n 12]   lists candidates, writes a contact sheet to look at
  find.py search "Category name" --from category [--start B]   lists files of one Commons category (no search engine, rarely busy)
  find.py search "words in title" --from unsplash [--skip 12]  CC0 Unsplash photos on Commons, from a local title list ($STYLE_TMP/unsplash-titles.txt)
  find.py add GROUP ENTRY-ID "File:Title.jpg" [--slot 1|2]    Wikimedia Commons file, by exact title
  find.py add GROUP ENTRY-ID openverse:UUID [--slot 1|2]      Openverse image, by id
Add saves images/GROUP/ENTRY-ID-SLOT.jpg (max 1000 px, overwrites that slot) and prints the example JSON to paste in the entry."""
from concurrent import futures
import sys,json,re,time,fcntl,html,subprocess,tempfile,os,argparse,pathlib,requests
R=pathlib.Path(__file__).resolve().parent.parent
TMP=os.environ.get('STYLE_TMP') or tempfile.gettempdir()
S=requests.Session();S.headers['User-Agent']='style-library-research/1.0 (python-requests)'
OK=re.compile(r'^(cc0|public domain|pd|cc[ -]by([ -]sa)?([ -]\d|$)|no restrictions)',re.I)
H=lambda r:r.content[:300].decode('latin1')
def get(u,**k):
    for i in range(6):
        with open(TMP+'/style-find.lock','w') as f:
            fcntl.flock(f,2);r=S.get(u,timeout=40,**k);time.sleep(.35)
        if r.status_code in(429,503):time.sleep(int(r.headers.get('retry-after')or 4*(i+1))+1);continue
        r.raise_for_status()
        if 'too-busy' in H(r) or 'ratelimited' in H(r):time.sleep(int(r.headers.get('retry-after')or 4*(i+1))+1);continue
        return r
    raise SystemExit('rate limited, try again later: '+u)
txt=lambda s:re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',s or ''))).strip()
def small(i):
    # full-size originals are throttled hard, scaled copies are not
    u=(i.get('thumburl')or i['url']).split('?')[0]
    if '/thumb/' in u or i['width']<=330 or '/commons/' not in u:return u
    return u.replace('/commons/','/commons/thumb/')+('/500px-' if i['width']>500 else '/330px-')+u.rsplit('/',1)[1]+('.jpg' if u.lower().endswith(('.tif','.tiff')) else '')
def commons(params):
    q=dict(action='query',format='json',prop='imageinfo',iiprop='url|extmetadata|size|mime',iiurlwidth=960,**params)
    ps=get('https://commons.wikimedia.org/w/api.php',params=q).json().get('query',{}).get('pages',{})
    o=[]
    for p in sorted(ps.values(),key=lambda p:p.get('index',0)):
        if 'imageinfo' not in p:continue
        i=p['imageinfo'][0];m={k:txt(str(v.get('value','')))for k,v in i.get('extmetadata',{}).items()}
        o.append(dict(id=p['title'],title=re.sub(r'\.\w+$','',p['title'][5:]),author=m.get('Artist','')[:120]or'Unknown',date=m.get('DateTimeOriginal','')[:40],license=m.get('LicenseShortName',''),licenseUrl=m.get('LicenseUrl',''),source=i['descriptionurl'],img=small(i),size=f"{i['width']}x{i['height']}",desc=m.get('ImageDescription','')[:160]))
    return o
def ov(r):
    l=r['license'];n={'cc0':'CC0','pdm':'Public domain'}.get(l,f"CC {l.upper()} {r.get('license_version')or''}".strip())
    return dict(id='openverse:'+r['id'],title=r.get('title')or'Untitled',author=r.get('creator')or'Unknown',date='',license=n,licenseUrl=r.get('license_url')or'',source=r['foreign_landing_url'],img=r['url'],thumb=r['thumbnail'],size=f"{r.get('width')}x{r.get('height')}",desc='')
def main():
    a=argparse.ArgumentParser();a.add_argument('cmd');a.add_argument('args',nargs='+');a.add_argument('--from',dest='src',default='commons');a.add_argument('-n',type=int,default=12);a.add_argument('--skip',type=int,default=0);a.add_argument('--start',default='');a.add_argument('--slot',type=int,default=1);a=a.parse_args()
    if a.cmd=='search':
        if a.src=='commons':c=commons(dict(generator='search',gsrsearch=a.args[0]+' filetype:bitmap',gsrnamespace=6,gsrlimit=a.n))
        elif a.src=='unsplash':
            w=a.args[0].lower().split();ts=[t for t in open(TMP+'/unsplash-titles.txt').read().split('\n')if all(re.search(r'\b'+x,t.lower())for x in w)]
            print(len(ts),'titles match');c=commons(dict(titles='|'.join(ts[a.skip:a.skip+min(a.n,24)])))if ts else[]
        elif a.src=='category':c=commons(dict(generator='categorymembers',gcmtitle='Category:'+a.args[0],gcmtype='file',gcmlimit=a.n,**({'gcmstartsortkeyprefix':a.start}if a.start else{})))
        else:c=[ov(r)for r in get('https://api.openverse.org/v1/images/',params=dict(q=a.args[0],license='cc0,pdm,by,by-sa',page_size=min(a.n,20))).json()['results']]
        for x in c:
            if not x['license'].strip():x['license']='?'
        c=[x for x in c if OK.match(x['license'])];d=tempfile.mkdtemp(prefix='find-',dir=TMP);cmd=['montage']
        def th(x):
            u=x.get('thumb')or x['img'].replace('/960px-','/330px-')
            for i in range(4):
                r=S.get(u,timeout=30)
                if r.status_code!=429:break
                time.sleep(3*(i+1))
            return r.content if r.ok else None
        with futures.ThreadPoolExecutor(3)as ex:bs=list(ex.map(th,c))
        for k,(x,b)in enumerate(zip(c,bs)):
            print(f"[{k}] {x['id']} | {x['license']} | {x['author'][:40]} | {x['date'][:12]} | {x['size']} | {x['desc'][:90]}"+(''if b else' (no thumb)'))
            if b:p=f'{d}/{k}';open(p,'wb').write(b);cmd+=['-label',str(k),p+'[0]']
        if len(cmd)>1:
            subprocess.run(cmd+['-thumbnail','300x300','-geometry','300x300+6+6','-tile','4x',f'{d}/sheet.jpg'],check=False);print('LOOK AT:',f'{d}/sheet.jpg')
        else:print('nothing with a free license')
        return
    g,e,i=a.args
    if i.startswith('openverse:'):x=ov(get(f'https://api.openverse.org/v1/images/{i[10:]}/').json())
    else:
        x=commons(dict(titles=i))
        if not x:raise SystemExit('not found: '+i)
        x=x[0]
    if not OK.match(x['license']):raise SystemExit('license not allowed: '+x['license'])
    o=R/f'images/{g}/{e}-{a.slot}.jpg';t=tempfile.mkdtemp(prefix='add-',dir=TMP)+'/in';open(t,'wb').write(get(x['img']).content)
    subprocess.run(['magick',t+'[0]','-auto-orient','-background','white','-flatten','-resize','1000x1000>','-strip','-quality','82',str(o)],check=True)
    print(json.dumps(dict(file=str(o.relative_to(R)),kind='real',title=x['title'],author=x['author'],date=x['date'],source=x['source'],license=x['license'],licenseUrl=x['licenseUrl'],shows='FILL: which marks of the style are visible here'),ensure_ascii=False,indent=1))
main()
