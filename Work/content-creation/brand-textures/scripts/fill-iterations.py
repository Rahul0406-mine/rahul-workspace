#!/usr/bin/env python3
"""Fill the Notion database "Element iterations" from a versions.csv, pictures uploaded into Notion.

  fill-iterations.py claude [--dry] [--one]
  fill-iterations.py chatgpt RESULT_FOLDER ... [--dry] [--one]     folders inside the repo, results on main
  fill-iterations.py check                                          read back the counts

Safe to run again: a row whose "File in GitHub" is already there is skipped. Adds rows only.
Never writes "My pick" or "My note": those are Rahul's. Uses the ntn login.
"""
import csv,html,json,pathlib,re,subprocess,sys,time
from collections import Counter
from urllib.parse import quote
R=pathlib.Path(__file__).resolve().parents[4];B=R/'Work/content-creation/brand-textures'
DB='441c9add-1f96-812d-8430-000b8ce2f22b';STYLES='43ec9add-1f96-817d-b65a-000bf14d2979'
NTN=str(pathlib.Path.home()/'.local/bin/ntn')
CATS=['Lines','Shapes','Marks and signs','Text','Pictures and figures','Surface effects','Boxes and labels','Text groups','Numbers and progress','Chart pieces','Connectors','Screens and devices','Full set']
# short ids used in v2/versions.csv -> "Style id" in the Styles table. Every other id is already the same.
V2={'Red chalk (gesture drawing)':['gesture-drawing'],'Engraving':['engraving'],'Monoline line art':['monoline-line-art'],'Mosaic':['mosaic'],'Etching with aquatint':['etching-aquatint'],
'Pointillism (Signac)':['pointillism'],'Acrylic':['acrylic'],'Japanese gold leaf (Rinpa)':['rinpa-gold-screen'],'Whiteboard doodle':['doodle-sketch'],'Renaissance and fresco':['renaissance','fresco'],
'Vermeer, cracked old oil':['vermeer'],'Stipple portrait hedcut':['stipple-hedcut'],'Scratchboard':['scratchboard'],'Ukiyo-e woodblock':['ukiyo-e'],'Blue and white porcelain':['blue-white-porcelain'],
'Leonardo notebooks':['leonardo-notebooks'],'Kintsugi':['kintsugi']}

def ntn(*a,data=None):
    for n in range(5):
        r=subprocess.run([NTN,*a],capture_output=True,timeout=100,**({'input':data}if data else{'stdin':subprocess.DEVNULL}));t=(r.stdout+r.stderr).decode(errors='replace')
        try:
            d=json.loads(r.stdout)
            if d.get('object')!='error':time.sleep(.35);return d
        except ValueError:pass
        if not re.search(r'\b429\b|rate.?limit|\b50[23]\b',t,re.I):break   # a timeout may have made the row: never repeat blindly
        time.sleep(3*2**n)
    sys.exit('Notion refused: '+t[-400:])
def rows(ds):
    out=[];c=None
    while 1:
        d=ntn('api',f'v1/data_sources/{ds}/query','--data',json.dumps({'page_size':100,**({'start_cursor':c}if c else{})}));out+=d['results'];c=d.get('next_cursor')
        if not c:return out
txt=lambda p:''.join(x['plain_text']for x in p[p['type']])
rt=lambda s:[{'text':{'content':s[i:i+1900]}}for i in range(0,len(s),1900)]
gh=lambda f:'https://github.com/Rahul0406-mine/rahul-workspace/blob/main/'+quote(str(f.relative_to(R)))
def made(m,by=''):
    m=m.lower()
    if 'image tool'in by or 'generated'in m:return'Mixed'if by=='both'or re.search('extract|measur|drawn',m)else'Image tool'
    if m=='measured, then drawn':return'Measured then drawn'
    e='extract'in m;d='drawn'in m or'measur'in m
    return'Mixed'if e and d else'Pulled from the picture'if e else'Drawn by code'if d else''

