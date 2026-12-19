#!/usr/bin/env python3
"""Render one fixed prompt with exact selected runtime inputs. Does not invoke a model."""
import argparse
import sys
import yaml
from importlib.util import spec_from_file_location, module_from_spec
from analysis_runtime import load,dump,contracts,claim_errors,validate_outcomes,run_key,scope_compatible,local_path,research_check,selected_inputs,expected_domain

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--claims',required=True);parser.add_argument('--outcomes',required=True)
    parser.add_argument('--job',required=True);parser.add_argument('--item',default='company');parser.add_argument('--output',required=True)
    parser.add_argument('--ledger-root');parser.add_argument('--executor',default='Codex main session');parser.add_argument('--retry-of')
    args=parser.parse_args();claims=load(args.claims);bundle=load(args.outcomes)
    errors=claim_errors(claims)+validate_outcomes(bundle,claims,False)
    # Planned runs may lack outcomes while being rendered; malformed existing outputs remain errors.
    if errors:raise ValueError('\n'.join(errors))
    data,library,runtime=contracts();prompt=next((p for p in library['prompts'] if p['id']==args.job),None)
    if prompt is None:raise ValueError('Unknown job')
    run=next((r for r in bundle['runs'] if run_key(r)==(args.job,args.item)),None)
    if run is None:raise ValueError('Requested run is not registered')
    job=next(j for j in data['jobs'] if j['id']==args.job)
    expected=expected_domain(job,bundle,runtime)
    if args.item not in expected or run['scope'] != expected[args.item]:raise ValueError('Requested run has invalid derived scope')
    if bundle.get('mode') == 'production':
        if not args.ledger_root:raise ValueError('Production prompt execution requires an immutable attempt ledger')
        admission = research_check(local_path(claims['research_log']))
        if admission: raise ValueError('Production research gate failed: ' + '; '.join(admission))
    by_run={run_key(o):o for o in bundle['outcomes']};inputs=[]
    jobs={j['id']:j for j in data['jobs']};assemblies={a['id']:a for a in data['assemblies']}
    dependency_errors, _, required = selected_inputs(run, by_run, jobs, assemblies, bundle['study_version'])
    for name in required:
        if not jobs[name].get('repeat_for') and (name,'company') not in by_run: dependency_errors.append('Required parent run is unfinished: '+name)
        if name not in bundle.get('coverage',{}): dependency_errors.append('Required input coverage is unfinished: '+name)
    if dependency_errors: raise ValueError('; '.join(dependency_errors))
    for ref in run.get('dependencies',[]):
        target=by_run.get((ref['job'],ref['run_item_key']))
        if target is None:raise ValueError('Required dependency is not finished')
        inputs.append(target)
    def definition(key):
        value=load(local_path('.claude/checklists/analysis-framework-definitions.yaml'))
        for part in key.split('.'):value=value[part]
        return value
    shared={k:v for k,v in library.items() if k!='prompts'}
    packet={'company':claims['company'],'study_version':claims['study_version'],'run':run,'shared_contract':shared,'fixed_prompt':prompt,'definition_values':{k:definition(k) for k in prompt['definitions']},'claims':[c for c in claims['claims'] if scope_compatible(run['scope'],c['scope'])],'selected_outcomes':inputs,'research_coverage':load(local_path(claims['research_log'])),'rules':{p:local_path(p).read_text() for p in prompt.get('rules_files',[])},'personal_evidence':bundle.get('personal_evidence',{}),'execution_note':'Execute this fixed prompt with these inputs; preserve missing evidence. Do not treat this rendered packet as a completed outcome.'}
    dump(args.output,packet);print(f'Rendered {args.job} for {args.item}')
    if args.ledger_root:
        spec=spec_from_file_location('execution_log',local_path('tools/checks/analysis-execution-log.py'));log=module_from_spec(spec);spec.loader.exec_module(log)
        attempt=log.start(args.ledger_root,'analysis',args.job+' for '+args.item,args.output,[args.claims,args.outcomes],args.executor,args.retry_of)
        print('Execution attempt started before response:',attempt)
    return 0
if __name__=='__main__':
    try:sys.exit(main())
    except (OSError,ValueError,KeyError,TypeError) as exc:print(f'FAIL: {exc}');sys.exit(1)
