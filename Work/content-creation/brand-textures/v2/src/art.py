"""Drawing layer. Elements are plain shapes, paths and words; a style decides how each is inked, using the tiles,
sprites and measurements made by extract.py. So any texture can be put on any category."""
import numpy as np, cv2, io, json, math, glob, functools, os
from PIL import Image
from scipy import ndimage as ndi
from scipy.spatial import cKDTree
import resvg_py
R='/mnt/project-files/brand-textures/'; TX1=R+'textures/'; TX=R+'v2/textures/'; FD='/home/claude/fonts'; Z=2
def find(n): return (TX if os.path.exists(TX+n) else TX1)+n
def res(n): f=TX+n+'.json'; return json.load(open(f))['pixels_per_post_pixel'] if os.path.exists(f) else 1
hx=lambda h:np.array([int(h[i:i+2],16)/255 for i in(1,3,5)],np.float32)
MEAS=json.load(open(TX+'strokes_and_measurements.json')) if os.path.exists(TX+'strokes_and_measurements.json') else {}
def _zoom(im,z):
    k=im.shape[0]; w=np.pad(im,((8,8),(8,8))+((0,0),)*(im.ndim-2),'wrap'); 
    if abs(z-1)>.01: w=cv2.resize(w,None,fx=z,fy=z,interpolation=cv2.INTER_CUBIC if z>1 else cv2.INTER_AREA)
    return w[int(8*z):int(8*z)+int(k*z),int(8*z):int(8*z)+int(k*z)]
@functools.lru_cache(None)
def tile(n,z=1.0): return np.clip(_zoom(cv2.cvtColor(cv2.imread(find(n+'_tile.png')),cv2.COLOR_BGR2RGB).astype(np.float32)/255,Z/res(n)*z),0,1)
@functools.lru_cache(None)
def thr(n,z=1.0):
    w=_zoom(np.load(find(n+'_thr.npy')).astype(np.float32),Z/res(n)*z); return (w.ravel().argsort().argsort().reshape(w.shape)/w.size).astype(np.float32)
@functools.lru_cache(None)
def strips(n):
    """real strokes, straightened: centre line removed, so each can be bent along any path"""
    out=[]
    for f in sorted(glob.glob(TX+n+'_[0-9].npy')):
        q=np.load(f).astype(np.float32); al,rel=q[...,0],q[...,1]; l,k=ndi.label(ndi.binary_dilation(al>.35,iterations=2)); sz=ndi.sum(al>.35,l,range(1,k+1)); al=al*(l==1+int(np.argmax(sz))); cov=al.sum(0)>al.sum(0).max()*.12; xs=np.where(cov)[0]; e=int((xs[-1]-xs[0])*(.14 if n=='seam' else .04)); al,rel=al[:,xs[0]+e:xs[-1]+1-e],rel[:,xs[0]+e:xs[-1]+1-e]
        y=np.arange(al.shape[0])[:,None]; c=(al*y).sum(0)/np.maximum(al.sum(0),1e-3); c=ndi.gaussian_filter1d(c,6); wd=ndi.gaussian_filter1d((al>.4).sum(0).astype(np.float32),8); h=al.shape[0]; Y=(np.linspace(-1,1,h)[:,None]*np.median(wd)*.95+c[None]).astype(np.float32); X=np.broadcast_to(np.arange(al.shape[1],dtype=np.float32),Y.shape).copy(); out.append((cv2.remap(al,X,Y,cv2.INTER_LINEAR,borderValue=0),cv2.remap(rel,X,Y,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE),float(np.median(wd))))
    return out
def cover(t,h,w,ox=0,oy=0): H,W=t.shape[:2]; return t[(np.arange(h)+oy)%H][:,(np.arange(w)+ox)%W]
@functools.lru_cache(None)
def sprites(n): return [cv2.cvtColor(cv2.imread(f,-1),cv2.COLOR_BGRA2RGBA).astype(np.float32)/255 for f in sorted(glob.glob(TX1+n+'/*.png'))]
def svg(body,w,h):
    s=f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w/Z} {h/Z}">{body}</svg>'
    return np.asarray(Image.open(io.BytesIO(bytes(resvg_py.svg_to_bytes(svg_string=s,font_dirs=[FD],skip_system_fonts=True)))).convert('RGBA'),np.float32)[...,3]/255
