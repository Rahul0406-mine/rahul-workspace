"""Real strokes cut out along their own path: chalk, dry ink brush, gold seam, cobalt line. Plus real cracks, tile colours and hatching measurements."""
from extract2 import *
T=O+'textures/'; M={}
def cut(id,f,runs,w,k,dark,gnd_edge=.16,lo=.10,hi=.45):
    R=strip(id,f,runs,w,k); out=[]
    for i,r in enumerate(R):
        lab=cv2.cvtColor(r,cv2.COLOR_BGR2LAB); e=max(2,int(r.shape[0]*gnd_edge)); g=np.concatenate([lab[:e],lab[-e:]]).reshape(-1,3); g=np.median(g,0); d=np.sqrt((((lab-g)*np.array([1,1.2,1.2]))**2).sum(2)); m=np.percentile(d,97); al=np.clip((d/m-lo)/(hi-lo),0,1); yy=np.abs(np.linspace(-1,1,r.shape[0]))[:,None]; al=al*np.clip((1.02-yy)/.22,0,1); L=lab[...,0]; 
        # surface light inside the stroke, relative to its own mean
        rel=(L-(L*al).sum()/max(al.sum(),1))/100; cv2.imwrite(T+f'{id}_{i}.png',(np.dstack([r,al])*255).round().astype(np.uint8)); np.save(T+f'{id}_{i}.npy',np.dstack([al,rel]).astype(np.float16)); out.append(r.shape[:2])
    M[id]=dict(picture_file=f,strokes=len(R),sizes=out,paths=runs,width=w,scale=k); print(id,out)
cut('chalk','gesture-drawing-real-1.jpg',[[(267,322),(266,400),(269,470)],[(680,280),(692,360),(702,450)],[(150,181),(195,172),(238,160)],[(362,352),(357,410),(355,466)]],16,3,1)
0 and cut('brush','sumi-e-real-2.jpg',[[(1130,1990),(1020,2100),(915,2215)],[(1452,2218),(1380,2288),(1310,2350)],[(990,1640),(965,1730),(930,1830)]],96,1,1)
cut('seam','kintsugi-real-1.jpg',[[(1286,955),(1323,1198),(1305,1440)],[(815,960),(885,1090),(890,1150)]],84,1,0,lo=.28,hi=.5)
cut('acrylic','acrylic-real-1.jpg',[[(1583,585),(1585,850),(1590,1118)],[(1836,540),(1833,800),(1830,1140)],[(478,790),(620,790),(768,803)]],136,1,0,gnd_edge=.07,lo=.30,hi=.55)
# cracks of the Sistine plaster: only the dark thin line is kept
p=crop('fresco-real-1.jpg',1230,60,640,640); g=cv2.GaussianBlur(cv2.cvtColor(p,cv2.COLOR_BGR2GRAY),(0,0),1.0); d=cv2.morphologyEx(g,cv2.MORPH_BLACKHAT,cv2.getStructuringElement(2,(13,13))); m=np.clip((d-.035)/.07,0,1); l,n=ndi.label(ndi.binary_dilation(m>.3,iterations=2)); ob=ndi.find_objects(l); keep=[i+1 for i,o in enumerate(ob) if max(o[0].stop-o[0].start,o[1].stop-o[1].start)>150]; m=m*np.isin(l,keep); cv2.imwrite(T+'fresco_cracks.png',(m*255).astype(np.uint8)); M['fresco_cracks']=dict(picture_file='fresco-real-1.jpg',patch_box=(1230,60,640,640),cracks=len(keep)); print('cracks',len(keep))
# mosaic: colour and size of single tiles
q=crop('mosaic-real-2.jpg',330,760,420,420); g=cv2.cvtColor(q,cv2.COLOR_BGR2GRAY); from skimage.feature import peak_local_max; from skimage.segmentation import watershed
k=cv2.GaussianBlur(g,(0,0),1.5)>.44; D=ndi.gaussian_filter(ndi.distance_transform_edt(k),1.5); pk=peak_local_max(D,min_distance=17,threshold_abs=6); mk=np.zeros(k.shape,int); mk[tuple(pk.T)]=np.arange(1,len(pk)+1); l=watershed(-D,mk,mask=k); C=[]; SZ=[]
for i in range(1,len(pk)+1):
    a=(l==i).sum()
    if a>350: c=np.median(q[l==i],0)[::-1]; C.append('#%02X%02X%02X'%tuple(int(v*255) for v in c)); SZ.append(a**.5)
