from styles import *
class Chalk(Conte):
    name='Red chalk'; src=['chalk','chalk_paper']; how='extracted'; P=dict(ground='#C9AA80',ink='#8F2606',accent='#8F2606',second='#A84F1D',muted='#4A2A18',light='#DCC39C',on='#F3E3C6')
    fonts=dict(Conte.fonts,head=('GaraB',0,1.08),num=('GaraB',0,1.1))
    def ground(s,a): t=cover(tile('chalk_paper'),a.H,a.W); a.im[:]=recolor(t,s.c('ground'),.6,1.15)
    def line(s,a,P,w,role,short=False,**k):
        w=max(w,4)*1.5; P=wob(P,.7,80,a.k); q=stroke(a,'chalk',P,w,which=[0,3][a.k%2],seed=a.k,stretch=float(np.clip(np.hypot(*np.diff(P,axis=0).T).sum()/(w*22),1,3.5)))
        if q is None: return
        sl,al,rel,u=q; g=cover(thr('conte',.8),*al.shape,sl[1].start,sl[0].start); al=np.clip(al*1.15,0,1)*smooth(-.12,.3,al*1.5-g*.7); c=np.clip(s.c(role)+rel[...,None]*.35,0,1); a.im[sl]=a.im[sl]*(1-al[...,None])+c*al[...,None]
class Aqua(Engrave):
    name='Etching with aquatint'; src=['goya_grain','goya_hatch']; how='extracted'; P=dict(ground='#E9E0D3',ink='#33281B',accent='#33281B',second='#6B5D4C',muted='#574A3A',light='#F3ECE0',on='#F3ECE0'); STEPS=(.16,.44,.74)
    fonts=dict(head=('ShipM',0,.95),num=('ShipM',0,.95),label=('GaraB',0,1.05),body=('GaraM',0,1.1),hand=('GaraI',0,1.12),code=('IBM Plex Mono',0,.9),slant=('GaraI',0,1.12))
    def ground(s,a): t=cover(tile('blockprint'),a.H,a.W); a.im[:]=recolor(t,s.c('ground'),0,.8)
    def ink(s,t,h,w,ox=0,oy=0,seed=0):
        """light to dark in hard steps: bare paper, light grain, dark grain, then scratched lines on top"""
        t=t+.012*noise(h,w,9*Z,seed); lv=np.where(t<s.STEPS[0],0,np.where(t<s.STEPS[1],.40,np.where(t<s.STEPS[2],.66,.88))); lv=ndi.gaussian_filter(lv.astype(np.float32),1.2); g=smooth(-.14,.14,lv-cover(thr('goya_grain'),h,w,ox,oy))*(lv>.03)*.86; return g
    def hatchline(s,t,h,w,ang,ph=None): return hatch(None,np.ones((h,w),np.float32),np.clip((t-.66)*1.5,0,.62),4.8,ang,3,False,phase=ph)
    def fill(s,a,m,t,role,edge=True,ang=44,**k):
        if role=='light': a.comp(m,s.c('light'))
        else:
            g=s.ink(np.broadcast_to(t,m.shape),a.H,a.W,a.k*61,a.k*37,a.k); h=s.hatchline(np.broadcast_to(t,m.shape),a.H,a.W,ang); a.comp(m*np.maximum(g,h),s.c('ink' if role=='accent' else role))
        if edge: s.rough(a,m)
    def rough(s,a,m):
        cs,_=cv2.findContours((m>.5).astype(np.uint8),cv2.RETR_LIST,cv2.CHAIN_APPROX_NONE)
        for c in cs:
            if len(c)>40: q=c[:,0,:]/Z; q=ndi.gaussian_filter1d(q.astype(float),2,axis=0,mode='wrap'); s.line(a,np.r_[q,q[:8]],2.4,'ink',short=True)
    def line(s,a,P,w,role,short=False,**k):
        w=w*.8; n=1 if w<3 else 3
        for i in range(n):
            q=a.dist(wob(np.asarray(P)+(0 if n==1 else (i-1)*w*.30),.5+.35*i,34,a.k*7+i),w+2)
            if q is None: continue
            sl,d,u,sd=q; b=(.9 if n>1 else w*.45)*(.8+.35*np.sin(u*23+i*2+a.k)); al=np.clip((b-d)*Z+.5,0,1)*.93; a.im[sl]=a.im[sl]*(1-al[...,None])+s.c(role)*al[...,None]
    def letter(s,a,m,role): e=cv2.erode(m,cv2.getStructuringElement(2,(3,3))); a.comp(m*np.maximum(m-e,.80+.20*(cover(thr('goya_grain'),a.H,a.W)<.8)),s.c(role))
    def figure(s,a,F,sl,**k):
        t=np.clip(F['tone']/1.02,0,1); m=smooth(.4,.9,F['mask']); h,w=t.shape; D=np.where(F['mask']>.5,np.clip(1.0-1.08*t**.75,0,1),0); g=s.ink(ndi.gaussian_filter(D,2.5),h,w,11,5,2)
        ph=((F['pos'][...,1]*.75+F['pos'][...,0]*.62+.5*F['pos'][...,2])*F['f'])/(4.8*Z)+.10*noise(h,w,12*Z,1); l=hatch(None,m,np.clip((D-.60)*1.7,0,.66),4.8,0,phase=ph,cross=False); ph2=((F['pos'][...,1]-.35*F['pos'][...,0]+.5*F['pos'][...,2])*F['f'])/(5.4*Z)+.12*noise(h,w,12*Z,2); l2=hatch(None,m,np.where(D>.36,np.clip((D-.36)*.8,0,.3),0),5.4,0,phase=ph2,cross=False); e=np.clip(cv2.dilate(F['mask'],np.ones((5,5)))-cv2.erode(F['mask'],np.ones((3,3))),0,1)
        g=np.maximum.reduce([g*m,l,l2,e*.95]); p=m[...,None]; a.im[sl]=a.im[sl]*(1-p*.5)+s.c('light')*p*.5; a.im[sl]=a.im[sl]*(1-g[...,None])+s.c('ink')*g[...,None]
