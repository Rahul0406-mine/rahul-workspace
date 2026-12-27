#!/usr/bin/env python3
"""Our own example pictures for the real art entries (artists, tools, traditions).
  python3 renders/art/real_art.py [entry-id ...]      writes images/art/ID-made.jpg (drawn at 1080x1350, stored 864 wide)
Needs: pip install pillow numpy resvg-py. Hand lettering uses Gochi Hand, Kalam, Anton and Shippori Mincho (Google Fonts, OFL):
put the .ttf files in a folder and set STYLE_FONTS to it.
All pictures are original. None copies a real painting; they show a broad technique only."""
import io,math,os,pathlib,random,sys
import numpy as np
from PIL import Image,ImageChops,ImageDraw,ImageFilter
import resvg_py
R=pathlib.Path(__file__).resolve().parents[2];FD=os.environ.get('STYLE_FONTS','fonts');W,H=1080,1350
def svg(body,bg):
    s=f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><rect width="{W}" height="{H}" fill="{bg}"/>{body}</svg>'
    return Image.open(io.BytesIO(bytes(resvg_py.svg_to_bytes(svg_string=s,font_dirs=[FD])))).convert('RGB')
def smooth(p,close=False):
    """Catmull-Rom through points as an SVG path"""
    q=[p[-1]]+p+[p[0],p[1]] if close else [p[0]]+p+[p[-1]]
    d=f'M{q[1][0]:.1f} {q[1][1]:.1f}'
    for i in range(1,len(q)-2):
        a,b,c,e=q[i-1:i+3];d+=f'C{b[0]+(c[0]-a[0])/6:.1f} {b[1]+(c[1]-a[1])/6:.1f} {c[0]-(e[0]-b[0])/6:.1f} {c[1]-(e[1]-b[1])/6:.1f} {c[0]:.1f} {c[1]:.1f}'
    return d
def wob(p,r,j=2.2,n=26):
    """hand line: resample and shake a little"""
    o=[]
    for (x,y),(u,v) in zip(p,p[1:]):
        k=max(1,int(math.hypot(u-x,v-y)/n))
        o+=[(x+(u-x)*i/k+r.uniform(-j,j),y+(v-y)*i/k+r.uniform(-j,j)) for i in range(k)]
    return smooth(o+[p[-1]])
def grain(im,a,seed=1,blur=0):
    n=np.random.default_rng(seed).normal(0,1,(H,W))
    if blur:n=np.asarray(Image.fromarray((n*40+128).clip(0,255).astype('uint8')).filter(ImageFilter.GaussianBlur(blur)),float);n=(n-n.mean())/n.std()
    return Image.fromarray((np.asarray(im,float)+n[...,None]*a).clip(0,255).astype('uint8'))