def claude():
    v=B/'v2';why={};out=[]
    page=(R/'Work/artifacts/brand-textures/index.html').read_text()
    for m in re.finditer(r'<h3>([^<]+)<span>.*?<p class="sig">.*?</p><p>(.*?)</p>',page,re.S):why[m[1].strip()]=html.unescape(re.sub('<[^>]+>','',m[2])).strip()
    for r in csv.DictReader(open(v/'versions.csv')):
        plain=r['style id']=='plain'
        w=''if plain else why.get(r['name'])
        if w is None:sys.exit('no sentence on the page for '+r['name'])
        cc=r['license']=='CC BY-SA 4.0'
        out.append(dict(name=r['name']if plain else f"{r['name']}: {r['style']}",file=v/r['file'],cat=r['category'],kind='Plain'if plain else'Version',result='Kept',pick=r['picked for its category']=='yes',why=w,
          style=[]if plain else V2[r['style']],made=''if plain else made(r['method']),credit=f"{r['artist']}, CC BY-SA 4.0"if cc else''))
    D='Dropped';E='Works, but three other figure styles came first because Rahul asked for them in his notes. Not a failure.'
    for f,n,c,s,w in[('figures-engrave','Pictures and figures, engraving','Pictures and figures',['engraving'],E),('figures-greek','Pictures and figures, Greek vase','Pictures and figures',['greek-vase'],E),
      ('marks-derain','Marks and signs, Derain dabs','Marks and signs',['fauvism'],'Single dabs are about 20 pixels in the picture, so they turn into blurry blobs when larger.'),
      ('shapes-mosaic-as-one-tile','Shapes, mosaic as one repeating tile','Shapes',['mosaic'],'One repeating tile cut from a photo looked like cracked mud or bark. Mosaic needs near-square tiles in rows, light gaps, and a color change from tile to tile.'),
      ('surface-klimt','Surface effects, Klimt gold flakes','Surface effects',['klimt'],'A ground full of gold flakes, no text stays readable on it. The flakes work only for a glow or a fade.'),
      ('text-lautrec','Text, Lautrec lettering','Text',['belle-epoque-poster'],'Looked like a comic font on burlap, not like his lettering.')]:
        same=[x for x in out if x['cat']==c and set(s)<=set(x['style'])]
        out.append(dict(name=f'Dropped: {n}',file=v/f'dropped/{f}.png',cat=c,kind='Version',result=D,pick=False,why=w,style=s,made=same[0]['made']if same else DROPPED_MADE.get(f,''),credit=same[0]['credit']if same else''))
    both='; '.join(dict.fromkeys(x['credit']for x in out if x['credit']and x['kind']=='Version'and x['name'].split(':')[0]in('Shapes 1','Numbers and progress 1','Connectors 1')))
    for s,w in[('renaissance','One brown ink, one plaster ground, one gold. Gold goes only on the thing to look at.'),('night','One cream ink, one cracked dark ground, one gold. The strongest in a feed and on video.'),('daylight','One blue ink, one cream paper, one red. The lightest and easiest to read.')]:
        for k in('post','cover'):out.append(dict(name=f'{s.title()} set, {k}',file=v/f'sets/{s}_{k}.png',cat='Full set',kind='Full set',result='Kept',pick=s=='renaissance',why=w,style=[],made='',credit=both if s=='night'else''))
    return out
# how each was made, from `how` and `src` in v2/src/styles.py and styles2.py
DROPPED_MADE={'figures-engrave':'Measured then drawn','figures-greek':'Pulled from the picture','marks-derain':'Pulled from the picture','surface-klimt':'Pulled from the picture','text-lautrec':'Pulled from the picture'}