esc=lambda s:s.replace('&','&amp;').replace('<','&lt;').replace('>','&gt;')
smooth=lambda a,b,x:np.clip((x-a)/(b-a),0,1)**2*(3-2*np.clip((x-a)/(b-a),0,1))
def noise(h,w,s,seed=0):
    r=np.random.default_rng(seed); g=r.standard_normal((int(h/s)+4,int(w/s)+4)).astype(np.float32); return cv2.resize(g,(w+int(4*s),h+int(4*s)),interpolation=cv2.INTER_CUBIC)[:h,:w]
# --- paths -> points
def bez(p,n=60):
    p=np.array(p,float); t=np.linspace(0,1,n)[:,None]
    if len(p)==2: return p[0]*(1-t)+p[1]*t
    if len(p)==3: return p[0]*(1-t)**2+2*p[1]*t*(1-t)+p[2]*t*t
    return p[0]*(1-t)**3+3*p[1]*t*(1-t)**2+3*p[2]*t*t*(1-t)+p[3]*t**3
def poly(*pts,n=30): return np.concatenate([bez(pts[i:i+2],n)[:-1] for i in range(len(pts)-1)]+[np.array([pts[-1]],float)])
def ell(cx,cy,rx,ry,a0=0,a1=360,n=140): a=np.radians(np.linspace(a0,a1,n)); return np.c_[cx+rx*np.cos(a),cy+ry*np.sin(a)]
def rrect(x,y,w,h,r=0):
    if r<=0: return poly((x,y),(x+w,y),(x+w,y+h),(x,y+h),(x,y))
    P=[]
    for cx,cy,a in[(x+w-r,y+r,-90),(x+w-r,y+h-r,0),(x+r,y+h-r,90),(x+r,y+r,180)]: P.append(ell(cx,cy,r,r,a,a+90,16))
    P=np.concatenate(P+[P[0][:1]]); return resample(P,6)
def resample(P,d):
    P=np.asarray(P,float); s=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]; n=max(2,int(s[-1]/d)+1); u=np.linspace(0,s[-1],n); return np.c_[np.interp(u,s,P[:,0]),np.interp(u,s,P[:,1])]
def dpath(P,close=True): return 'M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in P)+('Z' if close else '')
def star(cx,cy,r,n=5,q=.45,rot=-90): a=np.radians(rot+np.arange(2*n+1)*180/n); rr=np.where(np.arange(2*n+1)%2,r*q,r); return np.c_[cx+rr*np.cos(a),cy+rr*np.sin(a)]
@functools.lru_cache(None)
def pilfont(fam):
    from PIL import ImageFont
    alias={'IBM Plex Mono':'IBMPlexMono-Regular','Old Standard TT':'OldStandard-Regular','Caveat Brush':'CaveatBrush-Regular','Gochi Hand':'GochiHand-Regular','Kalam':'Kalam-Regular','Reenie Beanie':'ReenieBeanie','Homemade Apple':'HomemadeApple-Regular','IM FELL English':'IMFeENrm28P'}
    return ImageFont.truetype(f'{FD}/{alias.get(fam,fam)}.ttf',1000)
