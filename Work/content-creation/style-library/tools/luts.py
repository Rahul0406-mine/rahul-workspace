#!/usr/bin/env python3
"""Color looks as code. Writes luts/ID.cube (33 points, works in DaVinci Resolve, CapCut, Premiere) and the two preview images per look.
All looks are our own approximations by eye and from public descriptions. None is a copy of a paid or official LUT.
  luts.py            all looks     luts.py ID [ID]   some looks"""
import numpy as np,subprocess,sys,pathlib
R=pathlib.Path(__file__).resolve().parent.parent
Y=np.array([.2126,.7152,.0722]);lum=lambda c:(c@Y)[...,None]
hexc=lambda h:np.array([int(h[i:i+2],16)for i in(0,2,4)])/255
def curve(c,*pts):
    x,y=zip(*pts);x=np.array(x,float);y=np.array(y,float);h=np.diff(x);d=np.diff(y)/h
    m=np.r_[d[0],(d[1:]+d[:-1])/2,d[-1]]
    for i in range(len(d)):
        if d[i]==0:m[i]=m[i+1]=0
        else:
            a,b=m[i]/d[i],m[i+1]/d[i];s=a*a+b*b
            if s>9:t=3/s**.5;m[i]=t*a*d[i];m[i+1]=t*b*d[i]
    c=np.clip(c,0,1);i=np.clip(np.searchsorted(x,c)-1,0,len(h)-1);t=(c-x[i])/h[i]
    return(2*t**3-3*t*t+1)*y[i]+(t**3-2*t*t+t)*h[i]*m[i]+(-2*t**3+3*t*t)*y[i+1]+(t**3-t*t)*h[i]*m[i+1]
def con(c,k,p=.45):return curve(c,(0,0),(p*.5,p*.5*(1-k)),(p,p),(p+(1-p)*.5,p+(1-p)*(.5+k*.5)),(1,1))
def sat(c,s):l=lum(c);return l+(c-l)*s
def split(c,sh,hi,a=.2,b=.2,p=.5):
    l=np.clip(lum(c),0,1);s,h=hexc(sh),hexc(hi);s,h=s-s@Y,h-h@Y
    return c+s*a*np.clip(1-l/p,0,1)**.8*np.clip(l*8,0.25,1)+h*b*np.clip((l-p*.6)/(1-p*.6),0,1)
def hue(c):
    mx,mn=c.max(-1),c.min(-1);d=mx-mn+1e-9;r,g,b=c[...,0],c[...,1],c[...,2]
    return np.where(mx==r,((g-b)/d)%6,np.where(mx==g,(b-r)/d+2,(r-g)/d+4))*60,d/(mx+1e-9)
def tune(c,at,w,s=1,rot=0,l=1):
    """Change saturation, hue and lightness of one hue range only."""
    c=np.clip(c,0,1);h,ss=hue(c);d=np.abs((h-at+180)%360-180);k=(np.clip(1-d/w,0,1)**.7*np.clip(ss*3,0,1))[...,None]
    y=lum(c);v=c-y;t=np.radians(rot)*k[...,0];u=np.ones(3)/3**.5
    v2=v*np.cos(t)[...,None]+np.cross(np.broadcast_to(u,v.shape),v)*np.sin(t)[...,None]+u*(v@u)[...,None]*(1-np.cos(t))[...,None]
    return y*(1+(l-1)*k)+v2*(1+(s-1)*k)
def wb(c,r,g,b):return c*np.array([r,g,b])
def fade(c,b,w=1):return b+c*(w-b)
def bw(c,r,g,b):return np.repeat((c@np.array([r,g,b]))[...,None],3,-1)
def duo(c,*st):
    l=np.clip(con(lum(c),.25),0,1)[...,0];x=np.linspace(0,1,len(st));q=np.array([hexc(s)for s in st]);return np.stack([np.interp(l,x,q[:,i])for i in range(3)],-1)
