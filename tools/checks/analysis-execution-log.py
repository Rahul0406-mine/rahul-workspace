#!/usr/bin/env python3
"""Immutable attempt records for research, analysis and checks.

Start BEFORE execution. Finish saves the original response and validation report.
The ledger proves what was recorded, not that a model or tool was actually called;
executor and invocation evidence must honestly identify the actual execution.
"""
import argparse
import fcntl
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys

ROOT=Path(__file__).resolve().parents[2]

def now():
    return subprocess.check_output([sys.executable,str(ROOT/'.machine/scripts/records.py'),'now'],text=True).strip()

def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()

def encode(value):
    return json.dumps(value,sort_keys=True,ensure_ascii=False,separators=(',',':')).encode()

def write_new(path,value):
    path=Path(path)
    with path.open('xb') as stream:stream.write(json.dumps(value,ensure_ascii=False,indent=2).encode()+b'\n')

def snapshot(source,destination):
    source=Path(source).resolve();destination=Path(destination)
    destination.parent.mkdir(parents=True,exist_ok=True)
    with source.open('rb') as src,destination.open('xb') as dst:shutil.copyfileobj(src,dst)
    return {'original_path':str(source),'snapshot':str(destination.name if destination.parent.name not in ('inputs',) else Path('inputs')/destination.name),'sha256':digest(destination),'bytes':destination.stat().st_size}

def events(path):
    if not path.exists():return []
    return [json.loads(line) for line in path.read_text().splitlines() if line.strip()]

def append_event(root,value):
    path=root/'events.jsonl'
    with path.open('a+',encoding='utf-8') as stream:
        fcntl.flock(stream.fileno(),fcntl.LOCK_EX)
        stream.seek(0);previous=[json.loads(line) for line in stream if line.strip()]
        value=dict(value,previous_hash=previous[-1]['event_hash'] if previous else None)
        value['event_hash']=hashlib.sha256(encode(value)).hexdigest()
        stream.seek(0,os.SEEK_END);stream.write(json.dumps(value,ensure_ascii=False)+'\n');stream.flush();os.fsync(stream.fileno())
        fcntl.flock(stream.fileno(),fcntl.LOCK_UN)

def start(root,kind,name,prompt,inputs,executor,retry_of=None):
    root=Path(root).resolve();root.mkdir(parents=True,exist_ok=True)
    if retry_of:
        old=json.loads((root/retry_of/'request.json').read_text())
        if old['kind']!=kind or old['name']!=name:raise ValueError('Retry must identify the same kind and named job or query')
        if not (root/retry_of/'result.json').exists():raise ValueError('Prior attempt is still unfinished')
    for number in range(1,10000000):
        attempt=root/f'attempt-{number:06d}'
        try:attempt.mkdir();break
        except FileExistsError:continue
    request={'id':attempt.name,'kind':kind,'name':name,'started_at':now(),'executor':executor,'retry_of':retry_of,'prompt':snapshot(prompt,attempt/'prompt.snapshot'),'inputs':[],'recording_rule':'Snapshot created before execution; finish must preserve the actual response without replacing it with corrected output.'}
    for number,path in enumerate(inputs,1):request['inputs'].append(snapshot(path,attempt/'inputs'/f'{number:03d}-{Path(path).name}'))
    write_new(attempt/'request.json',request)
    append_event(root,{'event':'started','attempt':attempt.name,'at':request['started_at'],'request_sha256':digest(attempt/'request.json')})
    return attempt

def finish(attempt,response,checks,status,invocation):
    attempt=Path(attempt).resolve();root=attempt.parent
    if (attempt/'result.json').exists():raise ValueError('Finished attempt is immutable; create a linked retry')
    request=json.loads((attempt/'request.json').read_text())
    started=[e for e in events(root/'events.jsonl') if e['event']=='started' and e['attempt']==attempt.name]
    if len(started)!=1 or started[0]['request_sha256']!=digest(attempt/'request.json'):raise ValueError('Start record missing or changed')
    for entry in [request['prompt']]+request['inputs']:
        if digest(attempt/entry['snapshot'])!=entry['sha256']:raise ValueError('Captured instructions or inputs changed')
    check_data=json.loads(Path(checks).read_text())
    if check_data.get('verdict') not in ('pass','fail'):raise ValueError('Check record needs verdict pass or fail')
    if status=='accepted' and check_data['verdict']!='pass':raise ValueError('Cannot accept failed validation')
    if not invocation or not str(invocation).strip():raise ValueError('Actual invocation identity or honest execution description required')
    result={'id':attempt.name,'finished_at':now(),'status':status,'invocation':invocation,'response':snapshot(response,attempt/'response.snapshot'),'checks':snapshot(checks,attempt/'checks.snapshot'),'request_sha256':digest(attempt/'request.json')}
    if result['finished_at']<request['started_at']:raise ValueError('Finish precedes start')
    write_new(attempt/'result.json',result)
    append_event(root,{'event':'finished','attempt':attempt.name,'at':result['finished_at'],'status':status,'result_sha256':digest(attempt/'result.json')})
    return result

