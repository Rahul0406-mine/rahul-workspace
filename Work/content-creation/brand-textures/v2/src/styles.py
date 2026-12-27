from art import *
def lum(c): return (c*np.array([.3,.59,.11],np.float32)).sum(-1,keepdims=True)
def recolor(t,col,keep=.0,gain=1.0):
    """move a real tile to another colour but keep its own light and colour differences"""
    mu=t.reshape(-1,3).mean(0); d=(t-mu); g=lum(d); return np.clip(col+(d*keep+g*(1-keep))*gain,0,1)
class Conte(Style):
    name='Conte crayon'; src=['conte']; how='extracted'; P=dict(ground='#CDBE98',ink='#1E1B19',accent='#8E2F1C',second='#6B6250',muted='#4A4336',light='#E4D9BA',on='#F1E8CF')
    fonts=dict(head=('OldStandard',0,1),num=('OldStandard',0,1),label=('GaraB',0,1.05),body=('GaraM',0,1.08),hand=('Reenie Beanie',0,1.25),code=('IBM Plex Mono',0,.9),slant=('GaraI',0,1.1))
    G='conte'
    def ground(s,a):
        t=cover(tile('blockprint'),a.H,a.W); a.im[:]=recolor(t,s.c('ground'),0,1.0); rib=cover(thr(s.G),a.H,a.W); a.im*=(1-.035*(rib[...,None]<.12))
    def fill(s,a,m,t,role,**k):
        if role=='light': return a.comp(m*.75,s.c('light'))
        e=ndi.gaussian_filter(m,3.0); g=grain(s.G,a.H,a.W,np.clip(t*1.02-.55*(1-smooth(.35,.75,e)),0,1.1),.12,a.k*97,a.k*53); a.comp(g*smooth(.2,.6,e)*.96,s.c(role))
    def line(s,a,P,w,role,short=False,press=1.0,**k):
        w=max(w,4)*1.05; q=a.dist(wob(P,.7,60,a.k),w*2)
        if q is None: return
        sl,d,u,sd=q; h_,w_=d.shape; pr=1.0+.16*np.sin(u*9+a.k); dk=np.clip(1.32*pr*press-(d/w*1.15)**2*1.25,0,1.15); g=smooth(-.13,.13,dk-cover(thr(s.G),h_,w_,sl[1].start+a.k*31,sl[0].start)); im=a.im[sl]; a.im[sl]=im*(1-g[...,None]*.95)+s.c(role)*g[...,None]*.95
    def letter(s,a,m,role):
        e=m; g=grain(s.G,a.H,a.W,np.clip(1.02-.0*e,0,1)*np.ones_like(m)*.93,.14,a.k*13,a.k*29); a.comp(m*(.18+.82*g),s.c(role))
    def figure(s,a,F,sl,**k):
        t=np.clip(F['tone']/1.05,0,1); D=np.clip(1.08-1.12*t**.85,0,1.05)**1.1; m=ndi.gaussian_filter(F['mask'],2); h,w=m.shape; g=grain(s.G,h,w,np.where(m>.5,D,0),.12,5,9)*smooth(.3,.7,m); a.im[sl]=a.im[sl]*(1-g[...,None]*.96)+s.c('ink')*g[...,None]*.96
class Redon(Conte):
    name='Redon crayon shading'; src=['redon_sky','redon_pale']; G='redon_sky'; P=dict(ground='#EDEBDD',ink='#171613',accent='#A3341F',second='#5F5C52',muted='#4B483F',light='#F8F6EB',on='#F6F3E6')
    fonts=dict(head=('ShipM',0,.95),num=('ShipM',0,.95),label=('GaraB',0,1.05),body=('GaraM',0,1.08),hand=('GaraI',0,1.1),code=('IBM Plex Mono',0,.9),slant=('GaraI',0,1.1))
    def ground(s,a): a.im[:]=cover(tile('redon_pale'),a.H,a.W)*.6+.4*s.c('ground')
    def fill(s,a,m,t,role,flat=False,**k):
        if role=='light': return a.comp(m*.8,s.c('light'))
        g=grain(s.G,a.H,a.W,np.clip(t,0,1.1),.12,a.k*97,a.k*53); a.comp(m*g*.97,s.c(role))
    def line(s,a,P,w,role,short=False,**k): Conte.line(s,a,P,w*.95,role,short,press=1.12)
    def letter(s,a,m,role): a.comp(m*(.30+.70*grain('redon_sky',a.H,a.W,np.full_like(m,.95),.1,a.k*11)),s.c(role))
