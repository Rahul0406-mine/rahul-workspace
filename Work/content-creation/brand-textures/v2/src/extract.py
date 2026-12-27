"""Pull reusable textures out of the real style pictures.
crop -> flatten lighting -> quilt into a repeating tile (Efros & Freeman quilting, wrapped) -> save tile, threshold map, palette, measurements."""
import cv2, numpy as np, json, os, sys
from scipy import ndimage as ndi
A='/home/claude/rahul-workspace/Work/content-creation/style-library/images/art/'
O='/mnt/project-files/brand-textures/'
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
S='Georges Seurat'
tile_entry('conte','Pencil and charcoal','The walking man (Georges seurat en marche022300)',S,'Georges_seurat_en_marche022300).jpg','pencil-charcoal-2.jpg',(34,604,130,380),'crayon grain on ribbed paper, as a map of where ink sits at every darkness',['Lines','Marks and signs','Shapes','Pictures and figures'],18,416,64,12,hp=14)
tile_entry('litho','Belle Epoque poster','Divan Japonais, 1893','Henri de Toulouse-Lautrec','Henri_de_Toulouse-Lautrec_-_Divan_Japonais_-_Google_Art_Project.jpg','belle-epoque-poster-1.jpg',(232,684,140,64),'grey litho crayon spatter',['Screens and devices','Text groups','Surface effects'],10,416,64,12,hp=8)
tile_entry('signac','Pointillism','The Port of Saint-Tropez, 1901','Paul Signac','Paul_Signac_-_The_Port_of_Saint-Tropez_-_Google_Art_Project.jpg','pointillism-2.jpg',(15,10,560,120),'sky dabs in pink, aqua and cream',['Shapes','Surface effects','Chart pieces'],30,416,64,14,threshold=True)
tile_entry('signac_water','Pointillism','The Port of Saint-Tropez, 1901','Paul Signac','Paul_Signac_-_The_Port_of_Saint-Tropez_-_Google_Art_Project.jpg','pointillism-2.jpg',(235,445,320,132),'evening light on water, pink, gold and blue dabs',['Shapes','Chart pieces'],30,416,64,14)
tile_entry('munch','Edvard Munch','The Scream, 1893','Edvard Munch','Edvard_Munch,_1893,_The_Scream,_oil,_tempera_and_pastel_on_cardboard,_91_x_73_cm,_National_Gallery_of_Norway.jpg','expressionism-2.jpg',(180,30,440,210),'long dry paint streaks of the sky',['Surface effects','Shapes'],40,416,104,24)
tile_entry('vangogh','Post-Impressionism','The Starry Night, 1889','Vincent van Gogh','Van_Gogh_-_Starry_Night_-_Google_Art_Project.jpg','post-impressionism-1.jpg',(400,150,270,220),'thick separate strokes of the swirl',['Shapes','Surface effects'],40,416,104,26)
tile_entry('canvas','Suprematism','Supremus 55, 1916','Kazimir Malevich','Supremus_55_(Malevich,_1916).jpg','suprematism-2.jpg',(8,395,80,100),'aged cream canvas, weave and stains',['Surface effects','Boxes and labels'],14,416,64,14)
tile_entry('redon_dark','Surrealism (an 1882 print)','The Eye, Like a Strange Balloon, 1882','Odilon Redon','To_Edgar_Poe_(The_Eye,_Like_a_Strange_Balloon,_Mounts_toward_Infinity)_(A_Edgar_Poe_(L%27oeil,_comme_un_ballon_bizarre_se_dirige_vers_l%27infini))_LACMA_AC1997.14.1.1.jpg','surrealism-2.jpg',(360,714,210,80),'black crayon ground with small light scratches',['Surface effects','Screens and devices','Text'],16,416,64,12,hp=12)
tile_entry('redon_pale','Surrealism (an 1882 print)','The Eye, Like a Strange Balloon, 1882','Odilon Redon','To_Edgar_Poe_(The_Eye,_Like_a_Strange_Balloon,_Mounts_toward_Infinity)_(A_Edgar_Poe_(L%27oeil,_comme_un_ballon_bizarre_se_dirige_vers_l%27infini))_LACMA_AC1997.14.1.1.jpg','surrealism-2.jpg',(90,90,150,140),'soft crayon tone on pale paper',['Surface effects'],24,416,72,14,hp=18)
tile_entry('redon_sky','Surrealism (an 1882 print)','The Eye, Like a Strange Balloon, 1882','Odilon Redon','To_Edgar_Poe_(The_Eye,_Like_a_Strange_Balloon,_Mounts_toward_Infinity)_(A_Edgar_Poe_(L%27oeil,_comme_un_ballon_bizarre_se_dirige_vers_l%27infini))_LACMA_AC1997.14.1.1.jpg','surrealism-2.jpg',(70,592,620,96),'crayon tone of the sky, as a map of where ink sits at every darkness',['Shapes','Pictures and figures','Chart pieces','Surface effects'],12,416,64,14,hp=12)
tile_entry('redon_scratch','Surrealism (an 1882 print)','The Eye, Like a Strange Balloon, 1882','Odilon Redon','To_Edgar_Poe_(The_Eye,_Like_a_Strange_Balloon,_Mounts_toward_Infinity)_(A_Edgar_Poe_(L%27oeil,_comme_un_ballon_bizarre_se_dirige_vers_l%27infini))_LACMA_AC1997.14.1.1.jpg','surrealism-2.jpg',(395,851,290,62),'loose dark scratches over light',['Surface effects','Screens and devices'],16,420,56,14,hp=14)
tile_entry('blockprint','Ukiyo-e','The Great Wave, about 1830','Katsushika Hokusai','Tsunami_by_hokusai_19th_century.jpg','ukiyo-e-1.jpg',(610,30,250,110),'printed paper: fibre and wood grain of the pale sky',['Boxes and labels','Chart pieces'],5,416,48,12,hp=8)
# --- sprites
def sprites(id,style,title,author,link,f,box,what,cats,mask,amin,amax,elong=0,smax=999):
    p=add(id,style,title,author,link,f,box,what,'extracted sprites',cats); m=mask(p); n,l,st,ce=cv2.connectedComponentsWithStats(m.astype(np.uint8),connectivity=4)
    os.makedirs(O+'textures/'+id,exist_ok=True); out=[]
    for k in range(1,n):
        x,y,w,h,a=st[k]
        if not(amin<=a<=amax) or x<=1 or y<=1 or x+w>=p.shape[1]-1 or y+h>=p.shape[0]-1 or w<elong*h or h>smax: continue
        x0,y0,x1,y1=x-2,y-2,x+w+2,y+h+2; x0=max(x0,0);y0=max(y0,0)
        al=cv2.GaussianBlur((l[y0:y1,x0:x1]==k).astype(np.float32),(0,0),.6); im=p[y0:y1,x0:x1]; core=al>.75
        if core.sum()<8: continue
        # bleed the dab's own colour outward so no ground colour stays on the rim
        idx=ndi.distance_transform_edt(~core,return_distances=False,return_indices=True); im=im[idx[0],idx[1]]
        cv2.imwrite(O+'textures/%s/%03d.png'%(id,len(out)),(np.dstack([im,np.clip(al,0,1)])*255).round().astype(np.uint8)); out.append([int(w),int(h)])
    IDX[-1].update(sprites=len(out),sprite_folder=id,typical_size=[int(v) for v in np.median(out,0)] if out else None,palette=palette(p[m>0][None] if (m>0).sum()>50 else p,5)); print(' ',len(out),IDX[-1]['typical_size'])
