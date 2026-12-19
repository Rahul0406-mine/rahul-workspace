import json, re, html, os
R='/home/claude/rahul-workspace/Work/content-creation/references/'
O='/home/user/merge/out/'
def inline(t):
    t=html.escape(t, quote=False)
    t=re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', t)
    t=re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', t)
    t=re.sub(r'`([^`]+)`', r'<span class="mono">\1</span>', t)
    return t
def md(text, skip_h1=True):
    out=[]; lines=text.split('\n'); i=0; panel_open=False
    def close():
        nonlocal panel_open
        if panel_open: out.append('</div>'); panel_open=False
    while i<len(lines):
        l=lines[i]
        if l.startswith('# '):
            i+=1; continue
        if l.startswith('## '):
            close(); out.append('<div class="panel"><h2>%s</h2>'%inline(l[3:])); panel_open=True; i+=1; continue
        if l.startswith('### '):
            out.append('<h3>%s</h3>'%inline(l[4:])); i+=1; continue
        if l.startswith('|'):
            rows=[]
            while i<len(lines) and lines[i].startswith('|'):
                cells=[c.strip() for c in lines[i].strip().strip('|').split('|')]
                if not all(re.fullmatch(r':?-+:?',c) for c in cells): rows.append(cells)
                i+=1
            out.append('<div class="lfscroll"><table><thead><tr>'+''.join('<th>%s</th>'%inline(c) for c in rows[0])+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td>%s</td>'%inline(c) for c in r)+'</tr>' for r in rows[1:])+'</tbody></table></div>')
            continue
        if re.match(r'^\s*[-*] ', l):
            items=[]
            while i<len(lines) and re.match(r'^\s*[-*] ', lines[i]): items.append(re.sub(r'^\s*[-*] ','',lines[i])); i+=1
            out.append('<ul>'+''.join('<li>%s</li>'%inline(x) for x in items)+'</ul>'); continue
        if re.match(r'^\d+\. ', l):
            items=[]
            while i<len(lines) and re.match(r'^\d+\. ', lines[i]): items.append(re.sub(r'^\d+\. ','',lines[i])); i+=1
            out.append('<ol>'+''.join('<li>%s</li>'%inline(x) for x in items)+'</ol>'); continue
        if l.strip():
            if not panel_open: out.append('<div class="panel">'); panel_open=True
            out.append('<p>%s</p>'%inline(l))
        i+=1
    close(); return ''.join(out)
def table(head, rows):
    return '<div class="lfscroll"><table><thead><tr>'+''.join('<th>%s</th>'%h for h in head)+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td>%s</td>'%c for c in r)+'</tr>' for r in rows)+'</tbody></table></div>'
def panel(h, body, conf=None): return '<div class="panel"><h2>%s%s</h2>%s</div>'%(h, (' <span class="conf %s">%s</span>'%(conf,conf)) if conf else '', body)
def ul(items): return '<ul>'+''.join('<li>%s</li>'%x for x in items)+'</ul>'
CR={'greg':('Greg Isenberg','greg-isenberg'),'nate':('Nate Herk','nate-herk'),'nick':('Nick Saraev','nick-saraev'),'harry':('Harry Long','harry-long')}
pages={}
note='<p class="hint">From the shorts study: 36 shorts, 4 creators. Numbers are measured by script, styles are read from frames, rules are our reading. No viewer, watch-time or click data. Merged 2026-12-20.</p>'
# short-form playbook
pb=open(R+'playbook.md').read()
pages['sfplay']=('Short-form playbook','<h1>Short-form playbook</h1>'+note+md(pb))
# creators
def fmtnum(x,d=1):
    return ('%.*f'%(d,x)).rstrip('0').rstrip('.') if isinstance(x,(int,float)) else '-'
for k,(name,folder) in CR.items():
    d=json.load(open(O+k+'.json'))['shorts']
    g=d['graphics']; cats={}
    for x in g: cats[x['cat']]=cats.get(x['cat'],0)+1
    txt=open(R+'creators/'+folder+'.md').read()
    body='<h1>%s: short-form</h1>'%name+note+md(txt)
    # components
    rows=[]
    for x in sorted(g,key=lambda x:(x['cat'],x['name'])):
        s=x['seen_in'][0] if x['seen_in'] else {}
        rows.append([inline(x['name']), inline(x['cat']), 'Static' if x['type']=='static' else 'Motion', '<span class="mono">%s</span> %s s'%(s.get('video',''), fmtnum(s.get('at_s',0),2)) if s else '-', str(len({y.get('video') for y in x['seen_in']}))])
    nst=sum(x['type']=='static' for x in g)
    comp=('<p>%d components copied from frames: %d motion, %d static. Each one is rebuilt and playable in the <b>%s</b> motion library (top row), under the categories that start with "Short:". Every claim there is tagged measured, seen or inferred, and each component links to a reference frame.</p>'%(len(g),len(g)-nst,nst,name)+
          '<p><button class="btn" data-motion="%s">Open the %s library</button></p>'%(k,name)+
          table(['Category','Count'],[[inline(c),str(n)] for c,n in sorted(cats.items(),key=lambda a:-a[1])])+
          '<details class="lfsub"><summary>All %d components</summary>'%len(g)+table(['Component','Category','Type','First seen','Videos'],rows)+'</details>')
    if d['not_rebuilt']: comp+='<details class="lfsub"><summary>Seen but not rebuilt (%d)</summary>'%len(d['not_rebuilt'])+ul([inline(str(x)) for x in d['not_rebuilt']])+'</details>'
    body+=panel('Static and dynamic components', comp, 'seen')
    # per video editing and sound
    e=d['editing_shorts']; so=d['sound_shorts']; vr=[]
    for vid in e:
        a=e[vid]; b=so.get(vid,{})
        vr.append(['<span class="mono">%s</span>'%vid, fmtnum(a.get('cuts'),0), fmtnum(a.get('cuts_per_min')), fmtnum(a.get('median_shot_s'),2), fmtnum(b.get('lufs')), fmtnum(b.get('voice_minus_nonvoice_db')), fmtnum(b.get('words_per_min'),0), inline(str(a.get('caption_style',''))), inline(str(a.get('zooms','')))])
    body+=panel('Editing and sound per video', '<p class="hint">Cuts, shot length, loudness and words per minute are measured. Caption and zoom notes are read from frames.</p>'+table(['Video','Hard cuts','Cuts/min','Median shot s','LUFS','Voice above other sound, dB','Words/min','Captions','Zooms'],vr),'measured')
    tr=[[inline(t['name']), fmtnum(t.get('duration_s'),2) if t.get('duration_s') else '-', inline(str(t.get('evidence','')))] for t in d['transitions']]
    em=[inline(m['method']) for m in d['emphasis_methods']]
    fo=sorted({re.sub(r'\s*\(closest match\)','',f['name']) for f in d['fonts']})
    body+=panel('Transitions, emphasis and fonts', '<h3>Transitions (%d)</h3>'%len(tr)+table(['Transition','Seconds','Where'],tr)+'<h3>Emphasis methods</h3>'+ul(sorted(set(em)))+'<h3>Fonts (closest matches)</h3><p>'+', '.join(inline(f) for f in fo)+'</p>','seen')
    pages['sf'+k]=(name, body)
json.dump(pages, open('/home/user/merge/tabs/pages_auto.json','w'), ensure_ascii=False)
print({k:len(v[1]) for k,v in pages.items()})
