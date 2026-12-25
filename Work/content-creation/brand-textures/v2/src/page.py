import json,glob,os,html,sys
from PIL import Image
from concurrent.futures import ThreadPoolExecutor
R='/mnt/project-files/brand-textures/v2/'; O=R+'page/'; I={e['id']:e for e in json.load(open(R+'index.json'))}; e=html.escape
C=[('lines','Lines','Straight lines, arrows, dashes, underlines and rings. They have to stay clear when thin.',[('chalk','Feels like a person marking up a page. Good for underlines and circles.'),('engrave','The most precise of the three, and it still reads as drawn, not as software.'),('mono','You said you will use this one. It is the calm choice and never fights the text.')],2,'It gives every arrow and rule a trace of old print without hurting clarity.'),
('shapes','Shapes','Bars, circles, rings, pills and bubbles. Big areas, so the surface shows most here.',[('mosaic','You said to use it for shapes. The tiles make one bar look built from many small parts.'),('aqua','Your note asks for this kind of shading. Light, middle and dark steps tell bars apart with one ink.'),('signac','The dabs you liked in the second picture. The most colorful option.')],2,'It separates values with tone alone, so one ink is enough.'),
('marks','Marks and signs','Highlights, checks, crosses, a cursor. They point at one thing, so one strong color is enough.',[('acrylic','A real brush pull behind the words is a stronger highlight than a flat box.'),('leaf','Gold works as the one accent and stays readable under dark text.'),('doodle','You said you will try this. Fast and friendly, best for teaching steps.')],2,'Gold only on the thing to look at gives the whole brand one clear rule.'),
('text','Text','Headlines and big numbers get the style. Small text stays solid so it can be read.',[('fresco','Roman capitals carry the Renaissance idea by themselves, even with no picture.'),('engrave','Letters filled with lines, like the numbers on a banknote.'),('oil','Cracks inside the letters. Strong on dark, only for large sizes.')],1,'It is the clearest sign of a modern Renaissance brand.'),
('figures','Pictures and figures','Objects, statues and round pictures, never your face.',[('stipple','You said we need this. It turns any object into a newspaper portrait.'),('aqua','Grain and hatching give a full drawing with one ink.'),('dark','You said you will use this. The best one for a dark ground.')],2,'It keeps the most detail and matches the shading of the shapes.'),
('surface','Surface effects','The ground, a color fade, a glow, and dimming the rest so one card stands out.',[('oil','The cracks you pointed at in the second Vermeer picture. Quiet from far, rich up close.'),('fresco','A few long cracks and gold that breaks into flakes at the edges.'),('signac','The fade happens dab by dab, so it never looks like a software gradient.')],2,'It is calm enough to sit under text all day.'),
('boxes','Boxes and labels','Cards, flow boxes, pills, icon tiles, tags. The words inside come first.',[('engrave','A heavy line between two fine ones frames a card without shouting.'),('print','Flat color with a dark edge and a thin outline. Very easy to read.'),('porcelain','One blue does everything. The fresh, light option.')],1,'The frame is the same line as the arrows, so boxes and lines belong together.'),
('groups','Text groups','A name line, a title with a smaller line, a list, a caption, a footer.',[('leonardo','Reads like notes from a study. Good for research you want to show.'),('stipple','A newspaper column. The most readable of the three.'),('print','Blue print with red numbers, light and tidy.')],1,'It shows the work behind the claim, which fits an idea bank.'),
('numbers','Numbers and progress','Big numbers, progress bars, meters, a tag, a switch.',[('mosaic','Each tile is a small unit, so progress really looks counted.'),('acrylic','Each unit is one brush pull. Friendly and loud.'),('engrave','Numbers cut like money, which suits results and prices.')],3,'It needs no photo credit, and Numbers 1 does. If you like the tiles more, take Numbers 1.'),
('charts','Chart pieces','Bars, columns, axes, a target line, a table.',[('aqua','Darker grain means more. You can read the order before the numbers.'),('signac','Lively bars, but the texture is busy when a bar is thin.'),('print','The clearest chart of the three, with a fade at the start of each bar.')],1,'Tone does the ranking and leaves gold free for one bar.'),
('connectors','Connectors','Many into one, one into many, and an arrow back to the start.',[('seam','Gold joins the separate pieces, which is what a connector means.'),('mono','Clean and quick to follow, best for big maps.'),('leonardo','Thin pen lines, like a page from a notebook.')],3,'It fits the light ground. Alone, Connectors 1 looks the best, but it needs a dark ground and a photo credit.'),
('screens','Screens and devices','App window, terminal, chat bubble, post card, cursor.',[('dark','A terminal already is light on black, so this feels natural.'),('aqua','Turns a dull screenshot into something worth drawing.'),('mono','Best when the content of the screen matters more than the look.')],2,'A redrawn screen stops looking like every other tool post.')]
LAB=lambda k,i:f'{C[k][1]} {i}'
SETS=[('renaissance','Renaissance','One brown ink, one plaster ground, one gold. Gold goes only on the thing to look at.','This is the one I would take. It follows your note on a modern Renaissance brand, every part comes from public domain art, and it needs no photo credits.',dict(Lines='Lines 2, engraving',Shapes='Shapes 2, etching',**{'Marks and signs':'Marks and signs 2, gold leaf'},Text='Text 1, roman capitals',**{'Pictures and figures':'Pictures and figures 2, etching','Surface effects':'Surface effects 2, plaster cracks and gold flakes','Boxes and labels':'Boxes and labels 1, engraved frame','Text groups':'Text groups 1, Leonardo','Numbers and progress':'Numbers and progress 3, engraving, with gold leaf from Marks 2','Chart pieces':'Chart pieces 1, etching','Connectors':'Connectors 3, Leonardo pen','Screens and devices':'Screens and devices 2, etching'})),
('night','Night','One cream ink, one cracked dark ground, one gold.','The strongest in a feed and on video. The mosaic and the gold seams come from photos that ask for credit and the same license, so each post with them needs a credit line, or those two parts swapped out.',{'Lines':'Lines 2, engraving in cream','Shapes':'Shapes 1, mosaic','Marks and signs':'Marks and signs 2, gold leaf','Text':'Text 3, cracked oil','Pictures and figures':'Pictures and figures 3, scratchboard','Surface effects':'Surface effects 1, Vermeer cracks','Boxes and labels':'Boxes and labels 1, engraved frame in cream','Text groups':'Text groups 2, newspaper','Numbers and progress':'Numbers and progress 1, mosaic','Chart pieces':'Chart pieces 1, etching in cream','Connectors':'Connectors 1, gold seams','Screens and devices':'Screens and devices 1, scratchboard'}),
('daylight','Daylight','One blue ink, one cream paper, one red.','The lightest and easiest to read. It feels more like a poster than Renaissance.',{'Lines':'Lines 3, single line','Shapes':'Shapes 3, Signac dabs in red','Marks and signs':'Marks and signs 1, acrylic brush','Text':'Text 2, engraved letters','Pictures and figures':'Pictures and figures 1, stipple','Surface effects':'Surface effects 3, dab by dab fade','Boxes and labels':'Boxes and labels 2, woodblock','Text groups':'Text groups 3, woodblock','Numbers and progress':'Numbers and progress 2, acrylic brush','Chart pieces':'Chart pieces 3, woodblock','Connectors':'Connectors 2, single line','Screens and devices':'Screens and devices 3, single line'})]
def conv(a):
    s,d,w,q=a
    im=Image.open(s).convert('RGB'); 
    if im.width>w: im=im.resize((w,round(im.height*w/im.width)),Image.LANCZOS)
    im.save(d,'JPEG',quality=q,optimize=True,progressive=True)
