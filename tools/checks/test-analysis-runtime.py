#!/usr/bin/env python3
"""Adversarial regression checks for the analysis runtime, using the bounded Secfix case.

No model calls; the tests verify mechanical rejection, not company truth.
"""
from pathlib import Path
from copy import deepcopy
import subprocess
import sys
from analysis_runtime import load,dump,validate_outcomes,claim_errors,calculation_errors,object_hash,imported,digest,ROOT

BASE=ROOT/'Work/job-hunt/company-research/secfix/analysis/pilot'
OUT=ROOT/'.machine/Building/analysis-execution-repair/tests'
OUT.mkdir(parents=True,exist_ok=True)
claims=load(BASE/'claims.yaml');bundle=load(BASE/'outcomes.yaml');results=[]
def check(name,passed):
    results.append({'check':name,'passed':bool(passed)})
    if not passed:raise AssertionError(name)
def rejected(name,change):
    trial=deepcopy(bundle);change(trial);check(name,bool(validate_outcomes(trial,claims)))
def outcome(data,name):return next(o for o in data['outcomes'] if o['job']==name)
check('Real-source diagnostic claims validate',not claim_errors(claims))
check('Complete diagnostic outcome replay validates structurally',not validate_outcomes(bundle,claims))
rejected('Reject unknown claim reference',lambda d:outcome(d,'company-one-sentence')['claim_numbers'].append(99999))
rejected('Reject wrong study version',lambda d:outcome(d,'company-one-sentence').update(study_version='changed'))
rejected('Reject duplicate outcome run',lambda d:d['outcomes'].append(deepcopy(d['outcomes'][0])))
rejected('Reject omitted registered outcome',lambda d:d['outcomes'].pop())
rejected('Reject missing job coverage',lambda d:d['coverage'].pop('claim-answer-types'))
rejected('Reject undeclared dependency',lambda d:next(r for r in d['runs'] if r['job']=='company-one-sentence')['dependencies'].append({'job':'proof-of-work-picked','run_item_key':'company','result_item_key':None,'study_version':d['study_version']}))
rejected('Reject omitted scoped dependency',lambda d:next(r for r in d['runs'] if r['job']=='final-segments-decided')['dependencies'].pop())
rejected('Reject empty run scope',lambda d:next(r for r in d['runs'] if r['job']=='claim-answer-types').update(scope={}))
rejected('Reject company-wide empty scope',lambda d:d.update(scope={}))
def rebind(d):
    run=next(r for r in d['runs'] if r['job']=='segment-personal-job')
    run['scope']['candidate_segment']='another-group'
    matching=next(o for o in d['outcomes'] if (o['job'],o['run_item_key'])==(run['job'],run['run_item_key']))
    matching['scope']=dict(run['scope'])
rejected('Reject valid item key rebound to different parent group',rebind)
rejected('Reject classification outside closed set',lambda d:outcome(d,'segment-switching-balance-judged')['result'].update(choice='easy'))
def unsupported_yes(d):
    o=outcome(d,'segment-needs-distinct-tested');o.update(status='partial',claim_numbers=[],outcome_references=[]);o['result']['answer']='yes'
rejected('Reject partial yes without provenance',unsupported_yes)
def missing_extra(d):
    o=outcome(d,'first-value-step-described');o['result'].pop('time_to_first_value',None)
    for item in o['result'].get('items',[]):item.pop('time_to_first_value',None)
rejected('Reject absent declared first-value timing field',missing_extra)
rejected('Reject non-string yes value',lambda d:outcome(d,'segment-needs-distinct-tested')['result'].update(answer=True))
rejected('Reject uncited sentence',lambda d:outcome(d,'company-one-sentence')['result'].update(proposition_trace=[]))
def bad_partial_sentence(d):
    o=outcome(d,'company-one-sentence')
    o.update(status='partial',claim_numbers=[],outcome_references=[])
    o['result']['proposition_trace']=[{'arbitrary':'not a reference'}]