def stick_figures():
    r=random.Random(4);K='#1A1A1A';O='#F0702A';b=''
    L=lambda p,w=13,c=K:f'<path d="{wob(p,r)}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
    def head(x,y,q=52):
        return f'<path d="{smooth([(x+q*math.cos(t*.7)+r.uniform(-2,2),y+q*math.sin(t*.7)+r.uniform(-2,2)) for t in range(9)],True)}" fill="#FFFDF8" stroke="{K}" stroke-width="13"/>'
    def paper(x,y,a,s=1):
        return f'<g transform="translate({x} {y}) rotate({a}) scale({s})"><path d="{wob([(-34,-44),(34,-44),(34,44),(-34,44),(-34,-46)],r,1.5)}" fill="#FFFDF8" stroke="{K}" stroke-width="7" stroke-linejoin="round"/><path d="M-18 -20H18M-18 -2H18M-18 16H6" stroke="{K}" stroke-width="5" stroke-linecap="round"/></g>'
    T=lambda x,y,t,s=74,c=K,an='start',ro=0:f'<text x="{x}" y="{y}" font-family="Gochi Hand" font-size="{s}" fill="{c}" text-anchor="{an}" transform="rotate({ro} {x} {y})">{t}</text>'
    b+=T(70,130,'100 emails',104)
    # thrower
    b+=L([(300,372),(292,520)])+L([(296,410),(400,330),(452,246)])+L([(296,410),(196,352),(150,262)])+L([(292,520),(236,622),(214,668)])+L([(292,520),(368,598),(400,668)])+head(302,318)
    for x,y,a in[(590,232,14),(690,120,-22),(800,196,31),(935,132,-9),(640,350,-35),(748,330,8),(880,318,-18),(985,268,25),(690,470,40),(826,470,-28),(960,450,12),(588,590,-12),(740,620,22),(890,610,-6),(1000,600,30)]:b+=paper(x,y,a)
    b+=L([(490,210),(516,196)],8)+L([(482,250),(512,250)],8)
    b+=L([(40,690),(1040,684)],8)
    b+=T(70,806,'or 1 letter',104,O)
    # giver
    b+=L([(300,960),(306,1118)])+L([(302,1000),(400,1040),(474,1010)])+L([(302,1000),(232,1062),(206,1122)])+L([(306,1118),(256,1226),(238,1290)])+L([(306,1118),(364,1226),(384,1290)])+head(296,906)
    # receiver
    b+=L([(780,960),(774,1118)])+L([(778,1000),(690,1048),(616,1012)])+L([(778,1000),(858,936),(886,850)])+L([(774,1118),(716,1226),(700,1290)])+L([(774,1118),(832,1222),(856,1290)])+head(784,906)
    b+=f'<g transform="translate(545 990) rotate(-5)"><path d="{wob([(-72,-46),(72,-46),(72,46),(-72,46),(-72,-48)],r,1.5)}" fill="{O}" stroke="{K}" stroke-width="9" stroke-linejoin="round"/><path d="M-70 -44L0 12L70 -44" fill="none" stroke="{K}" stroke-width="9" stroke-linejoin="round"/></g>'
    b+=L([(850,800),(842,770)],8)+L([(900,790),(908,758)],8)+L([(944,820),(970,800)],8)+L([(40,1306),(1040,1302)],8)
    return grain(svg(b,'#FFFDF8'),1.5)

def single_line_drawing():
    # one open path: neck, back of head, face in side view, throat, loop, open hand line, phone, out
    d=('M-20 1190C70 1180 170 1150 206 1070C246 1000 184 940 158 850C120 720 146 560 260 480C370 404 526 420 582 516'
       'C606 558 604 600 602 632C604 664 646 700 660 736C666 756 638 762 620 764C620 782 638 790 634 806C630 818 616 818 616 826C622 838 628 850 618 866C608 888 610 902 602 918C590 944 548 946 506 932'
       'C472 922 458 960 462 1020C468 1120 530 1190 640 1190C790 1190 880 1080 846 994C818 928 734 954 742 1034C750 1096 830 1100 866 1030C904 950 850 800 726 676C736 634 742 610 742 566C700 560 676 540 676 500L676 280C676 236 700 212 744 212L960 212C1004 212 1026 236 1026 280L1026 500C1026 544 1004 568 960 568L850 568C822 600 776 650 742 672C800 720 960 730 1100 690')
    b=f'<path d="{d}" fill="none" stroke="#161616" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>'
    return grain(svg(b,'#F6F1E7'),1.6)

