import sys,time; from styles2 import *
def sw(k):
    t=time.time(); a=Art(620,520,STY[k],3)
    a.text(24,50,k+' label 17',26,'label'); a.text(24,140,'18 topics',92,'head'); a.fill(rrect(24,170,150,110,8),.35,'ink'); a.fill(rrect(190,170,150,110,8),.8,'second'); a.fill(ell(425,225,58,58),.9,'accent')
    a.line(bez([(24,320),(300,320)]),6); a.arrow(bez([(24,370),(150,420),(300,350)]),6); a.dash(bez([(24,440),(300,440)]),5); a.line(rrect(24,460,276,44,10),4); a.text(40,490,'body text, 571 lines',24,'body')
    a.fig('bust',330,260,255); a.out().save(f'/home/claude/prev/sw_{k}.png'); print(k,round(time.time()-t,1),flush=True)
for k in sys.argv[1:]: 
    try: sw(k)
    except Exception as e: import traceback; print(k,traceback.format_exc()[-700:])
