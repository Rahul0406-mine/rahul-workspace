import io,json,math,random,sys,pathlib
import numpy as np
from PIL import Image,ImageFilter,ImageFont,ImageDraw
from fontTools.ttLib import TTFont
from fontTools.pens.recordingPen import DecomposingRecordingPen
import resvg_py
FD='/home/claude/fonts';OUT=pathlib.Path('/mnt/project-files/brand-looks');OUT.mkdir(exist_ok=True)
M=json.load(open('/home/claude/gen/m.json'));T=M['T'];NM=[t[0] for t in T];N={t[0]:t[1] for t in T};ALL3=[t[0] for t in T if t[2]==3]
order=sorted(ALL3,key=lambda k:-N[k])+sorted([k for k in NM if k not in ALL3],key=lambda k:-N[k])
# ---- one set of words, used unchanged in all three looks
HEAD='I turned 3 videos into a map of 18 topics'
SUB=['A small test for my idea bank. The videos are','by Jayden Leilua, about cold email.']
STEPS=[('3 videos','read line by line'),('571 lines','every one tagged'),('124 notes','claims, examples, tools'),('18 topics','linked where they connect')]
FIND='7 topics came up in all 3 videos.';FIND2=['Pain research, copy and the offer','had the most in them.']
LIM="One creator so far, so it's one person's view.";SIG='Rahul on GTM'
COV=('3 videos in,','18 topics out');COVS='My idea bank test'
def render(body,w,h,bg):
    s=f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><rect width="{w}" height="{h}" fill="{bg}"/>{body}</svg>'
    return Image.open(io.BytesIO(bytes(resvg_py.svg_to_bytes(svg_string=s,font_dirs=[FD],skip_system_fonts=True)))).convert('RGB')
esc=lambda s:s.replace('&','&amp;').replace('<','&lt;')
FILE={'BricoHead':'BricoHead','BricoText':'BricoText','Old Standard TT':'OldStandard-Regular'}
def width(t,f,s,ls=0,file=None):return ImageFont.truetype(f'{FD}/{file or FILE[f]}.ttf',1000).getlength(t)*s/1000+ls*len(t)
def tx(x,y,t,f,s,c,an='start',ls=0,st='',w='400'):return f'<text x="{x}" y="{y}" font-family="{f}" font-size="{s}" font-weight="{w}" fill="{c}" text-anchor="{an}" letter-spacing="{ls}" {st}>{esc(t)}</text>'
# ================= A technical editorial
K='#0A0A0A';O='#FF3D00';G='#C9C9C9'
def bars(x,y,w,ch,gap,k=1.0):
    """18 columns, one block per note; y is the base line. Orange: in all three videos"""
    b='';p=w/18;cw=p*k
    for i,n in enumerate(order):
        for j in range(N[n]):b+=f'<rect x="{x+i*p:.1f}" y="{y-(j+1)*(ch+gap)+gap:.1f}" width="{cw:.1f}" height="{ch}" fill="{O if n in ALL3 else K}"/>'
    return b
