"""The 12 categories. One layout each, drawn once per style, so only the inking changes. Words and numbers are from his idea bank test."""
import sys,time; from styles2 import *
W=1080
def t(a,*x,**k): return a.text(*x,**k)
def lines(a):
    t(a,70,92,'cold email copy',46,'label'); a.line(bez([(70,116),(230,122),(420,112)]),7,'accent')            # underline
    t(a,620,92,'send more emails',46,'body',role='muted'); a.line(bez([(612,80),(800,70),(985,76)]),6)          # strike-through
    a.line(bez([(70,190),(1010,190)]),6)                                                                      # straight line
    t(a,70,335,'571',118,'num'); t(a,76,385,'lines read',34,'body'); a.arrow(bez([(330,298),(540,298)]),7,head=34) # straight arrow
    t(a,580,335,'124',118,'num'); t(a,586,385,'notes kept',34,'body'); a.arrow(bez([(810,280),(1000,300),(985,470)]),7,head=34) # curved arrow
    a.dash(bez([(70,452),(700,452)]),5)                                                                       # dashed line
    t(a,70,590,'18 topics',104,'head'); a.line(ell(612,560,96,66,-160,215),6,'accent'); t(a,612,582,'17',64,'num',an='middle') # outline round a detail
    a.line(bez([(560,640),(610,700),(760,690)]),4); t(a,775,702,'notes each, top 3',32,'body')
def shapes(a):
    for i,(h,r) in enumerate([(300,'ink'),(300,'ink'),(300,'accent'),(195,'second'),(125,'second')]): a.fill(rrect(70+i*92,400-h,70,h,0),[.85,.62,.9,.6,.4][i],r)
    a.line(bez([(56,404),(530,404)]),5)
    a.fill(ell(690,230,125,125),.75,'accent')                                     # circle
    o=a.m(f'<path fill-rule="evenodd" d="{dpath(ell(940,230,105,105))}{dpath(ell(940,230,66,66))}"/>'); a.fill(o,.28,'ink'); seg=a.m(f'<path d="{dpath(np.r_[ell(940,230,105,105,-90,50,60),ell(940,230,66,66,50,-90,60)])}"/>'); a.fill(seg,.95,'ink')   # ring 7 of 18
    t(a,940,246,'7',58,'num',an='middle')
    a.fill(rrect(70,480,400,88,44),.8,'ink') ; t(a,270,540,'Pain research',42,'label','on',an='middle')         # pill
    for i in range(7): a.fill(ell(98+i*62,640,22,22),.9 if i<3 else .35,'accent' if i<3 else 'ink')
    P=np.r_[rrect(560,450,440,170,26)]; b=np.maximum(a.pm(P),a.pm(np.array([(650,600),(636,692),(745,600)])*1.)); a.fill(b,.35,'second'); o='on' if a.st.name=='Mosaic' else 'ink'; t(a,780,522,'3 videos in,',42,'label',o,an='middle'); t(a,780,578,'18 topics out',42,'label',o,an='middle')
def marks(a):
    z=70*(.94 if a.st.fonts['head'][0]=='GochiHand' else 1); x0=70+a.tw('7 topics in ',z,'head'); a.fill(rrect(x0-(2 if a.st.name=='Flat acrylic brush' else 14),64,a.tw('all 3 videos',z,'head')+30,96,4),.8,'accent',mark=True); t(a,70,136,'7 topics in all 3 videos',z,'head',big=False)   # highlight
    for i,s in enumerate(['Pain research','Offer creation','Cold email copy']):
        y=250+i*92; a.line(poly((80,y),(106,y+28),(160,y-38)),9,'accent'); t(a,200,y+20,s,48,'body')
    for i,s in enumerate(['Your guesses','One creator']):
        y=250+i*92; a.line(bez([(650,y-28),(702,y+26)]),9); a.line(bez([(702,y-28),(650,y+26)]),9); t(a,734,y+20,s,48,'body')
    a.line(bez([(70,590),(260,582),(468,592)]),30,'accent') if a.st.name!='Single line' else a.line(bez([(70,610),(260,602),(468,612)]),9,'accent'); t(a,76,606,'17 notes',56,'label')                            # marker swipe
    a.line(np.r_[bez([(562,556),(566,508),(640,504),(640,556)]),bez([(640,556),(636,596),(600,590),(602,628)])],9); a.fill(ell(602,664,8,8),1,'ink')  # question mark
    T=poly((760,664),(822,544),(884,664),(760,664)); a.line(T,7); a.line(bez([(822,588),(822,624)]),7,short=True); a.fill(ell(822,642,5,5),1,'ink')
    C=np.array([(950,540),(950,664),(980,636),(1001,682),(1022,672),(1001,628),(1042,626)])*1.; a.fill(C,.9,'ink')  # cursor
