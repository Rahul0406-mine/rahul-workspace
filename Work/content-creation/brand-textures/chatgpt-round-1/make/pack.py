import os,shutil,zipfile,json
B='/home/claude/build/'; O='/home/claude/out/'; P='/home/claude/pack/'; from build import BATCH,CAT
shutil.rmtree(P,ignore_errors=True); os.makedirs(P); shutil.copy('/home/claude/rahul-workspace/Work/content-creation/brand-looks/map-data.json',B)
W=json.load(open(B+'words.json'))
for b in range(1,6):
    f=[]
    def add(src,dst): f.append((src,dst))
    for x in('HANDOFF.md','check.py','words.json','map-data.json'): add(B+x,x)
    for x in('styles.csv','credits.csv'): add(O+'common/'+x,x)
    for d,s in((O+'common/sheets/','sheets/'),(O+f'b{b}/sheets/','sheets/'),(B+'pictures/','pictures/'),(B+'closeups/','closeups/'),(B+'fonts/','fonts/')):
        for x in sorted(os.listdir(d)): add(d+x,s+x)
    if b<5:
        for c in BATCH[b]: add(B+f'layouts/{c}.svg',f'layouts/{c}.svg'); add(B+f'layouts/{c}.png',f'layouts/{c}.png')
    sh=[d for _,d in f if d.startswith('sheets/') and d.endswith('.jpg')]
    t=f'# Batch {b}: '+(', '.join(CAT[c] for c in BATCH[b]) if b<5 else 'three full sets')+'\n\nRead `HANDOFF.md` to the end first. It is the whole job.\n\nSheets to open and read the check word from ('+str(len(sh))+'):\n'+''.join(f'- `{x}`\n' for x in sh)+'\nAll files:\n'+''.join(f'- `{d}` ({max(1,round(os.path.getsize(s)/1024))} KB)\n' for s,d in f)
    with zipfile.ZipFile(P+f'batch-{b}.zip','w',zipfile.ZIP_DEFLATED) as z:
        z.writestr(f'batch-{b}/00-LIST.md',t)
        for s,d in f: z.write(s,f'batch-{b}/{d}')
    print(b,len(f)+1,round(os.path.getsize(P+f'batch-{b}.zip')/1e6,1),'MB',len(sh))
shutil.copy(B+'HANDOFF.md',P)
