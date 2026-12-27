import urllib.request,re,os
O='/home/claude/build/fonts/'
F=dict(cinzel=('Cinzel',[700]),ebgaramond=('EB Garamond',[500,700,'500i']),cormorantsc=('Cormorant SC',[700]),oldstandardtt=('Old Standard TT',[400,700]),playfairdisplay=('Playfair Display',[700,900]),shipporimincho=('Shippori Mincho',[600]),imfellenglish=('IM Fell English',[400]),fraunces=('Fraunces',[600,900]),ibmplexsans=('IBM Plex Sans',[400,700]),ibmplexmono=('IBM Plex Mono',[400]),bricolagegrotesque=('Bricolage Grotesque',[500,800]),jost=('Jost',[600]),archivonarrow=('Archivo Narrow',[700]),spacegrotesk=('Space Grotesk',[700]),gochihand=('Gochi Hand',[400]),kalam=('Kalam',[400]),caveatbrush=('Caveat Brush',[400]))
g=lambda u:urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'curl/8'})).read()
for d,(n,ws) in F.items():
    for w in ws:
        css=g('https://fonts.googleapis.com/css?family='+n.replace(' ','+')+':'+str(w)).decode(); u=re.findall(r'url\((https://fonts.gstatic.com[^)]+)\)',css); 
        f=n.replace(' ','')+'-'+str(w).replace('i','Italic')+'.ttf'; b=g(u[0]); open(O+f,'wb').write(b); print(f,len(b),len(u))
    try: open(O+'license-'+d+'.txt','wb').write(g(f'https://raw.githubusercontent.com/google/fonts/main/ofl/{d}/OFL.txt'))
    except Exception as e: print(d,e)