def chroma(p): l=cv2.cvtColor(p,cv2.COLOR_BGR2LAB); return l,np.hypot(l[...,1],l[...,2])
def derain(p):
    l,c=chroma(p); return ndi.binary_opening(c>26,iterations=1)
sprites('derain','Fauvism','Charing Cross Bridge, 1906','Andre Derain','Derain_CharingCrossBridge.png','fauvism-1.jpg',(560,480,390,290),'single paint dabs cut out one by one',['Marks and signs','Numbers and progress','Lines'],derain,60,900,1.3,24)
def monet(p):
    l,c=chroma(p); bg=cv2.medianBlur((p*255).astype(np.uint8),31).astype(np.float32)/255; d=l-cv2.cvtColor(bg,cv2.COLOR_BGR2LAB); return ndi.binary_opening(np.sqrt((d**2).sum(2))>13)
sprites('monet','Impressionism','Impression, Sunrise, 1872','Claude Monet','Monet_-_Impression,_Sunrise.jpg','impressionism-1.jpg',(480,420,440,300),'single water strokes in teal and orange',['Marks and signs','Lines'],monet,45,700,2,14)
def foam(p):
    l,c=chroma(p); return (l[...,0]>72)&(c<30)
sprites('foam','Ukiyo-e','The Great Wave, about 1830','Katsushika Hokusai','Tsunami_by_hokusai_19th_century.jpg','ukiyo-e-1.jpg',(180,130,200,280),'white foam dots on the dark blue',['Shapes','Numbers and progress'],foam,4,120)
# --- rain lines: measure and cut
p=add('rain','Ukiyo-e','Sudden Shower over Shin-Ohashi Bridge, 1857','Utagawa Hiroshige','Hiroshige_Atake_sous_une_averse_soudaine.jpg','ukiyo-e-2.jpg',(50,70,540,330),'thin ruled rain lines, cut as a mask and measured','extracted mask and measurements',['Connectors','Surface effects'])
g=cv2.cvtColor(p,cv2.COLOR_BGR2GRAY); bh=ndi.grey_closing(g,size=(1,9))-g; m=ndi.gaussian_filter1d(bh,3,axis=0); mk=np.clip((m-.05)/.10,0,1); save('rain_mask.png',np.repeat(mk[...,None],3,2))
rows=[np.diff(np.where(np.diff((mk[y]>.5).astype(int))==1)[0]) for y in range(20,300,5)]; wd=[(mk[y]>.5).sum()/max(1,(np.diff((mk[y]>.5).astype(int))==1).sum()) for y in range(20,300,5)]
IDX[-1].update(mask='rain_mask.png',measured=dict(line_gap_px=round(float(np.median(np.concatenate(rows))),1),line_width_px=round(float(np.median(wd)),1)),palette=palette(p,5)); print(IDX[-1]['measured'])
# --- banknote engraving: spacing, weight, tone steps
p=add('banknote','Engraving','US five dollar note, series 2003A','Bureau of Engraving and Printing','US_$5_series_2003A_obverse.jpg','engraving-2.jpg',(372,92,170,190),'line spacing, line weight at each tone, colours','measured, then drawn',['Lines','Pictures and figures','Boxes and labels','Numbers and progress','Chart pieces'])
G=cv2.cvtColor(load('engraving-2.jpg'),cv2.COLOR_BGR2GRAY)
def spacing(x,y,w,h,ax):
    q=G[y:y+h,x:x+w]; q=q-ndi.gaussian_filter(q,4); f=np.abs(np.fft.rfft(q-q.mean(ax,keepdims=True),n=1024,axis=ax))**2; s=f.mean(1-ax); fr=np.fft.rfftfreq(1024); ok=(fr>1/8)&(fr<1/2.05); k=np.where(ok)[0][s[ok].argmax()]; return 1/fr[k], float(s[k]/s[ok].mean())