L={
'clean-neutral':lambda c:sat(con(wb(c,1.01,1,.99),.14),1.05),
'teal-orange':lambda c:sat(con(split(tune(tune(tune(c,220,60,1.1,-22),110,60,.55,50),25,30,1.2),'0a5a6a','ffa257',.42,.2),.2),1.05),
'kodak-2383':lambda c:curve(split(tune(sat(c,1.05),220,50,.9,-14,.9),'10404a','ffc47a',.25,.2),(0,.02),(.2,.13),(.5,.5),(.8,.84),(1,.96)),
'portra-400':lambda c:fade(curve(sat(tune(tune(split(wb(c,1.03,1.005,.96),'4a5a4a','ffd9a8',.12,.22),25,35,.95,3,1.05),110,60,.72,-14),.92),(0,.02),(.25,.29),(.5,.56),(.8,.84),(1,.97)),.02),
'kodak-gold-200':lambda c:fade(con(sat(split(wb(c,1.06,1.01,.88),'6a4a10','ffc83a',.18,.2),1.1),.12),.025,.98),
'ektar-100':lambda c:con(tune(tune(sat(c,1.27),0,28,1.2,0,.95),220,50,1.15,0,.86),.22),
'kodachrome-64':lambda c:curve(tune(tune(tune(wb(sat(c,1.1),1.04,.99,.94),0,26,1.3,-2,.92),220,50,1.05,-10,.75),110,60,.75,-10,.85),(0,0),(.2,.1),(.5,.48),(.8,.86),(1,1)),
'velvia-50':lambda c:curve(tune(tune(sat(c,1.42),110,60,1.25,6,.88),285,60,1.3),(0,0),(.2,.09),(.5,.48),(.8,.87),(1,1)),
'fuji-pro-400h':lambda c:fade(curve(tune(tune(sat(split(c,'3a7a70','d8fff0',.16,.14),.85),110,60,.85,22),25,30,.92,-3,1.06),(0,.04),(.25,.33),(.5,.61),(.8,.87),(1,.98)),.02),
'classic-chrome':lambda c:curve(tune(tune(sat(c,.72),220,55,.95,-16,.86),5,35,.85,8),(0,.01),(.2,.13),(.5,.46),(.8,.81),(1,.98)),
'fuji-eterna':lambda c:fade(curve(sat(split(c,'2a5a55','f0ead8',.12,.08),.68),(0,.05),(.25,.27),(.5,.49),(.8,.75),(1,.93)),.02),
'cinestill-800t':lambda c:con(split(sat(wb(c,.86,.98,1.2),1.02),'103a6a','ff9a70',.35,.14),.16),
'instant-film':lambda c:fade(curve(split(sat(wb(c,1.02,1,.9),.75),'2a4a6a','ffe9a0',.3,.28),(0,.1),(.25,.29),(.5,.55),(.8,.83),(1,.94)),.05,.98),
'tri-x-400':lambda c:curve(bw(c,.34,.46,.2),(0,0),(.2,.1),(.5,.52),(.8,.89),(1,1)),
'silver-noir':lambda c:curve(bw(c,.5,.42,.08),(0,0),(.3,.08),(.5,.4),(.75,.86),(1,1)),
'soft-mono':lambda c:fade(curve(bw(c,.3,.5,.2),(0,.04),(.25,.3),(.5,.57),(.8,.84),(1,.97)),.05)*np.array([1,.99,.965]),
'bleach-bypass':lambda c:curve(sat(c,.38)*.55+.45*np.where(lum(c)<.5,2*c*lum(c),1-2*(1-c)*(1-lum(c))),(0,0),(.2,.1),(.5,.5),(.8,.9),(1,1)),
'cross-process':lambda c:np.stack([curve(c[...,0],(0,0),(.25,.15),(.5,.55),(.75,.88),(1,1)),curve(c[...,1],(0,0),(.25,.2),(.5,.57),(.75,.86),(1,1)),curve(c[...,2],(0,.2),(.5,.48),(1,.78))],-1),
'golden-warm':lambda c:sat(curve(split(wb(c,1.09,1.0,.8),'6a3010','ffb040',.18,.25),(0,.02),(.25,.25),(.5,.54),(.8,.85),(1,1)),1.08),
'cool-steel':lambda c:con(split(sat(wb(c,.9,.99,1.12),.62),'0a3050','cfe6ff',.3,.12),.2),
'code-green':lambda c:curve(split(sat(wb(c,.86,1.07,.84),.6),'0a4a20','c8ffb0',.4,.22),(0,0),(.25,.17),(.5,.46),(.8,.8),(1,.95)),
'neon-night':lambda c:con(split(tune(sat(wb(c,.92,.82,1.18),1.2),25,40,1.15,-22),'2a0a8a','ff4ad0',.5,.24),.26),
'day-for-night':lambda c:curve(sat(wb(c,.5,.72,1.12),.5),(0,0),(.25,.1),(.5,.27),(.8,.5),(1,.72)),
'pastel-candy':lambda c:fade(curve(tune(sat(split(wb(c,1.05,.99,.97),'8a5a80','ffe0c8',.15,.18),.9),220,60,1,-22,1.12),(0,.1),(.25,.38),(.5,.66),(.8,.89),(1,.99)),.06),
'faded-matte':lambda c:fade(curve(sat(split(c,'2a3a5a','ffe8c8',.15,.1),.78),(0,.06),(.25,.25),(.5,.5),(.8,.8),(1,.92)),.08,.98),
'bright-airy':lambda c:fade(curve(tune(sat(wb(c,1.02,1.01,1.0),.88),110,60,.6,10,1.1),(0,.05),(.25,.4),(.5,.7),(.8,.93),(1,1)),.02),
'dark-moody':lambda c:curve(tune(tune(split(sat(c,.72),'1a2a30','ffc890',.18,.14),110,65,.4,-25,.75),220,50,.5,0,.8),(0,.02),(.25,.13),(.5,.37),(.8,.7),(1,.92)),
'technicolor':lambda c:con(np.clip(c@np.array([[1.55,-.2,-.2],[-.35,1.4,-.25],[-.2,-.2,1.45]]),0,1)*np.array([1.02,.99,.96]),.14),
'sepia':lambda c:duo(c,'1c0f06','7a5230','d9b27c','fff3da'),
'duotone':lambda c:duo(c,'14103c','3a2bd6','ff6a4d','ffe9c2'),
'flat-log':lambda c:fade(sat(curve(c,(0,.02),(.2,.27),(.5,.5),(.8,.68),(1,.8)),.5),.1,1),
}
def look(i,c):
    """The look, with near-white pulled back toward neutral so skies and walls do not turn solid tint."""
    o=np.clip(L[i](c),0,1);k={'duotone':0,'sepia':0,'day-for-night':0,'flat-log':0,'cross-process':.35,'neon-night':.35,'code-green':.35}.get(i,.6)
    t=np.clip((lum(c)-.8)/.2,0,1);t=t*t*(3-2*t)*k;return o*(1-t)+t*lum(o)