jobs=[]
for k,n,_,its,_,_ in C:
    for s in ['plain']+[i[0] for i in its]: jobs.append((R+f'iterations/{k}-{s}.png',O+f'img/{k}-{s}.jpg',1080,84))
for s in SETS:
    jobs+=[(R+f'sets/{s[0]}_post.png',O+f'img/{s[0]}-post.jpg',1080,88),(R+f'sets/{s[0]}_cover.png',O+f'img/{s[0]}-cover.jpg',1600,86)]
for f in glob.glob(R+'previews/*.jpg'): jobs.append((f,O+'img/'+os.path.basename(f),320,84))
if '--html' not in sys.argv:
    with ThreadPoolExecutor(4) as p: list(p.map(conv,jobs))
size={os.path.basename(j[1]):Image.open(j[1]).size for j in jobs}
def img(n,alt,cls='',lazy=True): w,h=size[n]; return f'<img src="img/{n}" width="{w}" height="{h}" alt="{e(alt)}"{" class="+chr(34)+cls+chr(34) if cls else ""}{" loading=lazy" if lazy else ""}>'
M={'extracted':'Pulled from the picture','drawn':'Drawn by code, nothing extracted'}
def origin(s):
    d=I[s]; o='<div class="from">'
    if d.get('source_picture'):
        o+=f'<figure>{img(s+"-source.jpg","Patch of the source picture")}<figcaption>The picture</figcaption></figure>'
        if s+'-part.jpg' in size: o+=f'<figure>{img(s+"-part.jpg","The extracted part")}<figcaption>What I took</figcaption></figure>'
    m=d['method']; m=M.get(m,m[0].upper()+m[1:]); o+=f'<div><p><b>{e(m)}.</b> '+'. '.join(e(v[0].upper()+v[1:]) for v in d['parts'].values())+'.</p>'
    if d.get('source_picture'): o+=f'<p class="src"><a href="{e(d["link"])}">{e(d["source_picture"])}</a>, {e(d["artist"])}, {e(d["license"])}'+(f'; <a href="{e(d["second_picture"]["link"])}">{e(d["second_picture"]["title"])}</a>, {e(d["second_picture"]["artist"])}, {e(d["second_picture"]["license"])}' if d.get('second_picture') else '')+'</p>'
    return o+'</div></div>'
