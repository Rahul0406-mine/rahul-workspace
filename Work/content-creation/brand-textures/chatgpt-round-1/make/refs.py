import csv,json,collections,os,sys
from PIL import Image,ImageDraw,ImageFont
CC='/home/claude/rahul-workspace/Work/content-creation/'
E=json.load(open(CC+'graphic-elements/elements.json')); fam={e['name']:e['family'] for e in E if e['level']!='whole infographic'}
M={x['id']:x for x in json.load(open(CC+'graphic-elements/build/manifest.json'))}
R=[r for r in csv.DictReader(open(CC+'graphic-elements/graphics-tagged.csv')) if r['source'] in('gtm','viral-broad') and r['status']=='counted']
BT={1:['Lines','Shapes','Marks and signs'],2:['Text','Pictures and figures','Surface effects'],3:['Boxes and labels','Text groups','Numbers and progress'],4:['Chart pieces','Connectors','Screens and devices']}
def path(r): p=M[r['id']]['img'][0]; return CC+p.split('content-creation/')[1]
if __name__=='__main__':
    used=set(); ft=ImageFont.load_default(16)
    for b in(4,3,1,2):
        sc=[]
        for r in R:
            els=[x.strip() for x in r['elements_seen'].split(';')]; c=collections.Counter(fam.get(x) for x in els); s=sum(min(c[f],4) for f in BT[b])+2*sum(c[f]>0 for f in BT[b]); s-=3*('Photo or picture' in els)
            if b==2: s+=3*('Drawn object' in els)+2*('Stick figure' in els)+2*('Handwritten text' in els)+('Paper ground' in els)*4
            sc.append((s,r['id'],r))
        sc.sort(key=lambda x:(-x[0],x[1])); L=[r for s,i,r in sc if i not in used and os.path.exists(path(r))][:28]; 
        S=Image.new('RGB',(7*280,4*370),'white'); d=ImageDraw.Draw(S)
        for k,r in enumerate(L):
            im=Image.open(path(r)).convert('RGB'); im.thumbnail((272,340)); x,y=(k%7)*280,(k//7)*370; S.paste(im,(x,y+22)); d.text((x,y),r['id']+' '+r['creator'][:20],fill='black',font=ft)
        S.save(f'/home/claude/w/ref{b}.jpg',quality=85)