def a_post():
    W,H=1080,1350;m=64;b='';hs=150
    for i,l in enumerate(['I turned 3 videos','into a map of','18 topics']):b+=tx(m-6,m+hs*.78+i*hs*.9,l,'BricoHead',hs,K,ls=-4)
    y=524
    for i,l in enumerate(SUB):b+=tx(m,y+i*45,l,'BricoText',35,K)
    y=604;b+=f'<rect x="{m}" y="{y}" width="{W-2*m}" height="6" fill="{K}"/>';cw=(W-2*m)/4
    cap=[['read line','by line'],['every one','tagged'],['claims,','examples, tools'],['linked where','they connect']]
    for i,((n,_),c) in enumerate(zip(STEPS,cap)):
        a,u=n.split();x=m+(0,205,432,716)[i]
        if i:b+=f'<rect x="{x-20}" y="{y+26}" width="2" height="186" fill="{K}"/>'
        b+=tx(x-3,y+92,a,'BricoHead',82,K,ls=-2)+tx(x,y+134,u,'BricoHead',34,K,ls=-.5)
        for j,l in enumerate(c):b+=tx(x,y+174+j*36,l,'BricoText',30,K)
    base=1140;b+=bars(m,base,W-2*m,12.5,5,.8)+f'<rect x="{m}" y="{base+8}" width="{W-2*m}" height="3" fill="{K}"/>'
    p=(W-2*m)/18
    b+=f'<rect x="{m}" y="{base+8}" width="{7*p-p*.2:.0f}" height="12" fill="{O}"/>'
    b+=tx(m-2,base+72,FIND,'BricoHead',46,K,ls=-1)
    for i,l in enumerate(FIND2):b+=tx(m,base+120+i*42,l,'BricoText',35,K)
    b+=tx(W-m,base+160,SIG,'BricoHead',34,K,'end',-.5)
    # limit, on the empty right of the chart
    for i,l in enumerate(['One creator so far,',"so it's one person's view."]):b+=tx(W-m,886+i*40,l,'BricoText',31,K,'end')
    b+=f'<rect x="{W-m-216}" y="976" width="40" height="12.5" fill="{K}"/>'+tx(W-m,991,'is one note','BricoText',31,K,'end')
    return render(b,W,H,'#FFFFFF')
def a_cover():
    W,H=1920,1080;m=96;b=''
    b+=tx(m-14,m+214,COV[0],'BricoHead',300,K,ls=-9)+tx(m-14,m+214+262,COV[1],'BricoHead',300,K,ls=-9)
    b+=bars(m,950,W-2*m,12.6,5,.82)+f'<rect x="{m}" y="962" width="{W-2*m}" height="6" fill="{K}"/>'
    b+=tx(m,1034,COVS,'BricoHead',50,K,ls=-1)+tx(W-m,1034,SIG,'BricoHead',50,K,'end',-1)
    return render(b,W,H,'#FFFFFF')
# ================= B notebook
class Hand:
    def __init__(s,file):s.f=TTFont(f'{FD}/{file}.ttf');s.g=s.f.getGlyphSet();s.c=s.f.getBestCmap();s.u=s.f['head'].unitsPerEm;s.h=s.f['hmtx']
    def text(s,x,y,t,size,col,r,tilt=0,j=1.0,anchor=0,sw=0):
        """each letter is moved, turned, scaled and bent a little, so no two are the same"""
        k0=size/s.u;W=sum(s.h[s.c[ord(c)]][0] for c in t)*k0;x-=W*anchor;ph=r.uniform(0,6);cx=0;b='';ta=math.tan(math.radians(tilt))
        for i,c in enumerate(t):
            gn=s.c[ord(c)];a=s.h[gn][0]*k0
            if c==' ':cx+=a*r.uniform(.85,1.2);continue
            pen=DecomposingRecordingPen(s.g);s.g[gn].draw(pen);k=k0*(1+r.gauss(0,.035)*j);rot=math.radians(r.gauss(0,1.9)*j);sh=r.gauss(0,.05)*j
            oy=size*(.022*math.sin(ph+cx/size*.9)+r.gauss(0,.016))*j;p1,p2,q1,q2=[r.uniform(0,6.28) for _ in range(4)];am=size*.011*j;fr=5/size
            def P(p):
                u,v=p[0]*k,-p[1]*k;u-=v*sh;u+=am*math.sin(v*fr*1.3+p1)+am*.7*math.sin(u*fr+p2);v+=am*math.sin(u*fr*1.2+q1)+am*.7*math.sin(v*fr+q2)
                U=u*math.cos(rot)-v*math.sin(rot);V=u*math.sin(rot)+v*math.cos(rot);X=x+cx+U;return f'{X:.1f} {y+V+oy+(X-x)*ta:.1f}'
            d=''
            for op,ar in pen.value:
                if op=='moveTo':d+='M'+P(ar[0])
                elif op=='lineTo':d+='L'+P(ar[0])
                elif op=='curveTo':d+='C'+' '.join(P(q) for q in ar)
                elif op=='qCurveTo':
                    for n in range(len(ar)-1):
                        c1=ar[n];e=ar[n+1] if n==len(ar)-2 else((ar[n][0]+ar[n+1][0])/2,(ar[n][1]+ar[n+1][1])/2);d+='Q'+P(c1)+' '+P(e)
                elif op=='closePath':d+='Z'
            b+=f'<path d="{d}" fill="{col}"'+(f' stroke="{col}" stroke-width="{sw}"' if sw else '')+'/>';cx+=a+r.gauss(0,.012)*size*j
        return b
