#!/usr/bin/env python3
"""Merge entries into dist for the page: build.py OUTPUT_FOLDER. Images are re-encoded smaller, clips copied."""
import json,pathlib,sys,subprocess,shutil,concurrent.futures as cf
R=pathlib.Path(__file__).resolve().parent.parent;O=pathlib.Path(sys.argv[1]);D=[]
for g in('art','photo','color','design','video'):
    for f in sorted(R.glob(f'entries/{g}*.json')):D+=json.load(open(f))
D=[e for e in D if e['examples'] or e.get('noPicture')]
want=set(['images/color/original-portrait.jpg','images/color/original-scene.jpg'])
for e in D:
    for x in e['examples']:
        if x.get('url'):x['file']=x['url'];continue # linked picture, loads from its source
        want.add(x['file'])
        if x['file'].endswith('.mp4'):want.add(x['file'][:-4]+'.jpg')
def one(f):
    o=O/f;o.parent.mkdir(parents=True,exist_ok=True)
    if o.exists()and o.stat().st_mtime>(R/f).stat().st_mtime:return
    if f.endswith('.mp4'):shutil.copy2(R/f,o);o.touch()
    else:subprocess.run(['magick',str(R/f),'-resize','860x1075>','-strip','-quality','78',str(o)],check=True)
with cf.ThreadPoolExecutor(4)as p:list(p.map(one,sorted(want)))
O.joinpath('data.json').write_text('[\n'+',\n'.join(json.dumps(e,ensure_ascii=False)for e in D)+'\n]\n');shutil.copy(R/'page/index.html',O/'index.html')
json.dump(sorted(want),open(O/'files.txt','w'));print(len(D),'entries',len(want),'media files',sum((O/f).stat().st_size for f in want)//1024//1024,'MB')