def verify(root):
    root=Path(root).resolve();rows=events(root/'events.jsonl');errors=[];previous=None;starts={};finishes={}
    for row in rows:
        unsigned={k:v for k,v in row.items() if k!='event_hash'}
        if row.get('previous_hash')!=previous or row.get('event_hash')!=hashlib.sha256(encode(unsigned)).hexdigest():errors.append('Event hash chain broken')
        previous=row.get('event_hash');key=row.get('attempt')
        bucket=starts if row.get('event')=='started' else finishes if row.get('event')=='finished' else None
        if bucket is None:errors.append('Unknown ledger event');continue
        if key in bucket:errors.append('Duplicate lifecycle event')
        bucket[key]=row
    directories={p.name:p for p in root.glob('attempt-*') if p.is_dir()}
    for name,attempt in directories.items():
        try:
            request=json.loads((attempt/'request.json').read_text())
            if name not in starts or starts[name]['request_sha256']!=digest(attempt/'request.json'):errors.append(f'{name}: changed or unlogged request')
            for entry in [request['prompt']]+request['inputs']:
                if digest(attempt/entry['snapshot'])!=entry['sha256']:errors.append(f'{name}: changed input snapshot')
            if (attempt/'result.json').exists():
                result=json.loads((attempt/'result.json').read_text())
                if name not in finishes or finishes[name]['result_sha256']!=digest(attempt/'result.json'):errors.append(f'{name}: changed or unlogged result')
                if result['request_sha256']!=digest(attempt/'request.json'):errors.append(f'{name}: stale request binding')
                for entry in [result['response'],result['checks']]:
                    if digest(attempt/entry['snapshot'])!=entry['sha256']:errors.append(f'{name}: changed response or checks')
            elif name in finishes:errors.append(f'{name}: finished event without result')
        except (OSError,KeyError,ValueError) as exc:errors.append(f'{name}: {exc}')
    if (set(starts)|set(finishes))-set(directories):errors.append('Ledger names missing attempt directories')
    return {'verdict':'fail' if errors else 'pass','errors':errors,'started':len(starts),'finished':len(finishes),'pending':sorted(set(starts)-set(finishes)),'limits':['Immutable records establish artifact integrity, not independent proof of tool/model execution. Verify invocation evidence and executor identity.']}

def main():
    parser=argparse.ArgumentParser(description=__doc__);sub=parser.add_subparsers(dest='command',required=True)
    p=sub.add_parser('start');p.add_argument('--root',required=True);p.add_argument('--kind',choices=['research','analysis','check','fixture'],required=True);p.add_argument('--name',required=True);p.add_argument('--prompt',required=True);p.add_argument('--input',action='append',default=[]);p.add_argument('--executor',required=True);p.add_argument('--retry-of')
    p=sub.add_parser('finish');p.add_argument('--attempt',required=True);p.add_argument('--response',required=True);p.add_argument('--checks',required=True);p.add_argument('--status',choices=['accepted','rejected','tool-error'],required=True);p.add_argument('--invocation',required=True)
    p=sub.add_parser('verify');p.add_argument('--root',required=True)
    args=parser.parse_args()
    if args.command=='start':print(start(args.root,args.kind,args.name,args.prompt,args.input,args.executor,args.retry_of));return 0
    if args.command=='finish':print(json.dumps(finish(args.attempt,args.response,args.checks,args.status,args.invocation)));return 0
    report=verify(args.root);print(json.dumps(report,indent=2));return 0 if report['verdict']=='pass' else 1
if __name__=='__main__':
    try:sys.exit(main())
    except (OSError,ValueError,KeyError,TypeError) as exc:print(f'FAIL: {exc}');sys.exit(1)
