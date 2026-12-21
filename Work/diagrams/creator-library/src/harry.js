/* Harry Long: components, fonts and colour schemes. Twenty one components seen in video niAKQyv5hZU. Nothing here is shared with any other creator. */
const FONT_DEFS = [
  ['Inter', 'Inter', 'Sans', 700, 'Inter 700 + Inter'], ['Plus Jakarta Sans', 'Plus Jakarta Sans', 'Sans', 800, 'Plus Jakarta Sans 800 + Plus Jakarta Sans'],
  ['Outfit', 'Outfit', 'Sans', 700, 'Outfit + Outfit'], ['Manrope', 'Manrope', 'Sans', 800, 'Manrope 800 + Manrope'],
  ['Space Grotesk', 'Space Grotesk', 'Sans', 700, 'Space Grotesk + Space Grotesk'], ['Sora', 'Inter', 'Sans', 700, 'Sora + Inter'],
  ['Archivo', 'Archivo', 'Wide sans', 800, 'Archivo + Archivo'], ['DM Sans', 'DM Sans', 'Sans', 700, 'DM Sans + DM Sans']
].map(([h, b, cat, w, label]) => ({ h, b, cat, w, label }));

const SCHEMES = {
  midnight: { name: 'Midnight blue', dot: '#3b91fb', vars: { bg: 'radial-gradient(circle at 50% 40%, #1d3a63 0%, #0b1424 55%, #050709 100%)', card: '#0f1a2b', ink: '#ffffff', sub: '#9fb3cc', accent: '#3b91fb', tint: 'color-mix(in srgb, #3b91fb 20%, #0f1a2b)', track: '#25384f', tile: '#16263c', glow: '#ffffff' } },
  bright: { name: 'Bright white', dot: '#f0f0f0', vars: { bg: '#f0f0f0', card: '#ffffff', ink: '#111111', sub: '#6e6e6a', accent: '#3b91fb', tint: '#dbeafe', track: '#e2e2e2', tile: '#f6f6f6', glow: '#ffffff' } }
};

const Q = (host, html) => { host.innerHTML = html; return s => host.querySelector(s); };
const blurIn = (el, p) => { el.style.opacity = p; el.style.filter = `blur(${(1 - p) * 16}px)`; };
const clamp01 = x => Math.max(0, Math.min(1, x));
const box = (inner) => `<div style="position:absolute;inset:0;background:var(--bg);color:var(--ink);font-family:var(--bfont,inherit);overflow:hidden">${inner}</div>`;

