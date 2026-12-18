#!/bin/bash
# usage: search.sh "<query>" <file-slug>   (reads Taplio post search in the Orca tab; read only)
cd "$(dirname "$0")"
orca snapshot --interactive >/dev/null 2>&1
REF=$(orca snapshot 2>/dev/null | grep -o 'textbox[^[]*\[ref=e[0-9]*\]' | grep -i "topic\|:" | head -1 | grep -o 'e[0-9]*\]' | tr -d ']')
[ -z "$REF" ] && REF=$(orca snapshot 2>/dev/null | grep 'textbox' | head -1 | grep -o 'ref=e[0-9]*' | cut -d= -f2)
orca fill --element "$REF" --value "$2" >/dev/null 2>&1
orca keypress --key Enter >/dev/null 2>&1
sleep 7
orca snapshot > "raw-$1.txt" 2>&1
python3 -I - "raw-$1.txt" <<'P'
import sys,re
t=open(sys.argv[1]).read().split('\n')
posts=[];cur=None
for i,l in enumerate(t):
    m=re.match(r'\s+- button "([^"]+)" \[ref=e\d+\]$',l)
    if m and i+1<len(t) and 'StaticText' not in l and cur is None and m.group(1) not in('Save','Remix') and not re.search(r'Post options|Published|Content|Creator|Keywords|Sort|Most|Adjust|Clear|Open|1 Pub',m.group(1)):
        pass
for i,l in enumerate(t):
    if 'StaticText "' in l:
        s=l.split('StaticText "',1)[1].rstrip('"')
        if len(s)>120: posts.append((t[max(0,i-14):i],s))
for ctx,s in posts:
    name=next((re.search(r'button "([^"]+)"',c).group(1) for c in ctx if re.search(r'button "[^"]{3,}" \[ref',c) and 'Post options' not in c),'?')
    print('-',name,'|',s.replace('\\n',' ')[:260])
P
