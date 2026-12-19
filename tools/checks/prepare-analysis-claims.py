#!/usr/bin/env python3
"""Prepare numbered claims from human/agent-extracted passages; never infer facts from link labels."""
import argparse
import sys
from analysis_runtime import load, dump, local_path, digest, claim_errors, research_check

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--candidates', required=True)
    parser.add_argument('--research-log', required=True)
    parser.add_argument('--output', required=True)
    parser.add_argument('--mode', choices=['production','diagnostic'], default='production')
    parser.add_argument('--legacy-view', help='Also write the old study claims file, generated from these numbered claims, for the existing study checker')
    args=parser.parse_args()
    candidates=load(args.candidates)
    output=local_path(args.output)
    previous=load(output) if output.exists() else {}
    document={key:candidates[key] for key in ('company','study_version','scope')}
    document['research_log']=str(local_path(args.research_log).relative_to(local_path('.')))
    document['claims']=[]
    old={c['number']:c for c in previous.get('claims',[])}
    if previous and any(previous.get(k)!=document.get(k) for k in ('company','study_version','scope')):
        raise ValueError('Existing claim log belongs to another company, version or scope; use a new version path')
    for claim in candidates.get('claims',[]):
        claim=dict(claim)
        if 'number' not in claim: raise ValueError('Candidate needs a stable explicit number; no automatic renumbering')
        claim['source_sha256']=digest(local_path(claim['source_path']))
        if claim['number'] in old and any(claim.get(k)!=old[claim['number']].get(k) for k in ('statement','url','quotation','scope')):
            raise ValueError(f'Claim {claim["number"]} changed meaning; assign a new number and retain old evidence')
        document['claims'].append(claim)
    if set(old)-{c['number'] for c in document['claims']}:raise ValueError('Existing claim numbers cannot disappear')
    errors=claim_errors(document)
    research_errors=research_check(local_path(args.research_log))
    if args.mode=='production':errors+=research_errors
    if errors:
        print('\n'.join(errors));return 1
    if args.legacy_view:
        target=local_path(args.legacy_view)
        if target.exists() and 'generated_from' not in (load(target) or {}):
            print(f'FAIL: {args.legacy_view} is a hand written historical claims file; use a new path, it is never overwritten. Nothing was written.');return 1
    document['preparation']={'mode':args.mode,'research_gate':'fail' if research_errors else 'pass','research_errors':research_errors,'publication_ready':False}
    dump(output,document)
    if args.legacy_view:
        legacy={'company':document['company'],'checked_at':max((c['date']['checked'] for c in document['claims']),default=None),'generated_from':str(output.relative_to(local_path('.'))),'note':'Generated view. Edit the numbered claims file, never this one.','claims':[
            {'id':f'C{c["number"]}','claim':c['statement'],'entity':document['scope'].get('entity'),'source_url_or_path':c['url'],'excerpt_or_locator':c['quotation'],'source_date':c['date']['published'] or 'unknown','checked_at':c['date']['checked'],'evidence_type':c['kind'],'retrieval_status':c['retrieval'],'limitation':'A quotation proves what was published, not the underlying fact.'} for c in document['claims']]}
        import importlib.util
        spec=importlib.util.spec_from_file_location('check_company_study',local_path('tools/checks/check-company-study.py'));study=importlib.util.module_from_spec(spec);spec.loader.exec_module(study)
        import re
        notes={c['number']:c.get('conflict_resolution') for c in document['claims']}
        for topic,rx in study.TOPICS.items():
            group=[c for c in document['claims'] if re.search(rx,c['statement'],re.I)]
            if len(group)>=2:
                ids=', '.join(f'C{c["number"]}' for c in group)
                resolved='; '.join(sorted({notes[c['number']] for c in group if notes[c['number']]})) or 'not yet reviewed'
                legacy['claims'].append({'id':f'{topic.replace(" ","-")}-conflict','claim':f'Same-topic claims {ids} on {topic} are listed together for conflict review. Resolution: {resolved}.','entity':document['scope'].get('entity'),'source_url_or_path':'generated from the numbered claims','excerpt_or_locator':ids,'source_date':'unknown','checked_at':legacy['checked_at'],'evidence_type':'generated','retrieval_status':'not applicable','limitation':'Generated listing; it records no judgment unless a candidate carries a conflict_resolution note.'})
        dump(target,legacy)
    print(f'Prepared {len(document["claims"])} source-checked claims; research gate {document["preparation"]["research_gate"]}; mode {args.mode}.')
    return 0
if __name__=='__main__':
    try:sys.exit(main())
    except (OSError,ValueError,KeyError,TypeError) as exc:print(f'FAIL: {exc}');sys.exit(1)