# Preview-only film marks that a LUT cannot carry: grain amount, halation (red glow), vignette
FX={'portra-400':(.018,0,0),'kodak-gold-200':(.028,0,0),'kodachrome-64':(.012,0,0),'fuji-pro-400h':(.018,0,0),'cinestill-800t':(.03,.55,0),'instant-film':(.022,0,.3),'tri-x-400':(.055,0,0),'silver-noir':(.03,0,.25),'neon-night':(0,.2,0),'sepia':(.03,0,.25)}
def load(p):
    w,h=map(int,subprocess.check_output(['identify','-format','%w %h',p]).split());return np.frombuffer(subprocess.check_output(['magick',p,'-depth','8','rgb:-']),np.uint8).reshape(h,w,3)/255
def save(a,p):subprocess.run(['magick','-size',f'{a.shape[1]}x{a.shape[0]}','-depth','8','rgb:-','-quality','85',p],input=(np.clip(a,0,1)*255+.5).astype(np.uint8).tobytes(),check=True)
def blur(a,r):
    k=np.exp(-np.arange(-3*r,3*r+1)**2/(2*r*r));k/=k.sum()
    for ax in(0,1):a=np.apply_along_axis(lambda v:np.convolve(np.pad(v,3*r,'edge'),k,'valid'),ax,a)
    return a
if __name__=='__main__':
    ids=sys.argv[1:]or list(L);im={n:load(str(R/f'images/color/base-{n}-1.jpg'))for n in('portrait','scene')};im['portrait']=im['portrait']**.78  # face lifted evenly before every look
    if not sys.argv[1:]:save(im['portrait'],str(R/'images/color/original-portrait.jpg'));save(im['scene'],str(R/'images/color/original-scene.jpg'))
    g=np.linspace(0,1,33);B,G,Rr=np.meshgrid(g,g,g,indexing='ij');cube=np.stack([Rr,G,B],-1).reshape(-1,3)
    hot={n:blur(np.clip((lum(a)[...,0]-.82)/.18,0,1),9)for n,a in im.items()}if any(FX.get(i,(0,0))[1]for i in ids)else{}
    for i in ids:
        o=look(i,cube);open(R/f'luts/{i}.cube','w').write(f'TITLE "{i} (approximation, style library)"\nLUT_3D_SIZE 33\n'+'\n'.join('%.5f %.5f %.5f'%tuple(r)for r in o)+'\n')
        for n,a in im.items():
            x=look(i,a);gr,ha,vi=FX.get(i,(0,0,0));h,w=x.shape[:2]
            if ha:x=1-(1-x)*(1-hot[n][...,None]*np.array([1,.22,.12])*ha*(1-lum(a)*.75))
            if vi:yy,xx=np.mgrid[-1:1:h*1j,-1:1:w*1j];x=x*(1-vi*np.clip((xx**2+yy**2)-.6,0,1))[...,None]
            if gr:x=x+np.random.default_rng(7).normal(0,gr,(h,w,1))*(1-np.abs(lum(x)-.45))
            save(x,str(R/f'images/color/{i}-{n}.jpg'))
    print(len(ids),'looks written')
