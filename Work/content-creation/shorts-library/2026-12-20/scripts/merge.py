import json, os, re, glob, subprocess, base64, sys
P='/home/user/restore/r02/shorts-library/parts/'; N='/home/user/work/parts-new/'
REF_DIRS=[P+'ref_frames/',P+'w08_ref_frames/',P+'w12_ref_frames/','/home/user/work/ref_new/greg-isenberg/','/home/user/work/ref_new/nate-herk/']
SH='/home/user/restore/r01/references/shorts/'
OUT='/home/user/merge/out/'; os.makedirs(OUT+'refs',exist_ok=True)
BATCH={
 'greg':['w01','w02','w03','w04','w07','greg-4','w08','w09','w15','w16','w16b','w17','w17b','w18','w19','w20','w28','w29'],
 'nate':['w10','w11','w21','w22','w23','w24','w25','w26','w27','w30','w31'],
 'nick':['w12','w13','w14'],
 'harry':['w05','w06'],
}
FOLDER={'greg':'greg-isenberg','nate':'nate-herk','nick':'nick-saraev','harry':'harry-long'}
def path(b,ext):
    for d in (N,P):
        if os.path.exists(d+b+ext): return d+b+ext
def vidpath(v):
    for s in ('youtube','instagram'):
        p=SH+s+'/'+v+'/video.mp4'
        if os.path.exists(p): return p
report={}
for key,batches in BATCH.items():
    G={}; order=[]; ex={}; out={'transitions':[],'face_cam_layouts':[],'editing_shorts':{},'sound_shorts':{},'colours_shorts':{},'emphasis_methods':[],'fonts':[],'not_rebuilt':[]}
    js=[]
    def addseen(gid, items, src):
        tgt=G[gid] if gid in G else ex.setdefault(gid,{'seen_in':[]})
        for s in items or []:
            if isinstance(s,dict) and s not in tgt['seen_in']: tgt['seen_in'].append(s)
    for b in batches:
        jp=path(b,'.json')
        if jp:
            d=json.load(open(jp))
            for g in d.get('graphics',[]):
                gid=g['id']
                full=len([k for k in g if k not in('id','seen_in','reuse','refs')])>0
                if full and gid not in G:
                    g=dict(g); g.setdefault('seen_in',[]); g.setdefault('refs',[]); G[gid]=g; order.append(gid)
                elif full and gid in G:
                    for r in g.get('refs',[]):
                        if r not in G[gid]['refs']: G[gid]['refs'].append(r)
                    addseen(gid,g.get('seen_in'),b)
                else:
                    if gid in G:
                        for r in g.get('refs',[]) or []:
                            if r not in G[gid]['refs']: G[gid]['refs'].append(r)
                    addseen(gid,g.get('seen_in'),b)
            for gid,items in (d.get('seen_in_existing') or {}).items(): addseen(gid,items,b)
            for k in ('transitions','face_cam_layouts','emphasis_methods','fonts'):
                for x in d.get(k,[]) or []:
                    if x not in out[k]: out[k].append(x)
            for k in ('editing_shorts','sound_shorts','colours_shorts'):
                out[k].update(d.get(k,{}) or {})
            for x in d.get('not_rebuilt',[]) or []:
                if x not in out['not_rebuilt']: out['not_rebuilt'].append(x)
        jsp=path(b,'.js')
        if jsp: js.append((b,open(jsp).read()))
    # ids referenced as existing but actually defined later in shorts -> move
    for gid in list(ex):
        if gid in G:
            for s in ex[gid]['seen_in']:
                if s not in G[gid]['seen_in']: G[gid]['seen_in'].append(s)
            del ex[gid]
    graphics=[G[i] for i in order]
    for g in graphics:
        for s in g['seen_in']:
            try: s['at_s']=float(s.get('at_s',0) or 0)
            except: s['at_s']=0.0
        for a in g.get('animation',[]) or []:
            try: a['at_s']=float(a.get('at_s',0) or 0)
            except: a['at_s']=0.0
        g['seen_in'].sort(key=lambda s:(str(s.get('video')),s['at_s']))
        g.setdefault('cat','Overlay'); g.setdefault('type','motion'); g.setdefault('dur',3); g.setdefault('ui_id',g['id']); g.setdefault('desc',''); g.setdefault('name',g['id'])
        if not g.get('dur'): g['dur']=3
        g['form']='short'
    # refs
    [g.__setitem__('refs',g['refs'][:1]) for g in graphics]
    names=set(r for g in graphics for r in g['refs'])|set(f for l in out['face_cam_layouts'] for f in (l.get('frames') or [])[:1])
    refdata={}; missing=[]; regen=0
    for n in sorted(names):
        src=next((d+n for d in REF_DIRS if os.path.exists(d+n)),None)
        tmp=OUT+'refs/'+n
        if not src:
            m=re.match(r'sh_(.+?)_([0-9.]+)s_',n)
            vp=vidpath(m.group(1)) if m else None
            if vp:
                subprocess.run(['ffmpeg','-y','-v','error','-ss',m.group(2),'-i',vp,'-frames:v','1','-vf','scale=540:-2','-q:v','3',OUT+'refs/full_'+n],check=False)
                if os.path.exists(OUT+'refs/full_'+n): src=OUT+'refs/full_'+n; regen+=1
        if not src: missing.append(n); continue
        b=subprocess.run(['ffmpeg','-v','error','-i',src,'-vf','scale=216:-2','-q:v','9','-f','image2pipe','-vcodec','mjpeg','-'],capture_output=True).stdout
        if b: refdata[n]='data:image/jpeg;base64,'+base64.b64encode(b).decode()
        else: missing.append(n)
    for g in graphics: g['refs']=[r for r in g['refs'] if r in refdata]
    for l in out['face_cam_layouts']: l['frames']=[f for f in (l.get('frames') or [])[:1] if f in refdata]
    out['graphics']=graphics; out['seen_in_existing']=ex
    json.dump({'shorts':out,'refData':refdata},open(OUT+key+'.json','w'),ensure_ascii=False)
    code=''.join('\n/* shorts part %s */\ntry{\n%s\n}catch(e){console.error("shorts part failed","%s",e);}\n'%(b,c,b) for b,c in js)
    open(OUT+key+'.js','w').write(code)
    report[key]={'graphics':len(graphics),'static':sum(g['type']=='static' for g in graphics),'videos':len(out['editing_shorts']),'refs':len(refdata),'regen':regen,'missing_refs':len(missing),'existing_seen':len(ex),'js_bytes':len(code),'ref_bytes':sum(len(v) for v in refdata.values())}
print(json.dumps(report,indent=1))