class Art:
    def __init__(s,w,h,st,seed=1):
        s.w,s.h=w,h; s.H,s.W=int(h*Z),int(w*Z); s.st=st() if isinstance(st,type) else st; s.rng=np.random.default_rng(seed); s.im=np.ones((s.H,s.W,3),np.float32); s.k=0
        s.st.ground(s)
    # basics
    def comp(s,a,col):
        a=a[...,None] if a.ndim==2 else a; s.im=s.im*(1-a)+col*a
    def m(s,body): return svg(body,s.W,s.H)
    def pm(s,P): return s.m(f'<path d="{dpath(P)}"/>')
    def tone(s,t): return np.full((s.H,s.W),t,np.float32) if np.isscalar(t) else t
    def ramp(s,x0,y0,x1,y1,a,b):
        yy,xx=np.mgrid[:s.H,:s.W].astype(np.float32)/Z; u=((xx-x0)*(x1-x0)+(yy-y0)*(y1-y0))/((x1-x0)**2+(y1-y0)**2); return a+(b-a)*np.clip(u,0,1)
    # elements
    def fill(s,P,t=.7,role='ink',**k):
        m=P if isinstance(P,np.ndarray) and P.shape==(s.H,s.W) else s.pm(P); s.k+=1; s.st.fill(s,m,s.tone(t),role,**k); return m
    def line(s,P,w=5,role='ink',**k): s.k+=1; s.st.line(s,np.asarray(P,float),w,role,**k)
    def arrow(s,P,w=5,role='ink',head=26,**k):
        P=np.asarray(P,float); s.line(P,w,role,**k); e=P[-1]; q=P[max(0,len(P)-8)] if len(P)>8 else P[0]; a=math.atan2(e[1]-q[1],e[0]-q[0]); s.st.head(s,e,a,head,w,role)
    def dash(s,P,w=5,role='ink',on=26,off=18):
        Q=resample(P,2); k=int(on/2); g=int((on+off)/2)
        for i in range(0,len(Q)-k//2,g): s.line(Q[i:i+k+1],w,role,short=True)
    def text(s,x,y,t,size,face='body',role='ink',an='start',ls=0,rot=0,big=None):
        f,up,k=s.st.fonts[face]; t=t.upper() if up else t; size*=k
        b=f'<text x="{x}" y="{y}" font-family="{f}" font-size="{size:.1f}" text-anchor="{an}" letter-spacing="{ls}"'+(f' transform="rotate({rot} {x} {y})"' if rot else '')+f'>{esc(t)}</text>'
        m=s.m(b); s.k+=1
        if big if big is not None else (size>=72 and face in('head','num')): s.st.letter(s,m,role)
        else: s.comp(m*s.st.small,s.st.c(role))
        return m
    def tw(s,t,size,face='body'):
        f,up,k=s.st.fonts[face]; return pilfont(f).getlength(t.upper() if up else t)*size*k/1000
    def fig(s,name,x,y,h,**k):
        d=np.load(f'/home/claude/bt/r/{name}.npz'); f=h*Z/d['mask'].shape[0]; W=int(d['mask'].shape[1]*f); H=int(h*Z); rs=lambda a:cv2.resize(a.astype(np.float32),(W,H),interpolation=cv2.INTER_AREA)
        F=dict(mask=rs(d['mask']),tone=rs(d['tone']),n=rs(d['n']),pos=rs(d['pos'])); X,Y=int(x*Z),int(y*Z); s.k+=1
        x0,y0,x1,y1=max(X,0),max(Y,0),min(X+W,s.W),min(Y+H,s.H); F={a:b[y0-Y:y1-Y,x0-X:x1-X] for a,b in F.items()}; clip=k.pop('clip',None)
        if clip is not None: F['mask']=F['mask']*s.pm(clip)[y0:y1,x0:x1]
        F['f']=f; s.st.figure(s,F,(slice(y0,y1),slice(x0,x1)),**k); return W/Z
    def sprite(s,sp,x,y,scale,ang=0,tint=None,flip=False):
        h,w=sp.shape[:2]; k=scale*Z; M=cv2.getRotationMatrix2D((w/2,h/2),-ang,k); r=int(math.hypot(w,h)*k/2)+3; M[0,2]+=r-w/2; M[1,2]+=r-h/2
        a=sp.copy(); a[...,:3]*=a[...,3:]; q=cv2.warpAffine(a,M,(2*r,2*r),flags=cv2.INTER_CUBIC); X,Y=int(x*Z)-r,int(y*Z)-r; x0,y0,x1,y1=max(X,0),max(Y,0),min(X+2*r,s.W),min(Y+2*r,s.H)
        if x1<=x0 or y1<=y0: return
        q=q[y0-Y:y1-Y,x0-X:x1-X]; al=np.clip(q[...,3:],0,1); al=smooth(.25,.75,al); c=np.clip(q[...,:3]/np.maximum(q[...,3:],.05),0,1)
        if tint is not None: l=c.mean(2,keepdims=True); c=np.clip(tint*(1+1.1*(l-l[al[...,0]>.5].mean() if (al[...,0]>.5).any() else 0)),0,1)
        s.im[y0:y1,x0:x1]=s.im[y0:y1,x0:x1]*(1-al)+c*al
    def out(s): return Image.fromarray((np.clip(cv2.resize(s.im,(s.w,s.h),interpolation=cv2.INTER_AREA),0,1)*255).round().astype(np.uint8))
    def dist(s,P,width):  # distance to the path in 1x px and position 0..1 along it, only near the path
        Q=resample(P,1.0)*Z; pad=int(width*Z*2+12); x0,y0=np.maximum(Q.min(0).astype(int)-pad,0); x1=min(int(Q[:,0].max())+pad,s.W); y1=min(int(Q[:,1].max())+pad,s.H)
        if x1<=x0 or y1<=y0: return None
        yy,xx=np.mgrid[y0:y1,x0:x1]; k=cKDTree(Q); d,i=k.query(np.c_[xx.ravel(),yy.ravel()],distance_upper_bound=pad,workers=4); sh=xx.shape
        d=np.where(np.isfinite(d),d,pad).reshape(sh)/Z; i=np.minimum(i,len(Q)-1); T=np.gradient(Q,axis=0); v=np.c_[xx.ravel(),yy.ravel()]-Q[i]; sd=np.sign(T[i,0]*v[:,1]-T[i,1]*v[:,0]).reshape(sh)
        return (slice(y0,y1),slice(x0,x1)),d.astype(np.float32),(i/len(Q)).reshape(sh).astype(np.float32),(sd*d).astype(np.float32)
def stroke(a,name,P,w,which=None,seed=0,whole=False,stretch=1.0):
    """bend a real stroke along a path: returns area, how much ink, light on it"""
    S=strips(name); al,rel,wd=S[(seed if which is None else which)%len(S)]; q=a.dist(P,w*1.15+2)
    if q is None: return None
    sl,d,u,sd=q; Ln=float(np.hypot(*np.diff(np.asarray(P),axis=0).T).sum()); k=w/wd; L=al.shape[1]*k*stretch; r=np.random.default_rng(seed); off=r.uniform(0,1)*L; s=u*Ln+off; n_=al.shape[1]-1
    if whole: s=np.where(u<.5,u*Ln,L*max(1,math.ceil(Ln/L))-(1-u)*Ln) if Ln<L else s*0+u*Ln*1.0
    f1=np.mod(s/L,1); f2=np.mod(s/L+.5,1); wt=smooth(0,.10,f1)*smooth(1,.90,f1); H=al.shape[0]; v=(sd/(w*.95)*.5+.5)*(H-1); v=v.astype(np.float32); R=lambda q,f,b:cv2.remap(q,(f*n_).astype(np.float32),v,cv2.INTER_LINEAR,borderMode=b); A=R(al,f1,0)*wt+R(al,f2,0)*(1-wt); B=R(rel,f1,1)*wt+R(rel,f2,1)*(1-wt)
    if whole: wt=np.ones_like(u); A=R(al,np.clip(f1,0,.999),0); B=R(rel,np.clip(f1,0,.999),1)
    P=np.asarray(P); closed=np.hypot(*(P[0]-P[-1]))<w*1.2 and Ln>w*8
    end=1 if whole or closed else smooth(0,min(.12,w*.5/max(Ln,1)),u)*smooth(1,1-min(.12,w*.5/max(Ln,1)),u); return sl,np.clip(A,0,1)*end*(d<w*1.1),B,u
def wob(P,a,s,seed): 
    Q=resample(P,2); n=len(Q); r=np.random.default_rng(seed); k=max(4,int(n*2/s)+3); f=lambda:np.interp(np.linspace(0,k-1,n),np.arange(k),r.standard_normal(k)); 
    return Q+a*ndi.gaussian_filter1d(np.c_[f(),f()],s/6,axis=0,mode='nearest')
# ================= inks, each taking a mask + wanted darkness
def octave(ph,g):
    """keep the gap between lines near the measured one: double or halve the lines where the form squeezes or stretches them"""
    gy,gx=np.gradient(ph); n=ndi.gaussian_filter(np.hypot(gx,gy),4)*g; o=np.round(np.log2(np.clip(n,.15,8)*.95)); return ph*np.exp2(-o)
def hatch(s,m,t,gap,ang,seed=0,cross=True,lo=.06,box=None,phase=None):
    """engraved lines: gap as measured, weight swells with darkness"""
    h,w=m.shape; yy,xx=np.mgrid[:h,:w].astype(np.float32); a=math.radians(ang); out=np.zeros((h,w),np.float32); g=gap*Z
    def one(ph,d):
        gy,gx=np.gradient(ph); gn=np.maximum(np.hypot(gx,gy),1e-4); f=np.abs(ph-np.round(ph))/gn; return np.clip(d*.5/gn-f+.5,0,1)*(d>.02)
    ph=(octave(phase,g) if phase is not None else (xx*math.sin(a)+yy*math.cos(a))/g+.10*noise(h,w,60*Z,seed))
    d1=np.clip(t*1.05,0,.92); out=one(ph,np.where(d1<lo,0,d1*.92+.04))
    if cross:
        a2=a+math.radians(62); p2=(xx*math.sin(a2)+yy*math.cos(a2))/g; out=np.maximum(out,one(p2,np.clip((t-.55)*1.5,0,.8)))
    return out*m
def stipple(h,w,m,t,gap,ph=None,seed=0):
    """dots in rows; dot size follows darkness"""
    yy,xx=np.mgrid[:h,:w].astype(np.float32); g=gap*Z
    if ph is None:
        a=math.radians(24); u=(xx*math.cos(a)+yy*math.sin(a))/g+.12*noise(h,w,40*Z,seed); v=(-xx*math.sin(a)+yy*math.cos(a))/g+.12*noise(h,w,40*Z,seed+1)
    else: u,v=octave(ph[0],g),octave(ph[1],g)
    u=u+.5*(np.floor(v)%2); J=[np.gradient(q) for q in(u,v)]; gu=np.clip(np.hypot(*J[0]),.2/g,4/g); gv=np.clip(np.hypot(*J[1]),.2/g,4/g)
    fu=(u-np.floor(u)-.5)/gu; fv=(v-np.floor(v)-.5)/gv; rr=np.hypot(fu,fv); r=np.sqrt(np.clip(t,0,1)*1.02/np.pi/(gu*gv)); r=np.where(t<.05,0,r); r=np.minimum(r,.80/np.maximum(gu,gv)); return np.clip(r-rr+.5,0,1)*m
def grain(name,h,w,t,soft=.10,ox=0,oy=0): return smooth(-soft,soft,t-cover(thr(name),h,w,ox,oy))
def mosaic(h,w,m,cols,size,seed=0,field=None):
    """tiles laid in rows that follow the edge of the shape (drawn, not extracted)"""
    ys,xs=np.where(m>.5); 
    if len(ys)<50: return np.zeros((h,w,3),np.float32),m*0
    y0,y1,x0,x1=max(ys.min()-4,0),ys.max()+5,max(xs.min()-4,0),xs.max()+5; M=m[y0:y1,x0:x1]>.5; r=np.random.default_rng(seed); g=size*Z
    D=ndi.distance_transform_edt(np.pad(M,1))[1:-1,1:-1].astype(np.float32) if field is None else field[y0:y1,x0:x1]; D=ndi.gaussian_filter(D,g*.35); gy,gx=np.gradient(D); A=np.arctan2(gy,gx)
    q=np.argwhere(M); n=max(3,int(len(q)/(g*g))); S=q[r.choice(len(q),n,False)].astype(np.float32); sub=q[r.choice(len(q),min(len(q),n*60),False)].astype(np.float32)
    def near(p,k=7):
        k=min(k,len(S)); _,i=cKDTree(S).query(p,k=k,workers=4); i=i.reshape(len(p),-1); a=A[np.clip(S[i][...,0].astype(int),0,M.shape[0]-1),np.clip(S[i][...,1].astype(int),0,M.shape[1]-1)]; d=p[:,None]-S[i]; u=d[...,1]*np.cos(a)+d[...,0]*np.sin(a); v=-d[...,1]*np.sin(a)+d[...,0]*np.cos(a); c=np.maximum(np.abs(u),np.abs(v)); o=np.argsort(c,1)[:,:2]; rr=np.arange(len(p))[:,None]; return i[rr,o],c[rr,o]
    for _ in range(12):
        i,_c=near(sub); l=i[:,0]; c=np.bincount(l,minlength=n); S=np.where(c[:,None]>0,np.c_[np.bincount(l,sub[:,0],n),np.bincount(l,sub[:,1],n)]/np.maximum(c,1)[:,None],S).astype(np.float32)
    i,c=near(q.astype(np.float32)); gapd=(c[:,1]-c[:,0])/2 if c.shape[1]>1 else c[:,0]*0+9; e=D[q[:,0],q[:,1]] if field is None else gapd*0+9
    a=np.clip(np.minimum(gapd,e*1.2)-.055*g-.2,0,1); pick=r.integers(0,len(cols),n); base=np.array(cols)[pick]; 
    if callable(getattr(cols,'at',None)): base=cols.at(S)
    v=np.clip(1+.13*r.standard_normal(n),.7,1.3); tilt=r.uniform(-1,1,(n,2)); l=i[:,0]; dd=(q-S[l])/g; col=np.clip(base[l]*(v[l]*(1+.16*(dd*tilt[l]).sum(1)))[:,None]+.02*r.standard_normal((len(q),1)),0,1)
    C=np.zeros((h,w,3),np.float32); AA=np.zeros((h,w),np.float32); C[q[:,0]+y0,q[:,1]+x0]=col; AA[q[:,0]+y0,q[:,1]+x0]=a; return C,ndi.gaussian_filter(AA,.5)
def cracks(h,w,cell,seed=3):
    """age cracks: each crack stops where it meets an older one, thinner every generation (drawn from the look of the Vermeer)"""
    f=os.path.join('/home/claude/bt',f'crk_{h}_{w}_{cell}_{seed}.npz')
    if os.path.exists(f): z=np.load(f); return z['c'],z['l']
    q=2; H,W=h//q,w//q; r=np.random.default_rng(seed); lab=np.zeros((H,W),np.int32); depth=np.zeros((H,W),np.float32); nz=[noise(H,W,s,seed+i) for i,s in enumerate((9,22,60))]
    warp=nz[0]*1.1+nz[1]*3.2+nz[2]*9; warp2=noise(H,W,16,seed+9)*2+noise(H,W,50,seed+8)*8; todo=[(np.arange(H*W),0)]; X=np.tile(np.arange(W),H).astype(np.float32); Y=np.repeat(np.arange(H),W).astype(np.float32); wx=warp.ravel(); wy=warp2.ravel(); nl=1; L=lab.ravel(); lim=(cell*Z/q)**2; lev=[]
    while todo:
        p,g=todo.pop(); x,y=X[p],Y[p]; dx,dy=x-x.mean(),y-y.mean(); cxx,cyy,cxy=(dx*dx).mean(),(dy*dy).mean(),(dx*dy).mean(); a=.5*math.atan2(2*cxy,cxx-cyy)+r.normal(0,.28); u=(dx+wx[p])*math.cos(a)+(dy+wy[p])*math.sin(a); s=u>np.quantile(u,r.uniform(.36,.64)); nl+=1; L[p[s]]=nl
        if len(p)<lim*40: pass
        for k in(p[s],p[~s]):
            if len(k)>lim*r.uniform(.8,3.2): todo.append((k,g+1))
        if g<14: lev.append((nl,g))
    lab=L.reshape(H,W); 
    # crack strength: redo by comparing neighbours, older splits (big regions first) are wider
    e=(lab!=np.roll(lab,1,0))|(lab!=np.roll(lab,1,1)); d=ndi.distance_transform_edt(~e).astype(np.float32); fade=smooth(-1.5,.6,noise(H,W,35,seed+4)+.6*noise(H,W,12,seed+5)); c=np.clip(1.05-d*.75,0,1)*fade
    tone=r.normal(0,1,nl+2)[lab].astype(np.float32); c=cv2.resize(c,(w,h),interpolation=cv2.INTER_CUBIC); tone=cv2.resize(ndi.gaussian_filter(tone,1.2),(w,h)); np.savez(f,c=c,l=tone); return c,tone
def gold(h,w,m,seed=0,big=34):
    """gold leaf: square leaves, seams, small worn specks (drawn)"""
    g=big*Z; yy,xx=np.mgrid[:h,:w]; r=np.random.default_rng(seed); i=(yy//g).astype(int); j=((xx+ (i%2)*g*.4)//g).astype(int); T=r.normal(0,1,(i.max()+2,j.max()+2))[i,j]; n=noise(h,w,26*Z,seed)*.5+noise(h,w,7*Z,seed+1)*.25; v=.5+.07*T+.10*n+.035*noise(h,w,1.5*Z,seed+2)
    A,B,C=hx('#8A6420'),hx('#C9A046'),hx('#F2DC97'); v=np.clip(v,0,1)[...,None]; c=np.where(v<.5,A+(B-A)*v*2,B+(C-B)*(v-.5)*2); return c.astype(np.float32)
# ================= styles
class Style:
    name='plain'; solid=True; P=dict(onacc='#8FB0FF',ground='#F5F5F3',ink='#1B1B1D',accent='#2F6BFF',second='#A9ADB6',muted='#6B6E76',light='#FFFFFF',on='#FFFFFF'); small=1.0; dark=False
    fonts=dict(head=('PlexB',0,1),num=('PlexB',0,1),label=('PlexB',0,1),body=('PlexR',0,1),hand=('PlexR',0,1),code=('IBM Plex Mono',0,.92),slant=('PlexR',0,1))
    def c(s,r): return hx((s.P.get(r) or (s.P['ink'] if r=='box' else s.P['on'] if r=='onacc' else r)) if not str(r).startswith('#') else r)
    def ground(s,a): a.im[:]=s.c('ground')
    def fill(s,a,m,t,role,**k): 
        a.comp(m*(np.clip(t,0,1) if role!='light' else 1)**.8,s.c(role))
    def soft(s,a,P,w): a.comp(a.m(f'<path d="{dpath(P,False)}" fill="none" stroke="#000" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'),0)
    def line(s,a,P,w,role,short=False,**k): a.comp(a.m(f'<path d="{dpath(P,False)}" fill="none" stroke="#000" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'),s.c(role))
    def head(s,a,e,an,h,w,role):
        for d in(-.5,.5): a.line(bez([e,e-h*np.array([math.cos(an+d),math.sin(an+d)])],12),w,role,short=True)
    def letter(s,a,m,role): a.comp(m,s.c(role))
    def glow(s,a,d): a.comp(np.exp(-(d/95)**2)*.8,s.c('accent'))
    def figure(s,a,F,sl,**k): t=np.clip(F['tone'],0,1)[...,None]; c=.25+.72*t; m=F['mask'][...,None]; a.im[sl]=a.im[sl]*(1-m)+c*np.array([1,1,1.0])*m
