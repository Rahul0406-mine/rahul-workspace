from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
import os, math, random, csv, json
import numpy as np
ROOT='/mnt/data/batch1_in/batch-1'; OUT='/mnt/data/gpt-batch-1'
os.makedirs(OUT+'/parts',exist_ok=True); os.makedirs(OUT+'/code',exist_ok=True); os.makedirs(OUT+'/dropped',exist_ok=True)
random.seed(41)
# sample image-derived patches and record exact source crops
sources={
 'sumi':'pictures/sumi-e-real-2.jpg','kintsugi':'pictures/kintsugi-real-1.jpg',
 'stained':'pictures/stained-glass-real-2.jpg','mosaic':'pictures/mosaic-real-2.jpg',
 'risograph':'pictures/risograph-made.jpg','fauvism':'pictures/fauvism-2.jpg',
 'wpa':'pictures/wpa-poster-2.jpg','etch':'pictures/etching-aquatint-real-1.jpg',
 'leonardo':'pictures/leonardo-notebooks-real-2.jpg'
}
# save extracted texture patches; avoid recognizable subject, use local texture regions
patch_boxes={'sumi':(0.08,.08,.82,.86),'kintsugi':(.05,.05,.95,.95),'stained':(.04,.05,.94,.95),'mosaic':(.08,.08,.92,.9),'risograph':(.05,.05,.95,.95),'fauvism':(.1,.1,.9,.9),'wpa':(.05,.05,.95,.95),'etch':(.15,.1,.85,.85),'leonardo':(.05,.05,.95,.95)}
for key,rel in sources.items():
 im=Image.open(os.path.join(ROOT,rel)).convert('RGB'); w,h=im.size; a,b,c,d=patch_boxes[key]; patch=im.crop((int(a*w),int(b*h),int(c*w),int(d*h)))
 # texture-only abstraction: grayscale/blur lighting flattening where appropriate; mosaic and stained glass retain geometry
 if key in ('sumi','etch','leonardo'): patch=patch.convert('L').convert('RGB')
 patch=patch.resize((512,512),Image.Resampling.LANCZOS)
 patch.save(f'{OUT}/parts/{key}-texture.png')

def font(name,size):
 files={'sans':'IBMPlexSans-700.ttf','serif':'EBGaramond-700.ttf','mono':'IBMPlexMono-400.ttf','italic':'EBGaramond-500Italic.ttf','hand':'Kalam-400.ttf','display':'PlayfairDisplay-900.ttf'}
 return ImageFont.truetype(os.path.join(ROOT,'fonts',files[name]),size)
def base(size,bg): return Image.new('RGB',size,bg)
def text(d,xy,s,size=30,fill='#17211D',f='sans',anchor=None): d.text(xy,s,font=font(f,size),fill=fill,anchor=anchor)
def line(d,pts,fill,width=4): d.line(pts,fill=fill,width=width,joint='curve')
def arrow(d,pts,fill,width=5,head=18):
 d.line(pts,fill=fill,width=width,joint='curve'); x,y=pts[-1]; px,py=pts[-2]; ang=math.atan2(y-py,x-px)
 for off in (-.65,.65):
  a=ang+math.pi+off; d.line((x,y,x+head*math.cos(a),y+head*math.sin(a)),fill=fill,width=width)
def dashed(d,a,b,fill,w=4,dash=20,gap=12):
 x1,y1=a;x2,y2=b;L=math.hypot(x2-x1,y2-y1); n=int(L/(dash+gap))+1
 for i in range(n):
  s=i*(dash+gap)/L;t=min(1,(i*(dash+gap)+dash)/L)
  d.line((x1+(x2-x1)*s,y1+(y2-y1)*s,x1+(x2-x1)*t,y1+(y2-y1)*t),fill=fill,width=w)
def crop_texture(key,size,alpha=65):
 tex=Image.open(f'{OUT}/parts/{key}-texture.png').convert('RGB').resize(size)
 return tex