def smooth(p):
    q=[p[0]]+p+[p[-1]];d=f'M{p[0][0]:.1f} {p[0][1]:.1f}'
    for i in range(1,len(q)-2):
        a,b,c,e=q[i-1:i+3];d+=f'C{b[0]+(c[0]-a[0])/6:.1f} {b[1]+(c[1]-a[1])/6:.1f} {c[0]-(e[0]-b[0])/6:.1f} {c[1]-(e[1]-b[1])/6:.1f} {c[0]:.1f} {c[1]:.1f}'
    return d
def line(p,r,c,w,j=2.4,op=1):
    o=[]
    for (x,y),(u,v) in zip(p,p[1:]):
        k=max(2,int(math.hypot(u-x,v-y)/38));o+=[(x+(u-x)*i/k+(r.gauss(0,j) if i else r.gauss(0,j*.6)),y+(v-y)*i/k+r.gauss(0,j)) for i in range(k)]
    return f'<path d="{smooth(o+[p[-1]])}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" opacity="{op}"/>'
def blob(x,y,q,r,c,w,fill='none',turn=1.08):
    s=r.uniform(0,6.28);e=r.uniform(.9,1.1);n=11;o=[]
    for i in range(int(n*turn)+1):
        a=s+i*6.283/n;k=q*(1+r.gauss(0,.035))*(1-.03*i/n);o.append((x+k*e*math.cos(a),y+k/e*math.sin(a)))
    f=f'<path d="{smooth(o[:n+1])}Z" fill="{fill}"/>' if fill!='none' else ''
    return f+f'<path d="{smooth(o)}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/>'
def layout(w,h,rad,seed=3,it=2600):
    rng=np.random.default_rng(seed);n=len(NM);R=np.array([rad(N[k]) for k in NM]);p=rng.uniform(.2,.8,(n,2))*[w,h];E=[(NM.index(a),NM.index(b)) for a,b in M['P']]
    for t in range(it):
        c=1-t/it;d=p[:,None]-p[None];L=np.hypot(d[...,0],d[...,1])+1e-6;g=R[:,None]+R[None]+w*.045;f=(np.maximum(0,g-L)*.35+w*w*.0022/(L+20)*c)/L;np.fill_diagonal(f,0);v=(d*f[...,None]).sum(1)
        for a,b in E:
            q=p[b]-p[a];l=math.hypot(*q)+1e-6;z=(l-(R[a]+R[b]+w*.05))*.03;v[a]+=q/l*z;v[b]-=q/l*z
        v+=([w/2,h/2]-p)*.004;p+=np.clip(v,-9*c-1,9*c+1);p[:,0]=np.clip(p[:,0],R,w-R);p[:,1]=np.clip(p[:,1],R,h-R)
    lo=(p-R[:,None]).min(0);hi=(p+R[:,None]).max(0);p=(p-lo)*(np.array([w,h])/(hi-lo))
    for t in range(500):
        d=p[:,None]-p[None];L=np.hypot(d[...,0],d[...,1])+1e-6;g=R[:,None]+R[None]+w*.05;f=np.maximum(0,g-L)*.3/L;np.fill_diagonal(f,0);p+=(d*f[...,None]).sum(1);p[:,0]=np.clip(p[:,0],R,w-R);p[:,1]=np.clip(p[:,1],R,h-R)
    return p,R,E