def chatgpt(folders):
    out=[]
    for d in folders:
        d=pathlib.Path(d).resolve()
        for r in csv.DictReader(open(d/'versions.csv')):
            st=r['category'].lower().startswith('set');drop=r['kept or dropped'].strip().lower()=='dropped'
            lic=r['license'].split(';');art=r['artist'].split(';');src=[a.strip()+', '+l.strip()for a,l in zip(art,lic)if re.match(r'CC BY',l.strip())]
            n=r['name']if st else f"{r['name']}: {r['style']}"
            out.append(dict(name=('Dropped: 'if drop else'')+n+' (ChatGPT)',file=d/r['file'],cat='Full set'if st else r['category'],kind='Full set'if st else'Version',result='Dropped'if drop else'Kept',
              pick=r['picked for its category'].strip().lower()=='yes',why=r['why'],style=[]if st else r['style id'].split('-and-'),made=''if st else made(r['method'],r['made by'].strip().lower()),credit='; '.join(dict.fromkeys(src))))
    return out

def check():
    q=rows(DB);P=lambda r,k:r['properties'][k]
    sel=lambda k:dict(Counter((P(r,k)['select']or{}).get('name','')for r in q))
    u=[P(r,'File in GitHub')['url']for r in q]
    print(len(q),'rows |',sel('Made by'),sel('Kind'),sel('Result'));print(sel('Category'))
    print('without picture',sum(not P(r,'Picture')['files']for r in q),'| not stored in Notion',sum(f['type']!='file'for r in q for f in P(r,'Picture')['files']),'| duplicate files',len(u)-len(set(u)),'| suggested',sum(P(r,'Maker suggests')['checkbox']for r in q),'| with style',sum(bool(P(r,'Style')['relation'])for r in q))

def main():
    a=[x for x in sys.argv[1:]if not x.startswith('--')];dry='--dry'in sys.argv
    if a[0]=='check':return check()
    L=claude()if a[0]=='claude'else chatgpt(a[1:]);who='Claude'if a[0]=='claude'else'ChatGPT'
    L=[x for c in CATS for x in L if x['cat']==c]
    lost=[x['name']for x in L if not x['file'].is_file()or x['cat']not in CATS]
    if lost:sys.exit(f'picture or category missing: {lost}')
    print(len(L),'rows ready',dict(Counter(x['kind']+' '+x['result']for x in L)))
    if dry:
        for i,x in enumerate(L,1):print(i,x['name'],'|',x['made'],'|',','.join(x['style']),'|',x['credit'],'|','suggested'if x['pick']else'')
        return
    ids={txt(r['properties']['Style id']):r['id']for r in rows(STYLES)}
    miss={s for x in L for s in x['style']if s not in ids}
    if miss:sys.exit(f'style not in the Styles table: {miss}')
    old=rows(DB);have={r['properties']['File in GitHub']['url']for r in old}
    base=0 if who=='Claude'else max([r['properties']['Order']['number']or 0 for r in old]+[0]);n=0
    for i,x in enumerate(L,1):
        u=gh(x['file'])
        if u in have:continue
        if x['file'].stat().st_size>5e6:sys.exit(f"{x['file'].name} is over 5 MB, the limit of the free Notion plan")
        f=ntn('api','v1/file_uploads','--data',json.dumps({'mode':'single_part','filename':x['file'].name,'content_type':'image/png'}))
        f=ntn('api',f"v1/file_uploads/{f['id']}/send",'-X','POST','--file',str(x['file']))
        if f.get('status')!='uploaded':sys.exit('upload not finished: '+x['name'])
        sel=lambda v:{'select':{'name':v}if v else None}
        p={'Name':{'title':rt(x['name'])},'Picture':{'files':[{'type':'file_upload','file_upload':{'id':f['id']},'name':x['file'].name}]},'Made by':sel(who),'Category':sel(x['cat']),'Kind':sel(x['kind']),'Result':sel(x['result']),
           'Maker suggests':{'checkbox':x['pick']},'Why':{'rich_text':rt(x['why'])},'Style':{'relation':[{'id':ids[s]}for s in x['style']]},'How it was made':sel(x['made']),'Credit needed':{'rich_text':rt(x['credit'])},'File in GitHub':{'url':u},'Order':{'number':base+i}}
        ntn('api','v1/pages','--data','@-',data=json.dumps({'parent':{'type':'data_source_id','data_source_id':DB},'properties':p}).encode());n+=1
        if '--one'in sys.argv:break
    print(n,'rows added');check()
main()
