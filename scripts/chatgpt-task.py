#!/usr/bin/env python3
"""Give ChatGPT a task in the Orca browser and bring back its full answer, files and pictures.

  chatgpt-task.py new OUT PROMPT_FILE [ATTACH ...]   new chat: attach, send, wait, save
  chatgpt-task.py follow OUT PROMPT_FILE [ATTACH ...] next message in the same chat
  chatgpt-task.py collect OUT                         save the latest answer again (after a timeout)

OUT gets state.json, answer-N.md and files-N/. Uses the login already open in Orca. Never signs in.
Stops when the page shows a limit, a login or a human check. Never overwrites an answer.
"""
import base64,json,os,pathlib,re,subprocess,sys,time
O=os.environ.get('ORCA_CLI_COMMAND') or '/opt/stably-orca/resources/bin/orca-ide'
WAIT=int(os.environ.get('CHATGPT_WAIT','3000'))
A='[data-chatgpt-assistant-response],[data-message-author-role=assistant]'
U='[data-conversation-role=user],[data-message-author-role=user]'
STOP=re.compile(r"verify you are human|you.ve (?:hit|reached) (?:your|the)[^\n]*limit|limit (?:reached|resets)[^\n]*|too many requests|log in to continue|try again (?:after|later)[^\n]*|unusual activity[^\n]*",re.I)

def orca(*a):
    r=subprocess.run([O,*a,'--json'],capture_output=True,text=True,timeout=100)
    d=json.loads(r.stdout)
    if not d.get('ok'):raise RuntimeError(json.dumps(d.get('error'))[:300])
    return d['result']
def js(p,code):return orca('exec','--page',p,'--command','eval -b '+base64.b64encode(code.encode()).decode())['result']
def J(p,code):
    r=js(p,'JSON.stringify('+code+')')
    return json.loads(r)if isinstance(r,str)else r
def until(p,code,secs,what):
    end=time.time()+secs
    while time.time()<end:
        if J(p,'!!('+code+')'):return
        time.sleep(3)
    raise RuntimeError('page not ready: '+what)
def blocked(p):
    t=J(p,'(()=>{const n=[...document.querySelectorAll("[role=dialog],[role=alert],form")].map(e=>e.innerText).join("\\n");const m=(document.querySelector("main")||document.body).innerText;return n+"\\n"+document.title+"\\n"+(m.split("ChatGPT can make mistakes").pop().slice(-1500))})()')
    m=STOP.search(t);return m and m.group(0)

# Runs inside the page. Page scripts keep working; this only remembers what they were given.
HOOK='''(()=>{if(window.__t)return 1;const T=window.__t={urls:[],copied:"",files:{}};
const f=window.fetch;window.fetch=async(...a)=>{const r=await f(...a);try{const u=String(a[0]?.url||a[0]);
if(/download|files?\\//.test(u))r.clone().json().then(d=>{if(d&&d.download_url)T.urls.push([u.split("?")[0],d.download_url,d.file_name||""])}).catch(()=>{})}catch(e){}return r};
const w=navigator.clipboard;w.writeText=async t=>{T.copied=t};w.write=async i=>{for(const x of i)if(x.types.includes("text/plain"))T.copied=await(await x.getType("text/plain")).text()};
HTMLAnchorElement.prototype.click=function(){if(this.download||/^blob:|download|estuary/.test(this.href)){T.urls.push(["anchor",this.href,this.download||""]);return}this.dispatchEvent(new MouseEvent("click",{bubbles:true,cancelable:true}))};
return 1})()'''

def pull(p,url,path):
    """Fetch one address inside the page and write its bytes to disk."""
    js(p,'(()=>{const T=window.__t;T.b=null;T.e="";fetch('+json.dumps(url)+').then(async r=>{if(!r.ok)throw Error("HTTP "+r.status);const b=new Uint8Array(await r.arrayBuffer());let s="";for(let i=0;i<b.length;i+=32768)s+=String.fromCharCode(...b.subarray(i,i+32768));T.b=btoa(s);T.m=r.headers.get("content-type")||""}).catch(e=>T.e=String(e));return 1})()')
    until(p,'window.__t.b!==null||window.__t.e',120,'file download')
    e=J(p,'window.__t.e')
    if e:raise RuntimeError(e)
    n=J(p,'window.__t.b.length');s='';C=400000
    for i in range(0,n,C):s+=J(p,f'window.__t.b.slice({i},{i+C})')
    path.write_bytes(base64.b64decode(s));return path

def send(p,text,files):
    if files:
        orca('upload','--page',p,'--selector','input[aria-label="Attach files"]','--files',','.join(str(pathlib.Path(f).resolve())for f in files))
        for f in files:until(p,'document.querySelector("form").innerText.includes('+json.dumps(pathlib.Path(f).stem[:20])+')',120,'upload of '+str(f))
        time.sleep(5)
    orca('fill','--page',p,'--selector','div[contenteditable=true]','--value',text)
    S='button[aria-label="Send"],button[data-testid=send-button],button[aria-label="Send prompt"]'
    until(p,f'(b=>b&&!b.disabled)(document.querySelector({json.dumps(S)}))',180,'Send button (upload may still run)')
    js(p,HOOK);js(p,f'document.querySelector({json.dumps(S)}).click();1')
    until(p,'location.pathname.includes("/c/")',90,'chat address')

