// Render our own HTML examples with the installed Chrome.
//   node tools/render.mjs GROUP ENTRY-ID [more ids]        renders/GROUP/ID.html -> images/GROUP/ID-made.jpg (page 1080x1350, stored 864 wide)
//   node tools/render.mjs --video ENTRY-ID [more ids]      renders/video/ID.html -> images/video/ID-made.mp4 + poster .jpg (page 1280x720, 4 s, 24 fps)
// Video pages must define window.seek(seconds), which draws the exact frame for that time. Optional window.DURATION (max 6).
import {spawn,execFileSync} from 'node:child_process';import fs from 'node:fs';import os from 'node:os';import path from 'node:path';import {fileURLToPath,pathToFileURL} from 'node:url';
const root=process.env.STYLE_ROOT||path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');const a=process.argv.slice(2);const video=a[0]==='--video';const g=video?'video':a[0];const ids=a.slice(1);
const tmp=fs.mkdtempSync(path.join(process.env.STYLE_TMP||os.tmpdir(),'render-'));
const ch=spawn('google-chrome-stable',['--headless=new','--disable-gpu','--no-first-run','--hide-scrollbars','--allow-file-access-from-files','--remote-debugging-port=0','--user-data-dir='+tmp+'/profile','about:blank'],{stdio:['ignore','ignore','pipe']});
process.on('exit',()=>ch.kill());
const ws=await new Promise((r,j)=>{let b='';ch.stderr.on('data',d=>{b+=d;const m=b.match(/ws:\/\/\S+/);if(m)r(m[0])});setTimeout(()=>j(Error('chrome did not start '+b)),20000).unref()});
const port=new URL(ws).port;const tab=(await (await fetch(`http://127.0.0.1:${port}/json/list`)).json()).find(t=>t.type==='page');
const s=new WebSocket(tab.webSocketDebuggerUrl);await new Promise(r=>s.onopen=r);let n=0;const w=new Map();let ev=[];
s.onmessage=m=>{const d=JSON.parse(m.data);if(d.id){w.get(d.id)(d);w.delete(d.id)}else for(const e of [...ev])e(d)};
const cmd=(method,params={})=>new Promise((r,j)=>{const i=++n;w.set(i,d=>d.error?j(Error(d.error.message)):r(d.result));s.send(JSON.stringify({id:i,method,params}))});
await cmd('Page.enable');await cmd('Runtime.enable');ev.push(d=>{if(d.method==='Runtime.exceptionThrown')console.log('PAGE ERROR',d.params.exceptionDetails.exception?.description||d.params.exceptionDetails.text)});
let bad=0;
for(const id of ids)try{
 const src=path.join(root,'renders',g,id+'.html');if(!fs.existsSync(src))throw Error('no file '+src);
 const [W,H]=video?[1280,720]:[1080,1350];await cmd('Emulation.setDeviceMetricsOverride',{width:W,height:H,deviceScaleFactor:1,mobile:false});
 const load=new Promise(r=>{const f=d=>{if(d.method==='Page.loadEventFired'){ev=ev.filter(x=>x!==f);r()}};ev.push(f)});
 await cmd('Page.navigate',{url:pathToFileURL(src).href});await load;
 await cmd('Runtime.evaluate',{expression:'document.fonts.ready.then(()=>new Promise(r=>setTimeout(r,350)))',awaitPromise:true});
 const o=await cmd('Runtime.evaluate',{expression:'JSON.stringify([document.documentElement.scrollWidth,document.documentElement.scrollHeight])',returnByValue:true});const [sw,sh]=JSON.parse(o.result.value);if(sw>W||sh>H)console.log(`WARN ${id}: content ${sw}x${sh} overflows ${W}x${H}`);
 const out=path.join(root,'images',g,id+'-made');const shot=async(f,q)=>fs.writeFileSync(f,Buffer.from((await cmd('Page.captureScreenshot',{format:'jpeg',quality:q})).data,'base64'));
 if(!video){const t=path.join(tmp,id+'.jpg');await shot(t,95);execFileSync('magick',[t,'-resize','864x','-strip','-quality','84',out+'.jpg']);console.log('ok',out+'.jpg')}
 else{const dur=Math.min(6,(await cmd('Runtime.evaluate',{expression:'window.DURATION||4',returnByValue:true})).result.value),fps=24,d=path.join(tmp,id);fs.mkdirSync(d);
  for(let i=0;i<dur*fps;i++){const r=await cmd('Runtime.evaluate',{expression:`Promise.resolve(window.seek(${i/fps})).then(()=>1)`,awaitPromise:true});if(r.exceptionDetails)throw Error('seek failed: '+(r.exceptionDetails.exception?.description||''));await shot(path.join(d,String(i).padStart(4,'0')+'.jpg'),90)}
  execFileSync('ffmpeg',['-y','-v','error','-framerate',''+fps,'-i',d+'/%04d.jpg','-vf','scale=960:-2','-c:v','libx264','-crf','27','-preset','slow','-pix_fmt','yuv420p','-movflags','+faststart',out+'.mp4']);
  execFileSync('ffmpeg',['-y','-v','error','-ss',''+dur*.6,'-i',out+'.mp4','-frames:v','1','-q:v','4',out+'.jpg']);
  const sheet=path.join(tmp,id+'-frames.jpg');execFileSync('montage',[...[0.02,.2,.4,.6,.8,.98].map(k=>path.join(d,String(Math.floor(k*dur*fps)).padStart(4,'0')+'.jpg')),'-thumbnail','420x','-geometry','+4+4','-tile','3x',sheet]);
  console.log('ok',out+'.mp4',(fs.statSync(out+'.mp4').size/1024|0)+' KB','LOOK AT:',sheet)}
}catch(e){bad++;console.log('FAIL',id,e.message)}
s.close();process.exit(bad?1:0)
