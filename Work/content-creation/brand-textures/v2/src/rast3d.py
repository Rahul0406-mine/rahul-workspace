"""Small software renderer for CC0 scans (Poly Haven): gives light, normals and position per pixel, so inks can follow the form."""
import numpy as np,trimesh,cv2,glob,sys,os,json
from numba import njit
MD=os.environ.get('MODELS','/home/claude/zuujis-cc0/polyhaven-models-decor-and-art')
@njit(cache=True)
def zbuf(P,F,h,w):
    Z=np.full((h,w),-1e9,np.float32)
    for f in range(len(F)):
        a,b,c=P[F[f,0]],P[F[f,1]],P[F[f,2]];d=(b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
        if abs(d)<1e-9:continue
        x0=max(0,int(np.floor(min(a[0],b[0],c[0]))));x1=min(w-1,int(np.ceil(max(a[0],b[0],c[0]))));y0=max(0,int(np.floor(min(a[1],b[1],c[1]))));y1=min(h-1,int(np.ceil(max(a[1],b[1],c[1]))))
        for y in range(y0,y1+1):
            for x in range(x0,x1+1):
                v=((x-a[0])*(c[1]-a[1])-(y-a[1])*(c[0]-a[0]))/d;q=((b[0]-a[0])*(y-a[1])-(b[1]-a[1])*(x-a[0]))/d;u=1-v-q
                if u<-1e-4 or v<-1e-4 or q<-1e-4:continue
                z=u*a[2]+v*b[2]+q*c[2]
                if z>Z[y,x]:Z[y,x]=z
    return Z
@njit(cache=True)
def attr(P,F,A,h,w):
    Z=np.full((h,w),-1e9,np.float32);n=A.shape[2];O=np.zeros((h,w,n),np.float32)
    for f in range(len(F)):
        a,b,c=P[F[f,0]],P[F[f,1]],P[F[f,2]];d=(b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
        if d<=1e-9:continue
        x0=max(0,int(np.floor(min(a[0],b[0],c[0]))));x1=min(w-1,int(np.ceil(max(a[0],b[0],c[0]))));y0=max(0,int(np.floor(min(a[1],b[1],c[1]))));y1=min(h-1,int(np.ceil(max(a[1],b[1],c[1]))))
        for y in range(y0,y1+1):
            for x in range(x0,x1+1):
                v=((x-a[0])*(c[1]-a[1])-(y-a[1])*(c[0]-a[0]))/d;q=((b[0]-a[0])*(y-a[1])-(b[1]-a[1])*(x-a[0]))/d;u=1-v-q
                if u<-1e-4 or v<-1e-4 or q<-1e-4:continue
                z=u*a[2]+v*b[2]+q*c[2]
                if z>Z[y,x]:
                    Z[y,x]=z
                    for k in range(n):O[y,x,k]=u*A[f,0,k]+v*A[f,1,k]+q*A[f,2,k]
    return Z,O
def rot(ax,t):
    c,s=np.cos(t),np.sin(t);return np.array({'x':[[1,0,0],[0,c,-s],[0,s,c]],'y':[[c,0,s],[0,1,0],[-s,0,c]],'z':[[c,-s,0],[s,c,0],[0,0,1]]}[ax])
def nz(v):return v/np.maximum(np.linalg.norm(v,axis=-1,keepdims=True),1e-9)
def render(name,h=1500,yaw=0,pitch=0,light=(-.7,.75,.6),bump=1.,crop=None,ao=40,fill=.18):
    g=(glob.glob(f'{MD}/{name}/2k/*.gltf')+glob.glob(f'{MD}/{name}/1k/*.gltf'))[0];s=trimesh.load(g,process=False);geo=list(s.geometry.values());V=[];Fc=[];UV=[];N=[];off=0;tex=None
    for nd in s.graph.nodes_geometry:
        M,gn=s.graph[nd];m=s.geometry[gn];v=trimesh.transform_points(m.vertices,M);V.append(v);Fc.append(m.faces+off);off+=len(v);UV.append(m.visual.uv if m.visual.uv is not None else np.zeros((len(v),2)));N.append(m.vertex_normals@M[:3,:3].T);tex=m.visual.material
    V=np.concatenate(V);F=np.concatenate(Fc).astype(np.int64);UV=np.concatenate(UV);N=nz(np.concatenate(N))
    R=rot('x',np.radians(pitch))@rot('y',np.radians(yaw));V=V@R.T;N=N@R.T
    if crop:lo,hi=crop;yy=(V[:,1]-V[:,1].min())/np.ptp(V[:,1]);k=(yy[F]>=lo).any(1)&(yy[F]<=hi).any(1);F=F[k]
    U=V[np.unique(F)];mn,mx=U.min(0),U.max(0);pad=.03;sc=h*(1-2*pad)/(mx[1]-mn[1]);w=int((mx[0]-mn[0])*sc+2*pad*h)
    P=np.stack([(V[:,0]-mn[0])*sc+pad*h,h-((V[:,1]-mn[1])*sc+pad*h),V[:,2]*sc],1).astype(np.float32)
    F2=F[:,[0,2,1]] # y is flipped
    e1=V[F2[:,1]]-V[F2[:,0]];e2=V[F2[:,2]]-V[F2[:,0]];d1=UV[F2[:,1]]-UV[F2[:,0]];d2=UV[F2[:,2]]-UV[F2[:,0]];r=d1[:,0]*d2[:,1]-d2[:,0]*d1[:,1];r=np.where(abs(r)<1e-12,1e-12,r)[:,None]
    T=nz((e1*d2[:,1:2]-e2*d1[:,1:2])/r);Bt=nz((e2*d1[:,0:1]-e1*d2[:,0:1])/r)
    A=np.concatenate([N[F2],UV[F2],V[F2]*sc,np.repeat(T[:,None],3,1),np.repeat(Bt[:,None],3,1)],2).astype(np.float32)
    Z,O=attr(P,F2,A,h,w);mask=Z>-1e8;n=nz(O[...,:3]);uv=O[...,3:5];pos=O[...,5:8]
    nm=tex.normalTexture;al=tex.baseColorTexture;samp=lambda im,k:(lambda t:cv2.remap(t,(uv[...,0]%1*(t.shape[1]-1)).astype(np.float32),((1-uv[...,1])%1*(t.shape[0]-1)).astype(np.float32),cv2.INTER_LINEAR))(np.asarray(im.convert(k),np.float32)/255)
    if nm is not None and bump:
        q=samp(nm,'RGB')*2-1;t=nz(O[...,8:11]-n*(O[...,8:11]*n).sum(-1,keepdims=True));bt=nz(O[...,11:14]);n2=nz(t*q[...,:1]*bump+bt*q[...,1:2]*bump+n*np.maximum(q[...,2:3],.05));n=np.where(np.isfinite(n2),n2,n)
    alb=samp(al,'L') if al is not None else np.ones((h,w),np.float32)
    cen=np.array([w/2,h/2,(mn[2]+mx[2])/2*sc],np.float32)
    def vis(L,res=700,bias=.012):
        L=nz(np.array(L,float));up=np.array([0,1.,0]) if abs(L[1])<.95 else np.array([1.,0,0]);a=nz(np.cross(up,L));b=np.cross(L,a);B=np.stack([a,b,L]);Q=(V*sc)@B.T;l,u=Q.min(0),Q.max(0);k=res/max(u[0]-l[0],u[1]-l[1])
        S=zbuf(np.stack([(Q[:,0]-l[0])*k,(Q[:,1]-l[1])*k,Q[:,2]],1).astype(np.float32),F,res+1,res+1);q=pos@B.T;zz=cv2.remap(S,((q[...,0]-l[0])*k).astype(np.float32),((q[...,1]-l[1])*k).astype(np.float32),cv2.INTER_NEAREST);return (q[...,2]>=zz-bias*h).astype(np.float32)
    L=nz(np.array(light,float));sh=cv2.GaussianBlur(vis(L,1400),(0,0),h/420);key=np.clip((n@L),0,1)*sh
    rg=np.random.default_rng(1);oc=np.zeros((h,w),np.float32);W=1e-6
    for i in range(ao):
        z=(i+.5)/ao;ph=i*2.39996;s_=np.sqrt(1-z*z);d=np.array([s_*np.cos(ph),s_*np.sin(ph),z]);c=np.clip(n@d,0,1);oc+=c*vis(d,320,.02);W+=z
    oc=cv2.GaussianBlur(oc/W,(0,0),h/500);V_=np.array([0,0,1.]);Hf=nz(L+V_);sp=np.clip(n@Hf,0,1)**28*sh
    tone=key*.86+oc*fill*2.0+sp*.12;return dict(mask=mask.astype(np.float32),tone=np.clip(tone*mask,0,1.3).astype(np.float32),n=n.astype(np.float32),pos=pos.astype(np.float32),alb=alb.astype(np.float32),ao=oc.astype(np.float32),uv=uv,depth=Z)
JOBS=dict(bust=('marble_bust_01',dict(yaw=-28,pitch=4,light=(-.75,.6,.55))),bust_r=('marble_bust_01',dict(yaw=32,pitch=3,light=(.75,.65,.5))),horse=('horse_statue_01',dict(yaw=62,pitch=6,light=(-.6,.8,.6))),lion=('lion_head',dict(yaw=-24,pitch=4,light=(-.7,.75,.6))),vase=('brass_vase_03',dict(yaw=20,pitch=10,light=(-.75,.6,.55))),statue=('gothic_statue',dict(yaw=0,pitch=4)),clock=('wall_clock',dict(yaw=-18,pitch=10)),bull=('bull_head',dict(yaw=-30,pitch=4)))
if __name__=='__main__':
    os.makedirs('/home/claude/bt/r',exist_ok=True)
    for k in sys.argv[1:]:
        n,a=JOBS[k];r=render(n,**a);np.savez('/home/claude/bt/r/'+k+'.npz',**r);t=r['tone'];cv2.imwrite(f'/home/claude/bt/r/{k}.png',(np.clip(t+(1-r['mask'])*.5,0,1)**(1/1.6)*255).astype(np.uint8));print(k,t.shape,t[r['mask']>0].mean())
