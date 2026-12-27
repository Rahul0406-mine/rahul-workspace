// w29 yJK5GueSHmU (only the component missing from w16b.js)
(()=>{const c=v=>Math.min(1,Math.max(0,v));
const B=(x,y,w,h,bg,txt='',k='',col='#e8e8e4',ex='')=>`<div class="${k}" style="position:absolute;left:${x}px;top:${y}px;width:${w}px;height:${h}px;line-height:${h}px;background:${bg};color:${col};border-radius:10px;white-space:nowrap;overflow:hidden;text-align:center;${ex}">${txt}</div>`;
const CHIP=(x,y,w,txt)=>B(x,y,w,34,'linear-gradient(#3a4a40,#24302a)','&#128196; '+txt,'k','#e8e8e4',"font:600 15px/34px 'EB Garamond',Georgia,serif;border-radius:12px;box-shadow:0 6px 10px #0005,inset 0 1px 0 #6a7a70");
Object.assign(COMPS,{
'sh-note-link-chain':{full:true,mount(host){host.innerHTML=`<div style="position:absolute;left:328px;top:0;width:304px;height:540px;background:radial-gradient(#ece8e2,#bdb8b2);overflow:hidden"><div class="w" style="position:absolute;left:0;top:0;width:900px;height:540px;transform-origin:0 0"><svg width="900" height="540" style="position:absolute;left:0;top:0"><path class="l1" d="M110 280 C110 200 170 210 200 170 S250 120 250 105" fill="none" stroke="#7cc7b2" stroke-width="2.5" stroke-dasharray="5 5" pathLength="1"/><path class="l2" d="M560 330 C620 330 600 250 650 240 S700 200 720 195" fill="none" stroke="#7cc7b2" stroke-width="2.5" stroke-dasharray="5 5"/></svg>`+CHIP(40,280,150,'Project Notes')+CHIP(220,88,150,'Meeting Notes')+CHIP(490,325,100,'Ideas')+CHIP(700,180,100,'Goals')+`</div></div>`;const q=s=>host.querySelector(s),ks=host.querySelectorAll('.k'),w=q('.w'),l1=q('.l1'),l2=q('.l2');
 return t=>{t=t%4.5;const d1=c((t-.4)/.6),pb=c((t-.9)/.5),wh=c((t-1.9)/.4),d2=c((t-3.1)/.4),end=c((t-4.3)/.2);
  l1.style.opacity=d1;l1.style.clipPath=`inset(${(1-d1)*100}% 0 0 0)`;l2.style.opacity=d2;l2.style.clipPath=`inset(0 ${(1-d2)*100}% 0 0)`;
  ks[1].style.opacity=c((t-.9)*4);ks[3].style.opacity=c((t-3.3)*4);
  const s=(1.6-.6*pb)*(1-end*.98),x=-10-60*pb-430*wh,y=-60+60*pb;w.style.transform=`translate(${x*(1-end)+150*end}px,${y*(1-end)+270*end}px) scale(${s})`;w.style.filter=`blur(${Math.sin(wh*Math.PI)*4}px)`;};}}
});})();
