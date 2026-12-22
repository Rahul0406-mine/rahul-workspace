#!/usr/bin/env python3
"""Picture sheets for judging the library by eye. Puts every example of every style on a few big JPGs, labelled.
  sheets.py                                   all of entries/*.json -> sheets/
  sheets.py --name real-art "art-real*.json"  only these entry files -> sheets/real-art-NN.jpg (run this for a new set; old sheets stay as they are)
  --commit SHA   also write sheets/index.md, a table of every style with direct links to each single picture at that commit
  --max N   most pictures on one sheet (default 36)      --check   only check what is there, write nothing
Numbers live in sheets/numbers.json. A style keeps its number for good; new styles get the next free ones.
Needs Pillow and the Inter font."""
import json,sys,math,pathlib,argparse,collections,hashlib
from PIL import Image,ImageDraw,ImageFont
R=pathlib.Path(__file__).resolve().parent.parent;OUT=R/'sheets'
p=argparse.ArgumentParser();p.add_argument('files',nargs='*',default=['*.json']);p.add_argument('--name',default='');p.add_argument('--max',type=int,default=36);p.add_argument('--commit',default='');p.add_argument('--check',action='store_true');A=p.parse_args()
W,PAD,GAP,PG=2400,36,30,8          # sheet width, edge, gap between styles, gap between two pictures of one style
MINW=300                            # narrowest style block, so the label fits
FD=pathlib.Path('/usr/share/fonts/opentype/inter')
F=lambda w,s:ImageFont.truetype(str(FD/f'Inter-{w}.otf'),s)
fNum,fName,fFam,fTag,fH,fS=F('Bold',30),F('SemiBold',27),F('Regular',21),F('Medium',19),F('Bold',46),F('Regular',26)
ORDER=['art','photo','color','design','video']
TITLE={'art':'Art and illustration','photo':'Photography','color':'Film looks and color grades','design':'Graphic design','video':'Video and motion'}
KIND={'real':'found','made':'made by us','approximation':'our color look'}
NOTE={'color':'Every look is applied to the same two photos. The unnumbered block at the start is the photo before any look.',
      'video':'One still frame from each clip of about 4 seconds. The movement is NOT shown here.'}

ents=[]
for g in A.files:
    fs=sorted((R/'entries').glob(g))
    if not fs:sys.exit('no entry file '+g)
    for f in fs:ents+=json.load(open(f))
assert len({e['id'] for e in ents})==len(ents),'an id is there twice'
groups=[g for g in ORDER if any(e['group']==g for e in ents)];groups+=sorted({e['group'] for e in ents}-set(ORDER))
def pic(x):
    f=R/x['file']
    return f.with_suffix('.jpg') if f.suffix=='.mp4' else f       # clips are not in git; their still is
plan=[]                                                         # (group, part, parts, styles)
for g in groups:
    es=[e for e in ents if e['group']==g];fam=list(dict.fromkeys(e['family'] for e in es))
    es.sort(key=lambda e:fam.index(e['family']))                 # families together, order inside a family kept
    n=sum(len(e['examples']) for e in es);k=math.ceil(n/A.max);cuts=[0]
    run=[0]
    for e in es:run.append(run[-1]+len(e['examples']))
    for i in range(1,k):                                         # cut near the even point, at a family edge when one is close
        ideal=n*i/k;edge=[j for j in range(cuts[-1]+1,len(es)) if es[j]['family']!=es[j-1]['family'] and abs(run[j]-ideal)<=.22*n/k]
        cuts.append(min(edge or range(cuts[-1]+1,len(es)),key=lambda j:abs(run[j]-ideal)))
    cuts.append(len(es))
    plan+=[(g,i+1,k,es[cuts[i]:cuts[i+1]]) for i in range(k)]
nf=OUT/'numbers.json';num=json.load(open(nf)) if nf.exists() else {}
for _,_,_,es in plan:
    for e in es:num.setdefault(e['id'],max(num.values(),default=0)+1)

def wrap(t,f,w):
    out=['']
    for x in t.split():
        c=(out[-1]+' '+x).strip()
        if f.getlength(c)<=w or not out[-1]:out[-1]=c
        else:out.append(x)
    return out
class Block:
    def __init__(s,pics,tags,no,name,family):
        s.pics,s.tags,s.no,s.name,s.family=pics,tags,no,name,family
        s.r=[];s.im=[]
        for q in pics:
            with Image.open(q) as im:s.r.append(im.width/im.height)
    def picw(s,h):return sum(s.r)*h+PG*(len(s.r)-1)
    def width(s,h):return max(s.picw(h),MINW)
    def label(s,w):return wrap(s.name,fName,w-(fNum.getlength(s.no+'  ') if s.no else 0)),wrap(s.family,fFam,w)
    def labh(s,w):a,b=s.label(w);return 30+34*len(a)+27*len(b)+6