const COMPS = {
  'glow-typed-headline': { mount(host) {
    const text = 'Who to hire first';
    const q = Q(host, box(`<div id="h" style="position:absolute;left:60px;top:70px;width:700px;font-size:64px;font-weight:800;line-height:1.1;text-shadow:0 0 24px var(--glow)"><span id="t"></span><span id="c" style="display:inline-block;width:6px;height:60px;background:var(--accent);margin-left:6px;vertical-align:-8px"></span></div>`));
    return t => { const n = Math.floor(clamp01(t / 2) * text.length); q('#t').textContent = text.slice(0, n); q('#c').style.opacity = (Math.floor(t * 2) % 2) ? 0.2 : 1; };
  } },
  'step-card': { mount(host) {
    const q = Q(host, box(`<div id="s" style="position:absolute;left:0;right:0;top:170px;text-align:center"><div style="font-size:34px;font-weight:700;color:var(--accent)">Step 1</div><div style="font-size:76px;font-weight:800;margin-top:10px">Pick the prompt</div></div>`));
    return t => blurIn(q('#s'), clamp01(t / 0.6));
  } },
  'label-tag-top-left': { mount(host) {
    const q = Q(host, box(`<div id="tag" style="position:absolute;left:40px;top:30px;font-size:26px;font-weight:700;color:var(--accent)">Step 2 / Prompts</div><div id="card" style="position:absolute;left:120px;top:100px;width:720px;height:380px;border-radius:14px;background:var(--card)"></div><div style="position:absolute;left:40px;bottom:30px;width:130px;height:130px;border-radius:50%;background:var(--tile);border:4px solid var(--accent)"></div>`));
    return t => { blurIn(q('#tag'), clamp01(t / 0.5)); blurIn(q('#card'), clamp01((t - 0.3) / 0.6)); };
  } },
  'lower-third-offer': { mount(host) {
    const q = Q(host, box(`<div id="l" style="position:absolute;left:50px;right:50px;bottom:60px"><div style="font-size:54px;font-weight:800;text-shadow:0 0 18px var(--glow)">7 Day Free Trial</div><div style="font-size:24px;color:var(--sub);margin-top:8px">See if ChatGPT mentions your business</div></div>`));
    return t => { const p = clamp01(t / 0.6); q('#l').style.opacity = p; q('#l').style.transform = `translateY(${(1 - p) * 40}px)`; };
  } },
  'blue-wipe': { mount(host) {
    const q = Q(host, box(`<div style="position:absolute;inset:60px;border-radius:14px;background:var(--card);display:flex;align-items:center;justify-content:center;font-size:60px;font-weight:800">Card A</div><div id="b" style="position:absolute;inset:60px;border-radius:14px;background:var(--card);display:flex;align-items:center;justify-content:center;font-size:60px;font-weight:800;clip-path:inset(0 100% 0 0)">Card B</div><div id="w" style="position:absolute;top:0;bottom:0;left:0;width:100%;background:var(--accent);transform:translateX(-100%)"></div>`));
    return t => { const p = clamp01(t / 1.2); q('#w').style.transform = `translateX(${(p < 0.5 ? -100 + p * 200 : (p - 0.5) * 200) }%)`; q('#b').style.clipPath = p > 0.5 ? 'inset(0)' : 'inset(0 100% 0 0)'; };
  } },
  'brand-card': { mount(host) {
    const q = Q(host, box(`<div id="b" style="position:absolute;left:0;right:0;top:170px;text-align:center"><div style="font-size:110px;font-weight:800;text-shadow:0 0 30px var(--glow)">leadR</div><div style="font-size:26px;font-weight:700;margin-top:6px">Marketing With Harry</div></div>`));
    return t => blurIn(q('#b'), clamp01(t / 0.8));
  } },
  'article-card-face-cam': { mount(host) {
    Q(host, box(`<div style="position:absolute;left:40px;top:250px;width:480px;padding:18px 22px;border-radius:14px;background:var(--card);color:var(--ink);font-size:24px;font-weight:700;line-height:1.2">7. Informational queries trigger the most ghost citations<div style="font-size:12px;font-weight:400;color:var(--sub);margin-top:10px">Supporting text line</div></div><div style="position:absolute;right:0;top:0;width:360px;height:100%;background:var(--tile)"></div>`));
    return t => {};
  } },
  'circle-cam-screen-share': { mount(host) {
    Q(host, box(`<div style="position:absolute;left:150px;top:90px;width:660px;height:340px;border-radius:12px;background:var(--card)"></div><div style="position:absolute;left:30px;bottom:30px;width:110px;height:110px;border-radius:50%;background:var(--tile);border:3px solid var(--card)"></div>`));
    return t => {};
  } },
  'chat-popup-cards': { mount(host) {
    const q = Q(host, box(`<div id="a" style="position:absolute;left:60px;top:120px;width:360px;padding:16px 20px;border-radius:14px;background:var(--accent);color:#fff;font-size:22px;font-weight:700">Message</div><div id="b" style="position:absolute;left:120px;top:230px;width:360px;padding:16px 20px;border-radius:14px;background:var(--card);font-size:22px;font-weight:700">Reply</div>`));
    return t => { blurIn(q('#a'), clamp01(t / 0.4)); blurIn(q('#b'), clamp01((t - 0.5) / 0.4)); };
  } },
  'crowd-glow-logos': { mount(host) {
    const logos = [0, 1, 2, 3].map(i => `<div style="width:64px;height:64px;border-radius:16px;background:var(--tile);box-shadow:0 0 22px var(--glow)"></div>`).join('');
    Q(host, box(`<div style="position:absolute;left:0;right:0;bottom:0;height:200px;background:linear-gradient(transparent,#000)"></div><div style="position:absolute;left:0;right:0;top:230px;display:flex;gap:40px;justify-content:center">${logos}</div>`));
    return t => {};
  } },
  'logo-glow-headline': { mount(host) {
    Q(host, box(`<div style="position:absolute;left:0;right:0;top:130px;text-align:center"><div style="display:inline-block;width:150px;height:150px;border-radius:50%;background:#000;box-shadow:0 0 50px var(--glow)"></div><div style="font-size:60px;font-weight:800;margin-top:20px;text-shadow:0 0 26px var(--glow)">Glow headline</div></div>`));
    return t => {};
  } },
  'highlight-label-list': { mount(host) {
    Q(host, box(`<div style="position:absolute;left:50px;top:120px"><div style="display:inline-block;padding:4px 12px;background:var(--accent);color:#fff;font-size:34px;font-weight:700">2 ChatGPT Bot</div><div style="font-size:32px;font-weight:700;margin-top:14px">GPTBot</div><div style="font-size:18px;color:var(--sub);margin-top:6px;width:360px">It collects content that might go into training a future model of ChatGPT</div></div>`));
    return t => {};
  } },
  'prompt-tag-bottom-right': { mount(host) {
    Q(host, box(`<div style="position:absolute;left:100px;top:40px;width:760px;height:400px;border-radius:12px;background:var(--card)"></div><div style="position:absolute;right:40px;bottom:14px;font-size:13px;font-weight:700"><span style="padding:3px 8px;background:var(--ink);color:var(--bg)">Prompt</span><span style="padding:3px 8px;background:var(--accent);color:#fff">Find the Prompts You're Missing</span></div>`));
    return t => {};
  } },
  'typed-step-title': { mount(host) {
    const text = '5 Step Process';
    const q = Q(host, box(`<div style="position:absolute;left:46px;bottom:60px;font-size:64px;font-weight:800;text-shadow:0 0 18px var(--glow)"><span id="t"></span><i id="c" style="display:inline-block;width:5px;height:.9em;background:var(--accent);vertical-align:-.1em;margin-left:6px"></i></div>`));
    return t => { q('#t').textContent = text.slice(0, Math.floor(clamp01(t / 0.9) * text.length)); q('#c').style.opacity = t < 0.9 ? 1 : (Math.floor(t * 2) % 2 ? 0 : 1); };
  } },
  'bold-caption': { mount(host) {
    Q(host, box(`<div style="position:absolute;left:50px;right:50px;bottom:70px;text-align:center;font-size:52px;font-weight:800;text-shadow:0 0 18px var(--glow)">That is suggested to everyone</div>`));
    return t => {};
  } },
  'golden-hour-timer': { mount(host) {
    const q = Q(host, box(`<div style="position:absolute;left:70px;top:150px;width:230px;height:230px;border-radius:50%;border:12px solid var(--track);box-sizing:border-box"></div><svg style="position:absolute;left:70px;top:150px" width="230" height="230"><circle id="r" cx="115" cy="115" r="109" fill="none" stroke="#fbbf24" stroke-width="12" stroke-linecap="round" stroke-dasharray="685" stroke-dashoffset="0" transform="rotate(-90 115 115)"/></svg><div id="n" style="position:absolute;left:70px;top:240px;width:230px;text-align:center;font-size:48px;font-weight:700">29:15</div><div style="position:absolute;left:350px;top:150px;font-size:56px;font-weight:800">The <span style="color:#fbbf24">golden hour</span></div><div style="position:absolute;left:350px;top:225px;font-size:24px">after you post on LinkedIn</div><div style="position:absolute;left:350px;top:300px;font-size:38px;font-weight:700">matters more than <span style="color:var(--accent)">the post itself</span></div>`));
    return t => { const p = clamp01(t / 3); const s = Math.round(1755 * (1 - p)); q('#n').textContent = String(Math.floor(s / 60)).padStart(2, '0') + ':' + String(s % 60).padStart(2, '0'); q('#r').style.strokeDashoffset = 685 * p; };
  } },
  'tip-title-card': { mount(host) {
    const q = Q(host, box(`<div style="position:absolute;left:0;right:0;top:60px;text-align:center;font-size:420px;font-weight:800;opacity:.06">in</div><div id="t" style="position:absolute;left:0;right:0;top:150px;text-align:center"><div style="font-size:34px;font-weight:700;color:var(--accent)">Tip 2</div><div style="font-size:18px;letter-spacing:8px;color:var(--accent)">. . . . .</div><div style="font-size:80px;font-weight:800;line-height:1.05;margin-top:10px">Reply To<br>Every Comment</div></div>`));
    return t => blurIn(q('#t'), clamp01(t / 0.6));
  } },
  'floating-comment-pills': { mount(host) {
    const pill = (l, tp, w, n) => `<div class="p" style="position:absolute;left:${l}px;top:${tp}px;width:${w}px;padding:10px 14px;border-radius:12px;background:var(--card);color:var(--ink);box-shadow:0 8px 20px #0006"><div style="font-size:15px;font-weight:700">${n}</div><div style="font-size:12px;color:var(--sub)">Love this. So true</div></div>`;
    Q(host, box(pill(30, 60, 260, 'Sophie Carter') + pill(70, 150, 250, 'Hannah Cole') + pill(650, 80, 260, 'Daniel Reyes') + pill(620, 190, 280, 'Tom Whitfield') + `<div style="position:absolute;left:340px;top:150px;width:280px;height:380px;border-radius:50% 50% 0 0;background:var(--tile)"></div>`));
    return t => host.querySelectorAll('.p').forEach((el, i) => { const p = clamp01((t - i * 0.25) / 0.5); el.style.opacity = p; el.style.transform = `translateY(${(1 - p) * 30}px)`; });
  } },
  'numbered-checklist': { mount(host) {
    const items = ['Add the first comment', 'Reply to every comment', 'Check your benchmarks', 'Comment on client posts'];
    Q(host, box(`<div style="position:absolute;left:50px;top:70px;font-size:36px;font-weight:700;color:var(--accent)">The checklist</div>` + items.map((s, i) => `<div class="i" style="position:absolute;left:50px;top:${140 + i * 50}px;font-size:26px;font-weight:600">${i + 1} ${s}</div>`).join('')));
    return t => host.querySelectorAll('.i').forEach((el, i) => { el.style.opacity = clamp01((t - i * 0.4) / 0.3); });
  } },
  'big-stat-bars': { mount(host) {
    Q(host, box(`<div style="position:absolute;left:0;right:0;top:60px;text-align:center"><div style="display:inline-block;width:90px;height:90px;border-radius:20px;background:var(--accent);font-size:56px;font-weight:800;line-height:90px">in</div></div><div style="position:absolute;left:0;right:0;top:190px;text-align:center;font-size:150px;font-weight:800">1.2 <span style="color:var(--accent);font-size:90px">million</span></div>` + [0, 1, 2, 3, 4, 5, 6].map(i => `<div class="b" style="position:absolute;left:${60 + i * 130}px;bottom:0;width:70px;height:${100 + i * 45}px;background:var(--accent);opacity:.35;transform-origin:bottom"></div>`).join('')));
    return t => host.querySelectorAll('.b').forEach((el, i) => { el.style.transform = `scaleY(${clamp01((t - i * 0.1) / 0.6)})`; });
  } },
  'highlight-word-caption': { mount(host) {
    Q(host, box(`<div style="position:absolute;left:0;right:0;bottom:60px;text-align:center;font-size:54px;font-weight:800;text-shadow:0 2px 12px #0008">Link in the <span style="color:var(--accent)">description</span></div>`));
    return t => {};
  } },
  'sample': { mount(host) { host.innerHTML = box(`<div style="position:absolute;left:38px;top:150px;font-size:120px;font-weight:800;text-shadow:0 0 24px var(--glow)">42%</div><div style="position:absolute;left:42px;top:300px;font-size:15px;color:var(--sub)">Sample in this combination</div>`); } }
};


