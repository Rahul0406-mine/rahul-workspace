import glob,re,json,os,collections,itertools
W='/home/claude/work'; OUT=W+'/final'
V=open('/mnt/project-files/creator-studio/emotion-analysis/tag-system-v1.md').read()
def norm(s): return re.sub(r'\s+',' ',re.sub(r'\s*\(.*?\)','',s.strip()).replace('"','').replace('“','').replace('”','')).strip().lower()
# canonical vocab from tables A and B
canon={}
def tables(section):
    s=V[V.index(section):]; s=s[:s.index('\n### ',5)]
    for l in s.splitlines():
        if l.startswith('| ') and not l.startswith('| Tag') and not l.startswith('|---'):
            c=[x.strip() for x in l.strip('|').split('|')]
            tag=c[0]; subs=re.split(r',\s*(?![^()]*\))',c[1])
            for sb in subs:
                nm=norm(sb)
                canon[(norm(tag),nm)]=(tag,re.sub(r'\s*\(.*?\)','',sb).replace('"','').strip())
tables('### A. Move'); tables('### B. Function')
def lst(section):
    s=V[V.index(section):].split('\n',1)[1].strip().split('\n\n')[0]
    return {norm(x):re.sub(r'\s*\(.*?\)','',x).replace('"','').strip().rstrip('.') for x in re.split(r',\s*(?![^()]*\))',s.strip().rstrip('.'))}
DEV=lst('### C. Retention'); ST=lst('### D. Creator'); FE=lst('### E. Viewer')
unk=collections.Counter()
def ct(v):
    v=v.strip()
    if norm(v) in ('other','other:-'): return ('other','')
    if ':' not in v: unk[v]+=1; return (v,'')
    t,s=v.split(':',1)
    if norm(t)=='start': return ('Start','')
    k=(norm(t),norm(s))
    if k in canon: return canon[k]
    for (a,b),val in canon.items():
        if a==k[0] and (b.startswith(k[1]) or k[1].startswith(b)): return val
    unk[v]+=1; return (t.strip().title(),s.strip())
def cl(v,d):
    n=norm(v).rstrip('.')
    if n in d: return d[n]
    for k,x in d.items():
        if k.startswith(n) or n.startswith(k): return x
    unk[v]+=1; return v
creators=json.load(open(W+'/creators.json'))
plat={}
for f in glob.glob('/home/claude/extract/refs/references/shorts/*/*/analysis.md'):
    plat[f.split('/')[-2]]=f.split('/')[-3]
titles={}
for f in glob.glob('/home/claude/extract/refs/references/shorts/*/*/analysis.md'):
    titles[f.split('/')[-2]]=open(f).readline().lstrip('# ').strip()
for f in glob.glob('/home/claude/rahul-workspace/Work/content-creation/references/long-form/notes/*.md'):
    m=re.search(r'([A-Za-z0-9_-]{11})\.md$',f)
    if m: titles[m.group(1)]=open(f).readline().lstrip('# ').strip()
scripts=[]
J=json.load(open(W+'/jobs.json'))
for f in sorted(glob.glob(W+'/lines/S.*.tsv')):
    vid=os.path.basename(f)[2:-4]; scripts.append(('short',vid,[W+f'/out/{vid}.tsv']))
longs=collections.OrderedDict()
for j in J:
    if 'video' in j: longs.setdefault(j['video'],[]).append(W+f"/out/{j['id']}.tsv")
for v,fs in longs.items(): scripts.append(('long',v,fs))
data=[]
for kind,vid,fs in scripts:
    rows=[]
    for f in fs:
        for l in open(f):
            r=l.rstrip('\n').split('\t')
            if len(r)!=11: continue
            n,ts,line,mv,fn,dv,st,fe,it,kw,note=r
            mt,ms=ct(mv); ft,fsub=ct(fn)
            devs=[cl(d,DEV) for d in re.split(r';\s*',dv) if d.strip() not in ('-','')]
            rows.append(dict(n=n,ts=ts,line=line,mt=mt,ms=ms,ft=ft,fs=fsub,dev=devs,st=cl(st,ST) if norm(st)!='other' else 'other',fe=cl(fe,FE) if norm(fe)!='other' else 'other',it=int(it),kw=kw,note=note))
    data.append(dict(kind=kind,id=vid,creator=creators.get(vid,'?'),title=titles.get(vid,''),rows=rows,platform=plat.get(vid,'youtube')))
print('unknown values',unk.most_common(15))
json.dump(data,open(W+'/all.json','w'))
print(len(data), sum(len(d['rows']) for d in data))