h=[]
for k,n,must,its,pick,why in C:
    h.append(f'<section id="{k}"><div class="head"><h2>{n}</h2><p>{e(must)}</p><p class="pick"><b>My pick: {n} {pick}.</b> {e(why)}</p></div><div class="grid"><article class="plain">{img(k+"-plain.jpg","Plain version of "+n)}<h3>Plain</h3><p>No texture, to compare with.</p></article>')
    for i,(s,w) in enumerate(its,1): h.append(f'<article>{img(f"{k}-{s}.jpg",f"{n} {i}, {I[s]["style"]}")}<h3>{n} {i}<span>{e(I[s]["style"])}</span></h3><p class="sig">{e(I[s]["signature"])}</p><p>{e(w)}</p>{origin(s)}</article>')
    h.append('</div></section>')
sets=''
for i,(k,n,rule,why,tb) in enumerate(SETS):
    sets+=f'<section class="set {k}" id="set-{k}"><div class="head"><h2>{n} set</h2><p class="rule">{e(rule)}</p><p>{e(why)}</p></div><div class="pair">{img(k+"-post.jpg",n+" post")}<div>{img(k+"-cover.jpg",n+" video cover")}<table><tbody>'+''.join(f'<tr><th>{e(a)}</th><td>{e(b)}</td></tr>' for a,b in tb.items())+'</tbody></table></div></div></section>'
