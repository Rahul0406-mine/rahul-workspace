import sys,glob,os,re,json
W='/home/claude/work'
J=json.load(open(W+'/jobs.json'))
bad=0
def check(inp,outp):
    global bad
    if not os.path.exists(outp): print('MISSING',outp); bad+=1; return
    I=[l.split('\t',2) for l in open(inp).read().splitlines()]
    O=[l.split('\t') for l in open(outp).read().splitlines() if l.strip()]
    if any(len(r)!=11 for r in O): print('COLS',outp,[r[0] for r in O if len(r)!=11][:5]); bad+=1
    by={}
    for r in O: by.setdefault(re.sub(r'[a-z]$','',r[0]),[]).append(r)
    norm=lambda s:re.sub(r'\[[^\]]*\]|\s+','',s).lower()
    for n,ts,t in I:
        if n not in by: print('LINE MISSING',outp,n); bad+=1; continue
        joined=''.join(r[2] for r in by[n])
        if norm(joined)!=norm(t): print('TEXT DIFF',outp,n,repr(t[:60]),repr(joined[:60])); bad+=1
    extra=set(by)-{i[0] for i in I}
    if extra: print('EXTRA',outp,sorted(extra)[:5]); bad+=1
for j in J:
    if j['id'].startswith('shorts'):
        for f in j['files']:
            id=os.path.basename(f)[2:-4]; check(f,f'{W}/out/{id}.tsv')
    else:
        if os.path.exists(f"{W}/out/{j['id']}.tsv") or '--all' in sys.argv: check(j['files'][0],f"{W}/out/{j['id']}.tsv")
for id in ['sQtye43eyTs','hB5sq4QV6NA','DhFPY3lA3Xq']: check(f'{W}/lines/S.{id}.tsv',f'{W}/out/{id}.tsv')
print('problems',bad)