class Dark(Redon):
    name='Redon black crayon'; src=['redon_dark','redon_sky']; dark=True; P=dict(ground='#15130F',ink='#EFE8D3',accent='#E2B044',second='#8F8874',muted='#C2BAA2',light='#2A2720',on='#15130F')
    fonts=dict(head=('LGothic',0,1.32),num=('LGothic',0,1.32),label=('JostM',0,1),body=('JostM',0,1),hand=('GaraI',0,1.15),code=('IBM Plex Mono',0,.92),slant=('GaraI',0,1.15))
    def ground(s,a): t=cover(tile('redon_dark'),a.H,a.W); a.im[:]=np.clip((t-.09)*.9+s.c('ground')-.0,0,1)
    def line(s,a,P,w,role,short=False,**k): Conte.line(s,a,P,w*.9,role,short,press=1.1)
    def letter(s,a,m,role): a.comp(m*(.55+.45*grain('redon_sky',a.H,a.W,np.full_like(m,.95),.1,a.k*11)),s.c(role))
    def fill(s,a,m,t,role,**k):
        if role=='light': return a.comp(m*.85,s.c('light'))
        g=grain('redon_sky',a.H,a.W,np.clip(t,0,1.1),.12,a.k*97,a.k*53); a.comp(m*g*.97,s.c(role))
    def figure(s,a,F,sl,**k):
        t=np.clip(F['tone']/1.05,0,1); m=F['mask']; h,w=m.shape; ph=(F['pos'][...,1]+.55*F['pos'][...,2]-.25*F['pos'][...,0])*F['f']/(3.6*Z); rim=np.clip(1-F['n'][...,2],0,1)**3*.35
        T=np.where(m>.5,np.clip(t**1.35*1.02+rim-.05,0,1),0); H=hatch(None,smooth(.4,.9,m),T,3.6,0,phase=ph,cross=False,lo=.09); g=np.maximum(H,.0); a.im[sl]=a.im[sl]*(1-m[...,None]*.92)+s.c('ground')*m[...,None]*.6*.92+0; a.im[sl]=a.im[sl]*(1-g[...,None])+s.c('ink')*g[...,None]
class Engrave(Style):
    name='Banknote engraving'; src=['banknote']; how='measured'; GAP=5.6; P=dict(ground='#EFE9D2',ink='#1D2A24',accent='#1F6B4A',second='#6F7A6B',muted='#46524A',light='#F8F4E4',on='#F6F1DF')
    fonts=dict(head=('OldStandard',0,1),num=('OldStandard',0,1),label=('OldStandard',0,1),body=('Old Standard TT',0,1.05),hand=('OldStandardI',0,1.1),code=('IBM Plex Mono',0,.9),slant=('OldStandardI',0,1.08))
    def ground(s,a): t=cover(tile('blockprint'),a.H,a.W); a.im[:]=recolor(t,s.c('ground'),0,.8)
    ANG=[-24,28,8,-52,60]
    def fill(s,a,m,t,role,ang=None,edge=True,cross=True,**k):
        if role=='light': a.comp(m,s.c('light')); 
        else: a.comp(hatch(a,m,np.clip(t,0,1),s.GAP,s.ANG[a.k%5] if ang is None else ang,a.k,cross),s.c(role))
        if edge: e=np.clip(cv2.dilate(m,np.ones((3,3)))-cv2.erode(m,np.ones((3,3))),0,1); a.comp(e*.95,s.c('ink' if role=='light' else role))
    def line(s,a,P,w,role,short=False,**k):
        q=a.dist(wob(P,.25,80,a.k),w*2.4+4)
        if q is None: return
        sl,d,u,sd=q; body=.42*w*(.55+.75*np.sin(np.pi*np.clip(u,.0,1))**.7); al=np.clip((body-np.abs(sd))*Z+.5,0,1)
        if not short: 
            for o in(-1,1): al=np.maximum(al,np.clip((.55-np.abs(sd-o*(w*.62+2.6)))*Z+.5,0,1)*smooth(0,.03,u)*smooth(1,.97,u)*(d<w*.62+3.6))
        a.im[sl]=a.im[sl]*(1-al[...,None])+s.c(role)*al[...,None]
    def head(s,a,e,an,h,w,role):
        d=np.array([math.cos(an),math.sin(an)]); n=np.array([-d[1],d[0]]); b=e-d*h; P=np.array([e+d*3,b+n*h*.42,b+d*h*.22,b-n*h*.42,e+d*3]); m=a.pm(P); a.comp(m,s.c('ground')); a.fill(P,.8,role,ang=math.degrees(an)+90)
    def letter(s,a,m,role):
        """capitals cut like a banknote: solid outline, lined inside, lighter at the top"""
        H=a.H; ys=np.where(m.max(1)>.5)[0]; y0,y1=ys[0],ys[-1]; t=np.linspace(.42,1.05,y1-y0+1); T=np.zeros((H,1),np.float32); T[y0:y1+1,0]=t; e=cv2.erode(m,cv2.getStructuringElement(2,(7,7))); a.comp(np.maximum(m-e,0),s.c(role)); a.comp(hatch(a,e,np.broadcast_to(np.clip(T,0,.93),m.shape),3.1,0,1,False),s.c(role))
    def figure(s,a,F,sl,**k):
        t=np.clip(F['tone']/1.02,0,1); m=F['mask']; f=F['f']; X,Y,Zz=[F['pos'][...,i]*f for i in range(3)]; g=4.4*Z
        ph=(Y+.62*Zz-.28*X)/g; ph2=(X*.86+.5*Zz+.45*Y)/g; D=np.where(m>.5,np.clip(1.02-1.08*t**.8,0,1),0); D=ndi.gaussian_filter(D,.8); M=smooth(.4,.9,m)
        A=hatch(None,M,np.clip(D*.95+.0,0,.86),4.4,0,phase=ph,cross=False,lo=.05); B=hatch(None,M,np.clip((D-.52)*1.7,0,.74),4.4,0,phase=ph2,cross=False,lo=.04); g=np.maximum(A,B); e=np.clip(cv2.dilate(m,np.ones((3,3)))-cv2.erode(m,np.ones((3,3))),0,1); g=np.maximum(g,e*.9)
        a.im[sl]=a.im[sl]*(1-g[...,None])+s.c('ink')*g[...,None]