def paper(im,seed=2,edge=True):
    W,H=im.size;rng=np.random.default_rng(seed);A=np.asarray(im,float);n=Image.fromarray((rng.random((H//4,W//4))*255).astype('uint8')).resize((W,H),Image.BICUBIC).filter(ImageFilter.GaussianBlur(16));n=np.asarray(n,float);n=(n-n.mean())/n.std()
    X=np.arange(W)[None];Y=np.arange(H)[:,None];sh=(1-.17*np.exp(-X/(W*.03)))*(1.015-.05*(X/W*.5+Y/H*.5)) if edge else np.ones((H,W));A=A*sh[...,None]+n[...,None]*.7+rng.normal(0,1.5,(H,W,1));return Image.fromarray(A.clip(0,255).astype('uint8'))
B='#1E3A8A';RD='#D3352B';YL='#FFE34D'
def ruled(W,H,sp,off,mx,holes):
    b=''.join(f'<path d="M0 {y}H{W}" stroke="#B9CBE6" stroke-width="2"/>' for y in range(off,H,sp))+f'<path d="M{mx} 0V{H}" stroke="#E79A94" stroke-width="3"/>'
    for y in holes:b+=f'<circle cx="{mx*.42:.0f}" cy="{y+2}" r="19" fill="#CFC8B4"/><circle cx="{mx*.42:.0f}" cy="{y}" r="18" fill="#6B655A"/>'
    return b
def marker(x0,x1,y,h,r):
    s=''
    for i,dy in enumerate((-.22,.2)):s+=f'<path d="{smooth([(x0+r.uniform(-8,8),y+dy*h),((x0+x1)/2,y+dy*h+r.uniform(-4,4)),(x1+r.uniform(-10,10),y+dy*h-r.uniform(0,7))])}" stroke="{YL}" stroke-width="{h*.62:.0f}" fill="none" stroke-opacity=".78"/>'
    return s
def screen(x,y,w,h,r,c,wd,rot=0,fill='#FBF8EC'):
    return f'<g transform="translate({x} {y}) rotate({rot})"><rect x="{-w/2}" y="{-h/2}" width="{w}" height="{h}" fill="{fill}"/>'+line([(-w/2,-h/2),(w/2,-h/2),(w/2,h/2),(-w/2,h/2),(-w/2,-h/2-3)],r,c,wd,1.8)+line([(-w*.1,-h*.22),(w*.15,0),(-w*.1,h*.22),(-w*.1,-h*.22)],r,c,wd,1.2)+'</g>'
def arrow(p,r,c,w,s=20):
    (x,y),(u,v)=p[-2:];a=math.atan2(v-y,u-x);return f'<path d="{smooth(p)}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/>'+line([(u-s*math.cos(a-.55),v-s*math.sin(a-.55)),(u,v),(u-s*1.1*math.cos(a+.5),v-s*1.1*math.sin(a+.5))],r,c,w,1)
def mapdraw(x,y,w,h,rad,r,lw,seed,fill=True):
    p,R,E=layout(w,h,rad,seed);p[:,0]=w-p[:,0];b=''
    for a,c in E:
        q=p[c]-p[a];l=math.hypot(*q);u=q/l;s=p[a]+u*(R[a]+2);e=p[c]-u*(R[c]+2);k=r.uniform(-.09,.09)*l
        if l>R[a]+R[c]+4:b+=f'<path d="{smooth([(x+s[0],y+s[1]),(x+(s[0]+e[0])/2-u[1]*k,y+(s[1]+e[1])/2+u[0]*k),(x+e[0],y+e[1])])}" fill="none" stroke="{B}" stroke-width="{lw*.75:.1f}" stroke-linecap="round" opacity=".85"/>'
    for i,n in enumerate(NM):
        red=n in ALL3;b+=blob(x+p[i][0],y+p[i][1],R[i],r,RD if red else B,lw*1.25 if red else lw,'#FBF8EC')
    return b,{n:(x+p[i][0],y+p[i][1],R[i]) for i,n in enumerate(NM)}
def b_post():
    W,H=1080,1350;r=random.Random(8);A=Hand('CoveredByYourGrace');C=Hand('NanumPenScript-Regular');mx=112;b=ruled(W,H,60,86,mx,(200,675,1150));L=mx+34
    b+=marker(552,968,208,66,r)
    b+=A.text(L,130,'I turned 3 videos into',106,B,r,-.6)+A.text(L+4,238,'a map of 18 topics',116,B,r,.5)
    b+=C.text(L,322,SUB[0],50,B,r,-.2)+C.text(L+6,378,SUB[1],50,B,r,.3)
    # steps: a rough drawing beside each note
    ys=[470,606,742,878];X=L+4
    dr=lambda i,y:y
    b+=screen(X+40,ys[0]-20,74,52,r,B,5,-7)+screen(X+66,ys[0]+4,74,52,r,B,5,5)+screen(X+44,ys[0]+28,74,52,r,B,5,-3)
    for k in range(5):b+=line([(X+10,ys[1]-36+k*19),(X+r.uniform(74,108),ys[1]-37+k*19)],r,B,5,1.6)
    b+=line([(X-4,ys[1]-8),(X+116,ys[1]-10)],r,RD,4,2)
    for k,(dx,dy,a) in enumerate([(26,-16,-9),(74,-20,8),(30,28,6),(80,26,-7)]):b+=f'<g transform="translate({X+dx} {ys[2]+dy}) rotate({a})">'+line([(-20,-18),(20,-18),(20,18),(-20,18),(-20,-20)],r,B,4.5,1.3)+line([(-10,-4),(10,-5)],r,B,3.5,.8)+line([(-10,6),(4,6)],r,B,3.5,.8)+'</g>'
    q=[(X+20,ys[3]-22,15),(X+72,ys[3]-26,20),(X+46,ys[3]+22,17),(X+98,ys[3]+24,12)]
    for i,j in[(0,1),(1,2),(1,3),(0,2)]:b+=line([q[i][:2],q[j][:2]],r,B,4,1)
    for x,y,z in q:b+=blob(x,y,z,r,B,5,'#FBF8EC')
    for i,(n,t) in enumerate(STEPS):
        b+=A.text(X+140,ys[i]+2,n,70,B,r,r.uniform(-1.4,1.2))
        b+=C.text(X+143,ys[i]+47,t,43,B,r,r.uniform(-1,.9))
        if i<3:b+=arrow([(X+52+r.uniform(-4,4),ys[i]+58),(X+52+r.uniform(-5,5),ys[i]+88)],r,B,4.5,14)
    m,pos=mapdraw(664,414,384,486,lambda n:9+6.6*math.sqrt(n),r,4.6,5);b+=m
    # finding in red pen, tied to the red circles
    b+=A.text(L,1034,FIND,74,RD,r,-.5)+line([(L,1052),(L+300,1047),(L+650,1050)],r,RD,5,2)
    b+=C.text(L+2,1110,FIND2[0],54,B,r,.3)+C.text(L+6,1168,FIND2[1],54,B,r,-.3)
    b+=C.text(L,1252,LIM[0],72,B,r,0)+C.text(L+25,1252,LIM[1:],50,B,r,-.3)+A.text(1016,1318,SIG,50,B,r,-2,anchor=1)
    k=max((pos[n] for n in ALL3),key=lambda q:q[1]+q[2]);print('red',k);b+=arrow([(884,972),(k[0]-62,(k[1]+972)/2+14),(k[0]-k[2]-10,k[1]+k[2]*.5)],r,RD,5,20)
    return paper(render(b,W,H,'#FBF8EC'))
def b_cover():
    W,H=1920,1080;r=random.Random(15);A=Hand('CoveredByYourGrace');mx=170;b=ruled(W,H,90,120,mx,(190,540,890));L=mx+50
    b+=marker(L-6,L+650,610,140,r)
    b+=A.text(L,400,COV[0],215,B,r,-1.2)+A.text(L,680,COV[1],215,B,r,.5)
    b+=A.text(L,850,COVS,100,RD,r,-1)+line([(L,876),(L+300,868),(L+610,872)],r,RD,8,3)
    b+=A.text(L,1010,SIG,80,B,r,-1)
    m,_=mapdraw(1190,70,670,940,lambda n:14+11.5*math.sqrt(n),r,8,5);return paper(render(b+m,W,H,'#FBF8EC'),4)
# ================= C patent drawing
I='#15130F';PB='#F6F1E2'
def pl(p,w=3,f='none',c=I):return f'<path d="M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in p)+f'" fill="{f}" stroke="{c}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"/>'
def poly(p,w=3,f=PB):return pl(p+[p[0]],w,f)
D=(74,-44)
def slab(x,y,w,h,d=1,hat=True,f=PB,g=9):
    """box: front face plus top and right side in oblique view, hatched on the side"""
    a,c=D[0]*d,D[1]*d;b=poly([(x,y),(x+a,y+c),(x+w+a,y+c),(x+w,y)],3,f)+poly([(x+w,y),(x+w+a,y+c),(x+w+a,y+h+c),(x+w,y+h)],3,f)
    if hat:
        k=g
        while k<a:b+=pl([(x+w+k,y+c*k/a),(x+w+k,y+h+c*k/a)],1.6);k+=g
    return b+poly([(x,y),(x+w,y),(x+w,y+h),(x,y+h)],3,f)
def roll(cx,cy,q,d=1,crank=False):
    a,c=D[0]*d,D[1]*d;t=math.atan2(c,a);px,py=q*math.cos(t+math.pi/2),q*math.sin(t+math.pi/2)
    b=f'<circle cx="{cx+a}" cy="{cy+c}" r="{q}" fill="{PB}" stroke="{I}" stroke-width="3"/>'+f'<path d="M{cx+px} {cy+py}L{cx+a+px} {cy+c+py}L{cx+a-px} {cy+c-py}L{cx-px} {cy-py}Z" fill="{PB}"/>'+pl([(cx+px,cy+py),(cx+a+px,cy+c+py)])+pl([(cx-px,cy-py),(cx+a-px,cy+c-py)])
    for s in(.97,.9,.8,.67,.5):b+=pl([(cx+px*s+math.cos(t)*math.sqrt(1-s*s)*q,cy+py*s+math.sin(t)*math.sqrt(1-s*s)*q),(cx+px*s+a+math.cos(t)*math.sqrt(1-s*s)*q,cy+py*s+c+math.sin(t)*math.sqrt(1-s*s)*q)],1.6)
    b+=f'<circle cx="{cx}" cy="{cy}" r="{q}" fill="{PB}" stroke="{I}" stroke-width="3.4"/><circle cx="{cx}" cy="{cy}" r="{q*.3:.1f}" fill="{PB}" stroke="{I}" stroke-width="2.6"/><circle cx="{cx}" cy="{cy}" r="{q*.8:.1f}" fill="none" stroke="{I}" stroke-width="1.4"/>'
    return b
def num(x,y,n,to,bend=0,s=46):
    u,v=to;a=math.atan2(v-y,u-x);x0,y0=x+math.cos(a)*s*.62,y+math.sin(a)*s*.62;mxx,myy=(x0+u)/2-math.sin(a)*bend,(y0+v)/2+math.cos(a)*bend
    return f'<path d="M{x0:.0f} {y0:.0f}Q{mxx:.0f} {myy:.0f} {u} {v}" fill="none" stroke="{I}" stroke-width="2.4"/><circle cx="{u}" cy="{v}" r="4.5" fill="{I}"/>'+tx(x,y+s*.34,str(n),'Old Standard TT',s,I,'middle',w='700')
def machine(seed=5,nums=True):
    """drawn in a 940 x 600 box"""
    b='';F=PB
    # bed plate
    b+=slab(20,540,860,34,1,True,F,8)
    for x in(60,780):b+=poly([(x,574),(x+64,574),(x+54,600),(x+10,600)])
    # magazine with three screens
    b+=slab(40,300,34,240,1);
    for k in range(3):
        x,y=70+k*0,0
    for k in(2,1,0):
        x,y=78+k*40,250-k*62;b+=slab(x,y,170,108,.35,True,F,6)+f'<rect x="{x+12}" y="{y+12}" width="146" height="84" rx="8" fill="{F}" stroke="{I}" stroke-width="2"/>'+f'<path d="M{x+70} {y+34}L{x+106} {y+54}L{x+70} {y+74}Z" fill="{F}" stroke="{I}" stroke-width="3" stroke-linejoin="round"/>'
        for g in range(6):b+=pl([(x+74+g*5,y+38+g*2.8),(x+74+g*5,y+70-g*2.8)],1.4)
    # tape: out of the front screen, down round roller one, across to roller two
    ax,cy=D
    b+=poly([(150,358),(190,358),(190+ax*.35,358+cy*.35),(150+ax*.35,358+cy*.35)],2.4)
    b+=poly([(150,358),(150,440),(150+ax,440+cy),(150+ax,358+cy*.4),(150+ax*.35,358+cy*.35)],2.6)
    b+=roll(196,452,46)+roll(430,452,46)
    top=[(196,406),(430,406),(430+ax,406+cy),(196+ax,406+cy)];b+=poly(top,3)
    for g in range(13):
        x=214+g*16.5;l=[.86,.7,.8,.55,.86,.76,.6,.86,.82,.5,.8,.7,.86][g];b+=pl([(x+ax*.1,406+cy*.1),(x+ax*l,406+cy*l)],2.6)
    b+=pl([(196,498),(430,498)],3)
    # reading head over the tape
    b+=pl([(318,540),(318,498)],3)+slab(286,330,66,54,1,True,F,7)+poly([(298,384),(340,384),(319,402)],3)+slab(308,276,22,54,.5,True,F,6)
    # crank
    b+=pl([(196,452),(140,500)],12)+pl([(196,452),(140,500)],6,c=F)+f'<circle cx="140" cy="500" r="11" fill="{F}" stroke="{I}" stroke-width="3"/>'
    # notes falling into the tray
    def card(x,y,a,s=1):return f'<g transform="translate({x} {y}) rotate({a}) scale({s})">'+poly([(-27,-20),(27,-20),(27,20),(-27,20)],2.8)+pl([(-17,-7),(17,-7)],2.2)+pl([(-17,4),(8,4)],2.2)+'</g>'
    b+=card(520,398,18)+card(548,446,-14)
    a,c=D;x,y,w,h=490,486,112,54
    b+=poly([(x,y),(x+a,y+c),(x+w+a,y+c),(x+w,y)],3)+card(x+54,y-16,-8)+card(x+86,y-20,10)+card(x+112,y-22,-4)+card(x+70,y-2,4)
    b+=poly([(x+w,y),(x+w+a,y+c),(x+w+a,y+h+c),(x+w,y+h)],3);k=8
    while k<a:b+=pl([(x+w+k,y+c*k/a),(x+w+k,y+h+c*k/a)],1.6);k+=8
    b+=poly([(x,y),(x+w,y),(x+w,y+h),(x,y+h)],3)
    # board with eighteen pegs
    X,Y,Wd,Hh=628,70,300,392;b+=slab(X+40,Y+Hh,24,540-Y-Hh,.4)+slab(X+Wd-70,Y+Hh,24,540-Y-Hh,.4)+slab(X,Y,Wd,Hh,.3,True,F,6)+f'<rect x="{X+14}" y="{Y+14}" width="{Wd-28}" height="{Hh-28}" fill="{F}" stroke="{I}" stroke-width="2"/>'
    p,R,E=layout(Wd-52,Hh-52,lambda n:5+4.0*math.sqrt(n),seed)
    P=[(X+26+q[0],Y+26+q[1]) for q in p]
    for i,j in E:b+=pl([P[i],P[j]],2.4)
    big=None
    for i,n in enumerate(NM):
        q=R[i];u,v=P[i];b+=f'<circle cx="{u:.1f}" cy="{v:.1f}" r="{q:.1f}" fill="{F}" stroke="{I}" stroke-width="3"/>'
        if n in ALL3:
            t=-q+4
            while t<q:z=math.sqrt(max(0,q*q-t*t));b+=pl([(u-z*.707+t*.707,v+z*.707+t*.707),(u+z*.707+t*.707,v-z*.707+t*.707)],1.9);t+=4.6
    pos={n:(P[i][0],P[i][1],R[i]) for i,n in enumerate(NM)}
    return b,pos
def aged(im,s=6):return paper(im,s,False)
def c_post():
    W,H=1080,1350;f='Old Standard TT';b=''
    b+=tx(540,112,'I turned 3 videos into',f,92,I,'middle',w='700')+tx(540,208,'a map of 18 topics',f,92,I,'middle',w='700')
    for i,l in enumerate(SUB):b+=tx(540,272+i*44,l,f,38,I,'middle')
    m,pos=machine();b+=f'<g transform="translate(58 306)">{m}'
    t=pos['Pain research'];b+=num(36,120,1,(116,200),-14)+num(500,262,2,(452,378),12)+num(596,352,3,(560,424),10)+num(588,110,4,(640,150),-10)
    s=pos['Offer creation'];r3=max((pos[k] for k in ALL3),key=lambda q:q[0]);b+=num(972,int(r3[1])-40,5,(int(r3[0]+r3[2]*.5),int(r3[1])),-8)
    b+='</g>'+tx(540,952,'Fig. 1',f,38,I,'middle',st='font-style="italic"')
    y=1012
    for i,(n,c) in enumerate(STEPS):
        yy=y+i*46;b+=tx(90,yy,str(i+1),f,40,I,w='700')+tx(134,yy,n,f,40,I,w='700')+tx(134+width(n,f,40,file='OldStandard-Bold')+16,yy,c,f,38,I)
    y+=4*46;b+=tx(90,y,'5',f,40,I,w='700')+tx(134,y,FIND,f,40,I,w='700')+tx(134,y+44,' '.join(FIND2),f,36,I)
    b+=pl([(90,1264),(1000,1264)],2)+tx(90,1312,LIM,f,33,I)+tx(1000,1312,SIG,f,37,I,'end',st='font-style="italic"')
    return aged(render(b,W,H,PB))
def c_cover():
    W,H=1920,1080;f='Old Standard TT';b=''
    m,pos=machine();b+=f'<g transform="translate(424 262) scale(1.13)">{m}'
    b+='</g>'
    b+=tx(960,206,' '.join(COV),f,166,I,'middle',w='700',ls=-1)
    b+=tx(90,1020,COVS,f,64,I,st='font-style="italic"')+tx(1830,1020,SIG,f,64,I,'end',st='font-style="italic"')
    return aged(render(b,W,H,PB),7)
ALLF=dict(a_post=('a-technical-editorial-post',a_post),a_cover=('a-technical-editorial-cover',a_cover),b_post=('b-builders-notebook-post',b_post),b_cover=('b-builders-notebook-cover',b_cover),c_post=('c-patent-drawing-post',c_post),c_cover=('c-patent-drawing-cover',c_cover))
def compare():
    W,H=2400,1560;b='';im=render(''.join(tx(60+i*780,96,t,'BricoHead',54,K,ls=-1) for i,t in enumerate(['A  Technical editorial',"B  Builder's notebook",'C  Patent drawing'])),W,H,'#E4E4E1')
    for i,k in enumerate('abc'):
        n=[v[0] for v in ALLF.values() if v[0][0]==k]
        for f,y,w in[(n[0],136,720),(n[1],1066,720)]:
            q=Image.open(OUT/f'{f}.png');w2=720 if 'cover' in f else 720;q=q.resize((w2,round(q.height*w2/q.width)),Image.LANCZOS);im.paste(q,(60+i*780,136 if 'post' in f else 136+900+20))
    im.crop((0,0,W,136+900+20+405+60)).save(OUT/'compare-three-looks.png')
if __name__=='__main__':
    for k in sys.argv[1:]or ALLF:n,f=ALLF[k];f().save(OUT/f'{n}.png');print(n)
    compare()
