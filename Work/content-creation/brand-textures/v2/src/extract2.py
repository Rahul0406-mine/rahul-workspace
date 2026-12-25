"""Second extraction: only the trait that makes each art different (surface, line, tile shape, tone steps, palette), never the subject."""
from tools import *; import tools
S=2  # tiles are kept at 2 pixels per post pixel
def patch(f,box,k=1.0):
    p=crop(f,*box); return p if k==1 else cv2.resize(p,None,fx=k,fy=k,interpolation=cv2.INTER_AREA if k<1 else cv2.INTER_CUBIC)
def make(id,f,box,k,flatten,size,b,ov,hp=None,pal=5,res=2,tries=14,pre=None):
    p=crop(f,*box); save('../patches/%s.png'%id,p); q=patch(f,box,k); q=pre(q) if pre else flat(q,flatten); t=quilt(q,size,b,ov,tries); save(id+'_tile.png',t)
    e=dict(id=id,picture_file=f,picture_size='x'.join(map(str,load(f).shape[1::-1])),patch_box=box,tile=id+'_tile.png',tile_size=t.shape[0],pixels_per_post_pixel=res,picture_scale=k,palette=palette(p,pal))
    if hp: np.save(O+'textures/%s_thr.npy'%id,thr(t,hp).astype(np.float16)); save(id+'_thr.png',np.repeat(thr(t,hp)[...,None],3,2)); e['threshold_map']=id+'_thr.npy'
    json.dump(e,open(O+'textures/%s.json'%id,'w'),indent=1); print(id,t.shape,[c['hex'] for c in e['palette']],flush=True); return t
def crackmask(q):
    g=cv2.cvtColor(q,cv2.COLOR_BGR2GRAY); g=cv2.GaussianBlur(g,(0,0),.7); d=cv2.morphologyEx(g,cv2.MORPH_BLACKHAT,cv2.getStructuringElement(2,(9,9))); d=np.clip((d-.022)/.075,0,1); lab,n=ndi.label(d>.25); sz=ndi.sum(d>.25,lab,range(n+1)); d=d*np.isin(lab,np.where(sz>40)[0])+0*d; return np.repeat(d[...,None],3,2).astype(np.float32)
def uncrack(q):
    g=cv2.GaussianBlur(cv2.cvtColor(q,cv2.COLOR_BGR2GRAY),(0,0),1); d=cv2.morphologyEx(g,cv2.MORPH_BLACKHAT,cv2.getStructuringElement(2,(13,13))); m=cv2.dilate((d>.035).astype(np.uint8),np.ones((9,9))); return flat(cv2.inpaint((q*255).astype(np.uint8),m,7,cv2.INPAINT_TELEA).astype(np.float32)/255,40)
def strip(id,f,runs,w,k=1.0,mode='ink'):
    """rectify a real stroke along its own path into a straight strip; alpha comes from how far the colour is from the ground beside it"""
    im=load(f); out=[]
    for pts in runs:
        P=np.array(pts,float); s=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]; n=int(s[-1]*k); u=np.linspace(0,s[-1],n); C=np.c_[np.interp(u,s,P[:,0]),np.interp(u,s,P[:,1])]; C=ndi.gaussian_filter1d(C,8*k,axis=0,mode='nearest'); T=np.gradient(C,axis=0); T/=np.hypot(*T.T)[:,None]; N=np.c_[-T[:,1],T[:,0]]; v=np.linspace(-w/2,w/2,int(w*k)); X=(C[:,None,0]+N[:,None,0]*v[None]).T.astype(np.float32); Y=(C[:,None,1]+N[:,None,1]*v[None]).T.astype(np.float32); r=cv2.remap(im,X,Y,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); out.append(np.clip(r,0,1))
    return out
if __name__=='__main__':
    want=sys.argv[1:]
    J=dict(
     vermeer_net=lambda:make('vermeer_net','vermeer-real-2.jpg',(1610,1900,370,420),1.0,20,600,150,34,res=1.4,pre=crackmask,tries=8),
     vermeer_dark=lambda:make('vermeer_dark','vermeer-real-2.jpg',(560,3050,760,760),1.0,40,800,200,44,tries=10),
     goya_grain=lambda:make('goya_grain','etching-aquatint-real-1.jpg',(260,700,560,560),.62,16,640,96,18,hp=12),
     goya_hatch=lambda:make('goya_hatch','etching-aquatint-real-2.jpg',(1420,3640,210,200),1.0,30,560,110,26,hp=22),
     mosaic_gold=lambda:make('mosaic_gold','mosaic-real-2.jpg',(330,760,420,420),.62,60,640,130,34,tries=8),
     fresco_plaster=lambda:make('fresco_plaster','fresco-real-1.jpg',(1500,330,330,300),1.0,40,832,150,34,tries=8,pre=uncrack),
     rinpa_leaf=lambda:make('rinpa_leaf','rinpa-gold-screen-real-2.jpg',(1010,30,240,360),1.25,40,768,192,44,tries=6),
     klimt_flake=lambda:make('klimt_flake','klimt-real-2.jpg',(200,620,400,540),1.0,40,720,144,30,hp=30),
     schiele_drag=lambda:make('schiele_drag','schiele-real-1.jpg',(760,960,560,520),1.0,60,864,216,54,hp=30,tries=8),
     print_red=lambda:make('print_red','hokusai-real-1.jpg',(1130,600,420,320),1.0,14,640,96,20),
     chalk_paper=lambda:make('chalk_paper','gesture-drawing-real-1.jpg',(20,270,210,200),1.0,14,560,64,14,res=1.2),
     leonardo_paper=lambda:make('leonardo_paper','leonardo-notebooks-real-1.jpg',(1290,1010,150,330),1.0,20,640,96,20),
     greek_clay=lambda:make('greek_clay','greek-vase-real-1.jpg',(620,1230,300,110),1.0,10,560,72,16),
     impasto=lambda:make('impasto','oil-impasto-real-1.jpg',(560,330,160,430),1.0,40,720,150,36,tries=8))
    for k in(want or J): J[k]()