// shorts components
{
const LONG=Object.assign({},COMPS);
{ // w06.js
(()=>{
const cl=x=>Math.max(0,Math.min(1,x));
const F=(bg,h)=>`<div style="position:absolute;left:328px;top:0;width:304px;height:540px;overflow:hidden;background:${bg};color:#111418;font-family:var(--hfont,sans-serif);font-weight:700;text-align:center">${h}</div>`;
const at=(y,h,c,s='')=>`<div ${c} style="position:absolute;left:16px;right:16px;top:${y}px;${s}">${h}</div>`;
const pill=(t,bg,c='')=>`<span ${c} style="display:inline-block;margin:0 3px;padding:5px 11px;border-radius:20px;background:${bg};color:#fff;font-size:12px">${t}</span>`;
const desk=at(210,'','','height:150px;left:6px;right:170px;background:#d8c49c')+at(150,'','','width:64px;height:64px;left:170px;border-radius:50%;background:#d9a98a')+at(128,'','','left:172px;right:68px;height:30px;background:#c0282d;border-radius:30px 30px 0 0')+at(215,'','','left:120px;right:10px;height:150px;background:#eef0f6')+at(360,'','','left:0;right:0;height:180px;background:#e4e0d8')+at(380,'','','left:120px;right:120px;height:110px;background:#b98a52;border-radius:40px');
const navy='background:#0f2a5c;border:2px solid #d9a93f;border-top:8px solid #fff;border-radius:12px;color:#fff;padding:10px';
const gold=t=>`<div style="color:#f2c14e;font:italic 22px cursive">${t}</div>`;
const slide=(head,body)=>at(20,pill('DAY 18 OF 25','#0b63c4'),'')+at(65,`<div style="font-size:19px;padding-top:16px">${head}</div>${body}`,'','height:340px;background:#fff;border-radius:14px;box-shadow:0 4px 14px #0002')+at(432,'','','width:80px;height:80px;left:36px;border:3px solid #0b63c4;border-radius:50%;background:#d9a98a')+at(456,'Harry Long<div style="color:#0b63c4;font-size:11px">LinkedIn Christmas</div>','','left:134px;background:#fff;border-radius:8px;padding:4px;font-size:13px;text-align:left');
const row=(t,c='',s='')=>`<div ${c} style="margin:9px 10px 0;padding:8px;border:1.5px solid #e3e6ea;border-radius:8px;text-align:left;font-size:12px;${s}">${t}</div>`;
const post=x=>`<div style="margin:12px 10px 0;padding:8px;border:1px solid #e3e6ea;border-radius:8px;text-align:left;font-size:11px;font-weight:500">Posting every week changed my business.<br>More calls. More clients. More reach.<br>But it took me a year to work out why.${x}</div>`;
const run=(html,bg)=>({full:true,mount(host){host.innerHTML=F(bg,html);const els=[...host.querySelectorAll('[data-a]')];return t=>els.forEach(e=>{const p=cl((t-+e.dataset.a)/.25),o=e.dataset.o?cl((t-+e.dataset.o)/.25):0;e.style.opacity=p*(1-o);if(e.dataset.y)e.style.transform=`translateY(${(p-1+-o)*170}px)`;});}});
const S='#def0fb';
Object.assign(COMPS,{
'sh-advent-desk-scene':run(desk,'#a8a49c'),
'sh-day-banner':run(desk+at(22,'in &nbsp;Advent Calendar'+gold('Day 18 of 25'),'data-a="0.25" data-o="5.75" data-y="1"',navy),'#a8a49c'),
'sh-door-reveal':{full:true,mount(host){host.innerHTML=F('radial-gradient(#3b8be0,#0d3f86)',at(150,'<div style="padding-top:20px">'+pill('25 DAYS OF','#0b63c4')+'<div style="font-size:22px;margin-top:10px">LinkedIn<br><span style="color:#0b63c4">Christmas</span></div><div style="color:#c99a2e;font:italic 34px cursive">18th Dec</div></div>','','left:50px;right:50px;height:200px;background:#fff;border-radius:14px;overflow:hidden')+['left:50px','left:152px'].map((l,i)=>`<div data-d="${i}" style="position:absolute;${l};top:150px;width:102px;height:200px;background:#f1ebda;color:#c99a2e;font:italic 70px/200px cursive;overflow:hidden">${i?8:1}</div>`).join(''));const d=host.querySelectorAll('[data-d]');return t=>{const p=cl((t-.45)/.5);d.forEach((e,i)=>{e.style.transform=`translateX(${(i?1:-1)*p*110}px)`;e.style.opacity=p<1?1:0;});};}},
'sh-gold-tip-banner':run(desk+at(22,pill('DAY 18 TIP','#d9a93f')+'<div style="font-size:17px;margin-top:6px">End with a hard stop<br>and a</div>'+gold('question'),'data-a="0" data-o="3.75" data-y="1"',navy),'#a8a49c'),
'sh-navy-hook-box':run(desk+at(26,'Start strong with a hook<div style="color:#e8c46a;font-size:12px;margin-top:4px">But how do you finish?</div>','data-a="0" data-o="3.75"','background:#14224a;border:2px solid #d9a93f;border-radius:12px;color:#fff;padding:10px;font-size:17px'),'#a8a49c'),
'sh-post-teardown-slide':run(slide('How most posts <span style="color:#0b63c4">end</span>',post('<br><br><br>')),S),
'sh-fade-out-fail':run(slide('How most posts <span style="color:#0b63c4">end</span>',post('<div data-a="2.75" style="margin-top:8px">Thoughts?</div>'+['#linkedin #growth #marketing','#founders #sales #b2b','#content #business #tips'].map((h,i)=>`<div data-a="${4+i*.3}" style="color:#0b63c4">${h}</div>`).join(''))+'<div style="margin-top:20px;position:relative;height:30px"><div data-a="0" data-o="5.25" style="position:absolute;width:100%">'+pill('The fade out','#14224a')+'</div><div data-a="5.5" style="position:absolute;width:100%">'+pill('✕ Not the way to do it','#e5392d')+'</div></div>'),S),
'sh-hard-stop-question':run(slide('<span style="color:#d9a93f">End</span> like this',post('<div data-a="1.25" style="margin-top:8px;border:2px solid #d9a93f;padding:3px">Consistency beats talent. Every time.</div><div data-a="2.75" style="color:#888;margin:6px 0;text-align:center">- - - the pause where they think - - -</div><div data-a="2" style="border:2px solid #0b63c4;color:#0b63c4;padding:3px">What\'s the one thing stopping you posting every week?</div>')+'<div style="margin-top:18px;position:relative;height:30px"><div style="position:absolute;width:100%">'+pill('Hard stop','#d9a93f','data-a="1.25" data-o="5.75"')+pill('+ question','#14224a','data-a="2.25" data-o="5.75"')+'</div><div data-a="6" style="position:absolute;width:100%">'+pill('They answer in the comments','#0d9448')+'</div></div>'),S),
'sh-question-check-rows':run(slide('Make it <span style="color:#0b63c4">specific</span>','<div data-a="0" data-o="1.75" style="position:absolute;left:111px;top:90px;width:50px;height:50px;border-radius:50%;background:#0b63c4;color:#fff;font-size:30px;line-height:50px">?</div>'+row('Thoughts? <b style="float:right;color:#e5392d">✕</b>','data-a="2"')+row('What do you think? <b style="float:right;color:#e5392d">✕</b>','data-a="3"')+row('<b style="float:right;color:#0d9448">✓</b>What\'s the one thing stopping you posting every week?','data-a="5"','border-color:#0d9448')+'<div style="margin-top:24px">'+pill('Specific','#14224a','data-a="8"')+pill('Direct','#14224a','data-a="8.75"')+pill('Invites action','#d9a93f','data-a="9.75"')+'</div>'),S),
'sh-why-chain':run(slide('Why it <span style="color:#d9a93f">works</span>','<div data-a="0.25" style="margin-top:10px">'+pill('Hard stop + specific question','#14224a')+'</div>'+['More comments','Stronger golden hour','Algorithm pushes it further','Better chance of going viral'].map((s,i)=>row(`<span style="color:${['#0b63c4','#14224a','#7c4ddb','#d9a93f'][i]}">${i+1}</span>&nbsp; ${s}`,`data-a="${[2,5.5,6.5,9][i]}"`,i==3?'border-color:#d9a93f;background:#fff8e6':'')).join('<div style="color:#999;font-size:9px;margin-top:4px">▼</div>')),S)
});
})();

}
{ // w05.js
Object.assign(COMPS,(()=>{
 const F=(h,bg,body)=>{h.innerHTML=`<div style="position:absolute;left:328px;top:0;width:304px;height:540px;overflow:hidden;background:${bg};color:#111;font-family:var(--hfont)">${body}</div>`;return s=>h.querySelector(s);};
 const k=x=>Math.max(0,Math.min(1,x));
 const P=(id,t,y,c)=>`<div id="${id}" style="position:absolute;left:0;right:0;top:${y}px;text-align:center"><span style="background:${c};color:#fff;border-radius:20px;padding:4px 12px;font:700 13px var(--hfont)">${t}</span></div>`;
 const BN=(t,s,y)=>`<div id="b" style="position:absolute;left:18px;right:18px;top:${y}px;background:#0c2a5c;border:2px solid #d8a638;border-top:6px solid #fff;border-radius:10px;color:#fff;text-align:center;padding:10px;font:800 17px var(--hfont)">${t}<div style="color:#e8bc52;font:italic 18px cursive">${s}</div></div>`;
 const S=(title,body)=>P('d','DAY 17 OF 25',14,'#0a66c2')+`<div style="position:absolute;left:18px;top:48px;width:268px;height:340px;background:#fff;border-radius:12px"><div style="text-align:center;font:800 18px var(--hfont);margin-top:14px">${title}</div></div>${body}<div style="position:absolute;left:50px;top:400px;width:96px;height:96px;border-radius:50%;border:4px solid #0a66c2;background:#b98"></div><div style="position:absolute;left:166px;top:432px;background:#fff;border-radius:6px;padding:4px 8px;font:700 12px var(--hfont)">Harry Long</div>`;
 const post=`<div style="position:absolute;left:34px;top:106px;width:236px;font:600 11px var(--hfont)">Most founders write their LinkedIn posts<br>backwards. Here's what to fix first.</div>`;
 const C=(bg,html,f)=>({full:true,mount(h){const q=F(h,bg,html);return f?t=>f(q,t):()=>{};}});
 const L='#dbf0fb',D='#bdbbb4';
 return {
 'sh-series-banner':C(D,BN('in Advent Calendar','Day 17 of 25',20),(q,t)=>{q('#b').style.top=(20-110*(1-k(t*4)*(1-k((t-5.2)*4))))+'px';}),
 'sh-door-reveal':C('#1555a8',`<div style="position:absolute;left:52px;top:130px;width:200px;height:220px;background:#fff;border-radius:8px;text-align:center;padding-top:60px;font:800 24px var(--hfont)">LinkedIn Christmas</div>`+[0,1].map(i=>`<div id="d${i}" style="position:absolute;left:${52+i*100}px;top:130px;width:100px;height:220px;background:#f1e9da;color:#d8a638;font:800 48px var(--hfont);line-height:220px;text-align:center">${i?7:1}</div>`).join(''),(q,t)=>{const p=k((t-.45)/.6);[0,1].forEach(i=>{const e=q('#d'+i);e.style.transform=`translateX(${(i?1:-1)*p*100}px)`;e.style.opacity=1-k((p-.8)*5);});}),
 'sh-tip-banner':C(D,BN('Write a 10 out of 10','hook on every post',30)+P('g','DAY 17 TIP',18,'#d8a638'),(q,t)=>{const y=-110*(1-k(t*3));q('#b').style.transform=q('#g').style.transform=`translateY(${y}px)`;}),
 'sh-advent-slide':C(L,S('Only <b style="color:#0a66c2">2 lines</b> show',post)),
 'sh-post-hook-box':C(L,S('Only 2 lines show',post+'<div id="o" style="position:absolute;left:30px;top:102px;height:34px;border:2px solid #d8a638;border-radius:4px"></div>'+P('p',"That\'s your hook",200,'#d8a638')),(q,t)=>{const p=k(t-1);q('#o').style.width=240*p+'px';q('#o').style.opacity=p?1:0;q('#p').style.opacity=k((t-2.3)*4);}),
 'sh-cursor-see-more':C(L,S('Your one job',post+'<div id="m" style="position:absolute;right:40px;top:142px;font:700 11px var(--hfont)">...see more</div><div id="c" style="position:absolute;font-size:20px">&#x2196;</div>'+P('p','Get them to click see more',340,'#0c1f4a')),(q,t)=>{const p=k((t-1)/2);q('#c').style.left=150+100*p+'px';q('#c').style.top=300-150*p+'px';q('#m').style.color=t>3?'#0a66c2':'#666';}),
 'sh-donut-count':C(L,S('Where my time goes','<div id="r" style="position:absolute;left:92px;top:110px;width:120px;height:120px;border-radius:50%"></div><div id="n" style="position:absolute;left:112px;top:130px;width:80px;height:80px;border-radius:50%;background:#fff;text-align:center;line-height:80px;font:800 24px var(--hfont)"></div>'+P('p','Just the first two lines',260,'#0c1f4a')),(q,t)=>{const v=Math.round(80*k((t-.25)/1.5));q('#r').style.background=`conic-gradient(#d8a638 ${v}%,#dfe4ec 0)`;q('#n').textContent=v+'%';q('#p').style.opacity=k((t-3)*4);}),
 'sh-tagged-list':C(L,S('Write 5 hooks per post',[['Bold claim','#0c1f4a'],['Number','#0a66c2'],['Question','#7b4ddb'],['Mistake','#d93a2b'],['Story','#108a4e']].map((r,i)=>`<div id="w${i}" style="position:absolute;left:30px;top:${96+i*48}px;width:244px;height:42px;border:1px solid #ddd;border-radius:6px"><span style="background:${r[1]};color:#fff;border-radius:9px;padding:1px 7px;margin:4px;font:700 10px var(--hfont)">${r[0]}</span></div>`).join('')),(q,t)=>{[0,1.5,3.5,5.25,6.5].forEach((a,i)=>q('#w'+i).style.opacity=k((t-a)*4));}),
 'sh-pick-winner':C(L,S("Pick the one you\'d click",[0,1,2,3,4].map(i=>`<div id="w${i}" style="position:absolute;left:30px;top:${96+i*44}px;width:244px;height:36px;border:2px solid #ddd;border-radius:6px;font:600 11px var(--hfont)">Hook ${i+1}</div>`).join('')+P('p','Would my prospect click see more?',335,'#0a66c2')),(q,t)=>{q('#p').style.opacity=k((t-1)*4);const on=t>3;[0,1,2,3,4].forEach(i=>q('#w'+i).style.opacity=on&&i!==2?.3:1);q('#w2').style.borderColor=on?'#d8a638':'#ddd';q('#w2').textContent=on?'Hook 3 \u2713':'Hook 3';}),
 'sh-takeaway-card':C(D,BN("It\'s make or break",'Spend time on your hook',24),(q,t)=>{q('#b').style.transform=`scale(${k(t*4)})`;}),
 };
})());

}
Object.assign(COMPS,LONG);
}
CREATORS.harry = {
    defaults: { font: 0, colour: 'midnight' },
    name: 'Harry Long', title: 'Motion graphics library', fonts: FONT_DEFS, schemes: SCHEMES,
    catOrder: ['Emphasis', 'Process', 'UI', 'Structure', 'Brand','Hook','Transition','Overlay','Layout'],
    labSamples: ['glow-typed-headline', 'step-card', 'label-tag-top-left', 'blue-wipe', 'brand-card', 'article-card-face-cam', 'typed-step-title', 'golden-hour-timer', 'tip-title-card'],
    refBase: '../creator-analysis/creators/harry-long/ref_frames/',
    comps: COMPS, sample: { id: 'sample', mount: COMPS.sample.mount, dur: 0 }
  
};