class Stipple(Engrave):
    body=False
    name='Newspaper stipple'; src=[]; how='drawn'; P=dict(ground='#FAF9F4',ink='#121212',accent='#121212',second='#5A5A58',muted='#3A3A3A',light='#FFFFFF',on='#FFFFFF')
    def ground(s,a): a.im[:]=s.c('ground')
    def fill(s,a,m,t,role,edge=True,**k):
        if role=='light': a.comp(m,s.c('light'))
        else: a.comp(stipple(a.H,a.W,m,np.clip(t,0,1)*.9,5.2,seed=a.k),s.c(role))
        if edge: e=np.clip(cv2.dilate(m,np.ones((3,3)))-cv2.erode(m,np.ones((3,3))),0,1); a.comp(e,s.c('ink'))
    def line(s,a,P,w,role,short=False,**k): Style.line(s,a,P,w*.62,role)
    def letter(s,a,m,role): a.comp(m,s.c(role))
    def figure(s,a,F,sl,g=4.6,**k):
        t=np.clip(F['tone']/1.02,0,1); m=F['mask']; f=F['f']; X,Y,Zz=[F['pos'][...,i]*f for i in range(3)]; q=g*Z; ph=((Y+.45*Zz-.2*X)/q,(X*.97+.35*Zz+.2*Y)/q); D=np.where(m>.5,np.clip(1.0-1.06*t**.78,0,1),0); a.im[sl]=a.im[sl]*(1-m[...,None])+s.c('light')*m[...,None] if s.body else a.im[sl]; d=stipple(*m.shape,smooth(.4,.9,m),ndi.gaussian_filter(D,.8),g,ph); a.im[sl]=a.im[sl]*(1-d[...,None])+s.c('ink')*d[...,None]
class Signac(Style):
    name='Signac dabs'; src=['signac_water','signac']; how='extracted'; T='signac_water'; P=dict(ground='#FBF3E1',ink='#3B3F86',accent='#E2784B',second='#7FB3C8',muted='#5C5E92',light='#FFFDF6',on='#FFFDF6')
    fonts=dict(head=('JostB',0,1),num=('JostB',0,1),label=('JostB',0,1),body=('JostM',0,1),hand=('Kalam',0,.95),code=('IBM Plex Mono',0,.92),slant=('JostM',0,1))
    def ground(s,a): t=cover(tile('blockprint'),a.H,a.W); a.im[:]=recolor(t,s.c('ground'),0,.7)
    def fill(s,a,m,t,role,**k):
        if role=='light': return a.comp(m*.9,s.c('light'))
        T=cover(tile(s.T),a.H,a.W,a.k*131,a.k*71); col=s.c(role); o=recolor(T,col*.62+.38*T.reshape(-1,3).mean(0),1.15,1.15); 
        # the edge follows whole dabs: move the cut line by the tile's own light
        L=lum(T)[...,0]; e=ndi.gaussian_filter(m,3.5)+(ndi.gaussian_filter(L,1.5)-L.mean())*.8; a.comp(smooth(.44,.56,e)*smooth(0,.05,t),o*np.clip(1.12-.24*t[...,None],0,1.2))
    def letter(s,a,m,role): s.fill(a,m,np.full_like(m,.9),role)
    def line(s,a,P,w,role,short=False,**k):
        Q=resample(P,w*2.3); r=a.rng; T=tile(s.T); base=s.c(role)
        for i in range(len(Q)-1):
            c=(Q[i]+Q[i+1])/2; an=math.degrees(math.atan2(*(Q[i+1]-Q[i])[::-1])); hh=max(w,5); col=np.clip(base+r.normal(0,.07,3)+r.choice([0,0,.10,-.05]),0,1); m_=cv2.boxPoints(((c[0]*Z*8,c[1]*Z*8),(w*1.9*Z*8,hh*Z*8),an+r.normal(0,6))); x0,y0=(m_.min(0)/8-3).astype(int); x1,y1=(m_.max(0)/8+4).astype(int); x0,y0=max(x0,0),max(y0,0); al=np.zeros((max(y1-y0,1),max(x1-x0,1)),np.uint8); cv2.fillPoly(al,[np.round(m_-[x0*8,y0*8]).astype(np.int32)],255,cv2.LINE_AA,3); sub=a.im[y0:y1,x0:x1]; al=al[:sub.shape[0],:sub.shape[1],None]/255.; a.im[y0:y1,x0:x1]=sub*(1-al)+col*al