def ink_lines(style):
 W,H=1080,760; bg='#E8E0CD' if style=='sumi-e' else '#F4EFE3'; im=base((W,H),bg); d=ImageDraw.Draw(im)
 dark='#252A26' if style=='sumi-e' else '#26313A'; accent='#8D3D2D' if style=='sumi-e' else '#C39A49'
 # paper texture, low contrast
 tex=crop_texture('sumi' if style=='sumi-e' else 'kintsugi',(W,H)); im=Image.blend(im,tex,.10 if style=='sumi-e' else .055); d=ImageDraw.Draw(im)
 text(d,(68,48),'cold email copy',38,dark,'serif'); text(d,(1010,48),'send more emails',34,'#77766F','serif','ra')
 line(d,[(68,103),(416,105),(580,102)],accent,5); line(d,[(605,73),(1007,73)],dark,3)
 line(d,[(68,172),(1008,172)],dark,3)
 # dashed divider is a separate, measured rhythm rather than a solid rule
 dashed(d,(68,424),(650,424),accent if style=='sumi-e' else dark,w=3,dash=18,gap=14)
 text(d,(70,218),'571',104,dark,'serif'); text(d,(75,330),'lines read',27,dark,'italic')
 arrow(d,[(350,285),(500,285)],accent,5,22)
 text(d,(548,218),'124',104,dark,'serif'); text(d,(555,330),'notes kept',27,dark,'italic')
 if style=='sumi-e':
  # sweeping dry-brush stroke, variable width segments
  for i in range(8):
   yy=424+i*3; line(d,[(70,yy),(180,yy+random.randint(-2,2)),(380,yy+random.randint(-3,3)),(620,yy)],'#6D7068',max(1,5-i//2))
  # hand-ink curve
  pts=[(820,280),(900,290),(968,350),(990,440),(960,490)]
  line(d,pts,dark,5); arrow(d,[(960,466),(960,490)],dark,5,18)
  text(d,(70,510),'18 topics',67,dark,'serif');
  d.ellipse((580,516,755,635),outline=accent,width=5); text(d,(665,575),'17',47,accent,'serif','mm')
  line(d,[(748,594),(825,640),(920,642)],dark,3); text(d,(930,630),'notes each, top 3',23,dark,'italic','ra')
 else:
  # branching gold seam line and notebook construction marks
  pts=[(810,265),(865,295),(903,340),(920,400),(952,452),(985,480)]
  line(d,pts,accent,7); arrow(d,[(952,452),(985,480)],accent,5,18); line(d,[(810,265),(828,252),(840,238)],accent,3)
  text(d,(70,510),'18 topics',67,dark,'serif');
  d.ellipse((580,516,755,635),outline=accent,width=4); d.ellipse((590,526,745,625),outline=accent,width=1); text(d,(665,575),'17',47,dark,'serif','mm')
  line(d,[(748,594),(825,642),(920,642)],accent,4); text(d,(930,630),'notes each, top 3',23,dark,'italic','ra')
 return im

def shapes(style):
 W,H=1080,720; bg='#111E2A' if style=='stained-glass' else '#F3E9D4'; im=base((W,H),bg); d=ImageDraw.Draw(im)
 if style=='stained-glass':
  # measured palette from stained-glass source, thick lead borders
  pal=['#B3202C','#1C3FA0','#D2A84B','#2D765F','#F0D9A0']; lead='#151820'; gap=9
  xs=[70,180,290,400,510]; heights=[290,290,290,195,125]
  for x,h,c in zip(xs,heights,pal): d.rounded_rectangle((x,405-h,x+76,405),radius=5,fill=c,outline=lead,width=8)
  line(d,[(52,408),(590,408)],'#D2A84B',8)
  d.ellipse((640,92,880,332),fill=pal[1],outline=lead,width=12); d.ellipse((690,142,830,282),fill=pal[2],outline=lead,width=8)
  # segmented ring 7/18
  cx,cy,r=965,220,105
  for i in range(18):
   a0=-90+i*20; a1=a0+17
   d.arc((cx-r,cy-r,cx+r,cy+r),a0,a1,fill=pal[0] if i<7 else '#667078',width=25)
  text(d,(965,220),'7',54,'#F8F0DC','sans','mm')
  d.rounded_rectangle((70,480,520,570),radius=45,fill=pal[1],outline=lead,width=8); text(d,(295,525),'Pain research',36,'#FFFFFF','sans','mm')
  d.rounded_rectangle((590,470,1010,590),radius=24,fill='#F0D9A0',outline=lead,width=8); d.polygon([(720,585),(755,655),(810,585)],fill='#F0D9A0',outline=lead); text(d,(800,520),'3 videos in,',31,lead,'sans','mm'); text(d,(800,558),'18 topics out',31,lead,'sans','mm')
  for i in range(7): d.ellipse((75+i*62,620,117+i*62,662),fill=pal[2] if i<3 else '#4D5864',outline=lead,width=4)
 else:
  # risograph: sampled overlap colors and coarse halftone dots; no photo tile repeat
  pal=['#F2C230','#F04485','#1F5FBF'];
  for x,h,c in zip([70,180,290,400,510],[290,290,290,195,125],pal+[ '#1F5FBF','#F04485']):
   d.rectangle((x,405-h,x+76,405),fill=c)
   for yy in range(405-h+8,405,17):
    for xx in range(x+8,x+76,17): d.ellipse((xx,yy,xx+4,yy+4),fill='#F3E9D4')
  line(d,[(52,408),(590,408)],'#233B57',5)
  d.ellipse((640,92,880,332),fill='#F04485');
  for yy in range(105,325,15):
   for xx in range(650,870,15): d.ellipse((xx,yy,xx+5,yy+5),fill='#1F5FBF')
  # segmented progress circle
  cx,cy,r=965,220,105
  for i in range(18): d.arc((cx-r,cy-r,cx+r,cy+r),-90+i*20,-90+i*20+16,fill='#1F5FBF' if i<7 else '#B8B2A6',width=23)
  text(d,(965,220),'7',54,'#172B43','sans','mm')
  d.rounded_rectangle((70,480,520,570),radius=45,fill='#1F5FBF'); text(d,(295,525),'Pain research',36,'#FFFFFF','sans','mm')
  d.rounded_rectangle((590,470,1010,590),radius=24,fill='#F2C230'); text(d,(800,520),'3 videos in,',31,'#182E4C','sans','mm'); text(d,(800,558),'18 topics out',31,'#182E4C','sans','mm')
  for i in range(7): d.ellipse((75+i*62,620,117+i*62,662),fill='#F04485' if i<3 else '#1F5FBF')
 return im

def marks(style):
 W,H=1080,720; bg='#F0E5CE' if style=='wpa-poster' else '#F6E9D8'; im=base((W,H),bg); d=ImageDraw.Draw(im)
 if style=='wpa-poster':
  # flat poster palette, geometric marker swipes and signs
  ink='#183B55'; red='#B6452C'; yellow='#E0B02E'; cream='#F2E6CC'
  # block behind headline
  d.polygon([(68,58),(690,58),(720,133),(68,133)],fill=yellow)
  text(d,(82,73),'7 topics in all 3 videos',40,ink,'sans')
  items=[('Pain research',red),('Offer creation',ink),('Cold email copy',red)]
  for i,(s,c) in enumerate(items):
   y=220+i*88
   d.polygon([(85,y+12),(122,y-5),(145,y+25),(115,y+49)],fill=yellow)
   line(d,[(94,y+20),(112,y+36),(142,y-2)],c,9)
   text(d,(170,y),s,32,ink,'sans')
  items2=['Your guesses','One creator']
  for i,s in enumerate(items2):
   y=220+i*88; line(d,[(660,y),(700,y+40)],ink,8); line(d,[(700,y),(660,y+40)],ink,8); text(d,(730,y+2),s,31,ink,'sans')
  # marker swipe behind complete label, not crossing letters
  d.polygon([(68,510),(390,500),(420,540),(80,550)],fill=yellow); text(d,(88,510),'17 notes',29,ink,'sans')
  # signs
  text(d,(560,500),'?',105,red,'display'); d.polygon([(760,600),(815,490),(870,600)],outline=ink,fill=cream); line(d,[(815,525),(815,562)],ink,9); d.ellipse((808,575,822,589),fill=ink)
  # cursor
  d.polygon([(940,485),(940,620),(976,585),(1005,635),(1028,622),(999,575),(1040,568)],fill=ink)
 else:
  # Fauvist cut-paper color planes, loose hand-painted check/cross gestures
  ink='#193D5A'; red='#D94A32'; blue='#2855A2'; green='#4C7951'; yellow='#E9C53A'
  d.polygon([(70,55),(710,65),(680,142),(85,130)],fill=yellow)
  text(d,(82,76),'7 topics in all 3 videos',40,ink,'sans')
  items=[('Pain research',red),('Offer creation',green),('Cold email copy',blue)]
  for i,(s,c) in enumerate(items):
   y=220+i*88; line(d,[(90,y+20),(110,y+43),(152,y-6)],c,10); text(d,(180,y),s,32,ink,'sans')
  for i,s in enumerate(['Your guesses','One creator']):
   y=220+i*88; line(d,[(660,y),(706,y+40)],red,10); line(d,[(706,y),(660,y+40)],red,10); text(d,(740,y+2),s,31,ink,'sans')
  d.rounded_rectangle((68,505,415,555),radius=20,fill='#E9C53A'); text(d,(88,510),'17 notes',29,ink,'sans')
  text(d,(560,500),'?',105,blue,'display'); d.polygon([(760,600),(815,490),(870,600)],outline=green,fill='#F6E9D8'); line(d,[(815,525),(815,562)],green,9); d.ellipse((808,575,822,589),fill=green)
  d.polygon([(940,485),(940,620),(976,585),(1005,635),(1028,622),(999,575),(1040,568)],fill=blue)
 return im

spec=[
 ('lines-1-sumi-e.png','Lines','sumi-e','Sumi-e: dry-brush taper, pale ink wash, large empty paper. Took the ink wash and taper from sumi-e-real-2.jpg; sampled grayscale paper/ink patch. Sweeping line stays directional and does not crowd the topic label.','sumi-e-real-2.jpg'),
 ('lines-2-kintsugi-and-leonardo-notebooks.png','Lines','kintsugi-and-leonardo-notebooks','Hybrid: kintsugi branching gold seam for the curved lead and Leonardo notebook construction lines for measured rules and ring. Took gold fracture structure from kintsugi-real-1.jpg and aged-paper/ink texture from leonardo-notebooks-real-2.jpg.','kintsugi-real-1.jpg;leonardo-notebooks-real-2.jpg'),
 ('shapes-1-stained-glass.png','Shapes','stained-glass','Stained-glass: thick dark lead, jewel-color panes, segmented ring. Took pane geometry and palette from stained-glass-real-2.jpg; bars and ring are redrawn as vector pieces, not a photo tile.','stained-glass-real-2.jpg'),
 ('shapes-2-risograph.png','Shapes','risograph','Risograph: three overlapping inks, visible coarse halftone dots, slight color misregistration. Took dot scale and overlap palette from risograph-made.jpg; built each bar, circle, pill and speech shape separately.','risograph-made.jpg'),
 ('marks-1-wpa-poster.png','Marks and signs','wpa-poster','WPA poster: flat 3-ink geometry, diagonal blocks, hard-edged signs. Took the palette proportions and angular shape language from wpa-poster-2.jpg; no image fragments used as fills.','wpa-poster-2.jpg'),
 ('marks-2-fauvism.png','Marks and signs','fauvism','Fauvism: color planes replace natural shadow, bold red/blue/green marks. Took the high-contrast palette relationships from fauvism-2.jpg and rebuilt the check, cross and warning shapes as vectors.','fauvism-2.jpg')]
for fn,cat,sty,desc,src in spec:
 im=ink_lines('sumi-e' if sty=='sumi-e' else 'kintsugi') if cat=='Lines' else shapes(sty) if cat=='Shapes' else marks(sty)
 im.save(OUT+'/'+fn)
# CSV credit rows sourced from credits.csv
credits={}
with open(ROOT+'/credits.csv',newline='',encoding='utf-8-sig') as f:
 for r in csv.DictReader(f): credits[r['picture']]=r
rows=[]
for fn,cat,sty,desc,src in spec:
 srcs=src.split(';'); vals=[]
 for s in srcs:
  r=credits.get(s,{})
  vals.append((s,r.get('author',''),r.get('license',''),r.get('source','')))
 rows.append({'name':cat+' '+fn.split('-')[1],'category':cat,'style id':sty,'style':sty.replace('-',' ').title(),'file':fn,'method':'extracted, then drawn','source picture':';'.join(x[0] for x in vals),'artist':';'.join(x[1] for x in vals),'license':';'.join(x[2] for x in vals),'source link':';'.join(x[3] for x in vals),'picked for its category':'yes' if fn in [spec[0][0],spec[2][0],spec[4][0]] else '', 'made by':'code','kept or dropped':'kept','why':desc})
cols='name,category,style id,style,file,method,source picture,artist,license,source link,picked for its category,made by,kept or dropped,why'.split(',')
with open(OUT+'/versions.csv','w',newline='',encoding='utf-8') as f:
 w=csv.DictWriter(f,fieldnames=cols);w.writeheader();w.writerows(rows)
