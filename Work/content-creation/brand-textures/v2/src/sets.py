"""Three full sets. Each keeps one ink, one ground and one accent; every part borrows its trait from one of the iterations."""
import sys; from cats import *; from contextlib import contextmanager
SETS={
 'renaissance':dict(P=dict(ground='#EADFC8',ink='#3A2414',accent='#B98A2C',second='#7B5D42',muted='#5B4530',light='#F1E9D2',on='#F6EDD4',onacc='#F0CB74',box='#3A2414'),ground='fresco'),
 'night':dict(P=dict(ground='#1A150C',ink='#EFE0C4',accent='#D9A441',second='#8A7A5C',muted='#C9B48F',light='#2B2417',on='#1E190F',onacc='#8A5A10',box='#8C7A5E'),ground='oil'),
 'daylight':dict(P=dict(ground='#F3EDDA',ink='#1F3A66',accent='#C8452B',second='#7F9DB8',muted='#46608A',light='#FBF8EE',on='#F8F3E2',onacc='#F2A78F',box='#1F3A66'),ground='print')}
class Mix(Art):
    def __init__(s,w,h,name,seed=4):
        s.set=SETS[name]; s.cache={}; super().__init__(w,h,s.sub(s.set['ground']),seed)
    def sub(s,k):
        if k not in s.cache: q=STY[k](); q.P=dict(q.P,**s.set['P']); q.T='signac'; q.RAMP=['#A83222','#D9502F','#C8402A','#EE8A4C','#E0603A','#F2B08A'] if s.set['ground']=='print' else None; s.cache[k]=q
        return s.cache[k]
    @contextmanager
    def use(s,k):
        o=s.st; s.st=s.sub(k)
        try: yield s
        finally: s.st=o
def fitt(a,x,y,s,w,face,role='ink',an='start',mx=400): z=min(mx,w/a.tw(s,1,face)*1.0); a.text(x,y,s,z,face,role,an=an); return z
TOP=[('Pain research',17),('Cold email copy',17),('Sending infrastructure',17),('Offer creation',11),('List building',9)]
def meter(a,x,y,w,h,style,acc,rest,n=18,k=7):
    st=w/n
    for i in range(n):
        with a.use(acc if i<k else rest): a.fill(rrect(x+i*st,y,st*.78,h,2),.9 if i<k else .30,'accent' if i<k else 'second')
def ren_post():
    a=Mix(1080,1350,'renaissance')
    with a.use('aqua'): a.fig('bust',520,470,670)
    with a.use('fresco'):
        a.text(66,104,'My idea bank test',38,'label',role='muted'); fitt(a,62,236,'3 videos in,',930,'head',mx=138); fitt(a,62,376,'18 topics out',950,'head','accent',mx=138)
        a.text(66,452,'I read every line and kept 124 notes.',42,'body')
    with a.use('leonardo'): a.line(bez([(66,492),(520,492)]),4)
    for i,(n,v) in enumerate(TOP):
        y=560+i*108
        with a.use('fresco'): a.text(66,y,n,40,'body'); a.text(66+v*22+18,y+48,str(v),40,'num',big=False)
        with a.use('aqua'): a.fill(rrect(66,y+16,v*22,40,0),[.9,.9,.9,.6,.35][i],'ink')
    meter(a,66,1150,948,46,None,'fresco','engrave')
    with a.use('fresco'): a.text(66,1238,'7 topics came up in all 3 videos',40,'body'); 
    with a.use('engrave'): a.line(bez([(66,1268),(1014,1268)]),4)
    with a.use('fresco'): a.text(66,1318,'Rahul on GTM',32,'label'); a.text(1014,1318,'one creator so far',32,'slant',role='muted',an='end')
    return a
def ren_cover():
    a=Mix(1920,1080,'renaissance',8)
    with a.use('aqua'): a.fig('bust',1090,50,1100)
    with a.use('fresco'):
        a.text(104,170,'My idea bank test',52,'label',role='muted'); fitt(a,96,420,'3 videos in,',1010,'head',mx=230); fitt(a,96,650,'18 topics',1010,'head','accent',mx=230); 
    with a.use('leonardo'): a.line(bez([(104,730),(980,730)]),6)
    meter(a,104,800,880,70,None,'fresco','engrave')
    with a.use('fresco'): a.text(104,950,'7 came up in all 3 videos',58,'body')
    return a
