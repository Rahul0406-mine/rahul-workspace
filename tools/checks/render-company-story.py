#!/usr/bin/env python3
"""Validate structured narrative and render the fixed company reading document.

Draft output is the default. --publish is allowed only with research, runtime and
independent semantic review gates passed; it also requires the canonical company path.
"""
import argparse
import sys
from analysis_runtime import load,dump,contracts,local_path,gate_report,run_key,item_records,object_hash

def validate_story(story,bundle,claims,review):
    contract=load(local_path('.claude/checklists/company-story.yaml'))
    errors=[];numbers={c['number'] for c in claims['claims']};outcomes={run_key(o):o for o in bundle['outcomes']}
    if story.get('company')!=bundle['company'] or story.get('study_version')!=bundle['study_version']:errors.append('Story identity mismatch')
    expected=[section['name'] for part in contract['parts'] for section in part['sections']]
    actual=[s.get('name') for s in story.get('sections',[])]
    if actual!=expected:errors.append('Story must contain every fixed section in order, without duplicates')
    shared=contracts()[1]
    for section in story.get('sections',[]):
        if section.get('status') not in shared['outcome_contract']['status_values']:errors.append(f"{section.get('name')}: invalid section status")
        if not section.get('paragraphs') and not section.get('limits'):errors.append(f"{section.get('name')}: empty section without missing-evidence reason")
        for paragraph in section.get('paragraphs',[]):
            if not paragraph.get('text'):errors.append('Empty story paragraph')
            if paragraph.get('answer_type') not in shared['answer_types']:errors.append('Story paragraph missing evidence type')
            if not paragraph.get('claim_numbers') and not paragraph.get('outcome_references'):errors.append('Unsupported story paragraph')
            if any(n not in numbers for n in paragraph.get('claim_numbers',[])):errors.append('Story cites unknown claim')
            for ref in paragraph.get('outcome_references',[]):
                target=outcomes.get((ref.get('job'),ref.get('run_item_key')))
                if target is None or ref.get('study_version')!=bundle['study_version']:errors.append('Story cites missing or stale outcome')
                elif ref.get('result_item_key') is not None and ref['result_item_key'] not in {i['item_key'] for i in item_records(target)}:errors.append('Story cites missing result item')
    result=gate_report(bundle,claims)
    expected_hashes={'claims':object_hash(claims),'outcomes':object_hash(bundle),'story':object_hash(story),'story_contract':object_hash(contract),'prompt_library':object_hash(shared)}
    hashes_current=review.get('artifact_hashes')==expected_hashes
    independent=(review.get('company')==bundle['company'] and hashes_current and review.get('verdict')=='pass' and not review.get('unresolved_material_findings') and review.get('independent') is True and review.get('study_version')==bundle['study_version'])
    result['story_errors']=errors;result['independent_review_passed']=independent;result['review_artifacts_current']=hashes_current;result['expected_review_hashes']=expected_hashes
    result['publication_ready']=not errors and result['structural_verdict']=='pass' and result['research_verdict']=='pass' and bundle.get('mode')=='production' and independent
    return result

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ('claims','outcomes','story','output'):parser.add_argument('--'+name,required=True)
    parser.add_argument('--review');parser.add_argument('--report');parser.add_argument('--publish',action='store_true')
    args=parser.parse_args();claims=load(args.claims);bundle=load(args.outcomes);story=load(args.story);review=load(args.review) if args.review else {}
    report=validate_story(story,bundle,claims,review)
    if args.report:dump(args.report,report)
    if report['errors'] or report['story_errors']:raise ValueError('\n'.join(report['errors']+report['story_errors']))
    output=local_path(args.output);canonical=local_path(f"Work/job-hunt/master_docs/{claims['company'].lower()}.md")
    if output==canonical and not args.publish:raise ValueError('Canonical master requires explicit publish mode')
    if args.publish and (not report['publication_ready'] or output!=canonical):raise ValueError('Publication gates did not pass or output is not canonical')
    if args.publish and output.exists():
        backup=local_path(f"Work/job-hunt/company-research/{claims['company'].lower()}/analysis/master-before-{bundle['study_version']}.md")
        if backup.exists():raise ValueError('Preserved master copy already exists; do not overwrite history')
        backup.write_bytes(output.read_bytes())
    contract=load(local_path('.claude/checklists/company-story.yaml'))
    lines=[f"# {claims['company']}: company analysis",'',contract['header']['disclosure'],'',f"Study: {story['study_version']}. Evidence checked: {story.get('checked_at','not stated')}. Status: {'publication gates passed' if report['publication_ready'] else 'diagnostic draft; research or review gates incomplete'}.",'']
    sections={s['name']:s for s in story['sections']}
    for part in contract['parts']:
        lines += ['## '+part['name'],'',part['audience'],'']
        for section in part['sections']:
            value=sections[section['name']];lines+=['### '+section['name'],'']
            for paragraph in value.get('paragraphs',[]):
                citations=[]
                for number in paragraph.get('claim_numbers',[]):
                    claim=next(c for c in claims['claims'] if c['number']==number);citations.append(f"[source {number}]({claim['url']})")
                lines += [paragraph['text']+' ('+paragraph['answer_type']+'). '+', '.join(citations),'']
            lines += ['Evidence limit: '+limit for limit in value.get('limits',[])];lines+=['']
    output.parent.mkdir(parents=True,exist_ok=True);output.write_text('\n'.join(lines)+'\n')
    print(f"Rendered {'master' if args.publish else 'draft'}; publication ready: {report['publication_ready']}")
    return 0
if __name__=='__main__':
    try:sys.exit(main())
    except (OSError,ValueError,KeyError,TypeError) as exc:print(f'FAIL: {exc}');sys.exit(1)
