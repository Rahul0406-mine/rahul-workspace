"""Send each audit file to its own new ChatGPT chat in Orca and save the answers unchanged.
python3 run-audit.py AUDIT_DIR name name ...   Skips files that already have an answer. Prints counts only."""
import json,pathlib,re,subprocess,sys,time
D=pathlib.Path(sys.argv[1]); O='/opt/stably-orca/resources/bin/orca-ide'
def orca(*a): return json.loads(subprocess.run([O,*a,'--json'],capture_output=True,text=True,timeout=90).stdout)['result']
def js(p,code): return orca('exec','--page',p,'--command','eval '+json.dumps(code))['result']
def wait(p,code,secs):
    end=time.time()+secs
    while time.time()<end:
        if str(js(p,code)).strip('"')=='true': return
        time.sleep(3)
    raise RuntimeError('page not ready: '+code[:50])
def send(p,n):
    js(p,'location.href="https://chatgpt.com/";1'); time.sleep(8)
    wait(p,'!!document.querySelector("div[contenteditable=true]")&&!document.querySelector("main").innerText.includes("ChatGPT said:")',60)
    orca('upload','--page',p,'--selector','input[aria-label="Attach files"]','--files',str(D/f'{n}.md'))
    wait(p,f'document.querySelector("form").innerText.includes({json.dumps(n)})',60); time.sleep(6)
    orca('fill','--page',p,'--selector','div[contenteditable=true]','--value','Do the audit in the attached file. Read it to the end first.')
    time.sleep(3); orca('click','--page',p,'--selector','button[aria-label="Send"]')
    wait(p,'location.pathname.startsWith("/c/")',60)
READ='JSON.stringify({s:[...document.querySelectorAll("form button")].some(e=>/^Stop/.test(e.getAttribute("aria-label")||"")),t:(document.querySelector("main").innerText.split("ChatGPT said:")[1]||"").split("ChatGPT can make mistakes")[0]})'
todo=[n for n in sys.argv[2:] if not (D/f'{n}-chatgpt.md').exists()]
r=[orca('tab','create','--url','https://chatgpt.com/','--worktree',f'path:{pathlib.Path.home()}/Work/Workspace') for _ in range(min(2,len(todo)))]
free=[x['browserPageId'] for x in r]; busy={}; bad=[]; time.sleep(10)
while todo or busy:
    while todo and free and len(bad)<2:
        p,n=free.pop(),todo.pop(0)
        try: send(p,n); busy[p]=[n,'',time.time()]
        except Exception as e: bad.append(n); free.append(p); print(n,'NOT SENT',str(e)[:200],flush=True)
    if len(bad)>=2: todo=[]      # stop asking when ChatGPT or the page refuses twice
    if not busy: break
    time.sleep(30)
    for p,(n,last,t0) in list(busy.items()):
        try: a=json.loads(js(p,READ))
        except Exception: a={'s':True,'t':''}
        t=a['t'].strip()
        if not a['s'] and t==last and re.search(r'^([DMWX] \d|none)',t,re.M|re.I):
            (D/f'{n}-chatgpt.md').write_text(t+'\n'); print(n,{k:len(re.findall(rf'^{k} \d',t,re.M)) for k in 'DMWX'},f'{(time.time()-t0)/60:.0f} min',flush=True)
        elif time.time()-t0>1800: bad.append(n); print(n,'NO ANSWER, page says:',t[-200:],flush=True)
        else: busy[p][1]=t; continue
        del busy[p]; free.append(p)
print('answers',len(list(D.glob('*-chatgpt.md'))),'| not done',bad)