class Mosaic2(Mosaic):
    src=['mosaic_tiles','mosaic_gold']; how='extracted'; S=15
    def __init__(s):
        q=MEAS['mosaic_tiles']; bg=[c for c in q['blue_green'] if hx(c)[2]>hx(c)[0]]; s.SETS=dict(Mosaic.SETS,ink=['#4E3B34','#3F302E','#614A3C','#352A2B','#7A3B2C'],accent=q['gold'],second=['#24627A','#2F7A8C','#1C4A66','#3B8A7C','#245A73','#5B9A9E'],light=q['pearl'],pearl=['#D9C9A6','#E8DCC0','#C9B78F','#EFE6D0'])
    def real(s,a,role,z=.72):
        """the real tiles and gaps of the Ravenna wall; for other colours only the hue moves, tile by tile"""
        T=cover(tile('mosaic_gold',z),a.H,a.W,a.k*50,a.k*31)
        if role=='accent': return T
        L=lum(T); g=smooth(.18,.42,L); cs=np.array([hx(c) for c in s.SETS.get(role,s.SETS['ink'])]); n=noise(a.H,a.W,15*Z,a.k); q=np.clip(((n-n.min())/(n.max()-n.min())*len(cs)*1.6-.3*len(cs)),0,len(cs)-1.01); f=(q%1)[...,None]; q=q.astype(int); c=cs[q]*(1-f)+cs[np.minimum(q+1,len(cs)-1)]*f; return np.clip(c*(.45+.95*L/L[L>.4].mean()*.62)*g+hx('#1D1610')*(1-g),0,1)
    def lay(s,a,m,role,size):
        """real tiles from Ravenna laid in new rows: straight rows in bars, rings in circles, light mortar between"""
        T=tess(); r=np.random.default_rng(a.k); ys,xs=np.where(m>.5)
        if len(ys)<40: return
        y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1; h,w=y1-y0,x1-x0; g=size*Z; fillr=len(ys)/(h*w); cy,cx=(y0+y1)/2,(x0+x1)/2; rnd=abs(h-w)<.06*w and w>5.5*g and (.70<fillr<.83 or (m[int(cy),int(cx)]<.5 and w>5*g)); Q=[]; j=.055
        def quad(P): Q.append(np.array(P,np.float32)+r.normal(0,j*g,(4,2)).astype(np.float32))
        if rnd:
            R=w/2; n=max(1,round(R/g)); st=R/n
            for i in range(n):
                ro,ri=R-i*st,R-(i+1)*st; c=max(1,round(np.pi*(ro+ri)/g)) if ri>st*.3 else 3; o=r.uniform(0,6.28)
                for q in range(c):
                    A,B=o+q*2*np.pi/c,o+(q+1)*2*np.pi/c; quad([(cx+ri*np.cos(A),cy+ri*np.sin(A)),(cx+ro*np.cos(A),cy+ro*np.sin(A)),(cx+ro*np.cos(B),cy+ro*np.sin(B)),(cx+ri*np.cos(B),cy+ri*np.sin(B))])
        else:
            nr=max(1,round(h/g)); sy=h/nr
            for i in range(nr):
                nc=max(1,round(w/g)); W=r.uniform(.8,1.2,nc); W=np.r_[0,np.cumsum(W)/W.sum()]*w+x0; b=1.2*np.sin(np.linspace(0,3,nc+1)+i)*Z*.5
                for q in range(nc): quad([(W[q],y0+i*sy+b[q]),(W[q+1],y0+i*sy+b[q+1]),(W[q+1],y0+(i+1)*sy+b[q+1]),(W[q],y0+(i+1)*sy+b[q])])
        L=np.zeros((h+8,w+8,3),np.float32); AL=np.zeros((h+8,w+8),np.float32); cs=[hx(c) for c in s.SETS.get(role,s.SETS['ink'])]; src=np.array([(0,0),(40,0),(40,40),(0,40)],np.float32)
        for q in Q:
            c=q.mean(0); q=c+(q-c)*(1-.085-.6/g); q=q-[x0-4,y0-4]; bx0,by0=np.maximum(np.floor(q.min(0)).astype(int)-1,0); bx1,by1=np.minimum(np.ceil(q.max(0)).astype(int)+2,[w+8,h+8])
            if bx1-bx0<2 or by1-by0<2: continue
            p=T[r.integers(len(T))]; p=np.rot90(p,r.integers(4)).copy()
            if role!='accent': l=lum(p); p=np.clip(cs[r.integers(len(cs))]*(.62+.55*l/l.mean())*r.uniform(.88,1.14),0,1)
            else: p=np.clip(p*r.uniform(.84,1.10),0,1)
            M=cv2.getPerspectiveTransform(src,(q-[bx0,by0]).astype(np.float32)); sz=(int(bx1-bx0),int(by1-by0)); W_=cv2.warpPerspective(p,M,sz,flags=cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE); al=np.zeros((sz[1],sz[0]),np.uint8); cv2.fillConvexPoly(al,np.round((q-[bx0,by0])*16).astype(np.int32),255,cv2.LINE_AA,4); al=al.astype(np.float32)/255; S=(slice(by0,by1),slice(bx0,bx1)); L[S]=L[S]*(1-al[...,None])+W_*al[...,None]; AL[S]=np.maximum(AL[S],al)
        S=(slice(max(y0-4,0),min(y1+4,a.H)),slice(max(x0-4,0),min(x1+4,a.W))); oy,ox=S[0].start-(y0-4),S[1].start-(x0-4); hh,ww=S[0].stop-S[0].start,S[1].stop-S[1].start; L,AL=L[oy:oy+hh,ox:ox+ww],AL[oy:oy+hh,ox:ox+ww]; ms=m[S][...,None]; mort=hx(s.MORTAR)*(1+.05*noise(hh,ww,1.5*Z,3))[...,None]; sh=np.roll(np.roll(AL,Z,0),Z,1)[...,None]*(1-AL[...,None]); C=mort*(1-.35*sh); C=C*(1-AL[...,None])+L*AL[...,None]; a.im[S]=a.im[S]*(1-ms)+np.clip(C,0,1)*ms
    MORTAR='#CDBE9C'
    def fill(s,a,m,t,role,size=None,**k):
        if role=='light': return a.comp(m*.9,s.c('light'))
        ys,xs=np.where(m>.5); role='pearl' if role=='ink' and float(np.asarray(t).max())<.45 else role; sm=min(np.ptp(ys),np.ptp(xs))/Z if len(ys) else 0; s.lay(a,m,role,size or (15 if sm>60 else 11.5 if sm>30 else 9))
