#!/usr/bin/env python3
"""Test immutable attempt lifecycle and production outcome bindings. Fixtures only."""
from copy import deepcopy
import json
from pathlib import Path
from analysis_runtime import ROOT,load,dump,imported,contracts,execution_errors

base=ROOT/'.machine/Building/analysis-execution-repair/ledger-regressions'
base.mkdir(parents=True,exist_ok=True)
for number in range(1,100000):
    test=base/f'run-{number:05d}'
    try:test.mkdir();break
    except FileExistsError:continue
log=imported('analysis-execution-log');checks=[]
def check(name,passed):
    checks.append({'check':name,'passed':bool(passed)})
    if not passed:raise AssertionError(name)
claims=load(ROOT/'Work/job-hunt/company-research/secfix/analysis/pilot/claims.yaml')
old=load(ROOT/'Work/job-hunt/company-research/secfix/analysis/pilot/outcomes.yaml')
response=deepcopy(next(o for o in old['outcomes'] if o['job']=='company-one-sentence'))
run=deepcopy(next(r for r in old['runs'] if r['job']==response['job']))
packet={'company':claims['company'],'study_version':claims['study_version'],'run':run,'fixed_prompt':next(p for p in contracts()[1]['prompts'] if p['id']==response['job'])}
dump(test/'prompt.yaml',packet);dump(test/'claims.yaml',claims)
(test/'passed.json').write_text(json.dumps({'verdict':'pass','fixture':True}));(test/'failed.json').write_text(json.dumps({'verdict':'fail','fixture':True}))
root=test/'ledger'
attempt=log.start(root,'analysis',response['job']+' for '+response['run_item_key'],test/'prompt.yaml',[test/'claims.yaml'],'explicit unit fixture, not a company execution')
response['execution_attempt']=attempt.name;dump(test/'response.yaml',response)
log.finish(attempt,test/'response.yaml',test/'passed.json','accepted','Synthetic lifecycle fixture, not a model call')
check('Saved prompt, input and original response verify',log.verify(root)['verdict']=='pass')
bundle={**old,'mode':'production','execution_log':str(root.relative_to(ROOT)),'outcomes':[response]}
check('Accepted response binds to exact prompt and captured claims',not execution_errors(bundle,claims))
changed=deepcopy(bundle);changed['outcomes'][0]['reasoning']='Changed after recording'
check('Changed outcome cannot reuse accepted attempt',bool(execution_errors(changed,claims)))
changed=deepcopy(bundle);changed['outcomes'][0]['execution_attempt']='attempt-999999'
check('Missing execution attempt is rejected',bool(execution_errors(changed,claims)))
changed=deepcopy(bundle);changed['outcomes'][0]['execution_attempt']='../outside'
check('Execution attempt cannot escape ledger path',bool(execution_errors(changed,claims)))
changed=deepcopy(claims);changed['claims'][0]['statement']='Changed source claim'
check('Changed input cannot reuse prior model record',bool(execution_errors(bundle,changed)))
try:log.finish(attempt,test/'response.yaml',test/'passed.json','accepted','duplicate');duplicate=False
except ValueError:duplicate=True
check('Finished attempt cannot be overwritten',duplicate)
retry=log.start(root,'analysis',response['job']+' for '+response['run_item_key'],test/'prompt.yaml',[test/'claims.yaml'],'fixture',attempt.name)
try:log.finish(retry,test/'response.yaml',test/'failed.json','accepted','invalid acceptance');invalid=False
except ValueError:invalid=True
check('Failed checks cannot create accepted result',invalid)
log.finish(retry,test/'response.yaml',test/'failed.json','rejected','Failure fixture, preserved original response')
check('Rejected attempt and retry preserve history',log.verify(root)['verdict']=='pass')
(attempt/'response.snapshot').write_text('Tampered test fixture')
check('Tampering with saved response is detected',log.verify(root)['verdict']=='fail')
report={'verdict':'pass','case_count':len(checks),'cases':checks,'fixture_only':True,'limits':['These tests exercise recording integrity; they are not model executions or Secfix analysis outcomes.']}
(base/'report.json').write_text(json.dumps(report,indent=2));(test/'report.json').write_text(json.dumps(report,indent=2));print(f'PASS: {len(checks)} execution-ledger regression checks')