class Derain(Style):
    name='Fauve brush dabs'; src=['derain']; how='extracted'; P=dict(ground='#EFEDE0',ink='#23347A',accent='#E9B51C',second='#EE8C80',muted='#3D4A86',light='#FBFAF2',on='#1D2A63')
    fonts=dict(head=('BricoHead',0,1),num=('BricoHead',0,1),label=('BricoHead',0,.96),body=('BricoText',0,.98),hand=('Caveat Brush',0,1.1),code=('IBM Plex Mono',0,.92),slant=('BricoText',0,1))
    def ground(s,a): t=cover(tile('canvas'),a.H,a.W); a.im[:]=recolor(t,s.c('ground'),0,.35)
    def pick(s,role):
        S=sprites('derain'); c=[(q[...,:3]*q[...,3:]).sum((0,1))/q[...,3:].sum() for q in S]; b=s.c(role); d=[np.abs(x/x.max()-b/b.max()).sum() for x in c]; o=np.argsort(d)[:7]; return [S[i] for i in o if S[i].shape[1]>14]
    def fill(s,a,m,t,role,sc=1.35,dens=.62,**k):
        if role=='light': return a.comp(m*.9,s.c('light'))
        S=s.pick(role); r=a.rng; ys,xs=np.where(m>.5); x0,x1,y0,y1=xs.min()/Z,xs.max()/Z,ys.min()/Z,ys.max()/Z; keep=a.im.copy(); sx,sy=22*sc,11.5*sc; j=0; y=y0+sy*.4
        a.comp(m*.30,s.c(role)*.55+.45*s.c('ground'))
        while y<y1+sy*.3:
            x=x0+(j%2)*sx*.5+sx*.3
            while x<x1+sx*.3:
                X,Y=x+r.normal(0,2.2*sc),y+r.normal(0,1.3*sc); yi,xi=int(np.clip(Y*Z,0,a.H-1)),int(np.clip(X*Z,0,a.W-1))
                if m[yi,xi]>.5 and r.random()<.35+t[yi,xi]*.75: a.sprite(S[r.integers(len(S))],X,Y,sc*r.uniform(.9,1.12),r.normal(0,8),flip=r.random()<.5,tint=np.clip(s.c(role)*r.uniform(.93,1.07)+r.normal(0,.02,3),0,1))
                x+=sx
            y+=sy; j+=1
        e=smooth(.05,.35,cv2.GaussianBlur(m,(0,0),3))[...,None]; a.im=keep*(1-e)+a.im*e
    def line(s,a,P,w,role,short=False,**k):
        S=[q for q in s.pick(role) if q.shape[1]>q.shape[0]*1.5] or s.pick(role); sc=max(w/8.5,.55); r=a.rng; Q=resample(P,21*sc)
        for i in range(len(Q)-1):
            c=(Q[i]+Q[i+1])/2; an=math.degrees(math.atan2(*(Q[i+1]-Q[i])[::-1])); a.sprite(S[r.integers(len(S))],c[0],c[1],sc*1.12,an+r.normal(0,5),tint=np.clip(s.c(role)*r.uniform(.9,1.1),0,1))
