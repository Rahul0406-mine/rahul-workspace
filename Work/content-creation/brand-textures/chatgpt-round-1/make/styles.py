import json,glob,os,csv
from PIL import Image,ImageDraw,ImageFont
Image.MAX_IMAGE_PIXELS=None
CC='/home/claude/rahul-workspace/Work/content-creation/'; A=CC+'style-library/images/art/'; B='/home/claude/build/'
KEPT='''renaissance fresco leonardo-notebooks vermeer engraving etching-aquatint stipple-hedcut scratchboard scientific-plate gesture-drawing pencil-charcoal bruegel arcimboldo silhouette beardsley greek-vase mosaic stained-glass klimt rinpa-gold-screen kintsugi blue-white-porcelain ukiyo-e hokusai sumi-e chinese-ink-landscape ink-wash watercolor monet impressionism pointillism post-impressionism fauvism expressionism munch schiele cubism klee kandinsky mondrian suprematism hilma-af-klint surrealism belle-epoque-poster wpa-poster risograph gouache-midcentury photomontage-collage american-comic editorial-cartoon painted-anime-background pixel-art low-poly doodle-sketch monoline-line-art marker-sketch ballpoint-pen colored-pencil chalkboard oil-impasto acrylic pollock kusama'''.split()
E={}
for x in 'bcdef':
    for e in json.load(open(CC+f'style-library/entries/art-{x}.json')): E[e['id']]=e
def pics(i): return [f for f in sorted(glob.glob(A+i+'-*')) if not f.endswith(('stipple-hedcut-3.jpg','photomontage-collage-3.jpg','photomontage-collage-4.jpg','photomontage-collage-5.jpg')) and os.path.basename(f).rsplit('.',1)[0].replace('-real','').rsplit('-',1)[0]==i]
if __name__=='__main__':
    os.makedirs(B+'pictures',exist_ok=True); tot=0
    print(len(KEPT),len(set(KEPT)))
    for i in KEPT:
        P=pics(i); assert P,i
        for f in P:
            im=Image.open(f).convert('RGB'); im.thumbnail((1400,1400),Image.LANCZOS); o=B+'pictures/'+os.path.basename(f).rsplit('.',1)[0]+'.jpg'
            if max(Image.open(f).size)<=1300 and f.endswith('.jpg'): open(o,'wb').write(open(f,'rb').read())
            else: im.save(o,quality=82)
            tot+=os.path.getsize(o)
    print(len(os.listdir(B+'pictures')),tot/1e6)