bg=spacing(500,130,30,64,0); fh=spacing(395,92,24,24,0)
q=G[90:150,520:610]; IDX[-1].update(measured=dict(background_line_gap_px=round(float(bg[0]),2),forehead_line_gap_px=round(float(fh[0]),2),peak=round(bg[1],1),paper=round(float(np.percentile(q,95)),2),ink=round(float(np.percentile(G[60:330,350:560],1)),2)),palette=palette(load('engraving-2.jpg'),6)); D=lambda x,y,w,h:round(float(np.clip((.88-G[y:y+h,x:x+w].mean())/.78,0,1)),2); IDX[-1]['measured'].update(ink_share_forehead=D(395,92,24,24),ink_share_background=D(500,130,30,64),ink_share_cheek_shadow=D(378,210,14,16),note='lines are only 2 to 3 pixels apart in this file, too fine to cut out, so gap and weight are measured and the lines are drawn'); print(IDX[-1]['measured'])
# --- palettes only
for id,style,t,a,l,f in [('raphael','Renaissance','The School of Athens, 1511','Raphael','%22The_School_of_Athens%22_by_Raffaello_Sanzio_da_Urbino.jpg','renaissance-1.jpg'),('vaneyck','Renaissance','The Arnolfini Portrait, 1434','Jan van Eyck','Van_Eyck_-_Arnolfini_Portrait.jpg','renaissance-2.jpg'),('hokusai_pal','Ukiyo-e','The Great Wave, about 1830','Katsushika Hokusai','Tsunami_by_hokusai_19th_century.jpg','ukiyo-e-1.jpg'),('lautrec_pal','Belle Epoque poster','Divan Japonais, 1893','Henri de Toulouse-Lautrec','Henri_de_Toulouse-Lautrec_-_Divan_Japonais_-_Google_Art_Project.jpg','belle-epoque-poster-1.jpg')]:
    im=load(f); h,w=im.shape[:2]; add(id,style,t,a,l,f,(w//4,h//4,w//2,h//2),'colours only','sampled palette',['Colour for a whole set']); IDX[-1]['palette']=palette(im,8); print([c['hex'] for c in IDX[-1]['palette']])
json.dump(IDX,open(O+'textures/index.json','w'),indent=1,ensure_ascii=False)