def rowh(bs):
    lo,hi=60,1400
    for _ in range(40):
        m=(lo+hi)/2
        if sum(b.width(m) for b in bs)+GAP*(len(bs)-1)>W-2*PAD:hi=m
        else:lo=m
    return lo
def high(rs,hs):return sum(h+max(b.labh(b.width(h)) for b in r)+GAP for r,h in zip(rs,hs))+136
def rows(bs):
    """Split into rows. Chat apps shrink a picture to about 2048 on its long side, so pick the split that leaves the pictures largest after that."""
    ok=[];eff=lambda rs,hs:min(hs)*.3+sum(hs)/len(hs)*.7 if (H:=high(rs,hs))<=W else (min(hs)*.3+sum(hs)/len(hs)*.7)*W/H
    t=[sum(b.r) for b in bs]
    if max(t)/min(t)<1.05:                                      # all the same shape: an even grid, so sizes compare fairly
        for n in range(2,7):
            h=rowh(bs[:n]);rs=[bs[i:i+n] for i in range(0,len(bs),n)];hs=[h]*len(rs);ok.append((eff(rs,hs),rs,hs))
        return max(ok,key=lambda o:o[0])[1:]
    for n in range(2,len(bs)//2+1):                             # else rows of close to equal height
        h0=(W-2*PAD)/(sum(t)/n);INF=1e18;c=[[INF]*(len(bs)+1) for _ in range(n+1)];pr=[[0]*(len(bs)+1) for _ in range(n+1)];c[0][0]=0
        for r in range(1,n+1):
            for j in range(r,len(bs)+1):
                for i in range(max(r-1,j-10),j):
                    if c[r-1][i]<INF:
                        v=c[r-1][i]+math.log(rowh_c(bs,i,j)/h0)**2
                        if v<c[r][j]:c[r][j]=v;pr[r][j]=i
        if c[n][len(bs)]>=INF:continue
        cut=[len(bs)]
        for r in range(n,0,-1):cut.append(pr[r][cut[-1]])
        cut=cut[::-1];rs=[bs[cut[i]:cut[i+1]] for i in range(n)];hs=[rowh(r) for r in rs];ok.append((eff(rs,hs),rs,hs))
    return max(ok,key=lambda o:o[0])[1:]
_c={}
def rowh_c(bs,i,j):
    k=(id(bs),i,j)
    if k not in _c:_c[k]=rowh(bs[i:j])
    return _c[k]

pre=A.name+'-' if A.name else ''
man=[];drawn=collections.Counter();OUT.mkdir(exist_ok=True);total=len(plan)
for si,(g,part,parts,es) in enumerate(plan,1):
    bs=[]
    if g=='color':bs.append(Block([R/'images/color/original-portrait.jpg',R/'images/color/original-scene.jpg'],['before','before'],'','Before: no look applied','Reference photos, not a style'))
    for e in es:
        no=f"{num[e['id']]:03d}";xs=e['examples']
        bs.append(Block([pic(x) for x in xs],[f"{no}{'ab'[i] if len(xs)>1 else ''} {KIND[x['kind']]}" for i,x in enumerate(xs)],no,e['name'],e['family']))
    ns=[num[e['id']] for e in es];file=f'{pre}{si:02d}-{g}{"-"+str(part) if parts>1 else ""}.jpg'
    man.append({'sheet':file,'group':g,'title':TITLE.get(g,g)+(f', part {part} of {parts}' if parts>1 else ''),'styles':[e['id'] for e in es],'pictures':sum(len(e['examples']) for e in es)})
    if A.check:continue
    rs,hs=rows(bs);head=126+(38 if g in NOTE else 0)
    H=round(head+sum(h+max(b.labh(b.width(h)) for b in r)+GAP for r,h in zip(rs,hs))+10)
    im=Image.new('RGB',(W,H),'white');d=ImageDraw.Draw(im)
    d.text((PAD,26),f'Sheet {si} of {total}: {man[-1]["title"]}',font=fH,fill='#111')
    kinds={x['kind'] for e in es for x in e['examples']};key='all made by us.' if 'real' not in kinds else '"found" = real work or photo with a free license. "made by us" = built for this library.' if 'made' in kinds else 'all found: real work or photos with a free license.'
    d.text((PAD,84),f'Styles {min(ns):03d} to {max(ns):03d}, {len(es)} styles, {man[-1]["pictures"]} pictures'+('. ' if key[0]=='"' else ', ')+key,font=fS,fill='#444')
    if g in NOTE:d.text((PAD,120),NOTE[g],font=fS,fill='#B00020')
    y=head+10
    for r,h in zip(rs,hs):
        x=PAD
        for b in r:
            w=b.width(h);xx=x
            for q,t,a in zip(b.pics,b.tags,b.r):
                pw=round(a*h)
                with Image.open(q) as s:im.paste(s.convert('RGB').resize((pw,round(h)),Image.LANCZOS),(round(xx),round(y)))
                d.rectangle((round(xx),round(y),round(xx)+pw-1,round(y+h)-1),outline='#bbb')
                assert fTag.getlength(t)<=max(pw,w if len(b.pics)==1 else pw)+PG,(b.name,t)
                d.text((xx,y+h+5),t,font=fTag,fill='#777');xx+=pw+PG
            if b.no:drawn[int(b.no)]+=len(b.pics)
            yy=y+h+30;a,fm=b.label(w);ind=0
            if b.no:d.text((x,yy-2),b.no,font=fNum,fill='#C8102E');ind=fNum.getlength(b.no+'  ')
            for l in a:d.text((x+ind,yy),l,font=fName,fill='#111');yy+=34
            for l in fm:d.text((x,yy),l,font=fFam,fill='#555');yy+=27
            x+=w+GAP
        y+=h+max(b.labh(b.width(h)) for b in r)+GAP
    q=88
    while True:
        im.save(OUT/file,quality=q,optimize=True)
        if (OUT/file).stat().st_size<4_000_000 or q<60:break
        q-=5
    print(file,im.size,f'{(OUT/file).stat().st_size/1e6:.1f} MB','row heights',[round(h) for h in hs])
# check: every style once, every picture file there, numbers unique
c=collections.Counter(i for m in man for i in m['styles']);bad=[]
if set(c)!={e['id'] for e in ents} or max(c.values())>1:bad.append('styles missing or twice')
if len(set(num.values()))!=len(num):bad.append('a number is used twice')
if sum(m['pictures'] for m in man)!=sum(len(e['examples']) for e in ents):bad.append('picture count differs')
if not A.check and drawn!=collections.Counter({num[e['id']]:len(e['examples']) for e in ents}):bad.append('drawn pictures differ from the entries')
bad+=[f"no picture file {pic(x)}" for e in ents for x in e['examples'] if not pic(x).is_file()]
bad+=[f"no sheet {m['sheet']}" for m in man if not (OUT/m['sheet']).is_file()]
print(f"{len(man)} sheets, {len(c)} styles, {sum(m['pictures'] for m in man)} pictures.",'; '.join(bad) or 'ALL GOOD')
if not A.check:
    json.dump(num,open(nf,'w'),indent=0);json.dump(man,open(OUT/f'{pre}sheets.json','w'),indent=1)
if A.commit and not A.check:
    raw=f'https://raw.githubusercontent.com/Rahul0406-mine/rahul-workspace/{A.commit}/Work/content-creation/style-library/';by={e['id']:e for e in ents}
    L=['# Every style and its pictures','','Written by `tools/sheets.py`. Each picture link opens that one picture at a fixed commit. The sheets show the same pictures together.','',
       "## FIXED: Rahul's rules (only Rahul changes this section)",'','- "we are doing this because we will iterate them and then finalize our brand design and how we move forward" (Rahul, Dec 22)','- "i also want it to be able to see things" (Rahul, Dec 23, about ChatGPT)','']
    for m in man:
        L+=[f"## {m['title']}",'',f"Sheet: [{m['sheet']}]({m['sheet']})",'','| Number | Style | Family | Pictures | What the picture should show |','|---|---|---|---|---|']
        for i in m['styles']:
            e=by[i];xs=e['examples'];t=lambda s:s.replace('|','/').replace('\n',' ')
            L.append(f"| {num[i]:03d} | {t(e['name'])} | {t(e['family'])} | "+', '.join(f"[{num[i]:03d}{'ab'[k] if len(xs)>1 else ''} {KIND[x['kind']]}]({raw}{pic(x).relative_to(R).as_posix()})" for k,x in enumerate(xs))+' | '+' / '.join(t(x['shows']) for x in xs)+' |')
        L.append('')
    (OUT/f'{pre}index.md').write_text('\n'.join(L))
sys.exit(bool(bad))