@functools.lru_cache(None)
def tess(): return [cv2.cvtColor(cv2.imread(f),cv2.COLOR_BGR2RGB).astype(np.float32)/255 for f in sorted(glob.glob(TX+'tesserae/*.png'))]
@functools.lru_cache(None)
def thin_cracks():
    from skimage.morphology import skeletonize,remove_small_objects
    q=cv2.imread(TX+'fresco_cracks.png',0)>90; k=remove_small_objects(skeletonize(q),25,connectivity=2); w=ndi.distance_transform_edt(q); r=cv2.dilate(k.astype(np.float32),np.ones((2,2)))*np.clip(.45+.35*ndi.maximum_filter(w,3)/1.5,0,1); return ndi.gaussian_filter(r,.45)
class Fresco2(Fresco):
    name='Renaissance fresco'; src=['fresco_plaster','fresco_cracks','rinpa_leaf','raphael']; how='extracted'; P=dict(Fresco.P,ground='#E6DDC4'); NCR=3
    def ground(s,a):
        t=cover(tile('fresco_plaster'),a.H,a.W); a.im[:]=recolor(t,s.c('ground'),.35,1.25); a.im*=(1+.02*noise(a.H,a.W,150*Z,2))[...,None]; ck=thin_cracks(); r=a.rng
        for i,(cx,cy,sc,ro) in enumerate([(.86,.20,1.7,0),(.10,.74,1.5,180),(.62,.88,1.2,90)][:s.NCR]):
            k=sc*Z/2*1.1; M=cv2.getRotationMatrix2D((320,320),ro,k); M[0,2]+=cx*a.W-320; M[1,2]+=cy*a.H-320; q=cv2.warpAffine(ck,M,(a.W,a.H),flags=cv2.INTER_LINEAR); q=smooth(.35,.75,q); a.comp(np.roll(q,2,1)*.35,np.array([1,.98,.92])); a.comp(q*.6,s.c('second'))
    def leaf(s,a): t=cover(tile('rinpa_leaf'),a.H,a.W,a.k*60,a.k*45); return np.clip(recolor(t,hx('#C99B38'),.35,2.3),0,1)
    def fill(s,a,m,t,role,**k):
        if role=='accent': e=smooth(.42,.58,ndi.gaussian_filter(m,1.6)+.07*noise(a.H,a.W,4*Z,a.k)*(ndi.gaussian_filter(m,4)<.85)); e=e*smooth(-.03,.03,np.asarray(t)*1.0+.22-cover(thr('klimt_flake'),a.H,a.W)); a.comp(e,s.leaf(a))
        else: Engrave.fill(s,a,m,t,role,**k)
    def letter(s,a,m,role):
        if role=='accent': a.comp(m,s.leaf(a)); return
        Fresco.letter(s,a,m,role)
