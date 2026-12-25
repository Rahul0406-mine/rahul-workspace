import csv,json,os,glob,shutil,zipfile,re
from styles import *
from refs import path as refpath, R as REFS
V='/home/claude/v2/'; W='/home/claude/rahul-workspace/'; O='/home/claude/out/'
MAIN=V2='7f937c776d39a2b752ddff1e979117be056ee92e'
RAW='https://raw.githubusercontent.com/Rahul0406-mine/rahul-workspace/'
BATCH={1:['lines','shapes','marks'],2:['text','figures','surface'],3:['boxes','groups','numbers'],4:['charts','connectors','screens']}
CAT={'lines':'Lines','shapes':'Shapes','marks':'Marks and signs','text':'Text','figures':'Pictures and figures','surface':'Surface effects','boxes':'Boxes and labels','groups':'Text groups','numbers':'Numbers and progress','charts':'Chart pieces','connectors':'Connectors','screens':'Screens and devices'}
VER=list(csv.DictReader(open(V+'versions.csv')))
DROP={1:['shapes-mosaic-as-one-tile','marks-derain'],2:['text-lautrec','surface-klimt'],3:[],4:[]}
POSTS={1:'G009 G010 G126 G023 G060 G152 G057 G122 G123',2:'V169 G082 V180 G036 G045 G142 V072 G176 V010',3:'G007 G062 G132 G169 G039 V037 G011 G210 G114',4:'G046 G134 V082 G088 G048 G152 G071 V041 G163'}
WORD=json.load(open('/home/claude/w/check-words.json'))   # the words are not in the repo, so ChatGPT can't look them up
F=lambda z,b=700:ImageFont.truetype(f'/home/claude/build/fonts/IBMPlexSans-{b}.ttf',z)
def title(d,w,t,word): d.text((20,16),t,fill='#111',font=F(34)); s=f'Check word: {word}'; d.text((w-20-d.textlength(s,font=F(30)),20),s,fill='#B00020',font=F(30))
def fit(im,w,h): im=im.convert('RGB'); k=min(w/im.width,h/im.height); return im.resize((max(1,round(im.width*k)),max(1,round(im.height*k))),Image.LANCZOS)
NOTE={r['id']:r['note'] for r in json.load(open('/home/claude/w/notes.json'))}
def stylesheets(o):
    for s in range(4):
        L=KEPT[s*16:s*16+16]; S=Image.new('RGB',(2000,70+4*430),'white'); d=ImageDraw.Draw(S); title(d,2000,f'Styles Rahul kept, sheet {s+1} of 4. Left: a picture. Right: its surface up close.',WORD[f's{s+1}'])
        for i,k in enumerate(L):
            x,y=(i%4)*500+10,70+(i//4)*430; P=pics(k); a=Image.open(P[0]); q=sorted(glob.glob(B+f'closeups/{k}-*')); S.paste(fit(a,280,380),(x,y+34))
            if q: c=Image.open(q[0])
            else: im=a.convert('RGB'); z=min(im.size)//3; c=im.crop((im.width//2-z//2,im.height//2-z//2,im.width//2+z//2,im.height//2+z//2))
            S.paste(fit(c,190,190),(x+290,y+34))
            if len(P)>1: S.paste(fit(Image.open(P[1]),190,185),(x+290,y+229))
            d.text((x,y),k,fill='#111',font=F(23))
        S.save(o+f'styles-{s+1}.jpg',quality=86)
def tried(o,b):
    C=BATCH[b]; w=630; rows=[]
    for c in C: rows.append([(f'{CAT[c]} {j}: {v["style"]}',V+v['file']) for j,v in enumerate([v for v in VER if v['category']==CAT[c] and v['style id']!='plain'],1)])
    if DROP[b]: rows.append([('DROPPED: '+x,V+f'dropped/{x}.png') for x in DROP[b]])
    H=70+sum(max(round(Image.open(f).height*w/Image.open(f).width) for _,f in r)+44 for r in rows); S=Image.new('RGB',(3*(w+20),H),'white'); d=ImageDraw.Draw(S); title(d,S.width,f'Already tried by Claude, batch {b}. Learn from it, do not copy it.',WORD[f't{b}']); y=70
    for r in rows:
        h=0
        for j,(t,f) in enumerate(r): im=fit(Image.open(f),w,2000); x=j*(w+20)+10; d.text((x,y),t,fill='#B00020' if t[0:4]=='DROP' else '#111',font=F(24)); S.paste(im,(x,y+34)); h=max(h,im.height)
        y+=h+44
    S.save(o+f'already-tried-{b}.jpg',quality=86)
def triedsets(o):
    S=Image.new('RGB',(1940,70+34+760+34+40+350),'white'); d=ImageDraw.Draw(S); title(d,1940,'Already tried by Claude: 3 full sets. Learn from them, do not copy them.',WORD['t5'])
    for j,n in enumerate(['renaissance','night','daylight']): x=j*645+10; d.text((x,70),n.capitalize(),fill='#111',font=F(24)); S.paste(fit(Image.open(V+f'sets/{n}_post.png'),608,760),(x,104)); S.paste(fit(Image.open(V+f'sets/{n}_cover.png'),622,350),(x,884))
    S.save(o+'already-tried-sets.jpg',quality=88)
IDX={}
for g in('gtm','viral-broad'):
    for l in open(CC+f'visual-library/{g}/index.jsonl'):
        r=json.loads(l)
        for f in r['files']: IDX[f]=r['url']
def posts(o,b):
    M={r['id']:r for r in REFS}; L=POSTS[b].split(); c=640; S=Image.new('RGB',(3*c+20,70+3*690),'white'); d=ImageDraw.Draw(S); title(d,S.width,f'Real posts by creators, batch {b}: see the use, never copy a look',WORD[f'p{b}']); rows=[]
    for i,k in enumerate(L):
        r=M[k]; p=refpath(r); x,y=(i%3)*c+10,70+(i//3)*690; S.paste(fit(Image.open(p),620,640),(x,y+34)); d.text((x,y),f'{i+1}. {r["creator"].encode("latin1","ignore").decode("latin1").strip()}',fill='#111',font=F(24)); rows.append([i+1,r['creator'],r['elements_seen'],RAW+MAIN+'/'+p.split(W)[1],IDX.get(os.path.basename(p),'')])
    S.save(o+f'real-posts-{b}.jpg',quality=86); csv.writer(open(o+f'real-posts-{b}.csv','w',newline='')).writerows([['number','creator','elements in it','picture in the repo','post']]+rows)
def styledata(o):
    r=[]; cr=[]
    for k in KEPT:
        e=E[k]; q=e['recognize']; P=pics(k); ex={os.path.basename(x['file']):x for x in e['examples'] if x.get('file')}
        r.append([k,e['name'],NOTE[k],q.get('color',''),q.get('light',''),q.get('shape',''),q.get('type',''),e['recipe'],e['watchOut'],'; '.join('pictures/'+os.path.basename(p).rsplit('.',1)[0]+'.jpg' for p in P),'; '.join(sorted('closeups/'+os.path.basename(x) for x in glob.glob(B+f'closeups/{k}-*'))),'; '.join(ex[os.path.basename(p)]['license'] for p in P)])
        for p in P: x=ex[os.path.basename(p)]; cr.append([os.path.basename(p).rsplit('.',1)[0],x['title'],x['author'],x['license'],x['source'] if x['source'].startswith('http') else 'rahul-workspace',RAW+MAIN+'/'+p.split(W)[1]])
    csv.writer(open(o+'styles.csv','w',newline='')).writerows([['id','name','his note','color','light','shape','type','recipe','watch out','pictures','closeups','license']]+r)
    csv.writer(open(o+'credits.csv','w',newline='')).writerows([['picture','title','author','license','source','full size in the repo']]+cr); return r,cr
if __name__=='__main__':
    shutil.rmtree(O,ignore_errors=True); C=O+'common/'; os.makedirs(C+'sheets'); stylesheets(C+'sheets/'); styledata(C)
    for b in BATCH: os.makedirs(O+f'b{b}/sheets'); tried(O+f'b{b}/sheets/',b); posts(O+f'b{b}/sheets/',b)
    os.makedirs(O+'b5/sheets'); triedsets(O+'b5/sheets/')
