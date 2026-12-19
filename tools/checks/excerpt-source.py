#!/usr/bin/env python3
"""Print capped windows around exact phrases from a saved source, so a whole page never enters context.

Usage: excerpt-source.py <saved file> <phrase> [<phrase> ...] [--window 300] [--cap 4000]
HTML is reduced to text first. Exits 1 if a phrase is not found (never guess around a miss).
"""
import argparse
import re
import sys
from pathlib import Path
from analysis_runtime import source_text, normalize

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('file');parser.add_argument('phrases',nargs='+')
    parser.add_argument('--window',type=int,default=300);parser.add_argument('--cap',type=int,default=4000)
    args=parser.parse_args()
    text=normalize(source_text(Path(args.file)))
    out=[];missing=[]
    for phrase in args.phrases:
        hit=re.search(re.escape(normalize(phrase)),text,re.I)
        if not hit:missing.append(phrase);continue
        out.append(f'[{phrase}] ...{text[max(0,hit.start()-args.window):hit.end()+args.window][:2*args.window+hit.end()-hit.start()]}...')
    printed='\n\n'.join(out)
    print(printed[:args.cap]+('\n[capped]' if len(printed)>args.cap else ''))
    if missing:
        print('NOT FOUND: '+'; '.join(missing),file=sys.stderr);return 1
    return 0
if __name__=='__main__':
    sys.exit(main())