class Print(Style):
    name='Woodblock print'; src=['hokusai_pal','blockprint','foam']; how='extracted'; P=dict(ground='#F4EBD3',ink='#213D5B',accent='#B8432F',second='#8FB0BD',muted='#3C5670',light='#FBF6E6',on='#F8F1DD')
    fonts=dict(head=('ShipM',0,.94),num=('ShipM',0,.94),label=('ShipM',0,.94),body=('ShipM',0,.92),hand=('ShipM',0,.95),code=('IBM Plex Mono',0,.92),slant=('ShipM',0,.92))
    def ground(s,a): t=cover(tile('blockprint'),a.H,a.W); a.im[:]=recolor(t,s.c('ground'),.6,1.3)
    def fill(s,a,m,t,role,foam=False,edge=True,fade=False,**k):
        if role=='light': a.comp(m*.85,s.c('light'))
        else:
            n=lum(cover(tile('blockprint'),a.H,a.W,a.k*77,a.k*41))[...,0]; n=(n-n.mean())/n.std(); M=np.roll(np.roll(m,int(1.6*Z),1),int(1.0*Z),0); wood=noise(a.H//2+1,8,3,a.k); wd=cv2.resize(np.repeat(ndi.gaussian_filter1d(np.random.default_rng(a.k).standard_normal((a.H,1)),2.2,axis=0),a.W,1).astype(np.float32),(a.W,a.H)); wd+=.35*noise(a.H,a.W,40*Z,a.k); A=np.clip(.55+.55*t+.035*wd+.03*n,0,1); a.comp(M*(A if not fade else np.clip(t*A*1.1,0,1)),s.c(role))
            if foam:
                S=sprites('foam'); r=a.rng; ys,xs=np.where(cv2.erode(m,np.ones((17,17)))>.5)
                for _ in range(int(len(ys)/(Z*Z)/foam)): i=r.integers(len(ys)); a.sprite(S[r.integers(len(S))],xs[i]/Z,ys[i]/Z,r.uniform(.5,1.05),r.uniform(0,360),tint=s.c('light'))
        if edge:
            cs,_=cv2.findContours((m>.5).astype(np.uint8),cv2.RETR_LIST,cv2.CHAIN_APPROX_NONE); L=np.zeros((a.H,a.W),np.uint8)
            for c in cs:
                if len(c)>20: c=np.c_[ndi.gaussian_filter1d(c[:,0,:].astype(float),2.2,axis=0,mode='wrap')]; cv2.polylines(L,[np.round(c*8).astype(np.int32)],True,255,int(2.2*Z),cv2.LINE_AA,3)
            a.comp(L/255.,hx('#1B2E45'))
    def line(s,a,P,w,role,short=False,**k):
        q=a.dist(wob(P,.5,50,a.k),w*1.5)
        if q is None: return
        sl,d,u,sd=q; n=.5+.5*np.sin(u*7+a.k); b=w*.5*(.62+.5*n); al=np.clip((b-d)*Z+.5,0,1)*(.93); a.im[sl]=a.im[sl]*(1-al[...,None])+s.c(role)*al[...,None]
    def figure(s,a,F,sl,**k):
        t=np.clip(F['tone']/1.05,0,1); m=F['mask']; q=np.where(t>.62,0,np.where(t>.36,1,2)); q=ndi.median_filter(q,9); a.comp
        for v,c in((0,'light'),(1,'second'),(2,'ink')): M=smooth(.4,.6,ndi.gaussian_filter(((q==v)&(m>.5)).astype(np.float32),1.2))[...,None]; a.im[sl]=a.im[sl]*(1-M)+s.c(c)*M
class Pal(list):
    pass
class Mosaic(Style):
    name='Mosaic'; src=[]; how='drawn'; S=14; P=dict(ground='#DFD3BA',ink='#2C2A2C',accent='#C99A2E',second='#1F3A6E',muted='#4E4940',light='#EFE6D2',on='#F7EFD9')
    fonts=dict(head=('CinzelB',0,.86),num=('CinzelB',0,.9),label=('CinzelB',0,.88),body=('GaraM',0,1.1),hand=('GaraI',0,1.1),code=('IBM Plex Mono',0,.9),slant=('GaraI',0,1.1))
    SETS=dict(accent=['#C99A2E','#D8AE45','#B5842A','#E3C36A','#A77A2B','#C48F2A'],second=['#1F3A6E','#2A4C86','#16294F','#35619A','#234A7C','#1B3260'],ink=['#2F2D30','#3D3A3B','#252326','#4A3B34'],light=['#EFE6D2','#E3D8BE','#F5EFE0','#D8CCB0'],muted=['#7C7464','#8B8371','#6A6456'])
    def ground(s,a): t=cover(tile('blockprint'),a.H,a.W); a.im[:]=recolor(t,s.c('ground'),0,1.0); a.im*=1+.02*noise(a.H,a.W,30*Z,1)[...,None]
    def fill(s,a,m,t,role,size=None,**k):
        cs=[hx(c) for c in s.SETS.get(role,s.SETS['ink'])]; c,al=mosaic(a.H,a.W,m,cs,size or s.S,a.k); a.comp(m,hx('#3A3228')*np.array(1.)); a.comp(al,c)
    def line(s,a,P,w,role,short=False,**k):
        w=max(w*1.7,9); m=a.m(f'<path d="{dpath(P,False)}" fill="none" stroke="#000" stroke-width="{w}" stroke-linecap="butt" stroke-linejoin="miter"/>'); s.fill(a,m,a.tone(1.),role,size=w*.92)
    def head(s,a,e,an,h,w,role): d=np.array([math.cos(an),math.sin(an)]); n=np.array([-d[1],d[0]]); a.fill(np.array([e+d*6,e-d*h+n*h*.6,e-d*h-n*h*.6]),1,role)
    def letter(s,a,m,role): s.fill(a,m,a.tone(1.),role,size=9)
class Canvas(Style):
    name='Malevich canvas'; src=['canvas']; how='extracted'; P=dict(ground='#EBDDA9',ink='#191714',accent='#C2331F',second='#E39A1F',muted='#5C5340',light='#F6EDCB',on='#F6EDCB')
    fonts=dict(head=('JostB',0,1),num=('JostB',0,1),label=('JostB',0,1),body=('JostM',0,1),hand=('JostM',0,1),code=('IBM Plex Mono',0,.92),slant=('JostM',0,1))
    def ground(s,a): t=cover(tile('canvas'),a.H,a.W); a.im[:]=np.clip(recolor(t,s.c('ground'),.7,1.5),0,1)
    def fill(s,a,m,t,role,**k):
        T=cover(tile('canvas'),a.H,a.W,a.k*51,a.k*23); L=lum(T)[...,0]; L=(L-L.mean())/L.std(); br=cv2.resize(ndi.gaussian_filter(np.random.default_rng(a.k).standard_normal((a.H//4,a.W//4)),(1.2,14)).astype(np.float32),(a.W,a.H)); br/=br.std(); col=np.clip(s.c(role)*(1+.05*L+.035*br)[...,None],0,1); a.comp(m*np.clip(.35+.65*t,0,1)*(1-.10*np.clip(L-1.2,0,1)),col)
    def line(s,a,P,w,role,short=False,**k): m=a.m(f'<path d="{dpath(P,False)}" fill="none" stroke="#000" stroke-width="{w*1.25}" stroke-linecap="butt" stroke-linejoin="miter"/>'); s.fill(a,m,a.tone(1.),role)
    def head(s,a,e,an,h,w,role): d=np.array([math.cos(an),math.sin(an)]); n=np.array([-d[1],d[0]]); a.fill(np.array([e+d*4,e-d*h+n*h*.55,e-d*h-n*h*.55]),1,role)
    def letter(s,a,m,role): s.fill(a,m,a.tone(1.),role)
class Lautrec(Style):
    name='Lautrec poster'; src=['litho','lautrec_pal']; how='extracted'; P=dict(ground='#D9CDB4',ink='#1C191C',accent='#E0B23A',second='#8D8168',muted='#4C4433',light='#EDE4CD',on='#EFE6CF')
    fonts=dict(head=('Caveat Brush',0,1.25),num=('Caveat Brush',0,1.25),label=('Kalam',0,1.0),body=('Kalam',0,.98),hand=('Kalam',0,1.0),code=('IBM Plex Mono',0,.92),slant=('Kalam',0,1))
    def ground(s,a): t=cover(tile('litho'),a.H,a.W); a.im[:]=recolor(t,s.c('ground'),0,1.0)
    def fill(s,a,m,t,role,edge=True,**k):
        if role=='second': T=cover(tile('litho'),a.H,a.W,a.k*51,a.k*23); a.comp(m,recolor(T,s.c('second')*.5+.5*s.c('ground'),0,2.6))
        else: g=thr('litho'); G=cover(g,a.H,a.W,a.k*17,a.k*37); a.comp(m*smooth(-.1,.1,np.clip(t*1.12,0,1.12)-G) if role=='ink' else m*(.86+.14*G),s.c(role))
        if edge and role!='ink': 
            e=np.clip(cv2.dilate(m,cv2.getStructuringElement(2,(5,5)))-cv2.erode(m,cv2.getStructuringElement(2,(5,5))),0,1); a.comp(e*.85,s.c('ink'))
    def line(s,a,P,w,role,short=False,**k): Print.line(s,a,P,w*1.15,role,short)
    def letter(s,a,m,role): 
        o=cv2.dilate(m,cv2.getStructuringElement(2,(13,13))); a.comp(o,s.c('ink')); a.comp(m,s.c('light' if role=='ink' else role))
class Fresco(Engrave):
    name='Cracked fresco and ink'; src=['raphael']; how='drawn'; P=dict(ground='#E4D8B8',ink='#3A2414',accent='#B98A2C',second='#7B5027',muted='#5B4530',light='#EFE6CC',on='#F6EDD4')
    fonts=dict(head=('CinzelB',0,.86),num=('CinzelB',0,.9),label=('CinzelB',0,.84),body=('GaraM',0,1.12),hand=('GaraI',0,1.12),code=('IBM Plex Mono',0,.9),slant=('GaraI',0,1.12))
    CR=.42
    def ground(s,a):
        c,l=cracks(a.H,a.W,46); g=s.c('ground'); n=.022*noise(a.H,a.W,130*Z,2)+.014*noise(a.H,a.W,24*Z,3)+.010*noise(a.H,a.W,2.2*Z,4)+.012*np.clip(l,-2,2); streak=.012*cv2.resize(noise(a.H//2,a.W//12+4,2,5),(a.W,a.H)); a.im[:]=np.clip(g*(1+n+streak)[...,None],0,1); a.comp(np.roll(c,2,0)*.25,np.array([1,.97,.88])); a.comp(c*s.CR,s.c('ink'))
    def line(s,a,P,w,role,short=False,**k):
        q=a.dist(wob(P,.8,70,a.k),w*1.6+3)
        if q is None: return
        sl,d,u,sd=q; b=.5*w*(.6+.5*np.sin(np.pi*np.clip(u,.02,.98))**.6+.10*np.sin(u*31+a.k)); al=np.clip((b-d)*Z+.5,0,1)*(.80+.20*np.clip(np.abs(sd)/np.maximum(b,.1),0,1)); a.im[sl]=a.im[sl]*(1-al[...,None])+s.c(role)*al[...,None]
    def fill(s,a,m,t,role,leaf=False,**k):
        if role=='accent': e=smooth(.4,.6,ndi.gaussian_filter(m,2)+.10*noise(a.H,a.W,5*Z,a.k)*.5); a.comp(e*(1-.8*smooth(1.5,2.0,noise(a.H,a.W,3*Z,a.k+3))),gold(a.H,a.W,m,a.k))
        else: Engrave.fill(s,a,m,t,role,**k)
    def letter(s,a,m,role):
        if role=='accent': a.comp(m,gold(a.H,a.W,m,a.k,60)); return
        a.comp(m*(.90+.05*np.clip(noise(a.H,a.W,6*Z,a.k),-1,1)),s.c(role))
class Seam(Style):
    name='Kintsugi seams'; src=[]; how='drawn'; dark=True; P=dict(ground='#1C2426',ink='#EFE7D2',accent='#D9AE4A',second='#5D6B6A',muted='#B9B9A8',light='#2B3638',on='#1C2426')
    fonts=dict(head=('CormSC',0,1.12),num=('CormSC',0,1.1),label=('GaraB',0,1.05),body=('GaraM',0,1.1),hand=('GaraI',0,1.1),code=('IBM Plex Mono',0,.9),slant=('GaraI',0,1.1))
    def ground(s,a):
        n=.05*noise(a.H,a.W,120*Z,1)+.03*noise(a.H,a.W,20*Z,2); sp=smooth(1.9,2.6,noise(a.H,a.W,1.6*Z,3))*.10; yy,xx=np.mgrid[:a.H,:a.W]; v=1.16-.42*(((xx/a.W-.4)**2+(yy/a.H-.3)**2)); a.im[:]=np.clip(s.c('ground')*(v*(1+n))[...,None]+sp[...,None]*.8,0,1)
    def fill(s,a,m,t,role,**k):
        if role=='accent': return a.comp(m,gold(a.H,a.W,m,a.k))
        sh=np.clip(ndi.gaussian_filter(m,9*Z),0,1); a.comp(m*np.clip(t*.4+.6,0,1),np.clip(s.c(role)*(1+.03*noise(a.H,a.W,20*Z,a.k))[...,None],0,1))
    def line(s,a,P,w,role,short=False,**k):
        if role!='ink' and role!='accent': return Style.line(s,a,P,w,role)
        P=wob(P,5.0 if not short else 1,34,a.k); W=w*1.2; q=a.dist(P,W*2)
        if q is None: return
        sl,d,u,sd=q; r=np.random.default_rng(a.k); n=ndi.gaussian_filter1d(r.standard_normal(400),5); n/=n.std(); b=W*.5*np.clip(1+.38*n[np.clip((u*399).astype(int),0,399)],.45,1.9); hgt=np.sqrt(np.clip(1-(d/b)**2,0,1)); al=np.clip((b-d)*Z+.5,0,1); gy,gx=np.gradient(ndi.gaussian_filter(hgt*b*Z*.6,1.0)); L=np.clip(.52-.55*gx-.75*gy,0,1); L=L**1.0; c=np.where(L[...,None]<.5,hx('#6E4A14')+(hx('#D2A03E')-hx('#6E4A14'))*L[...,None]*2,hx('#D2A03E')+(hx('#FFF1BE')-hx('#D2A03E'))*(L[...,None]-.5)*2)
        shd=smooth(b*1.0+5,b*.6,np.roll(np.roll(d,int(2.4*Z),0),int(1.4*Z),1))*.4; a.im[sl]*=(1-shd[...,None]); a.im[sl]=a.im[sl]*(1-al[...,None])+c*al[...,None]
    def letter(s,a,m,role): a.comp(m,gold(a.H,a.W,m,a.k,80) if role=='accent' else s.c(role))
class Mono(Style):
    name='Single line'; src=[]; how='drawn'; P=dict(ground='#F7F3EA',ink='#1F2A44',accent='#D4552D',second='#C9C3B4',muted='#586078',light='#F7F3EA',on='#1F2A44'); LW=4.2
    fonts=dict(head=('BricoHead',0,1),num=('BricoHead',0,1),label=('BricoText',0,1),body=('BricoText',0,1),hand=('CavS',0,1.2),code=('IBM Plex Mono',0,.92),slant=('BricoText',0,1))
    def line(s,a,P,w,role,short=False,**k): Style.line(s,a,P,s.LW,role)
    def fill(s,a,m,t,role,edge=True,**k):
        if role=='accent' : a.comp(m,s.c('accent'))
        if edge:
            cs,_=cv2.findContours((m>.5).astype(np.uint8),cv2.RETR_LIST,cv2.CHAIN_APPROX_NONE); L=np.zeros((a.H,a.W),np.uint8)
            for c in cs:
                if len(c)>20: cv2.polylines(L,[c],True,255,int(s.LW*Z),cv2.LINE_AA)
            a.comp(ndi.gaussian_filter(L/255.,.8),s.c('ink'))
    def figure(s,a,F,sl,**k):
        m=F['mask']; n=F['n']; p=ndi.gaussian_filter(F['pos'][...,2],1.5); e=cv2.dilate(m,np.ones((5,5)))-cv2.erode(m,np.ones((5,5))); z=np.abs(cv2.Laplacian(p.astype(np.float32),cv2.CV_32F,ksize=5)); 
        N=[ndi.gaussian_filter(n[...,i]*m,2.5) for i in range(3)]; gd=sum(np.hypot(*np.gradient(q)) for q in N); c=smooth(.035,.06,gd)*(m>.5); from skimage.morphology import skeletonize,remove_small_objects; sk=skeletonize(remove_small_objects(c>.5,400)); L=cv2.dilate(sk.astype(np.float32),cv2.getStructuringElement(2,(7,7))); L=np.maximum(ndi.gaussian_filter(L,.8),e); a.im[sl]=a.im[sl]*(1-L[...,None])+s.c('ink')*L[...,None]
class Doodle(Style):
    name='Whiteboard marker'; src=[]; how='drawn'; P=dict(ground='#FBFBFA',ink='#17181C',accent='#D8281F',second='#2458C7',muted='#4A4D55',light='#FFFFFF',on='#FFFFFF')
    fonts=dict(head=('Gochi Hand',0,1.12),num=('Gochi Hand',0,1.15),label=('Gochi Hand',0,1.12),body=('Gochi Hand',0,1.1),hand=('Gochi Hand',0,1.1),code=('Gochi Hand',0,1.05),slant=('Gochi Hand',0,1.1))
    def ground(s,a): yy,xx=np.mgrid[:a.H,:a.W]; a.im[:]=s.c('ground')*(1-.035*((xx/a.W-.35)**2+(yy/a.H-.3)**2))[...,None]; a.im-=.010*np.clip(noise(a.H,a.W,60*Z,3),0,2)[...,None]
    def line(s,a,P,w,role,short=False,**k):
        w=max(w,5.5)*1.05; q=a.dist(wob(P,2.6 if not short else 1.0,46,a.k),w)
        if q is None: return
        sl,d,u,sd=q; al=np.clip((w*.5*(1+.06*np.sin(u*17+a.k))-d)*Z+.5,0,1)*(.90+.10*smooth(.0,.06,u)); a.im[sl]=a.im[sl]*(1-al[...,None])+a.im[sl]*s.c(role)*al[...,None]*.25+s.c(role)*al[...,None]*.75
    def fill(s,a,m,t,role,edge=True,**k):
        if role!='light':
            ys,xs=np.where(m>.5); x0,x1,y0,y1=xs.min()/Z,xs.max()/Z,ys.min()/Z,ys.max()/Z; g=13-5*float(t[m>.5].mean()); pts=[]; L=max(x1-x0,y1-y0)*1.5; k=0; c=-L
            keep=a.im.copy(); P=[]
            y=y0-L*.6
            while y<y1+L*.3: P+=[(x0-6,y+ (x1-x0)*.5+6),(x1+6,y-3)] if k%2 else [(x1+6,y),(x0-6,y+(x1-x0)*.5+3)]; y+=g; k+=1
            s.line(a,poly(*P,n=12),5,role,short=True); M=smooth(.3,.7,ndi.gaussian_filter(m,2.5))[...,None]; a.im=keep*(1-M)+a.im*M
        if edge:
            cs,_=cv2.findContours((m>.5).astype(np.uint8),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)
            for c in cs:
                if len(c)>40: q=c[:,0,:]/Z; q=np.r_[q,q[:max(4,len(q)//40)]]; s.line(a,q,5.5,'ink' if role=='light' else role)
STY=dict(plain=Style,conte=Conte,redon=Redon,dark=Dark,engrave=Engrave,stipple=Stipple,signac=Signac,derain=Derain,print=Print,mosaic=Mosaic,canvas=Canvas,lautrec=Lautrec,fresco=Fresco,seam=Seam,mono=Mono,doodle=Doodle)
