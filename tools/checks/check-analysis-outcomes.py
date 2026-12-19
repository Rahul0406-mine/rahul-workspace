#!/usr/bin/env python3
"""Validate real runtime claims, outcomes, references, repeated coverage and calculation audit."""
import argparse
import sys
from analysis_runtime import load,dump,gate_report

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--claims',required=True)
    parser.add_argument('--outcomes',required=True)
    parser.add_argument('--report')
    parser.add_argument('--partial',action='store_true',help='Validate existing runs without certifying full coverage.')
    args=parser.parse_args()
    report=gate_report(load(args.outcomes),load(args.claims),not args.partial)
    if args.partial:report['limits'].append('Partial run check; full job coverage not certified.')
    if args.report:dump(args.report,report)
    print(f"Structure: {report['structural_verdict']}; research: {report['research_verdict']}; mode: {report['mode']}; publication ready: false")
    for error in report['errors']:print('FAIL:',error)
    return 0 if report['execution_admitted'] else 1
if __name__=='__main__':
    try:sys.exit(main())
    except (OSError,ValueError,KeyError,TypeError) as exc:print(f'FAIL: {exc}');sys.exit(1)