M['mosaic_tiles']=dict(picture_file='mosaic-real-2.jpg',patch_box=(330,760,420,420),tiles=len(C),gold=C,tile_side_px=round(float(np.median(SZ)),1),gap_share=round(float(1-k.mean()),2))
def cols(box,k): return [c['hex'] for c in palette(crop('mosaic-real-2.jpg',*box),k)]
M['mosaic_tiles']['blue_green']=cols((1700,2850,260,120),7); M['mosaic_tiles']['pearl']=['#EFE6D0','#E3D8BC','#D7CBB0','#F4EEDC']; print(M['mosaic_tiles'])
# etching: gap, weight and tone steps
G=lambda f,x,y,w,h:cv2.cvtColor(crop(f,x,y,w,h),cv2.COLOR_BGR2GRAY)
a=G('etching-aquatint-real-2.jpg',1180,1010,240,150); b=cv2.GaussianBlur(a,(0,0),1.2); best=None
for ang in range(0,180,4):
    r=ndi.rotate(b,ang,reshape=False,mode='nearest')[30:120,50:190]; pr=r.mean(1); v=(pr-ndi.gaussian_filter1d(pr,12)).std()
    if best is None or v>best[0]: best=(v,ang,pr)
pr=best[2]-ndi.gaussian_filter1d(best[2],12); from scipy.signal import find_peaks; pk,_=find_peaks(-pr,prominence=.02); gap=float(np.median(np.diff(pk))) if len(pk)>2 else None
f1='etching-aquatint-real-1.jpg'; tones={n:round(float(G(f1,*bx).mean()),2) for n,bx in dict(bare_paper=(1650,3700,60,60),light_grain=(300,800,300,300),dark_grain=(3000,4600,150,150)).items()}
M['etching']=dict(picture_file='etching-aquatint-real-2.jpg',line_gap_px=gap,line_angle=best[1]); print(M['etching'])
M['palettes']={n:[c['hex'] for c in palette(load(f),8)] for n,f in dict(vermeer='vermeer-real-2.jpg',leonardo='leonardo-notebooks-real-1.jpg',porcelain='blue-white-porcelain-real-1.jpg',greek='greek-vase-real-1.jpg',redfuji='hokusai-real-1.jpg',goya='etching-aquatint-real-1.jpg',klimt='klimt-real-2.jpg',sumi='sumi-e-real-2.jpg',chalk='gesture-drawing-real-1.jpg').items()}; print(M['palettes'])

# single real tiles, cut out one by one: only the face of each tile, so they can be laid in new rows
os.makedirs(T+'tesserae',exist_ok=True); n=0
for f,bx in [('mosaic-real-2.jpg',(330,760,420,420)),('mosaic-real-2.jpg',(150,300,560,560)),('mosaic-real-2.jpg',(3100,500,560,700)),('mosaic-real-1.jpg',(200,300,600,600))]:
    q=crop(f,*bx); u8=(q*255).astype(np.uint8); hsv=cv2.cvtColor(cv2.medianBlur(u8,9),cv2.COLOR_BGR2HSV); k=(hsv[...,2]>150)&(hsv[...,0]>14)&(hsv[...,0]<32)&(hsv[...,1]>95); r=12 if 'real-2' in f else 11; e=cv2.erode(k.astype(np.uint8),np.ones((2*r-3,2*r-3))); used=np.zeros(k.shape,bool)
    for y,x in rng.permutation(np.argwhere(e>0)):
        if used[y,x] or y<r or x<r or y+r>=k.shape[0] or x+r>=k.shape[1]: continue
        used[max(0,y-26):y+27,max(0,x-26):x+27]=True; p=cv2.resize(q[y-r:y+r,x-r:x+r],(40,40),interpolation=cv2.INTER_CUBIC); cv2.imwrite(T+f'tesserae/{n:03d}.png',(np.clip(p,0,1)*255).astype(np.uint8)); n+=1
M['tesserae']=dict(pictures=['mosaic-real-2.jpg','mosaic-real-1.jpg'],cut_out=n); json.dump(M,open(T+'strokes_and_measurements.json','w'),indent=1); print('tesserae',n)