STATE='(()=>{const a=[...document.querySelectorAll('+json.dumps(A)+')],m=document.querySelector("main");const u=[...document.querySelectorAll('+json.dumps(U)+')].pop();return{done:!!u&&[...a,...[...m.querySelectorAll("img")].filter(e=>e.naturalWidth>200)].some(e=>u.compareDocumentPosition(e)&4),busy:[...document.querySelectorAll("button")].some(e=>/^Stop/.test(e.getAttribute("aria-label")||"")),n:a.length,len:m.innerText.length,imgs:m.querySelectorAll("img").length,tail:m.innerText.slice(-200)}})()'
def finish(p,turns):
    end=time.time()+WAIT;last=None;same=0
    while time.time()<end:
        time.sleep(15)
        b=blocked(p)
        if b:raise SystemExit('STOPPED, the page says: '+b)
        try:s=J(p,STATE)
        except Exception:continue
        k=(s['n'],s['len'],s['imgs']);same=same+1 if k==last and not s['busy']else 0;last=k
        if same>=2 and s['done']:return
    raise SystemExit('NO FINISHED ANSWER yet. Run collect later.')

def collect(p,out,n):
    ans=out/f'answer-{n}.md'
    if ans.exists():raise SystemExit(f'{ans} exists, not overwritten')
    js(p,HOOK);js(p,'window.__t.copied="";window.__t.urls=[];1')
    # the last turn is everything after the last user message
    js(p,'''(()=>{const u=[...document.querySelectorAll('''+json.dumps(U)+''')].pop();window.__last=[...document.querySelectorAll('''+json.dumps('main button,main img,main a,'+A)+''')].filter(e=>u.compareDocumentPosition(e)&4);return 1})()''')
    js(p,'(()=>{const b=window.__last.filter(e=>/^Copy( response)?$/.test(e.getAttribute("aria-label")||"")&&!e.closest("pre")).pop();b&&b.click();return 1})()');time.sleep(2)
    t=J(p,'window.__t.copied');how='copy button'
    if not t:t=J(p,'window.__last.filter(e=>e.matches('+json.dumps(A)+')).map(e=>e.innerText).join("\\n\\n")');how='page text'
    ans.write_text(t+'\n');d=out/f'files-{n}';d.mkdir(exist_ok=True);got=[];bad=[]
    # pictures
    for i,u in enumerate(dict.fromkeys(J(p,'window.__last.filter(e=>e.matches("img")&&e.naturalWidth>200).map(e=>e.currentSrc||e.src)')),1):
        try:got.append(kind(pull(p,u,d/f'picture-{i}')))
        except Exception as e:bad.append(f'picture {i}: {str(e)[:120]}')
    # download links
    names=J(p,'(window.__dl=window.__last.filter(e=>e.matches("button,a")&&!e.closest("pre")&&(/\\.(zip|png|jpe?g|webp|svg|pdf|md|html|css|json|txt|csv|mp4)\\b/i.test(e.innerText)||/^download/i.test(e.innerText.trim()||e.getAttribute("aria-label")||"")||/^sandbox:/.test(e.getAttribute("href")||"")))).map(e=>e.innerText.trim()||e.getAttribute("aria-label")||"")')
    for i,name in enumerate(names):
        try:
            js(p,f'window.__t.urls=[];window.__dl[{i}].click();1');until(p,'window.__t.urls.length',20,'link for '+name)
            _,u,fn=J(p,'window.__t.urls.find(x=>x[1])')
            fn=re.sub(r'[^\w.\- ]','_',fn or name)[:100]
            f=d/fn
            if f.exists():f=d/f'{i}-{fn}'
            f=kind(pull(p,u,f))
            if any(g.read_bytes()==f.read_bytes()for g in got):f.unlink()   # same file offered twice
            else:got.append(f)
            time.sleep(1)
        except Exception as e:bad.append(f'{name}: {str(e)[:120]}')
    print(f'{ans.name}: {len(t)} characters ({how})');[print('  saved',g.name,g.stat().st_size)for g in got];[print('  FAILED',b)for b in bad]
def kind(f):
    b=f.read_bytes()[:12]
    x='.png'if b[:4]==b'\x89PNG'else'.jpg'if b[:3]==b'\xff\xd8\xff'else'.webp'if b[8:12]==b'WEBP'else''
    if x and not f.suffix:f=f.rename(f.with_suffix(x))
    return f

def main():
    cmd,out,*r=sys.argv[1:];out=pathlib.Path(out);out.mkdir(parents=True,exist_ok=True);sf=out/'state.json'
    if cmd=='new':
        if sf.exists():raise SystemExit('OUT already holds a chat, use follow')
        p=orca('tab','create','--url','https://chatgpt.com/','--worktree',f'path:{pathlib.Path.home()}/Work/Workspace')['browserPageId'];n=1
    else:
        s=json.loads(sf.read_text());p=s['page'];n=s['turn']+(cmd=='follow')
        try:u=J(p,'location.href')
        except Exception:
            p=orca('tab','create','--url',s['url'],'--worktree',f'path:{pathlib.Path.home()}/Work/Workspace')['browserPageId'];u=s['url'];time.sleep(8)
        if u.split('?')[0]!=s['url']and'local-chatgpt'not in s['url']:orca('goto','--page',p,'--url',s['url']);time.sleep(8)
    until(p,'document.querySelector("div[contenteditable=true]")',90,'message box (is the login still open?)')
    b=blocked(p)
    if b:raise SystemExit('STOPPED, the page says: '+b)
    if cmd!='collect':
        send(p,pathlib.Path(r[0]).read_text().strip(),r[1:])
        sf.write_text(json.dumps({'page':p,'url':J(p,'location.href').split('?')[0],'turn':n})+'\n')
        print('sent',J(p,'location.href'),flush=True)
    finish(p,n)
    sf.write_text(json.dumps({'page':p,'url':J(p,'location.href').split('?')[0],'turn':n})+'\n')   # the first address is temporary
    collect(p,out,n)
main()
