# contact sheet: sheet.py out.jpg cols width img...   (label = file stem)
import sys, os
from PIL import Image, ImageDraw
out,cols,w=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); fs=sys.argv[4:]
h=int(w*9/16); rows=(len(fs)+cols-1)//cols
S=Image.new("RGB",(cols*w,rows*h),"black"); d=ImageDraw.Draw(S)
for i,f in enumerate(fs):
    x,y=(i%cols)*w,(i//cols)*h
    S.paste(Image.open(f).convert("RGB").resize((w,h)),(x,y))
    t=os.path.splitext(os.path.basename(f))[0]
    d.rectangle([x,y,x+8+7*len(t),y+14],fill="black"); d.text((x+4,y+2),t,fill="yellow")
S.save(out,quality=82)