rejected('Reject partial sentence with fabricated nonempty trace',bad_partial_sentence)
rejected('Reject trace pointing to nonexistent claim',lambda d:outcome(d,'company-one-sentence')['result'].update(proposition_trace=[{'claim_numbers':[999999]}]))
rejected('Reject text standing in for trace references',lambda d:outcome(d,'company-one-sentence')['result'].update(proposition_trace=['source exists']))
rejected('Reject trace citation omitted from top provenance',lambda d:outcome(d,'company-one-sentence').update(claim_numbers=[]))
rejected('Reject too-long sentence',lambda d:outcome(d,'company-one-sentence')['result'].update(sentence='word '*31))
bad=deepcopy(claims);bad['claims'][0]['quotation']='This quotation does not exist in source.'
check('Reject invented quotation',bool(claim_errors(bad)))
bad=deepcopy(claims);bad['claims'][0]['source_sha256']='changed'
check('Reject modified source bytes',bool(claim_errors(bad)))
bad=deepcopy(claims);bad['claims'][0]['scope']={}
check('Reject claim with empty scope',bool(claim_errors(bad)))
# Arithmetic inputs must equal structured source observations, not arbitrary numbers attached to a real citation.
observation={1:{'numeric_value':100,'metric':{'unit':'currency','period':'2025','definition':'accounting revenue','currency':'USD'},'scope':{'entity':'Example'}},2:{'numeric_value':120,'metric':{'unit':'currency','period':'2026','definition':'accounting revenue','currency':'USD'},'scope':{'entity':'Example'}}}
inputs=[{'claim_number':n,'value':c['numeric_value'],'entity':'Example',**c['metric']} for n,c in observation.items()]
figure={'value':20,'unit':'percent','calculation':{'operation':'growth percent','inputs':inputs,'decimal_places':4}}
check('Accept correct compatible growth computation',not calculation_errors(figure,observation))
f=deepcopy(figure);f['calculation']['inputs'][1]['value']=180
check('Reject numeric input not matching cited claim',bool(calculation_errors(f,observation)))
f=deepcopy(figure);f['value']=21
check('Reject wrong computed result',bool(calculation_errors(f,observation)))
f=deepcopy(figure);f['calculation']['operation']='divide';f['value']=100/120
check('Reject division across different periods',bool(calculation_errors(f,observation)))
f=deepcopy(figure);f['calculation']['inputs'][0]['currency']='EUR'
check('Reject incompatible source currency',bool(calculation_errors(f,observation)))
f=deepcopy(figure);f['calculation']['inputs'][0]['value']=0
check('Reject zero growth baseline',bool(calculation_errors(f,observation)))
def calculation_case(operation,first,second,unit,value,currency='not applicable',**extra):
    observations={1:{'numeric_value':first[0],'metric':first[1],'scope':{'entity':'Example'}},2:{'numeric_value':second[0],'metric':second[1],'scope':{'entity':'Example'}}}
    operands=[{'claim_number':number,'value':source['numeric_value'],'entity':'Example',**source['metric']} for number,source in observations.items()]
    figure={'value':value,'unit':unit,'currency':currency,'calculation':{'operation':operation,'inputs':operands,'decimal_places':4,**extra}}
    return figure,observations
revenue=(1000000,{'unit':'currency','period':'2025','definition':'accounting revenue','currency':'USD'})
employees=(10,{'unit':'people','period':'2025','definition':'average employees','currency':'not applicable'})
f,observations=calculation_case('revenue per employee',revenue,employees,'currency per employee',100000,'USD')
check('Accept currency revenue divided by average employee count',not calculation_errors(f,observations))
wrong=deepcopy(f);wrong['calculation']['inputs'][1]['period']='2026'
check('Reject revenue per employee with unmatched period',bool(calculation_errors(wrong,observations)))
wrong=deepcopy(f);wrong['calculation']['inputs'][1]['definition']='end-date employees'
check('Reject endpoint staff count passed as period-average count',bool(calculation_errors(wrong,observations)))
cash=(1200000,{'unit':'currency','period':'2026-11-30','definition':'available cash','currency':'USD'})
burn=(100000,{'unit':'currency per month','period':'2026-11','period_start':'2026-11-01','period_end':'2026-11-30','definition':'monthly net cash use','currency':'USD'})
f,observations=calculation_case('runway months',cash,burn,'months',12,assumed_constant_rate=True,assumptions=['Measured monthly net cash use is assumed to continue after the cash date.'])
check('Accept dated cash divided by aligned monthly burn',not calculation_errors(f,observations))
wrong=deepcopy(f);wrong['calculation']['inputs'][0]['definition']='cumulative funding'
check('Reject funding substituted for available cash',bool(calculation_errors(wrong,observations)))
wrong=deepcopy(f);wrong['calculation']['inputs'][1]['period_end']='2026-10-31'
check('Reject cash and burn without aligned measurement boundary',bool(calculation_errors(wrong,observations)))
wrong=deepcopy(f);wrong['calculation'].pop('assumptions')
check('Reject runway without explicit forecast assumption',bool(calculation_errors(wrong,observations)))
wrong=deepcopy(f);wrong['calculation']['inputs'][1]['value']=0
check('Reject zero monthly burn as finite runway',bool(calculation_errors(wrong,observations)))
cost=(1200,{'unit':'currency per customer','period':'2026-11','definition':'customer acquisition cost','currency':'USD','cohort':'new November customers'})
profit=(100,{'unit':'currency per customer per month','period':'2026-11','definition':'monthly gross profit per customer','currency':'USD','cohort':'new November customers'})
f,observations=calculation_case('acquisition payback months',cost,profit,'months',12)
check('Accept cohort-matched acquisition cost divided by monthly gross profit',not calculation_errors(f,observations))
wrong=deepcopy(f);wrong['calculation']['inputs'][1]['cohort']='all customers'
check('Reject acquisition payback mixing customer cohorts',bool(calculation_errors(wrong,observations)))
wrong=deepcopy(f);wrong['calculation']['inputs'][1]['currency']='EUR'
check('Reject acquisition payback mixing currencies',bool(calculation_errors(wrong,observations)))
def command(arguments):
    return subprocess.run([sys.executable,*arguments],cwd=ROOT,text=True,capture_output=True)