class Acrylic(Style):
    name='Flat acrylic brush'; src=['acrylic']; how='extracted'; P=dict(ground='#F4F0E4',ink='#17393B',accent='#F0A32C',second='#8C9A2E',muted='#48605C',light='#FBF9F1',on='#F8F4E6')
    fonts=dict(head=('BricoHead',0,1),num=('BricoHead',0,1),label=('BricoHead',0,.96),body=('BricoText',0,.98),hand=('Caveat Brush',0,1.1),code=('IBM Plex Mono',0,.92),slant=('BricoText',0,1))
    def ground(s,a): t=cover(tile('canvas'),a.H,a.W); a.im[:]=recolor(t,s.c('ground'),0,.35)
    def pull(s,a,P,w,role,which,clip=None):
        q=stroke(a,'acrylic',P,w,which=which,seed=a.k,whole=True)
        if q is None: return
        sl,al,rel,u=q; al=smooth(.3,.7,al); al=al if clip is None else al*clip[sl]; c=np.clip(s.c(role)*(1+np.clip(rel,-.16,.22)*1.7)[...,None],0,1); a.im[sl]=a.im[sl]*(1-al[...,None])+c*al[...,None]
    def line(s,a,P,w,role,short=False,**k): s.pull(a,wob(P,.8,120,a.k),max(w,6)*1.55,role,a.k%2)
    def fill(s,a,m,t,role,mark=False,**k):
        if role=='light': return a.comp(m*.9,s.c('light'))
        ys,xs=np.where(m>.5); x0,x1,y0,y1=xs.min()/Z,xs.max()/Z,ys.min()/Z,ys.max()/Z; w,h=x1-x0,y1-y0; box=(m[ys.min():ys.max()+1,xs.min():xs.max()+1]>.5).mean()>.93; b=float(np.asarray(t).max()); keep=a.im.copy()
        vert=h>w*1.15; L=w if vert else h; n=max(1,round(L/ (100 if box else 62))); st=L/n; cl=None if box else smooth(.25,.75,ndi.gaussian_filter(m,2))
        for i in range(n):
            a.k+=1; c=(x0 if vert else y0)+st*(i+.5); P=bez([(c,y0+2),(c,y1-2)]) if vert else bez([(x0+2,c),(x1-2,c)]); s.pull(a,wob(P,.8,140,a.k),st*(1.02 if n==1 else 1.12),role,a.k%2,cl)
        if b<.45: a.im=keep*.55+a.im*.45
    def letter(s,a,m,role):
        r=cv2.resize(ndi.gaussian_filter(np.random.default_rng(a.k).standard_normal((a.H//4,a.W//4)),(.9,20)).astype(np.float32),(a.W,a.H)); r/=r.std(); a.comp(m,np.clip(s.c(role)*(1+.06*r)[...,None],0,1))
class OldOil(Dark):
    name='Cracked old oil paint'; src=['vermeer_dark','vermeer_net']; how='extracted'; dark=True; P=dict(ground='#1E190F',ink='#EFE0C4',accent='#D9A441',second='#3F6E93',muted='#C9B48F',light='#3A3122',on='#1E190F'); NET=1.15
    fonts=dict(head=('PlayB',0,.98),num=('PlayB',0,1),label=('GaraB',0,1.05),body=('GaraM',0,1.12),hand=('GaraI',0,1.14),code=('IBM Plex Mono',0,.9),slant=('GaraI',0,1.14))
    def ground(s,a):
        t=cover(tile('vermeer_dark',1.25),a.H,a.W); a.im[:]=np.clip(recolor(t,s.c('ground'),.6,1.05),0,1); yy,xx=np.mgrid[:a.H,:a.W]; a.im*=(1.22-.45*((xx/a.W-.4)**2+(yy/a.H-.35)**2))[...,None]
    def net(s,a,z=None): return lum(cover(tile('vermeer_net',z or s.NET),a.H,a.W,a.k*83,a.k*47))[...,0]
    def fill(s,a,m,t,role,**k):
        c=s.c(role); n=s.net(a); v=(1+.05*noise(a.H,a.W,40*Z,a.k)+.02*noise(a.H,a.W,3*Z,a.k+1)); e=ndi.gaussian_filter(m,1.2); a.comp(e*np.clip(.25+.8*t,0,1),np.clip(c*v[...,None],0,1)); a.comp(m*n*.62*np.clip(.3+t,0,1),c*.28); a.comp(m*np.roll(n,3,0)*.14,np.array([1,.96,.85]))
    def line(s,a,P,w,role,short=False,**k):
        q=a.dist(wob(P,.6,60,a.k),w*1.6)
        if q is None: return
        sl,d,u,sd=q; b=w*.5*(.75+.3*np.sin(np.pi*u)); al=np.clip((b-d)*Z*.7+.5,0,1); n=s.net(a)[sl]; c=s.c(role)*(1+.12*np.clip(-sd/b,-1,1))[...,None]; a.im[sl]=a.im[sl]*(1-al[...,None])+np.clip(c,0,1)*al[...,None]*(1-.55*n[...,None])
    def letter(s,a,m,role): n=s.net(a,.9); a.comp(m*(1-.62*n),s.c(role))
    def figure(s,a,F,sl,**k):
        t=np.clip(F['tone']/1.05,0,1); m=F['mask'][...,None]; c=np.clip((.08+.98*t[...,None]**1.15)*hx('#E5CBA6')*(1+.06*(t[...,None]-.5)),0,1); n=s.net(a)[sl][...,None]; a.im[sl]=a.im[sl]*(1-m)+c*(1-.45*n)*m
class Seam2(Seam):
    src=['seam']; how='extracted'; P=dict(Seam.P,box='#8C7A6E',ground='#1D1517',light='#3A2B2E',muted='#D3C3A8',second='#8C3A26')
    def ground(s,a):
        Seam.ground(s,a); n=lum(cover(tile('vermeer_net',1.6),a.H,a.W))[...,0]; a.im*=(1-.20*n)[...,None]
    def line(s,a,P,w,role,short=False,**k):
        if role not in('ink','accent'): return Style.line(s,a,P,w,role)
        w=w*1.45; P=wob(P,3.0 if not short else .8,60,a.k); q=stroke(a,'seam',P,w,which=0,seed=a.k,stretch=3.4)
        if q is None: return
        sl,al,rel,u=q; Ln=float(np.hypot(*np.diff(P,axis=0).T).sum()); r=np.random.default_rng(a.k); nn=ndi.gaussian_filter1d(r.standard_normal(600),max(2,600*14/max(Ln,60))); nn/=nn.std()+1e-6; D=a.dist(P,w*1.15+2)[1]; b=w*.5*np.clip(.92+.26*nn[np.clip((u*599).astype(int),0,599)],.55,1.6); al=np.clip((b-D)*Z*.8+.5,0,1); h=np.sqrt(np.clip(1-(D/b)**2,0,1)); gy,gx=np.gradient(ndi.gaussian_filter(h*b*Z*.5,1.2)); g=np.clip(.50-.40*gx-.62*gy+ndi.gaussian_filter(rel,(1,5))*1.1,0,1)[...,None]; c=np.where(g<.5,hx('#7A5216')+(hx('#CC9A34')-hx('#7A5216'))*g*2,hx('#CC9A34')+(hx('#FFEFB4')-hx('#CC9A34'))*(g-.5)*2); sh=ndi.gaussian_filter(np.roll(al,int(1.6*Z),0),2.5)*.5; a.im[sl]*=1-sh[...,None]; a.im[sl]=a.im[sl]*(1-al[...,None])+c*al[...,None]
class Leaf(Fresco2):
    name='Japanese gold leaf'; src=['rinpa_leaf']; P=dict(ground='#F6F1E4',ink='#1E2B52',accent='#C99B38',second='#2F6B4A',muted='#46507A',light='#FBF8EF',on='#1E2B52'); fonts=Print.fonts
    def ground(s,a): t=cover(tile('blockprint'),a.H,a.W); a.im[:]=recolor(t,s.c('ground'),0,.8)
    def line(s,a,P,w,role,short=False,**k):
        if role=='accent': m=a.m(f'<path d="{dpath(P,False)}" fill="none" stroke="#000" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'); return s.fill(a,m,a.tone(1),role)
        Print.line(s,a,P,w*1.1,role,short)
    def head(s,a,e,an,h,w,role): Style.head(s,a,e,an,h,w,role)
    def fill(s,a,m,t,role,**k):
        if role=='accent': return Fresco2.fill(s,a,m,t,role)
        a.comp(m*np.clip(.3+.7*t,0,1) if role!='light' else m,s.c(role))
    def letter(s,a,m,role): a.comp(m,s.leaf(a) if role=='accent' else s.c(role))
class Klimt(Leaf):
    name='Klimt gold flakes'; src=['klimt_flake']; P=dict(ground='#3A2408',ink='#F6DFA0',accent='#F0B03C',second='#8A5A16',muted='#D9B871',light='#4A3010',on='#2A1A06'); dark=True; fonts=dict(Dark.fonts,head=('CormSC',0,1.05),num=('CormSC',0,1.05),label=('JostM',0,1))
    def flakes(s,a): return cover(tile('klimt_flake'),a.H,a.W),cover(thr('klimt_flake'),a.H,a.W)
    def ground(s,a): T,r=s.flakes(a); a.im[:]=s.c('ground')*(.9+.2*lum(T)); s.dust(a,np.full((a.H,a.W),.12,np.float32))
    def dust(s,a,t): T,r=s.flakes(a); a.comp(smooth(-.02,.03,t-(1-r)),np.clip(T*1.12,0,1))
    def fill(s,a,m,t,role,**k):
        if role=='light': return a.comp(m*.7,s.c('light'))
        if role=='accent': s.dust(a,m*np.asarray(t))
        else: a.comp(m*np.clip(.3+.7*t,0,1),s.c(role))
    def line(s,a,P,w,role,short=False,**k): Style.line(s,a,P,w*.8,role)
    def letter(s,a,m,role): T,_=s.flakes(a); a.comp(m,np.clip(T*1.25+.06,0,1) if role=='accent' else s.c(role))
    def glow(s,a,d): s.dust(a,np.exp(-(d/105)**2)*1.1)
class Print2(Print):
    src=['print_red','blockprint','redfuji palette']; P=dict(Print.P,onacc='#F2A78F',ink='#1F3A66',accent='#A43524',second='#6D93AE',ground='#EFE8D2')
    def fill(s,a,m,t,role,foam=False,edge=True,fade=False,**k):
        if role=='light': a.comp(m*.85,s.c('light'))
        else:
            T=cover(tile('print_red'),a.H,a.W,a.k*77,a.k*41); M=np.roll(np.roll(m,int(1.6*Z),1),int(1.0*Z),0); ys,xs=np.where(m>.5); w_,h_=np.ptp(xs)+1,np.ptp(ys)+1; yy,xx=np.mgrid[:a.H,:a.W]; v=(xx-xs.min())/w_ if w_>h_*1.6 else (yy-ys.min())/h_; bk=1-.42*(1-smooth(0,.55,v)); bk=bk if min(w_,h_)>24*Z else 1+0*bk
            a.comp(M*(np.clip(t,0,1) if fade else 1),np.clip(recolor(T,s.c(role),0,1.9)*bk[...,None]*1.06,0,1))
        if edge: Print.fill(s,a,m,t*0,'none',edge=True) if 0 else s.key(a,m)
    def key(s,a,m):
        cs,_=cv2.findContours((m>.5).astype(np.uint8),cv2.RETR_LIST,cv2.CHAIN_APPROX_NONE); L=np.zeros((a.H,a.W),np.uint8)
        for c in cs:
            if len(c)>20: c=np.c_[ndi.gaussian_filter1d(c[:,0,:].astype(float),2.2,axis=0,mode='wrap')]; cv2.polylines(L,[np.round(c*8).astype(np.int32)],True,255,int(2.2*Z),cv2.LINE_AA,3)
        a.comp(L/255.,hx('#16243C'))
class Porcelain(Style):
    name='Blue and white porcelain'; src=['porcelain palette']; how='measured'; P=dict(ground='#E9EFEE',ink='#2A3F78',accent='#2A3F78',second='#7F97BE',muted='#4B5E8C',light='#F6F9F8',on='#F6F9F8')
    fonts=dict(head=('ShipM',0,.95),num=('ShipM',0,.95),label=('ShipM',0,.94),body=('ShipM',0,.92),hand=('ShipM',0,.95),code=('IBM Plex Mono',0,.92),slant=('ShipM',0,.92))
    def ground(s,a): yy,xx=np.mgrid[:a.H,:a.W]; a.im[:]=s.c('ground')*(1.035-.07*((xx/a.W-.35)**2+(yy/a.H-.25)**2))[...,None]; a.im=np.clip(a.im+.006*noise(a.H,a.W,60*Z,2)[...,None],0,1)
    def wash(s,a,m,t):  # colour sits thicker at the edge, thin in the middle
        d=ndi.distance_transform_edt(m>.5)/Z; yy,xx=np.mgrid[:a.H,:a.W]; br=cv2.resize(ndi.gaussian_filter(np.random.default_rng(a.k).standard_normal((a.H//4,a.W//4)),(1.1,22)).astype(np.float32),(a.W,a.H)); br/=br.std()+1e-6; ys,xs=np.where(m>.5); u=(xx-xs.min())/max(1,xs.max()-xs.min()); r=.50+.36*np.exp(-d/2.6)+.045*br+.13*(1-u)+.05*noise(a.H,a.W,60*Z,a.k); return np.clip(r*(.35+.75*t),0,1)
    def fill(s,a,m,t,role,edge=True,**k):
        if role=='light': a.comp(m*.7,s.c('light'))
        else: c0,c1=hx('#8FA6CC'),hx('#1C2A5E'); r=s.wash(a,m,t); a.comp(m*np.clip(r*1.5,0,1),c0+(c1-c0)*np.clip(r*1.05,0,1)[...,None])
        if edge:
            cs,_=cv2.findContours((m>.5).astype(np.uint8),cv2.RETR_LIST,cv2.CHAIN_APPROX_NONE)
            for c in cs:
                if len(c)>40: q=c[:,0,:]/Z; s.line(a,np.r_[q,q[:6]],3.0,'ink',short=True)
    def line(s,a,P,w,role,short=False,**k):
        q=a.dist(wob(P,.7,60,a.k),w*1.4+2)
        if q is None: return
        sl,d,u,sd=q; Ln=float(np.hypot(*np.diff(P,axis=0).T).sum()); b=w*.5*(1+.20*np.sin(u*Ln/26+a.k)+.10*np.sin(u*Ln/11)); al=np.clip((b-d)*Z+.5,0,1); den=np.clip(.62+.30*(d/b)**2+.16*np.sin(u*13+a.k),0,1)[...,None]; c=hx('#6C86B8')+(hx('#1C2A5E')-hx('#6C86B8'))*den; hal=smooth(b+3.2,b,d)*.16; a.im[sl]=a.im[sl]*(1-hal[...,None])+hx('#9DB2D6')*hal[...,None]; a.im[sl]=a.im[sl]*(1-al[...,None])+c*al[...,None]
    def letter(s,a,m,role): r=np.clip(.80+.12*noise(a.H,a.W,14*Z,a.k),0,1); a.comp(m,hx('#5E79B0')+(hx('#1C2A5E')-hx('#5E79B0'))*r[...,None])
class Leonardo(Fresco2):
    name='Leonardo notebook'; solid=False; src=['leonardo_paper','leonardo palette']; how='extracted'; P=dict(ground='#D6BB84',ink='#4A2A12',accent='#8A2F14',second='#7A5427',muted='#5E3B1B',light='#E6CF9E',on='#F3E3BC')
    fonts=dict(head=('IM FELL English',0,1.08),num=('GaraI',0,1.12),label=('GaraI',0,1.18),body=('GaraI',0,1.18),hand=('Homemade Apple',0,.74),code=('GaraI',0,1.15),slant=('GaraI',0,1.15))
    def ground(s,a): t=cover(tile('leonardo_paper'),a.H,a.W); yy,xx=np.mgrid[:a.H,:a.W]; e=np.minimum.reduce([xx,a.W-xx,yy,a.H-yy])/(60*Z); a.im[:]=recolor(t,s.c('ground'),.7,1.1)*(1-.13*np.exp(-e*1.6)+.018*noise(a.H,a.W,110*Z,3))[...,None]
    def fill(s,a,m,t,role,edge=True,**k):
        if role=='light': return a.comp(m*.55,s.c('light'))
        a.comp(hatch(a,m,np.clip(np.asarray(t)*.62,0,.5),5.0,-38,a.k,False)*.9,s.c(role))
        if edge:
            cs,_=cv2.findContours((m>.5).astype(np.uint8),cv2.RETR_LIST,cv2.CHAIN_APPROX_NONE)
            for c in cs:
                if len(c)>40: q=c[:,0,:]/Z; s.line(a,np.r_[q,q[:6]],2.8,role)
    def line(s,a,P,w,role,short=False,**k): Fresco.line(s,a,P,w*.62,role,short); Fresco.line(s,a,np.asarray(P)+.8,max(w*.26,1.2),role,short)
    def head(s,a,e,an,h,w,role): Style.head(s,a,e,an,h,w,role)
    def letter(s,a,m,role): a.comp(m*(.86+.08*np.clip(noise(a.H,a.W,5*Z,a.k),-1,1)),s.c(role))
class Greek(Style):
    name='Greek vase, black figure'; src=['greek_clay']; how='extracted'; P=dict(ground='#CD5E2F',ink='#1B1210',accent='#F1DBC8',second='#7A2413',muted='#2E1712',light='#DE7A4A',on='#F0DAC6')
    fonts=dict(head=('CinzelB',0,.88),num=('CinzelB',0,.9),label=('CinzelB',0,.84),body=('GaraM',0,1.1),hand=('GaraI',0,1.1),code=('IBM Plex Mono',0,.9),slant=('GaraI',0,1.1))
    def ground(s,a): t=cover(tile('greek_clay'),a.H,a.W); a.im[:]=recolor(t,s.c('ground'),.8,1.6)
    def fill(s,a,m,t,role,**k): a.comp(m if role in('ink','light') else m*.95,np.clip(s.c(role)*(1+.05*noise(a.H,a.W,30*Z,a.k))[...,None],0,1))
    def figure(s,a,F,sl,**k):
        m=F['mask']; n=F['n']; h,w=m.shape; b=(hx('#1B1210')*(1+.10*noise(h,w,20*Z,4))[...,None]); a.im[sl]=a.im[sl]*(1-m[...,None])+b*m[...,None]; from skimage.morphology import skeletonize,remove_small_objects
        gd=sum(np.hypot(*np.gradient(ndi.gaussian_filter(n[...,i]*m,2.2*Z))) for i in range(3)); inn=cv2.erode(m,np.ones((15,15)))>.5; sk=skeletonize(remove_small_objects((gd>np.percentile(gd[inn],88))&inn,900)); sk=remove_small_objects(sk,60,connectivity=2); L=ndi.gaussian_filter(cv2.dilate(sk.astype(np.float32),cv2.getStructuringElement(2,(4,4))),.8); a.im[sl]=a.im[sl]*(1-L[...,None]*.9)+hx('#D9784A')*L[...,None]*.9
STY.update(acrylic=Acrylic,klimt=Klimt,chalk=Chalk,aqua=Aqua,mosaic=Mosaic2,fresco=Fresco2,oil=OldOil,seam=Seam2,leaf=Leaf,print=Print2,porcelain=Porcelain,leonardo=Leonardo,greek=Greek)

Fresco2.glow=lambda s,a,d: a.comp(smooth(-.03,.03,np.exp(-(d/105)**2)*1.25-cover(thr('klimt_flake'),a.H,a.W)),s.leaf(a))
def _sg(s,a,d):
    T=cover(tile('signac_water'),a.H,a.W); L=lum(T)[...,0]; e=np.exp(-(d/100)**2)*1.5; w=smooth(.35,.65,e+(L-L.mean())*1.6); a.comp(w,recolor(T,hx('#F2B25A')*.75+.25*T.reshape(-1,3).mean(0),1.2,1.1))
Signac.glow=_sg

_sf=Signac.fill
def _sfill(s,a,m,t,role,fade=False,**k):
    if s.RAMP and role=='accent':  # every dab gets one of a few neighbouring hues, picked by its own colour
        T=cover(tile(s.T),a.H,a.W,a.k*131,a.k*71); lab=cv2.cvtColor(T,cv2.COLOR_RGB2LAB)[...,1]; q=ndi.gaussian_filter(lab,.8); q=np.interp(q,np.quantile(q,np.linspace(0,1,40)),np.linspace(0,1,40))*(len(s.RAMP)-1.001); f=smooth(.25,.75,q%1)[...,None]; C=np.array([hx(c) for c in s.RAMP]); q=q.astype(int); L=lum(T); o=np.clip((C[q]*(1-f)+C[q+1]*f)*(1+1.5*(L-L.mean())),0,1); e=ndi.gaussian_filter(m,3.5)+(ndi.gaussian_filter(L[...,0],1.5)-L.mean())*.8; return a.comp(smooth(.44,.56,e),o)
    if fade:  # the fade happens dab by dab
        T=cover(tile(s.T),a.H,a.W,a.k*131,a.k*71); r=ndi.gaussian_filter(lum(T)[...,0],1.5); r=(r-r.mean())/r.std()*.16+.5; m=m*smooth(-.05,.05,t*1.25-.05-r); o=recolor(T,s.c(role)*.62+.38*T.reshape(-1,3).mean(0),1.15,1.15); return a.comp(m,o)
    keep=a.im.copy(); _sf(s,a,m,t,role,**k)
    if role!='light' and float(np.asarray(t).max())<.45: a.im=a.im*.45+keep*.55
Signac.fill=_sfill

def _pg(s,a): t=cover(tile('blockprint'),a.H,a.W); a.im[:]=recolor(t,s.c('ground'),.4,.8)
Print2.ground=_pg
_mf=Mono.figure
def _mfig(s,a,F,sl,**k):
    if F['mask'].shape[0]<420*Z: 
        m=F['mask']; L=np.clip(1.0-1.35*np.clip(F['tone'],0,1),0,1); q=smooth(.42,.5,ndi.gaussian_filter(L,1.6*Z))*smooth(.4,.7,m); a.im[sl]=a.im[sl]*(1-q[...,None])+s.c('ink')*q[...,None]; return
    _mf(s,a,F,sl,**k)
Mono.figure=_mfig

Signac.RAMP=None
