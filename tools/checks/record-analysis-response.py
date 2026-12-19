#!/usr/bin/env python3
"""Validate and retain one actual response; import only an accepted outcome.

The original response is always preserved. Rejected responses need a new linked
attempt; do not rewrite their files and call the rewritten text the original.
"""
import argparse
from copy import deepcopy
from pathlib import Path
import sys
from analysis_runtime import load,dump,gate_report,local_path,digest,imported,run_key

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ('claims','outcomes','response','attempt','invocation'):parser.add_argument('--'+name,required=True)
    args=parser.parse_args();attempt=local_path(args.attempt);log=imported('analysis-execution-log')
    if (attempt/'result.json').exists():raise ValueError('Attempt already finished; retained response cannot be replaced')
    request=log.json.loads((attempt/'request.json').read_text());packet=load(attempt/request['prompt']['snapshot'])
    claims=load(args.claims);bundle=load(args.outcomes);raw=load(args.response)
    errors=[]
    if request['kind']!='analysis' or run_key(raw)!=run_key(packet['run']):errors.append('Response does not belong to this actual prompt attempt')
    if raw.get('execution_attempt')!=attempt.name:errors.append('Response must identify its started execution attempt')
    if any(run_key(o)==run_key(raw) for o in bundle.get('outcomes',[])):errors.append('A result for this run is already accepted; no silent replacement')
    for filename in (args.claims,args.outcomes):
        source=Path(filename).resolve();captured=next((x for x in request['inputs'] if x['original_path']==str(source)),None)
        if captured is None or captured['sha256']!=digest(source):errors.append('Input changed after execution started; retry against current snapshot')
    trial=deepcopy(bundle);trial.setdefault('outcomes',[]).append(raw)
    try:report=gate_report(trial,claims,complete=False)
    except (KeyError,TypeError,ValueError) as exc:report={'execution_admitted':False,'errors':['Malformed response: '+str(exc)]}
    errors+=report.get('errors',[])
    verdict='pass' if not errors and report.get('execution_admitted') else 'fail'
    checked={'verdict':verdict,'errors':errors,'gate':report,'check':'Actual saved response validated before canonical import; partial run validation does not certify full study.'}
    checks_path=attempt/'validation.original.json';log.write_new(checks_path,checked)
    log.finish(attempt,args.response,checks_path,'accepted' if verdict=='pass' else 'rejected',args.invocation)
    if verdict=='pass':
        dump(args.outcomes,trial);print('Accepted original response and imported exactly one outcome.');return 0
    print('Rejected response preserved; canonical outcomes unchanged.')
    for error in errors:print('FAIL:',error)
    return 1
if __name__=='__main__':
    try:sys.exit(main())
    except (OSError,ValueError,KeyError,TypeError) as exc:print(f'FAIL: {exc}');sys.exit(1)