# A pending run cannot omit its dependencies, even though its outcome does not yet exist.
minimal={k:deepcopy(v) for k,v in bundle.items() if k not in ('runs','outcomes','coverage')}
minimal['runs']=[deepcopy(next(r for r in bundle['runs'] if r['job']==name)) for name in ('claim-answer-types','company-one-sentence')]
minimal['runs'][1]['dependencies']=[]
minimal['outcomes']=[deepcopy(outcome(bundle,'claim-answer-types'))];minimal['coverage']={'claim-answer-types':bundle['coverage']['claim-answer-types']}
dump(OUT/'missing-input.yaml',minimal)
cmd=['tools/checks/render-analysis-job.py','--claims',str(BASE/'claims.yaml'),'--outcomes',str(OUT/'missing-input.yaml'),'--job','company-one-sentence','--output',str(OUT/'bad-packet.yaml')]
check('Renderer rejects pending run with no required dependency',command(cmd).returncode!=0)
minimal['mode']='production';minimal['runs']=minimal['runs'][:1];dump(OUT/'production.yaml',minimal)
cmd=['tools/checks/render-analysis-job.py','--claims',str(BASE/'claims.yaml'),'--outcomes',str(OUT/'production.yaml'),'--job','claim-answer-types','--output',str(OUT/'production-packet.yaml')]
check('Renderer rejects production admission with incomplete research',command(cmd).returncode!=0)
renderer=imported('render-company-story');story=load(BASE/'story.yaml')
initial=renderer.validate_story(story,bundle,claims,{})
review={'company':'Secfix','study_version':bundle['study_version'],'independent':True,'verdict':'pass','unresolved_material_findings':[],'artifact_hashes':initial['expected_review_hashes']}
check('Current review is bound to actual artifacts',renderer.validate_story(story,bundle,claims,review)['independent_review_passed'])
changed=deepcopy(story);changed['sections'][0]['paragraphs'][0]['text']+=' Changed after review.'
check('Modified story invalidates prior semantic review',not renderer.validate_story(changed,bundle,claims,review)['independent_review_passed'])
wrong=deepcopy(review);wrong['company']='Another company'
check('Review cannot transfer between companies',not renderer.validate_story(story,bundle,claims,wrong)['independent_review_passed'])
check('Diagnostic evidence never becomes publication ready',not renderer.validate_story(story,bundle,claims,review)['publication_ready'])
master=ROOT/'Work/job-hunt/master_docs/secfix.md';before=digest(master)
cmd=['tools/checks/render-company-story.py','--claims',str(BASE/'claims.yaml'),'--outcomes',str(BASE/'outcomes.yaml'),'--story',str(BASE/'story.yaml'),'--output',str(master),'--publish']
check('Publication command rejects incomplete research',command(cmd).returncode!=0 and digest(master)==before)
fixture=OUT/'duplicate.yaml';fixture.write_text('company: Secfix\ncompany: Other\n')
try:load(fixture);duplicate_rejected=False
except ValueError:duplicate_rejected=True
check('Reject duplicate mapping keys',duplicate_rejected)
dump(OUT/'report.yaml',{'cases':results,'case_count':len(results),'limits':['No independent model execution or complete company research claimed.','Arithmetic observations are synthetic unit fixtures; Secfix source packet is real.']})
print(f'PASS: {len(results)} runtime adversarial and integration checks')