def words(a):
    t(a,72,96,'My idea bank test',38,'label',role='muted'); y=250
    t(a,66,y,'3 videos in,',150 if a.st.name!='x' else 140,'head'); t(a,66,y+150,'18 topics',150,'head'); 
    t(a,72,y+226,'Every line read and tagged by what it teaches.',40,'body')
    t(a,66,640,'124',170,'num',role='accent' if a.st.name not in('Banknote engraving',) else 'ink'); t(a,440,590,'notes kept',44,'label'); t(a,440,640,'from 571 lines',40,'body')
    t(a,745,640,'one creator so far',36,'hand',rot=-5)
def figures(a):
    a.fig('bust',30,50,640)
    a.fig('horse',560,70,330)
    cx,cy,r=905,560,125; C=ell(cx,cy,r,r); 
    if a.st.name not in('Greek vase, black figure',): a.fill(C,.30,'second' if a.st.name!='plain' else 'second')
    a.fig('lion',cx-150,cy-112,265,clip=C); a.line(C,5)
    a.fill(rrect(560,480,165,112,6),.12,'light'); a.line(rrect(560,480,165,112,6),5); a.line(poly((562,484),(642,546),(723,484)),5); t(a,560,655,'cold email',36,'body')
def surface(a): 
    s=a.st
    for i,(w,n) in enumerate([('Pain research',17),('Cold email copy',17),('Offer creation',11),('Results',7)]):
        x=70+(i%2)*480; y=70+(i//2)*210; lit=i==0; k=0
        a.line(rrect(x,y,450,180,14),4,'ink'); t(a,x+30,y+104,str(n),84,'num',role='ink',big=False); t(a,x+150,y+98,w,38,'label')
        if not lit: a.comp(a.pm(rrect(x-10,y-10,470,200,18))*(.42 if s.dark else .60),s.c('ground'))                                 # dimmed rest
    m=a.pm(rrect(70,520,450,200,0)); a.fill(m,a.ramp(70,0,520,0,1.05,0.0),'accent' if s.name!='Etching with aquatint' else 'ink',fade=True,edge=False)                    # colour fade
    g=a.m('<circle cx="790" cy="620" r="150"/>'); yy,xx=np.mgrid[:a.H,:a.W]; d=np.hypot(xx/Z-790,yy/Z-620); s.glow(a,d); t(a,790,650,'7',110,'num',an='middle',big=False)   # glow
def boxes(a):
    P=rrect(60,60,560,300,18); a.fill(P,.08,'light'); a.line(P,6); t(a,100,130,'Pain research',50,'label'); t(a,100,196,'17 notes from 3 videos.',36,'body'); t(a,100,246,'Start here before you write',36,'body'); t(a,100,296,'a single cold email.',36,'body')
    a.fill(rrect(690,60,330,86,43),.85,'ink'); t(a,855,118,'Cold email copy',36,'label','on',an='middle')     # pill label
    a.fill(rrect(690,190,150,150,26),.5,'second'); E=rrect(722,232,86,62,5); a.fill(E,.0,'light'); a.line(E,4); a.line(poly((724,236),(765,268),(806,236)),4) # icon tile
    a.fill(ell(945,265,64,64),.9,'accent'); t(a,945,288,'7',68,'num','on' if a.st.name not in('plain',) else 'on',an='middle',big=False)  # number badge
    xs=[60,410,760]
    for i,(x,w) in enumerate(zip(xs,['571 lines','124 notes','18 topics'])):
        P=rrect(x,440,260,110,12); a.fill(P,.08,'light'); a.line(P,5); t(a,x+130,508,w,42,'label',an='middle')
        if i<2: a.arrow(bez([(x+272,495),(x+338,495)]),5,head=24)
    P=rrect(60,630,960,90,8); a.line(P,5); a.fill(rrect(60,630,190,90,8),.8,'accent'); t(a,155,687,'Limit',38,'label','on',an='middle'); t(a,278,687,"One creator so far, so it's one person's view.",34,'body')
def groups(a):
    C=ell(122,122,58,58); a.fill(C,.15,'light'); a.fig('lion',50,62,130,clip=C); a.line(C,4); t(a,206,112,'Rahul on GTM',46,'label'); t(a,206,162,'My idea bank test',36,'body',role='muted')
    t(a,64,300,'What came up most',84,'head'); t(a,66,362,'Four topics hold half of all 124 notes.',38,'body')
    for i,(n,w) in enumerate([(17,'Pain research'),(17,'Cold email copy'),(17,'Sending infrastructure'),(11,'Offer creation')]):
        y=446+i*60; t(a,66,y,str(i+1)+'.',40,'label',role='accent'); t(a,120,y,w,40,'body'); t(a,620,y,str(n),42,'num',an='end',big=False); a.line(bez([(66,y+18),(620,y+18)]),2.4)
    so=a.st.solid; a.fill(rrect(680,400,340,232,6),.75 if so else .22,'ink',ang=20); o='on' if so else 'ink'; t(a,850,478,'so what does',40,'label',o,an='middle'); t(a,850,548,'pain',74,'label','onacc' if so else 'accent',an='middle'); t(a,850,604,'sound like?',40,'label',o,an='middle')
    a.line(bez([(60,690),(1020,690)]),4); t(a,64,738,'Rahul on GTM',32,'label'); t(a,1016,738,'1 of 6',32,'body',an='end')
def numbers(a):
    t(a,56,230,'571',230,'num'); t(a,64,292,'lines read by hand' if 0 else 'lines, each one tagged',40,'body')
    t(a,600,96,'Topics in all 3 videos',36,'label'); 
    B=rrect(600,120,420,64,32); a.fill(B,.10,'light'); a.line(B,4); a.fill(rrect(600,120,163+20,64,32),.85,'accent'); t(a,600,236,'7 of 18',40,'label')      # progress bar
    for i in range(18): x=64+(i%18)*53.4; a.fill(rrect(x,350,40,76,3),.85 if i<7 else .22,'accent' if i<7 else 'second')                               # meter of blocks
    t(a,64,476,'7 filled, 11 to go',36,'body')
    cx,cy=190,630; o=a.m(f'<path fill-rule="evenodd" d="{dpath(ell(cx,cy,100,100))}{dpath(ell(cx,cy,66,66))}"/>'); a.fill(o,.22,'second'); a.fill(a.pm(np.r_[ell(cx,cy,100,100,-90,50,60),ell(cx,cy,66,66,50,-90,60)]),.9,'accent'); t(a,cx,cy+18,'39%',46,'num',an='middle',big=False)
    T=np.array([(400,630),(450,560),(690,560),(690,700),(450,700)])*1.; a.fill(T,.12,'light'); a.line(np.r_[T,T[:1]],5); a.line(ell(452,630,11,11),4,short=True); t(a,580,655,'124',76,'num',an='middle',big=False)     # tag
    a.fill(rrect(790,585,190,92,46),.85,'ink'); a.fill(ell(934,631,34,34),0,'light'); t(a,885,728,'on',36,'body',an='middle')    # toggle
def charts(a):
    D=[('Pain research',17),('Cold email copy',17),('Sending setup',17),('Offer creation',11),('List building',9),('Results',7)]
    for i,(n,v) in enumerate(D): y=60+i*62; t(a,66,y+36,n,36,'body'); a.fill(rrect(350,y,v*33,44,0),[.95,.95,.95,.62,.62,.32][i],['accent','accent','accent','ink','ink','second'][i]); t(a,350+v*33+18,y+36,str(v),38,'num',big=False)
    a.line(bez([(340,46),(340,432)]),4)
    a.line(poly((70,500),(70,720),(560,720)),5)
    for i,v in enumerate([17,17,11,9,7,7]): h=v*11.5; a.fill(rrect(94+i*78,718-h,56,h,0),[.95,.95,.7,.55,.4,.25][i],'ink')
    a.dash(bez([(80,592),(556,592)]),4,'accent')
    for r in range(4): a.line(bez([(640,506+r*70),(1016,506+r*70)]),3)
    for i,(p,q) in enumerate([('Videos','3'),('Notes','124'),('Topics','18')]): t(a,656,553+i*70,p,36,'body'); t(a,1000,553+i*70,q,40,'num',an='end',big=False)
    a.line(bez([(850,506),(850,716)]),3)
def links(a):
    for i in range(3): y=90+i*120; a.fill(rrect(60,y-38,200,76,10),.12,'light'); a.line(rrect(60,y-38,200,76,10),4,'box'); t(a,160,y+13,f'Video {i+1}',36,'label',an='middle'); a.line(bez([(264,y),(380,y),(330,210),(436,210)]),7,'ink')
    a.fill(ell(535,210,98,98),.12,'light'); a.line(ell(535,210,98,98),5,'box'); t(a,535,212,'124',66,'num',an='middle',big=False); t(a,535,254,'notes',32,'body',an='middle')
    for i,w in enumerate(['Pain','Copy','Offer','Results']): y=66+i*96; a.line(bez([(636,210),(740,210),(690,y),(800,y)]),7,'ink'); a.fill(rrect(806,y-32,214,64,32),.12,'light'); a.line(rrect(806,y-32,214,64,32),4,'box'); t(a,913,y+12,w,36,'label',an='middle')
    for i,(w,x) in enumerate([('Research',70),('Write',420),('Send',770)]): P=rrect(x,480,240,92,10); a.fill(P,.12,'light'); a.line(P,5,'box'); t(a,x+120,538,w,40,'label',an='middle'); 
    for x in(318,668): a.arrow(bez([(x,526),(x+90,526)]),6,head=26)
    a.arrow(bez([(890,580),(880,716),(200,716),(190,586)]),6,head=28)
    t(a,540,664,'what replies teach you',32,'hand',an='middle')
def screens(a):
    P=rrect(50,50,600,420,18); a.fill(P,.06,'light'); a.line(P,6); a.line(bez([(52,112),(648,112)]),4)
    for i in range(3): a.fill(ell(88+i*34,81,10,10),.8,['accent','second','ink'][i],edge=False)
    t(a,620,92,'idea bank',30,'body',an='end')
    for i,(n,v) in enumerate([('Pain research',17),('Cold email copy',17),('Offer creation',11),('Results',7)]): y=172+i*76; t(a,86,y+12,n,36,'body'); a.fill(rrect(370,y-18,v*13.5,34,0),[.9,.75,.55,.3][i],'accent' if i==0 else 'ink')
    T=rrect(700,50,330,250,14); dk=a.st.dark; a.fill(T,.97,'light' if dk else 'ink',ang=20); c='ink' if dk or a.st.name=='Single line' else 'on'; 
    if dk: a.line(T,4)
    for i,s in enumerate(['> read 3 videos','571 lines','124 notes','18 topics']): t(a,728,112+i*52,s,29,'code',c)
    B=np.maximum(a.pm(rrect(700,350,330,120,26)),a.pm(np.array([(965,455),(996,516),(905,460)])*1.)); a.fill(B,.22,'second' ); a.line(rrect(700,350,330,120,26),4) if dk else 0; t(a,865,424,'Which topic first?',34,'label',role='ink' if not a.st.dark else 'ink',an='middle')
    P=rrect(50,520,980,210,18); a.fill(P,.06,'light'); a.line(P,5); C=ell(140,625,56,56); a.fig('lion',70,568,125,clip=C); a.line(C,4); t(a,226,600,'Rahul on GTM',38,'label'); t(a,226,652,'I turned 3 videos into a map of 18 topics.',35,'body'); t(a,226,700,'24 likes' if 0 else 'My idea bank test',30,'body',role='muted')
    C=np.array([(0,0),(0,62),(15,48),(26,72),(37,67),(26,44),(47,43)])*1.15+[600,330]; a.fill(C,1,'ink')
CATS=dict(lines=('Lines',lines,760,'chalk engrave mono'),shapes=('Shapes',shapes,720,'mosaic aqua signac'),marks=('Marks and signs',marks,720,'acrylic leaf doodle'),text=('Text',words,720,'fresco engrave oil'),figures=('Pictures and figures',figures,720,'stipple aqua dark'),surface=('Surface effects',surface,790,'oil fresco signac'),boxes=('Boxes and labels',boxes,770,'engrave print porcelain'),groups=('Text groups',groups,770,'leonardo stipple print'),numbers=('Numbers and progress',numbers,760,'mosaic acrylic engrave'),charts=('Chart pieces',charts,770,'aqua signac print'),connectors=('Connectors',links,760,'seam mono leonardo'),screens=('Screens and devices',screens,770,'dark aqua mono'))
OUT=R+'v2/iterations/'; os.makedirs(OUT,exist_ok=True)
def go(k,s,out=OUT):
    t0=time.time(); n,f,h,_=CATS[k]; a=Art(W,h,STY[s],5); f(a); a.out().save(f'{out}{k}-{s}.png'); print(k,s,round(time.time()-t0,1),flush=True)
if __name__=='__main__':
    for j in sys.argv[1:]:
        k,s=j.split('-')
        try: go(k,s)
        except Exception: import traceback; print(j,traceback.format_exc()[-600:])
