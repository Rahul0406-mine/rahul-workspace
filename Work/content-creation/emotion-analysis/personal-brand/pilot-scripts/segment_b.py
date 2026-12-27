import re,sys,json
# usage: segment.py transcript.txt kind(short|long) out.tsv
src,kind,out=sys.argv[1:4]
txt=open(src).read()
pieces=[]  # (ts, text)
for ln in txt.splitlines():
    m=re.match(r'\[\s*([0-9:.]+)(?:-\s*[0-9.]+)?\]\s*(.*)',ln)
    if not m: continue
    ts,t=m.group(1),m.group(2)
    t=re.sub(r'\[(music|laughter|applause|snorts|gasps|sighs[^\]]*|sighs and gasps)\]','',t,flags=re.I)
    t=t.replace('>>',' [>>] ')
    pieces.append((ts,t.strip()))
def fmt(ts):
    if ':' in ts: return ts
    s=float(ts); return f"{int(s//60):02d}:{int(s%60):02d}"
# build char stream with ts positions
stream='';marks=[]
for ts,t in pieces:
    if not t: continue
    marks.append((len(stream),fmt(ts))); stream+=t+' '
stream=re.sub(r'\s+',' ',stream)
# recompute marks roughly: rebuild exact
stream='';marks=[]
for ts,t in pieces:
    t=re.sub(r'\s+',' ',t).strip()
    if not t: continue
    marks.append((len(stream),fmt(ts))); stream+=t+' '
sents=[];start=0
for m in re.finditer(r'(?<=[.?!])\s+(?=[A-Z"\'0-9])|(?<=,)\s+(?=(?:but|although|though)\s)|\s+(?=\[>>\])',stream):
    sents.append((start,stream[start:m.start()].strip())); start=m.end()
sents.append((start,stream[start:].strip()))
def tsat(pos):
    r=marks[0][1]
    for p,t in marks:
        if p<=pos: r=t
        else: break
    return r
with open(out,'w') as f:
    n=0
    for p,s in sents:
        if not s or not re.search(r'[A-Za-z0-9]',s): continue
        n+=1; f.write(f"{n}\t{tsat(p)}\t{s}\n")
print(out,n)