def marker_sketch():
    r=random.Random(7);K='#1c1c1c';b=''
    A,B,C,D_=(250,560),(610,640),(610,1010),(250,900);E_,F,G=(860,540),(860,880),(500,470)
    def poly(p):return ' '.join(f'{x},{y}' for x,y in p)
    def streak(i,p,c,op,ang,n,w):
        x0=min(x for x,_ in p)-200;x1=max(x for x,_ in p)+200;y0=min(y for _,y in p)-200;y1=max(y for _,y in p)+200;s=''
        for k in range(n):
            y=y0+(y1-y0)*k/n+r.uniform(-4,4);dy=(x1-x0)*math.tan(ang);s+=f'<path d="M{x0} {y:.0f}L{x1} {y+dy:.0f}" stroke="{c}" stroke-width="{w}" stroke-opacity="{op*r.uniform(.5,1.15):.2f}"/>'
        return f'<clipPath id="{i}"><polygon points="{poly(p)}"/></clipPath><g clip-path="url(#{i})"><polygon points="{poly(p)}" fill="{c}" fill-opacity="{op*.8:.2f}"/>{s}</g>'
    # colour block behind
    s=''
    for k in range(15):
        y=300+k*48;s+=f'<path d="M{118+r.uniform(-16,16):.0f} {y+24:.0f}L{962+r.uniform(-34,26):.0f} {y-24:.0f}" stroke="#39B0A8" stroke-width="54" stroke-opacity="{r.uniform(.5,.72):.2f}"/>'
    b+=s
    b+=streak('sh',[(250,900),(610,1010),(860,880),(1010,960),(700,1120),(330,990)],'#2b2f33',.5,.2,14,60)
    b+=f'<polygon points="{poly([A,B,C,D_])}" fill="#fff"/><polygon points="{poly([B,E_,F,C])}" fill="#fff"/><polygon points="{poly([A,B,E_,G])}" fill="#fff"/>'
    b+=streak('fr',[A,B,C,D_],'#F0702A',.62,.2,13,40)+streak('sd',[B,E_,F,C],'#C24A12',.72,-.36,13,44)+streak('tp',[A,B,E_,G],'#F7A06B',.42,.2,9,34)
    ln=lambda p,q,w=5,o=20:(lambda L:f'<path d="M{p[0]-(q[0]-p[0])/L*o:.0f} {p[1]-(q[1]-p[1])/L*o:.0f}L{q[0]+(q[0]-p[0])/L*o:.0f} {q[1]+(q[1]-p[1])/L*o:.0f}" stroke="{K}" stroke-width="{w}" stroke-linecap="round"/>')(math.hypot(q[0]-p[0],q[1]-p[1]))
    for p,q,w in[(A,B,5),(B,C,8),(C,D_,8),(D_,A,6),(B,E_,5),(E_,F,7),(F,C,8),(A,G,5),(G,E_,5)]:b+=ln(p,q,w)+ln((p[0]+3,p[1]+4),(q[0]-2,q[1]+3),2,34)
    # slot on top, papers falling in
    b+=f'<polygon points="430,556 640,598 690,570 486,530" fill="#26292c" stroke="{K}" stroke-width="5"/>'
    for x,y,a in[(560,500,-8),(500,392,14),(650,372,-20)]:
        b+=f'<g transform="translate({x} {y}) rotate({a})"><rect x="-46" y="-58" width="92" height="116" fill="#fff" stroke="{K}" stroke-width="6"/><path d="M-26 -30H26M-26 -8H26M-26 14H8" stroke="#8a8f94" stroke-width="7"/></g>'
    b+=f'<polygon points="430,556 640,598 690,570 676,567 634,588 446,551" fill="#C24A12" stroke="{K}" stroke-width="4"/>'
    # dial and outlet on the front
    b+=f'<ellipse cx="368" cy="722" rx="62" ry="70" transform="rotate(-8 368 722)" fill="#fff" stroke="{K}" stroke-width="7"/><path d="M368 722L402 682" stroke="{K}" stroke-width="9" stroke-linecap="round"/><path d="M324 752l-10 8M326 690l-10-8M368 664v-12" stroke="{K}" stroke-width="5"/>'
    b+=f'<polygon points="440,850 574,884 574,944 440,902" fill="#26292c" stroke="{K}" stroke-width="6"/><polygon points="470,888 556,912 470,1010 372,976" fill="#fff" stroke="{K}" stroke-width="6"/><path d="M448 926L508 942M424 952L486 970" stroke="#F0702A" stroke-width="8"/>'
    b+=f'<path d="M680 720L800 662M680 760L800 700M680 800L800 738" stroke="{K}" stroke-width="7" stroke-linecap="round"/>'
    # highlight
    b+='<path d="M268 580L590 652" stroke="#fff" stroke-width="9" stroke-opacity=".85" stroke-linecap="round"/>'
    T=lambda x,y,t,s=50:f'<text x="{x}" y="{y}" font-family="Kalam" font-weight="700" font-size="{s}" fill="{K}">{t}</text>'
    ar=lambda p,q:(lambda a:f'<path d="M{p[0]} {p[1]}Q{(p[0]+q[0])/2+30} {(p[1]+q[1])/2-24} {q[0]} {q[1]}M{q[0]-26*math.cos(a-.5):.0f} {q[1]-26*math.sin(a-.5):.0f}L{q[0]} {q[1]}L{q[0]-26*math.cos(a+.5):.0f} {q[1]-26*math.sin(a+.5):.0f}" fill="none" stroke="{K}" stroke-width="6" stroke-linecap="round"/>')(math.atan2(q[1]-p[1],q[0]-p[0])+.25)
    b+=T(70,130,'The lead sorter, idea 1',74)+f'<path d="M72 158Q420 142 800 154" stroke="#F0702A" stroke-width="9" fill="none" stroke-linecap="round"/>'
    b+=T(740,300,'every lead in')+ar((748,316),(706,360))+T(66,480,'how strict?')+ar((190,500),(300,660))+T(90,1180,'only the good ones out')+ar((330,1130),(400,1020))
    return grain(svg(b,'#FCFBF7'),2.2)