fails=[('Single dabs from Derain','Each dab is about 20 pixels in the picture. Made larger they turn into blurry blobs, so real acrylic pulls replaced them.'),('Lettering like Lautrec','It looked like a comic font on burlap, not like him. Dropped.'),('A ground full of Klimt gold flakes','Beautiful alone, but no text stays readable on it. I kept the flakes only for the gold glow in Surface effects 2.'),('Mosaic as one repeating tile','It looked like cracked mud. Now each tile is cut out and laid in rows, straight in bars and in rings in circles.'),('Banknote and Dürer lines','The lines are only 2 to 3 pixels apart in these files, too fine to cut out. I measured the banknote and drew the lines. The Dürer copy was too small to use at all.'),('Pollock threads','I left them out. I had only our own drawn copy to take from, and thrown paint looks random and cheap when code repeats it.'),('Graffiti and Aboriginal dots','Not touched. The painters are not named, so the rights are not clear.')]
code=['A face or a figure in real oil paint. Code can shade a 3D object, but it cannot decide where a brush should go. A painter or an image model would do that better.','Rich ornament, like porcelain flowers or a full engraved banknote border. An illustrator would do it better.','A style of its own for people. These figures come from free 3D scans of statues, so living people would look like marble.']
css='''
:root{color-scheme:light dark;--bg:light-dark(#ffffff,#121110);--ink:light-dark(#171512,#f1ede4);--mut:light-dark(#5d584f,#aaa395);--line:light-dark(#d9d4c8,#37332c);--gold:light-dark(#8a5c00,#e5b750);--soft:light-dark(#f4f1ea,#1d1b18)}
:root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}
*{box-sizing:border-box;min-width:0}html{scroll-padding-top:16px}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 "Schibsted Grotesk",system-ui,sans-serif;overflow-x:clip}
img{max-width:100%;height:auto;display:block}a{color:inherit;text-underline-offset:3px}
header,section,footer{padding:clamp(28px,5vw,64px) max(4vw,16px);max-width:1320px;margin:auto}
h1,h2{font-weight:800;line-height:1.05;margin:0;letter-spacing:-.02em}h1{font-size:clamp(34px,6vw,54px)}h2{font-size:clamp(30px,4.6vw,44px)}
p{margin:0 0 10px;max-width:66ch}header p{font-size:18px;margin-top:14px}
.hero{display:grid;gap:10px;margin-top:22px}.hero a{display:block;text-decoration:none;font-weight:700}.hero img{width:100%}.hero span{display:block;padding:6px 0 4px}
@media(min-width:760px){.hero{grid-template-columns:2fr 1fr;grid-template-rows:auto auto}.hero a:first-child{grid-row:1/3}}
nav{display:flex;gap:8px;overflow-x:auto;padding:18px 0 4px}nav a{flex:none;padding:11px 14px;background:var(--soft);text-decoration:none;font-weight:600;font-size:15px}
section{border-top:1px solid var(--line)}.head{margin-bottom:24px}.head p{margin-top:10px}.pick b{color:var(--gold)}
.grid{display:grid;gap:40px 28px}@media(min-width:860px){.grid{grid-template-columns:1fr 1fr}}
article>img{width:100%}h3{font-size:22px;line-height:1.2;margin:14px 0 6px;font-weight:800}h3 span{display:block;font-size:16px;font-weight:500;color:var(--mut);margin-top:2px}
.sig{font-weight:600}.from{display:grid;grid-template-columns:84px 84px 1fr;gap:10px;margin-top:14px;font-size:14px;line-height:1.45;color:var(--mut)}.from figure{margin:0}.from figure img{width:84px;height:84px;object-fit:cover}.from figcaption{font-size:13px;margin-top:4px}.from div{grid-column:auto/-1}.from p{margin-bottom:6px}
@media(max-width:520px){.from div{grid-column:1/-1}}
.src{overflow-wrap:anywhere}
.set{max-width:none;padding-inline:max(4vw,16px,calc((100vw - 1320px)/2 + 4vw))}
.renaissance{background:#eadfc8;color:#2f1d10}.night{background:#1a150c;color:#efe0c4}.daylight{background:#f3edda;color:#1f3a66}
.rule{font-size:20px;font-weight:700}
.pair{display:grid;gap:22px}@media(min-width:860px){.pair{grid-template-columns:1fr 1.15fr;align-items:start}}.pair img{width:100%}
table{border-collapse:collapse;width:100%;margin-top:18px;font-size:15px}th,td{text-align:left;padding:8px 10px 8px 0;border-top:1px solid color-mix(in srgb,currentColor 25%,transparent);vertical-align:top}th{width:42%;font-weight:700}
dl{margin:0;display:grid;gap:16px}dt{font-weight:800;font-size:18px}dd{margin:2px 0 0;max-width:66ch}@media(min-width:860px){dl{grid-template-columns:1fr 1fr;gap:22px 40px}}
ul{padding-left:20px;max-width:66ch}li{margin-bottom:8px}footer{border-top:1px solid var(--line);font-size:14px;color:var(--mut)}:focus-visible{outline:3px solid var(--gold);outline-offset:2px}
'''
nav=''.join(f'<a href="#{k}">{n}</a>' for k,n,*_ in C)+'<a href="#set-renaissance">The 3 sets</a><a href="#failed">What failed</a>'
doc=f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Brand textures</title><meta name="claude:search" content="A visual comparison page of brand elements drawn in art textures. Twelve categories such as lines, shapes, text and charts, each in a plain version and three art styles, then three full brand sets with a post and a video cover. A moodboard, style tile or texture library to choose from."><meta name="viewport" content="width=device-width,initial-scale=1"><link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Schibsted+Grotesk:wght@400;500;600;700;800&display=swap" rel="stylesheet"><style>{css}</style></head><body>
<header><h1>Brand textures</h1><p>Your elements in the art styles you kept: 12 categories, 3 versions each, then 3 full sets. From each style I took only what makes it different, like the cracks, the line or the tiles, never the subject.</p><p>I would take the Renaissance set. Every version has a name, such as "Lines 2", so you can answer with names.</p>
<div class="hero">{''.join(f'<a href="#set-{k}">{img(k+"-cover.jpg",n+" set, video cover",lazy=False)}<span>{n} set</span></a>' for k,n,*_ in SETS)}</div><nav aria-label="Sections">{nav}</nav></header>
{''.join(h)}{sets}
<section id="failed"><div class="head"><h2>What failed</h2></div><dl>{''.join(f'<div><dt>{e(a)}</dt><dd>{e(b)}</dd></div>' for a,b in fails)}</dl><h3 style="margin-top:34px">What code can't draw well</h3><ul>{''.join(f'<li>{e(x)}</li>' for x in code)}</ul></section>
<footer><p>Numbers come from your idea bank test: 3 videos, 571 lines, 124 notes, 18 topics, all from one creator.</p><p>Statues are free 3D scans from Poly Haven, CC0. Fonts are free from Google Fonts. Mosaic photos by Petar Milosevic and the kintsugi cup photo by Chiara Lorenzetti are CC BY-SA 4.0, changed here into tiles and a gold line, so anything public that uses them needs that credit and the same license.</p></footer></body></html>'''
open(O+'index.html','w').write(doc); print(len(doc),sum(os.path.getsize(f) for f in glob.glob(O+'img/*'))/1e6,len(glob.glob(O+'img/*')))
