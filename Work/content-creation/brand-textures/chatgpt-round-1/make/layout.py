"""Records the 12 plain layouts (positions, words, numbers) from cats.py as SVG and as a list, so ChatGPT starts from the same content."""
import re,json,sys,types,math,os
import numpy as np
SRC=open('/home/claude/v2/src/cats.py').read(); ART=open('/home/claude/v2/src/art.py').read()
G={'np':np,'math':math}
a=ART.index('def bez('); b=ART.index('@functools.lru_cache(None)\ndef pilfont'); exec(ART[a:b],G)
body=SRC[SRC.index('W=1080'):SRC.index("OUT=R+")]
from PIL import ImageFont
FT={'head':'IBMPlexSans-700','num':'IBMPlexSans-700','label':'IBMPlexSans-700','body':'IBMPlexSans-400','hand':'IBMPlexSans-400','code':'IBMPlexMono-400','slant':'IBMPlexSans-400'}
F='/home/claude/build/fonts/'
C=dict(onacc='#8FB0FF',ground='#F5F5F3',ink='#1B1B1D',accent='#2F6BFF',second='#A9ADB6',muted='#6B6E76',light='#FFFFFF',on='#FFFFFF',box='#1B1B1D')
fam={'IBMPlexSans-700':('IBM Plex Sans',700),'IBMPlexSans-400':('IBM Plex Sans',400),'IBMPlexMono-400':('IBM Plex Mono',400)}
esc=lambda s:s.replace('&','&amp;').replace('<','&lt;').replace('>','&gt;')
class St: name='plain'; solid=True; dark=False; P=C; fonts=dict(head=('PlexB',0,1)); c=staticmethod(lambda r:r)
class Rec:
    W=1080
    def __init__(s,h): s.H=h; s.st=St; s.o=[]; s.t=[]; s.n=0
    def _p(s,x): s.o.append(x)
    def text(s,x,y,w,z,face,role='ink',an='start',rot=0,big=None,**k):
        f=FT[face]; n,wt=fam[f]; r=f' transform="rotate({rot} {x} {y})"' if rot else ''
        s._p(f'<text x="{x:.0f}" y="{y:.0f}" font-family="{n}" font-weight="{wt}" font-size="{z}" fill="{C[role]}" text-anchor="{an}"{r}>{esc(w)}</text>'); s.t.append(w)
    def tw(s,w,z,face,*k): return ImageFont.truetype(F+FT[face]+'.ttf',100).getlength(w)*z/100
    def line(s,P,w,role='ink',**k): P=G['resample'](P,8); s._p(f'<path d="{G["dpath"](P,False)}" fill="none" stroke="{C[role]}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>')
    def dash(s,P,w,role='ink',**k): s._p(f'<path d="{G["dpath"](G["resample"](P,8),False)}" fill="none" stroke="{C[role]}" stroke-width="{w}" stroke-dasharray="18 14" stroke-linecap="round"/>')
    def arrow(s,P,w,role='ink',head=30,**k):
        s.line(P,w,role); d=P[-1]-P[-4]; an=math.atan2(d[1],d[0])
        for q in(-.5,.5): e=P[-1]; s.line(G['bez']([e,e-head*np.array([math.cos(an+q),math.sin(an+q)])],12),w,role)
    def pm(s,P): return [G['dpath'](np.asarray(P))]
    def m(s,b): return re.findall(r' d="([^"]+)"',b) or [b]
    def fill(s,m,t=1,role='ink',**k):
        m=s.pm(m) if isinstance(m,np.ndarray) else m; op=min(1,max(0,t if not isinstance(t,str) else 1))**.8 if role!='light' else 1; f=C[role]
        if isinstance(t,str): f='url(#fade)'; op=1
        for d in m: s._p(f'<path fill-rule="evenodd" d="{d}" fill="{f}" fill-opacity="{op:.2f}"/>')
    def comp(s,m,c): 
        for d in m[0] if isinstance(m,tuple) else m: s._p(f'<path d="{d}" fill="{C["ground"]}" fill-opacity="{m[1] if isinstance(m,tuple) else 1}"/>')
    def ramp(s,*k): return 'ramp'
    def fig(s,name,x,y,h,clip=None,**k):
        w=h*{'bust':.55,'horse':.5,'lion':.85}[name]
        if clip is not None: s.t.append('[round picture: one object of your choice]'); q=np.asarray(clip); cx,cy=q.mean(0); s._p(f'<text x="{cx:.0f}" y="{cy+6:.0f}" font-family="IBM Plex Sans" font-size="{max(13,h*.09):.0f}" fill="#6B6E76" text-anchor="middle">object</text>'); return
        s.t.append(f'[{"large" if h>400 else "small"} figure or object of your choice, about {h} high]'); s._p(f'<rect x="{x}" y="{y}" width="{w:.0f}" height="{h}" fill="#A9ADB6" fill-opacity=".35" stroke="#6B6E76" stroke-dasharray="8 8"/><text x="{x+w/2:.0f}" y="{y+h/2:.0f}" font-family="IBM Plex Sans" font-size="28" fill="#6B6E76" text-anchor="middle">your object</text>')
class Mask(list):
    def __mul__(s,o): return (s,o)
Rec.pm=lambda s,P: Mask([G['dpath'](np.asarray(P))])
St.glow=staticmethod(lambda a,d:a._p('<circle cx="790" cy="620" r="170" fill="url(#glow)"/>'))
class NP: 
    def __getattr__(s,k): return getattr(np,k)
    def maximum(s,a,b): return Mask(list(a)+list(b)) if isinstance(a,list) else np.maximum(a,b)
G['np']=NP(); G['Z']=2; exec(body,G)
O='/home/claude/build/layouts/'; os.makedirs(O,exist_ok=True)
D='<defs><linearGradient id="fade"><stop offset="0" stop-color="#2F6BFF"/><stop offset="1" stop-color="#2F6BFF" stop-opacity="0"/></linearGradient><radialGradient id="glow"><stop offset="0" stop-color="#2F6BFF" stop-opacity=".8"/><stop offset="1" stop-color="#2F6BFF" stop-opacity="0"/></radialGradient></defs>'
import resvg_py; W={}
for k,(n,f,h,_) in G['CATS'].items():
    a=Rec(h); f(a); s=f'<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="{h}" viewBox="0 0 1080 {h}">{D}<rect width="1080" height="{h}" fill="{C["ground"]}"/>'+'\n'.join(a.o)+'</svg>'
    open(O+k+'.svg','w').write(s); W[k]=dict(category=n,canvas=[1080,h],words=a.t); open(O+k+'.png','wb').write(bytes(resvg_py.svg_to_bytes(svg_string=s,font_dirs=[F],skip_system_fonts=True)))
json.dump(W,open('/home/claude/build/words.json','w'),indent=1,ensure_ascii=False); print({k:(v['canvas'],len(v['words'])) for k,v in W.items()})