def night_post():
    a=Mix(1080,1350,'night')
    with a.use('dark'): a.fig('lion',500,520,620)
    with a.use('oil'):
        a.text(66,108,'My idea bank test',40,'label',role='muted'); fitt(a,60,250,'3 videos in,',930,'head',mx=156); fitt(a,60,404,'18 topics out',950,'head','accent',mx=156)
        a.text(66,480,'I read every line and kept 124 notes.',42,'body')
    X=150; ys=[570,740,910,1080]; W=[('3','videos'),('571','lines'),('124','notes'),('18','topics')]
    with a.use('seam'):
        a.line(np.r_[bez([(170,570),(250,650),(200,720)]),bez([(200,720),(140,810),(220,900)]),bez([(220,900),(270,980),(180,1080)])],15,'accent')
    for (n,w),y in zip(W,ys):
        with a.use('engrave'): a.comp(a.pm(rrect(66,y-52,330,104,12)),a.st.c('light')); a.line(rrect(66,y-52,330,104,12),4.5,'box')
        with a.use('oil'): a.text(90,y+22,n,64,'num',big=False); a.text(90+a.tw(n,64,'num')+18,y+18,w,40,'body')
    meter(a,66,1176,948,44,None,'mosaic','dark')
    with a.use('oil'): a.text(66,1262,'7 topics came up in all 3 videos',40,'body'); a.text(66,1318,'Rahul on GTM',34,'label',role='muted'); a.text(1014,1318,'one creator so far',34,'slant',role='muted',an='end')
    return a
def night_cover():
    a=Mix(1920,1080,'night',8)
    with a.use('dark'): a.fig('bull',1130,130,900)
    with a.use('seam'): a.line(np.r_[bez([(1080,-20),(1130,60),(1060,120),(1100,190)]),bez([(1100,190),(1060,300),(1010,330),(1030,420)])][:],16,'accent') if 0 else None
    with a.use('oil'): a.text(104,170,'My idea bank test',54,'label',role='muted'); fitt(a,96,430,'3 videos in,',980,'head',mx=236); fitt(a,96,670,'18 topics',980,'head','accent',mx=236)
    with a.use('seam'): a.line(bez([(104,750),(380,735),(640,775),(900,748)]),13,'accent')
    with a.use('oil'): a.text(104,850,'7 came up in all 3 videos',58,'body')
    return a
def day_post():
    a=Mix(1080,1350,'daylight')
    with a.use('signac'): a.fill(ell(796,762,234,234),.9,'accent')
    a.sub('stipple').body=True
    with a.use('stipple'): a.fig('horse',590,500,610)
    with a.use('engrave'): 
        a.text(66,104,'My idea bank test',40,'label',role='muted'); fitt(a,60,246,'3 videos in,',900,'head',mx=164); fitt(a,60,406,'18 topics out',950,'head',mx=164)
    with a.use('print'): a.text(66,478,'I read every line and kept 124 notes.',40,'body')
    for i,(n,v) in enumerate(TOP):
        y=566+i*108
        with a.use('print'): a.text(66,y,n,37,'body'); a.fill(rrect(66,y+16,v*23,40,0),.9,'ink' if i<3 else 'second'); a.text(66+v*23+18,y+49,str(v),40,'num',big=False)
    with a.use('acrylic'): a.fill(rrect(58,1176,360,66,0),.9,'accent')
    with a.use('print'): a.text(82,1223,'7 topics came up',42,'label','on'); a.text(452,1223,'in all 3 videos',42,'body')
    with a.use('mono'): Style.line(a.st,a,bez([(66,1268),(1014,1268)]),3.5,'ink')
    with a.use('print'): a.text(66,1318,'Rahul on GTM',34,'label'); a.text(1014,1318,'one creator so far',34,'body',role='muted',an='end')
    return a
def day_cover():
    a=Mix(1920,1080,'daylight',8)
    with a.use('signac'): a.fill(ell(1430,520,390,390),.9,'accent')
    a.sub('stipple').body=True
    with a.use('stipple'): a.fig('horse',1085,40,1010,g=5.6)
    with a.use('engrave'): a.text(104,170,'My idea bank test',54,'label',role='muted'); fitt(a,92,430,'3 videos in,',920,'head',mx=250); fitt(a,92,670,'18 topics',920,'head',mx=250)
    with a.use('acrylic'): a.fill(rrect(96,770,300,92,0),.9,'accent')
    with a.use('print'): a.text(126,836,'7 came up',56,'label','on'); a.text(440,836,'in all 3 videos',56,'body')
    return a
J=dict(renaissance_post=ren_post,renaissance_cover=ren_cover,night_post=night_post,night_cover=night_cover,daylight_post=day_post,daylight_cover=day_cover)
OS=R+'v2/sets/'; os.makedirs(OS,exist_ok=True)
if __name__=='__main__':
    for k in sys.argv[1:]:
        try: J[k]().out().save(OS+k+'.png'); print(k)
        except Exception: import traceback; print(k,traceback.format_exc()[-700:])
