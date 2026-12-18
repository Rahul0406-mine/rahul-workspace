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

CREATORS.harry = {
    defaults: { font: 0, colour: 'midnight' },
    name: 'Harry Long', title: 'Motion graphics library', fonts: FONT_DEFS, schemes: SCHEMES,
    catOrder: ['Emphasis', 'Process', 'UI', 'Structure', 'Brand'],
    labSamples: ['glow-typed-headline', 'step-card', 'label-tag-top-left', 'blue-wipe', 'brand-card', 'article-card-face-cam', 'typed-step-title', 'golden-hour-timer', 'tip-title-card'],
    refBase: '../creator-analysis/creators/harry-long/ref_frames/',
    comps: COMPS, sample: { id: 'sample', mount: COMPS.sample.mount, dur: 0 }
  
};
