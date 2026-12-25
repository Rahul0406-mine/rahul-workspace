"""Shared tools: pull reusable textures out of the real style pictures.
crop -> flatten lighting -> quilt into a repeating tile (Efros & Freeman quilting, wrapped) -> save tile, threshold map, palette, measurements."""
import cv2, numpy as np, json, os, sys
from scipy import ndimage as ndi
A='/home/claude/rahul-workspace/Work/content-creation/style-library/images/art/'
O='/mnt/project-files/brand-textures/v2/'
C='https://commons.wikimedia.org/wiki/File:'
rng=np.random.default_rng(7)
def load(f): return cv2.imread(A+f,cv2.IMREAD_COLOR).astype(np.float32)/255
def crop(f,x,y,w,h): return load(f)[y:y+h,x:x+w].copy()
def flat(im,s,keepcolor=True):
    lab=cv2.cvtColor(im,cv2.COLOR_BGR2LAB); lo=cv2.GaussianBlur(lab,(0,0),s,borderType=cv2.BORDER_REFLECT)
    d=lab-lo+lab.reshape(-1,3).mean(0); return np.clip(cv2.cvtColor(d.astype(np.float32),cv2.COLOR_LAB2BGR),0,1)
def mincut(e):  # vertical seam through error e (h,w): returns mask 0/1, 1 = right of the seam
    h,w=e.shape; c=e.copy()
    for i in range(1,h):
        p=np.pad(c[i-1],1,constant_values=1e9); c[i]+=np.minimum(np.minimum(p[:-2],p[1:-1]),p[2:])
    m=np.zeros((h,w),np.float32); j=int(c[-1].argmin())
    for i in range(h-1,-1,-1):
        m[i,j:]=1
        if i: lo=max(0,j-1); j=lo+int(c[i-1,lo:j+2].argmin())
    return m
def quilt(src,size,b,ov,tries=14):
    """repeating tile of size x size. The canvas is filled block by block, wrapping round both edges."""
    H,W=src.shape[:2]; step=b-ov; n=size//step; size=n*step
    pen=np.zeros((H-b+1,W-b+1),np.float32); out=np.zeros((size,size,3),np.float32); done=np.zeros((size,size),np.float32)
    for i in range(n):
        for j in range(n):
            ys=(np.arange(b)+i*step)%size; xs=(np.arange(b)+j*step)%size
            tgt=out[np.ix_(ys,xs)]; ms=done[np.ix_(ys,xs)]
            if ms.sum()==0: y=rng.integers(0,H-b+1);x=rng.integers(0,W-b+1)
            else:
                m3=np.repeat(ms[...,None],3,2); e=cv2.matchTemplate(src,tgt,cv2.TM_SQDIFF,mask=m3); e=e+(np.median(e)-e.min())*pen; f=e.ravel(); k=np.argpartition(f,min(tries,f.size-1))[:tries]
                y,x=np.unravel_index(rng.choice(k),e.shape)
            yy,xx=np.ogrid[:H-b+1,:W-b+1]; pen+=np.exp(-((yy-y)**2+(xx-x)**2)/(2*(b*.35)**2)); blk=src[y:y+b,x:x+b]; a=np.ones((b,b),np.float32); err=((blk-tgt)**2).sum(2)
            if ms[b//2,0]: a[:,:ov]=np.minimum(a[:,:ov],mincut(err[:,:ov]))
            if ms[0,b//2]: a[:ov]=np.minimum(a[:ov],mincut(err[:ov].T).T)
            if ms[b//2,-1]: a[:,-ov:]=np.minimum(a[:,-ov:],mincut(err[:,-ov:][:,::-1])[:,::-1])
            if ms[-1,b//2]: a[-ov:]=np.minimum(a[-ov:],mincut(err[-ov:].T[:,::-1])[:,::-1].T)
            a=cv2.GaussianBlur(a,(0,0),.7); a=np.where(ms>0,a,1)[...,None]
            out[np.ix_(ys,xs)]=blk*a+tgt*(1-a); done[np.ix_(ys,xs)]=1
    return out
def thr(tile,hp=None):
    """rank map 0..1: ink goes down where the wanted darkness is above this value, so the real grain decides where ink sits"""
    g=cv2.cvtColor(tile,cv2.COLOR_BGR2GRAY)
    if hp: g=g-ndi.gaussian_filter(g,hp,mode='wrap')
    r=g.ravel().argsort().argsort().reshape(g.shape)/g.size; return r.astype(np.float32)
def palette(im,k=6):
    p=cv2.cvtColor(im,cv2.COLOR_BGR2LAB).reshape(-1,3); p=p[rng.choice(len(p),min(len(p),40000),False)]
    _,l,c=cv2.kmeans(p.astype(np.float32),k,None,(3,40,.1),4,cv2.KMEANS_PP_CENTERS); n=np.bincount(l.ravel(),minlength=k); o=n.argsort()[::-1]
    c=np.clip(cv2.cvtColor(c[None].astype(np.float32),cv2.COLOR_LAB2BGR)[0],0,1)
    return [{'hex':'#%02X%02X%02X'%tuple(int(round(v*255)) for v in c[i][::-1]),'share':round(float(n[i]/n.sum()),2)} for i in o]
def save(n,im): cv2.imwrite(O+'textures/'+n,(np.clip(im,0,1)*255).round().astype(np.uint8))
IDX=[]
def add(id,style,title,author,link,f,box,what,method,cats,**k):
    p=crop(f,*box); save('../patches/%s.png'%id,p)
    IDX.append(dict(id=id,style=style,source_picture=title,artist=author,link=C+link,license='Public domain',picture_file=f,picture_size='x'.join(map(str,load(f).shape[1::-1])),patch_box=box,extracted=what,method=method,suits=cats,**k)); print(id,flush=True); return p
def tile_entry(id,style,title,author,link,f,box,what,cats,flatten,size,b,ov,hp=None,threshold=True,pal=6):
    p=add(id,style,title,author,link,f,box,what,'extracted tile',cats)
    t=quilt(flat(p,flatten),size,b,ov); save(id+'_tile.png',t)
    e=IDX[-1]; e['tile']=id+'_tile.png'; e['tile_size']=t.shape[0]; e['scale']='1 picture pixel = 1 pixel in a 1080 wide post'
    if threshold: np.save(O+'textures/%s_thr.npy'%id,thr(t,hp).astype(np.float16)); save(id+'_thr.png',np.repeat(thr(t,hp)[...,None],3,2)); e['threshold_map']=id+'_thr.npy'
    e['palette']=palette(p,pal); return t