def scratchboard():
    S=2;w,h=W*S,H*S;t=Image.new('L',(W,H),0);d=ImageDraw.Draw(t);ang=np.zeros((H,W));Y,X=np.mgrid[0:H,0:W].astype(float)
    lx,ly=330,390;a=np.arctan2(Y-ly,X-lx);dist=np.hypot(X-lx,Y-ly);tone=np.zeros((H,W))
    beam=np.clip(1-np.abs(a-.6)/.15,0,1)**.7*np.clip(1.15-dist/1150,0,1)*(X>lx);tone+=beam*.85;ang[:]=0;m=beam>.02;ang[m]=a[m]
    glow=np.clip(1-dist/150,0,1)**1.4;tone=np.maximum(tone,glow);m=(glow>.05)&(beam<.05);ang[m]=a[m]
    sea=np.clip((Y-930)/60,0,1);wave=.5+.5*np.sin(Y*.13+18*np.sin(X*.011)+6*np.sin(X*.027));ss=sea*np.clip(wave-.62,0,1)*1.5*(1-.55*np.clip((Y-930)/420,0,1));m=Y>930;tone=np.where(m,ss+beam*.2,tone);ang[m]=(.22*np.cos(X*.011))[m]
    path=np.exp(-((X-(690+.25*(Y-930)))/110)**2)*(Y>930)*np.clip(wave-.3,0,1);tone=np.maximum(tone,path*.8)
    # tower: lit from the right, rows run round it
    top,bot=452,1010;hw=56+(Y-top)/(bot-top)*52;u=(X-lx)/hw;tw=(np.abs(u)<1)&(Y>top)&(Y<bot);band=((Y-top)//112).astype(int)%2
    lit=np.clip(.15+.95*np.clip(u+.25,0,1),0,1)*(1-.35*np.clip((u-.82)/.18,0,1));tone=np.where(tw,np.where(band==0,lit,lit*.16),tone);ang=np.where(tw,-.35*u,ang)
    def shape(p,val,an):
        nonlocal tone,ang
        k=Image.new('L',(W,H));ImageDraw.Draw(k).polygon(p,fill=255);k=np.asarray(k)>0;tone=np.where(k,val,tone);ang=np.where(k,an,ang)
    shape([(lx-74,452),(lx+74,452),(lx+74,436),(lx-74,436)],.75,0);shape([(lx-40,434),(lx+40,434),(lx+40,352),(lx-40,352)],1,math.pi/2);shape([(lx-54,350),(lx+54,350),(lx,282)],np.clip((X-lx+30)/70,0,.95),1.1)
    # rocks: round stones, lit from the upper right
    for x0,y0,rx,ry in[(120,1040,150,74),(560,1060,140,66),(400,1050,120,80),(250,1070,130,86),(40,1130,150,80),(480,1150,170,84),(180,1170,190,86),(330,1240,220,80)]:
        u,v=(X-x0)/rx,(Y-y0)/ry;rr=np.hypot(u,v)+.07*np.sin(5*np.arctan2(v,u)+x0);m=rr<1;lit=np.clip(.55*u-.75*v-.05,0,1)*np.clip((1-rr)/.07,0,1);tone=np.where(m,lit*.95,tone);ang=np.where(m,np.arctan2(v/ry,u/rx)+math.pi/2,ang)
    # ship in the beam
    shape([(838,900),(1002,900),(972,946),(866,946)],.92,0);shape([(914,890),(922,890),(922,760),(914,760)],1,math.pi/2);shape([(930,884),(990,884),(930,776)],.85,1.05);shape([(906,884),(906,792),(860,884)],.55,-1.1)
    rng=np.random.default_rng(3);im=Image.new('L',(w,h),13);d=ImageDraw.Draw(im);n=150000
    xs=rng.uniform(0,W-1,n);ys=rng.uniform(0,H-1,n);q=rng.random(n)
    for x,y,z in zip(xs,ys,q):
        v=tone[int(y),int(x)]
        if z>v*.62:continue
        l=(9+13*v)/2;an=ang[int(y),int(x)]+rng.normal(0,.05);c,s=math.cos(an)*l,math.sin(an)*l
        x1,y1=min(max(x+c,0),W-1),min(max(y+s,0),H-1);x0,y0=min(max(x-c,0),W-1),min(max(y-s,0),H-1)
        if tone[int(y1),int(x1)]<v*.3 or tone[int(y0),int(x0)]<v*.3:continue
        d.line([x0*S,y0*S,x1*S,y1*S],fill=int(205+45*rng.random()),width=2 if v<.5 else 3)
    for _ in range(70):
        x,y=rng.uniform(20,W-20),rng.uniform(20,700)
        if tone[int(y),int(x)]<.02:
            k=rng.choice([3,4,6]);d.line([x*S-k,y*S,x*S+k,y*S],fill=235,width=2);d.line([x*S,y*S-k,x*S,y*S+k],fill=235,width=2)
    im=im.resize((W,H),Image.LANCZOS).convert('RGB');return im

def kintsugi():
    r=random.Random(21);rng=np.random.default_rng(5);Y,X=np.mgrid[0:H,0:W].astype(float)
    n=lambda bl,s:np.asarray(Image.fromarray((np.random.default_rng(s).random((H,W))*255).astype('uint8')).filter(ImageFilter.GaussianBlur(bl)),float)
    f=lambda a:(a-a.mean())/a.std()
    light=1.12-.42*np.hypot((X-300)/1100,(Y-260)/1300);base=np.array([42,56,66.])[None,None]*light[...,None]
    base+=f(n(60,1))[...,None]*3.2+f(n(9,2))[...,None]*1.6+f(n(1,3))[...,None]*1.2
    spk=(f(n(1.6,4))>3.1)[...,None];base=np.where(spk,base*.55,base);im=Image.fromarray(base.clip(0,255).astype('uint8'))
    hit=(660,430);segs=[]
    def crack(x,y,a,w,depth=0,mx=70):
        for k in range(mx):
            st=r.uniform(30,64);a+=r.gauss(0,.07);a2=a+r.choice([-1,1])*r.uniform(.02,.2);u,v=x+math.cos(a2)*st,y+math.sin(a2)*st;w2=max(3.2,w*r.uniform(.93,1.0));segs.append((x,y,u,v,w,w2));x,y,w=u,v,w2
            if depth<1 and k in(5,10) and r.random()<.6:crack(x,y,a+r.choice([-1,1])*r.uniform(.6,.95),w*.6,depth+1)
            if not(-60<x<W+60 and -60<y<H+60):return
    for a in(-2.5,-1.45,-.35,.62,2.86):crack(*hit,a+r.uniform(-.05,.05),15)
    S=2;mk=Image.new('L',(W*S,H*S));d=ImageDraw.Draw(mk)
    for x,y,u,v,w,z in segs:
        l=math.hypot(u-x,v-y) or 1;nx,ny=-(v-y)/l*S/2,(u-x)/l*S/2
        d.polygon([(x*S+nx*w,y*S+ny*w),(u*S+nx*z,v*S+ny*z),(u*S-nx*z,v*S-ny*z),(x*S-nx*w,y*S-ny*w)],fill=255);k=z*S/2;d.ellipse([u*S-k,v*S-k,u*S+k,v*S+k],fill=255)
        if r.random()<.12:k=z*S*r.uniform(.6,.95);d.ellipse([u*S-k,v*S-k*.8,u*S+k,v*S+k*.8],fill=255)
    k=20*S;d.ellipse([hit[0]*S-k,hit[1]*S-k*.8,hit[0]*S+k,hit[1]*S+k*.8],fill=255)
    mk=mk.filter(ImageFilter.GaussianBlur(3)).point(lambda v:0 if v<100 else min(255,(v-100)*5)).resize((W,H),Image.LANCZOS)
    hgt=np.asarray(mk.filter(ImageFilter.GaussianBlur(3.2)),float)/255;gy,gx=np.gradient(hgt);sh=(-gx*.7-gy*.8);sh=sh/(np.abs(sh).max());var=f(n(22,9))*.07+f(n(2,8))*.05
    g=(.62+sh*1.1+var)[...,None].clip(0,1.25);gold=np.where(g<.6,np.array([110,72,24.])+(np.array([201,150,62.])-np.array([110,72,24.]))*g/.6,np.array([201,150,62.])+(np.array([255,236,176.])-np.array([201,150,62.]))*((g-.6)/.55).clip(0,1))
    shadow=ImageChops.offset(mk,4,6).filter(ImageFilter.GaussianBlur(5));A=np.asarray(im,float)*(1-np.asarray(shadow,float)[...,None]/255*.45);m=np.asarray(mk,float)[...,None]/255
    im=Image.fromarray((A*(1-m)+gold*m).clip(0,255).astype('uint8'))
    t=svg('<g font-family="Shippori Mincho" font-weight="700" fill="#fff"><text x="84" y="1010" font-size="82">We lost the deal.</text><text x="84" y="1118" font-size="82">We kept the lesson.</text><text x="86" y="1246" font-size="34">Rahul on GTM</text></g>','#000').convert('L')
    return Image.composite(Image.new('RGB',(W,H),'#EFE6D2'),im,t)

def pollock():
    S=2;rng=np.random.default_rng(12);im=Image.new('RGB',(W*S,H*S),'#CDB894');d=ImageDraw.Draw(im)
    for _ in range(9000):
        x,y=rng.uniform(0,W*S),rng.uniform(0,H*S);c=int(rng.integers(-12,12));d.line([x,y,x+rng.uniform(4,18),y],fill=(205+c,184+c,148+c))
    def thread(col,wm,n):
        x,y=rng.uniform(-100,W+100),rng.uniform(-100,H+100);a=rng.uniform(0,6.28);da=0;w=wm;sp=rng.uniform(7,11)
        for k in range(n):
            da=da*.96+rng.normal(0,.022);a+=da;x+=math.cos(a)*sp;y+=math.sin(a)*sp;w+=(wm*(.55+.9*rng.random()**2)-w)*.12
            if x<-140 or x>W+140 or y<-140 or y>H+140:a+=.35;da=.05
            q=w*S/2;d.ellipse([x*S-q,y*S-q,x*S+q,y*S+q],fill=col);d.line([(x-math.cos(a)*sp)*S,(y-math.sin(a)*sp)*S,x*S,y*S],fill=col,width=max(1,int(w*S)))
            if rng.random()<.014:
                for _ in range(int(rng.integers(3,11))):
                    t,l=rng.uniform(0,6.28),rng.exponential(26);q=rng.exponential(2.6)*S;u,v=(x+math.cos(t)*l)*S,(y+math.sin(t)*l)*S;d.ellipse([u-q,v-q,u+q,v+q],fill=col)
    K,Wt,G,Ru,Te='#151412','#F1EDE2','#8D8F8C','#B0512B','#2F7F80'
    for col,w,n,c in[(G,5,420,9),(K,8,420,9),(Te,5,240,4),(Wt,6,420,9),(K,4,520,10),(Ru,5,220,4),(Wt,3,520,9),(K,2.4,600,8),(G,2.2,480,5)]:
        for _ in range(c):thread(col,w,n)
    for _ in range(420):
        x,y=rng.uniform(0,W*S),rng.uniform(0,H*S);q=rng.exponential(3.4)*S;d.ellipse([x-q,y-q,x+q,y+q],fill=[K,Wt,Ru,Te,G][int(rng.choice(5,p=[.4,.32,.1,.08,.1]))])
    return im.resize((W,H),Image.LANCZOS)

def rothko():
    f=lambda bl,s:(lambda a:(a-a.mean())/a.std())(np.asarray(Image.fromarray((np.random.default_rng(s).random((H,W))*255).astype('uint8')).filter(ImageFilter.GaussianBlur(bl)),float))
    Y,X=np.mgrid[0:H,0:W].astype(float);warp=f(26,1)*7+f(7,2)*4
    A=np.ones((H,W,3))*np.array([46,30,44.]);A+=(f(70,3)*3)[...,None]
    def block(x0,y0,x1,y1,c,soft,s):
        nonlocal A
        e=lambda v:1/(1+np.exp(-v/soft));m=e(X-x0+warp)*e(x1-X+warp)*e(Y-y0+warp)*e(y1-Y+warp);k=(.9+.05*f(90,s)+.035*f(14,s+1)).clip(0,1);m=(m*k)[...,None]
        cx=1-.16*np.hypot((X-(x0+x1)/2)/(x1-x0),(Y-(y0+y1)/2)/(y1-y0))[...,None];A=A*(1-m)+np.array(c,float)*cx*1.06*m
    block(78,84,1002,770,(24,92,98),15,10);block(96,838,984,1262,(206,128,44),15,20)
    A+=(f(1,30)*2.2+(np.sin(X*2.1)+np.sin(Y*2.1))*.9)[...,None];return Image.fromarray(A.clip(0,255).astype('uint8'))

def escher():
    """impossible triangle: three equal L shaped faces in triangle coordinates (p,q,r), p+q+r=L"""
    L,w=960,132;h=L*math.sqrt(3)/2;x0,y0=(W-L)/2,(H+h)/2-30;K='#191919';b=''
    xy=lambda v:(x0+v[1]+v[2]/2,y0-v[2]*math.sqrt(3)/2)
    F=[(L-w,w,0),(w,L-w,0),(w,2*w,L-3*w),(2*w,2*w,L-4*w),(2*w,L-3*w,w),(L-w,0,w)]
    for i,(lw,gap,an)in enumerate([(1.6,13,0),(4.2,11,-60),(8.2,12.5,60)]):
        pts=' '.join('%.1f,%.1f'%xy(v[-i:]+v[:-i] if i else v) for v in F);st=''.join(f'<path d="M-900 {k*gap}H900" stroke="{K}" stroke-width="{lw}"/>' for k in range(-90,90))
        b+=f'<clipPath id="f{i}"><polygon points="{pts}"/></clipPath><g clip-path="url(#f{i})"><g transform="translate(540 700) rotate({an})">{st}</g></g><polygon points="{pts}" fill="none" stroke="{K}" stroke-width="7" stroke-linejoin="round"/>'
    return grain(svg(b,'#F2EBDC'),3.5)

def kusama():
    S=2;im=Image.new('RGB',(W*S,H*S),'#F3EAD7');d=ImageDraw.Draw(im);T='#0F6B70';C='#F3EAD7'
    # wall: rows of dots whose size swells and shrinks
    gx=54
    for j in range(-1,int(H/46)+2):
        for i in range(-1,int(W/gx)+2):
            x=i*gx+(gx/2 if j%2 else 0);y=j*47;q=(6+13*(.5+.5*math.sin(x*.0115+1.3*math.sin(y*.006))))*S;d.ellipse([x*S-q,y*S-q,x*S+q,y*S+q],fill=T)
    prof=[(250,132),(290,120),(350,96),(430,104),(520,190),(620,290),(740,346),(860,348),(980,300),(1080,214),(1150,172),(1186,180)]
    ys=np.array([p[0] for p in prof],float);rs=np.array([p[1] for p in prof],float)
    from numpy.polynomial import polynomial as _
    def rad(y):
        i=int(np.clip(np.searchsorted(ys,y)-1,0,len(ys)-2));t=(y-ys[i])/(ys[i+1]-ys[i]);p0,p1,p2,p3=rs[max(i-1,0)],rs[i],rs[i+1],rs[min(i+2,len(rs)-1)];return .5*(2*p1+(p2-p0)*t+(2*p0-5*p1+4*p2-p3)*t*t+(3*p1-p0-3*p2+p3)*t**3)
    yy=np.linspace(ys[0],ys[-1],300);cx=540;edge=[((cx-rad(y))*S,y*S) for y in yy]+[((cx+rad(y))*S,y*S) for y in yy[::-1]]
    d.ellipse([(cx-rad(1186))*S,1160*S,(cx+rad(1186))*S,1210*S],fill=T);d.polygon(edge,fill=T);d.ellipse([(cx-132)*S,226*S,(cx+132)*S,274*S],fill=T);d.ellipse([(cx-112)*S,234*S,(cx+112)*S,266*S],fill='#093F43')
    cols=26;y=300;hit=None
    while y<1176:
        r=rad(y);sl=abs(rad(min(y+4,1186))-rad(y-4))/8;step=2*math.pi*r/cols
        for k in range(cols):
            if True:
                th=(k+(.5 if int((y-300)/1)%2 else 0))*2*math.pi/cols-math.pi/2+(.12 if False else 0)
            c=math.cos(th)
            if c<=.08:continue
            z=step*(.33+.09*math.sin(k*2*math.pi/cols*3+y*.004));x=cx+r*math.sin(th);a=z*c;bb=z/math.sqrt(1+sl*sl*1.1);col=C
            d.ellipse([(x-a)*S,(y-bb)*S,(x+a)*S,(y+bb)*S],fill=col)
            if hit is None and y>640 and .9<c<.97 and x>cx:hit=(x,y,a,bb)
        y+=max(17,step*.9/math.sqrt(1+sl*sl*.8))
    x,y,a,bb=hit;d.ellipse([(x-a*1.15)*S,(y-bb*1.15)*S,(x+a*1.15)*S,(y+bb*1.15)*S],fill='#F2542D');return im.resize((W,H),Image.LANCZOS)

ALL={'stick-figures':stick_figures,'single-line-drawing':single_line_drawing,'marker-sketch':marker_sketch,'scratchboard':scratchboard,'kintsugi':kintsugi,'pollock':pollock,'rothko':rothko,'escher':escher,'kusama':kusama}
for i in sys.argv[1:]or ALL:
    o=pathlib.Path(os.environ.get('STYLE_OUT',R/'images/art'))/f'{i}-made.jpg';ALL[i]().resize((864,1080),Image.LANCZOS).save(o,quality=84,optimize=True);print('ok',o)
