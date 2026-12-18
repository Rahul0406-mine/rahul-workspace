/* Nate Herk: components, fonts and colour schemes. Nothing here is shared with any other creator. */
const FONT_DEFS = [
  ['Inter', 'Inter', 'Sans', 700, 'Inter + Inter'],
  ['Inter Tight', 'Inter', 'Sans', 700, 'Inter Tight + Inter'], ['DM Sans', 'DM Sans', 'Sans', 700, 'DM Sans + DM Sans'], ['Manrope', 'Manrope', 'Sans', 800, 'Manrope + Manrope'],
  ['Plus Jakarta Sans', 'Plus Jakarta Sans', 'Sans', 800, 'Plus Jakarta Sans 800 + Plus Jakarta Sans'], ['Space Grotesk', 'Inter', 'Sans', 700, 'Space Grotesk + Inter'], ['Sora', 'Inter', 'Sans', 700, 'Sora + Inter'],
  ['Outfit', 'Outfit', 'Sans', 700, 'Outfit + Outfit'], ['Archivo', 'Archivo', 'Wide sans', 800, 'Archivo + Archivo'],
  ['JetBrains Mono', 'Inter', 'Tech', 700, 'JetBrains Mono + Inter'], ['Space Mono', 'Space Mono', 'Tech', 700, 'Space Mono + Space Mono'], ['Fraunces', 'Inter', 'Expressive serif', 700, 'Fraunces + Inter']
].map(([h, b, cat, w, label]) => ({ h, b, cat, w, label }));

const darkVars = accent => ({ bg: '#101010', card: '#181818', ink: '#f0f0f0', sub: '#909090', accent, tint: `color-mix(in srgb, ${accent} 18%, #181818)`, track: '#303030', tile: '#222222', glow: `color-mix(in srgb, ${accent} 30%, #101010)` });
const SCHEMES = {
  coral: { name: 'Coral', dot: '#d57755', vars: darkVars('#d57755') }, teal: { name: 'Teal', dot: '#55efe0', vars: darkVars('#55efe0') }, gold: { name: 'Gold', dot: '#e9b711', vars: darkVars('#e9b711') },
  docs: { name: 'Docs light', dot: '#e9b711', vars: { bg: '#f4f0e6', card: '#ffffff', ink: '#1a1a1a', sub: '#6b675e', accent: '#d57755', tint: '#fbe9a0', track: '#e3ded0', tile: '#efeadb', glow: '#fffaf0' } }
};

const Q = (host, html) => { host.innerHTML = html; return s => host.querySelector(s); };
const AB = 'position:absolute;';
const MASCOT = ['..XXXXXXXXX..', '..XXXXXXXXX..', 'XXXkXXXXXkXXX', 'XXXXXXXXXXXXX', '..XXXXXXXXX..', '..X.X...X.X..', '..X.X...X.X..'];
const mascot = (w, extra = '') => `<svg viewBox="0 0 13 7" width="${w}" height="${w * 7 / 13}" shape-rendering="crispEdges" style="${extra}">` + MASCOT.map((r, y) => [...r].map((c, x) => c === '.' ? '' : `<rect x="${x}" y="${y}" width="1.02" height="1.02" fill="${c === 'k' ? '#101010' : 'var(--accent)'}"/>`).join('')).join('') + '</svg>';
const card = (x, y, w, h, inner, id = '', extra = '') => `<div ${id ? `id="${id}"` : ''} style="${AB}left:${x}px;top:${y}px;width:${w}px;height:${h}px;border-radius:14px;background:var(--card);border:1px solid var(--track);${extra}">${inner}</div>`;
const rise = (el, p, d = 20) => { el.style.opacity = p; el.style.transform = `translateY(${(1 - p) * d}px)`; };

const COMPS = {
  'mascot-boot': { mount(host) {
    const q = Q(host, `<div id="m" style="${AB}left:400px;top:150px">${mascot(160)}</div><div id="pr" style="${AB}left:330px;top:340px;font:600 26px var(--bfont);color:var(--ink);font-family:ui-monospace,monospace">&gt; <span id="tx"></span><span id="cur" style="display:inline-block;width:14px;height:26px;background:var(--accent);vertical-align:-4px"></span></div>`);
    const m = q('#m'), tx = q('#tx'), cur = q('#cur'), s = 'learn claude code';
    return t => { const p = POP(P(t, .1, .5)); m.style.transform = `scale(${p})`; m.style.opacity = Math.min(1, p * 3); tx.textContent = s.slice(0, Math.round(s.length * P(t, 1, 1.4))); cur.style.opacity = Math.floor(t * 2) % 2 ? 0 : 1; };
  } },
  'level-index': { mount(host) {
    const names = ['Fix your setup', 'Talk to it better', 'Manage it like an employee', 'Scale it like Anthropic'], items = [['Plan mode', 'Auto mode', 'Skip prompts'], ['Ultrathink', 'Say what instead', 'One line rule'], ['Fork a chat', 'Advisor', 'Audit weekly'], ['Parallel agents', 'Cache keeper', 'One folder']];
    const q = Q(host, T('<em>39</em> Claude Code tricks', 'Four levels, one list') + names.map((n, i) => `<div class="col" style="${AB}left:${28 + i * 194}px;top:130px;width:182px"><div style="background:var(--accent);color:#101010;border-radius:20px;padding:8px 12px;font:var(--hw) 12px var(--hfont)">LEVEL ${i + 1}<div style="font:600 13px var(--bfont);margin-top:2px">${n}</div></div>${items[i].map((it, k) => `<div class="it" style="margin-top:14px;font:500 13px var(--bfont);color:var(--sub)"><b style="color:var(--ink)">${i * 3 + k + 1}</b>&nbsp; ${it}</div>`).join('')}</div>`).join(''));
    const cols = [...host.querySelectorAll('.col')], hi = host.querySelectorAll('.col > div:first-child');
    return t => { cols.forEach((c, i) => rise(c, E(P(t, .2 + i * .25, .5)), 24)); const f = Math.min(3, Math.floor(P(t, 2.2, 1.6) * 4)); hi.forEach((h, i) => { h.style.opacity = t > 2.2 && i !== 2 ? .35 : 1; }); };
  } },
  'pill-callout': { mount(host) {
    const pills = [['claude --dangerously-skip-permissions', 'var(--accent)'], ["Say 'ultrathink' to think harder", 'var(--ink)']];
    const q = Q(host, `<div style="${AB}left:0;top:0;width:960px;height:540px;background:linear-gradient(#202020,#101010)"></div><div style="${AB}left:360px;top:120px;width:240px;height:240px;border-radius:50%;background:#2a2a2a"></div>` + pills.map((p, i) => `<div class="pl" style="${AB}left:${60 + i * 200}px;top:${400 + i * 54}px;display:flex;align-items:center;gap:10px;padding:12px 22px;border-radius:30px;background:#181818ee;border:1px solid var(--track);font:600 17px var(--bfont);color:var(--ink)"><span style="width:12px;height:12px;border-radius:50%;background:${p[1]}"></span>${p[0]}</div>`).join(''));
    const pl = [...host.querySelectorAll('.pl')];
    return t => pl.forEach((el, i) => { const p = POP(P(t, .3 + i * .9, .45)); el.style.opacity = Math.min(1, p * 3); el.style.transform = `translateY(${(1 - p) * 30}px) scale(${.9 + .1 * p})`; });
  } },
  'compare-dim-bright': { mount(host) {
    const q = Q(host, T('Dangerous commands <em>caught</em>', 'Share caught by each method') + card(60, 150, 400, 250, `<div style="${AB}left:30px;top:30px;font:500 16px var(--bfont);color:var(--sub)">People checking by hand</div><div id="a" class="big" style="${AB}left:30px;top:100px;font-size:110px;color:var(--sub)">0%</div>`, 'ca', 'opacity:.7') + card(500, 150, 400, 250, `<div style="${AB}left:30px;top:30px;font:500 16px var(--bfont);color:var(--ink)">Auto mode</div><div id="b" class="big acc" style="${AB}left:30px;top:100px;font-size:110px">0%</div>`, 'cb'));
    const a = q('#ca'), b = q('#cb'), n = q('#b');
    return t => { rise(a, E(P(t, .1, .5))); rise(b, E(P(t, .5, .5))); n.textContent = Math.round(62 * E(P(t, 1.2, 1.4))) + '%'; };
  } },
  'never-vs-ask': { mount(host) {
    const row = (x, ico, col, txt, id) => card(x, 190, 400, 120, `<div style="${AB}left:28px;top:36px;width:44px;height:44px;border-radius:50%;background:${col};color:#101010;font:800 24px var(--hfont);text-align:center;line-height:44px">${ico}</div><div style="${AB}left:92px;top:44px;font:600 21px var(--bfont);color:var(--ink)">${txt}</div>`, id);
    const q = Q(host, T('Say what to do <em>instead</em>') + row(60, '×', '#e5484d', 'NEVER delete files', 'x1') + row(500, '✓', 'var(--accent)', 'Ask before deleting files', 'x2'));
    const a = q('#x1'), b = q('#x2');
    return t => { rise(a, E(P(t, .2, .5)), 0); a.style.transform = `translateX(${(1 - E(P(t, .2, .5))) * -40}px)`; a.style.filter = `grayscale(${P(t, 1.6, .4)})`; a.style.opacity = E(P(t, .2, .5)) * (1 - .5 * P(t, 1.6, .4)); const p = POP(P(t, 1.2, .5)); b.style.opacity = Math.min(1, p * 3); b.style.transform = `translateX(${(1 - p) * 40}px)`; };
  } },
  'terminal-highlight-box': { mount(host) {
    const q = Q(host, `<div style="${AB}left:0;top:0;width:960px;height:540px;background:#000"></div><div id="ln" style="${AB}left:60px;top:430px;font:500 24px ui-monospace,monospace;color:#f0f0f0">The prompt reads <span id="w" style="padding:3px 6px">/fork the chat</span> and what's next.</div><div style="${AB}left:60px;top:490px;font:500 13px ui-monospace,monospace;color:#909090">auto mode on (shift+tab to cycle)</div><div id="bx" style="${AB}left:268px;top:422px;width:0;height:48px;border:3px solid #e4ab2e;border-radius:6px;box-sizing:border-box"></div>`);
    const bx = q('#bx'), ln = q('#ln');
    return t => { ln.style.opacity = E(P(t, 0, .4)); bx.style.width = 190 * EIO(P(t, 1, .5)) + 'px'; bx.style.opacity = P(t, 1, .1); };
  } },
  'terminal-prompt': { mount(host) {
    const s = 'Build me the settings page. Be ambitious:';
    const q = Q(host, card(90, 90, 780, 340, `<div style="padding:16px 18px;border-bottom:1px solid var(--track);font:600 14px var(--bfont);color:var(--sub)"><span style="color:#e5484d">●</span> <span style="color:#e9b711">●</span> <span style="color:#55c46b">●</span> &nbsp; Claude Code</div><div style="${AB}left:28px;top:90px;right:28px;font:500 22px ui-monospace,monospace;color:var(--ink)">&gt; <span id="a"></span><span id="h" style="outline:3px solid #e4ab2e;outline-offset:2px;border-radius:3px;opacity:0"></span><span id="c" style="display:inline-block;width:12px;height:24px;background:var(--ink);vertical-align:-4px"></span></div>`, 'win'));
    const a = q('#a'), h = q('#h'), c = q('#c'), win = q('#win'), cut = s.indexOf('Be ambitious');
    return t => { rise(win, E(P(t, 0, .4)), 14); const n = Math.round(s.length * P(t, .5, 2)); a.textContent = s.slice(0, Math.min(n, cut)); h.textContent = s.slice(cut, Math.max(cut, n)); h.style.opacity = n > cut ? 1 : 0; c.style.opacity = Math.floor(t * 2) % 2 ? 0 : 1; };
  } },
  'docs-highlighter': { mount(host) {
    const q = Q(host, `<div style="${AB}left:0;top:0;width:960px;height:540px;background:#f4f0e6"></div><div id="pg" style="${AB}left:180px;top:70px;width:600px;font:500 22px/1.7 Georgia,serif;color:#2b2a27"><div style="font:700 30px var(--hfont);margin-bottom:18px">Manage context</div>Keep one session per task. <span style="position:relative;display:inline-block"><span id="hl" style="${AB}left:0;top:6px;height:76%;width:0;background:#e9b711;opacity:.85"></span><span style="position:relative">Clear the chat when the task changes, so old files stop costing tokens.</span></span> Check usage after each step.</div>`);
    const hl = q('#hl'), pg = q('#pg');
    return t => { rise(pg, E(P(t, 0, .5)), 10); hl.style.width = 100 * EIO(P(t, 1.1, 1.1)) + '%'; };
  } },
  'tweet-card': { mount(host) {
    const q = Q(host, card(240, 120, 480, 280, `<div style="${AB}left:24px;top:24px;width:44px;height:44px;border-radius:50%;background:var(--track)"></div><div style="${AB}left:80px;top:26px;font:700 16px var(--bfont);color:var(--ink)">Simon Willison</div><div style="${AB}left:80px;top:48px;font:500 13px var(--bfont);color:var(--sub)">@simonw</div><div style="${AB}right:22px;top:20px;width:30px;height:30px;border-radius:50%;background:var(--tile);color:var(--sub);text-align:center;line-height:30px">×</div><div style="${AB}left:24px;top:96px;right:24px;font:500 19px/1.45 var(--bfont);color:var(--ink)">The best way to learn what the model can do is to <em>keep trying it</em> on real work.</div>`, 'tw'));
    const tw = q('#tw');
    return t => { const p = POP(P(t, .1, .5)); tw.style.opacity = Math.min(1, p * 3); tw.style.transform = `scale(${.92 + .08 * p}) translateY(${(1 - p) * 20}px)`; };
  } },
  'mode-flow': { mount(host) {
    const ns = ['Idle', 'Loading', 'Ready', 'Checkout', 'Paid'];
    const q = Q(host, T('Every mode your app <em>can be in</em>') + ns.map((n, i) => `<div class="nd" style="${AB}left:${50 + i * 180}px;top:230px;width:120px;height:64px;border-radius:12px;background:var(--card);border:2px solid var(--track);text-align:center;line-height:60px;font:700 17px var(--hfont);color:var(--ink)">${n}</div>`).join('') + ns.slice(1).map((n, i) => `<div class="ar" style="${AB}left:${172 + i * 180}px;top:261px;width:56px;height:3px;background:var(--accent);transform-origin:0 50%;transform:scaleX(0)"></div>`).join(''));
    const nd = [...host.querySelectorAll('.nd')], ar = [...host.querySelectorAll('.ar')];
    return t => { nd.forEach((el, i) => { const p = POP(P(t, .2 + i * .6, .4)); el.style.opacity = Math.min(1, p * 3); el.style.transform = `scale(${p})`; el.style.borderColor = P(t, .2 + i * .6, .1) > 0 ? 'var(--accent)' : 'var(--track)'; }); ar.forEach((el, i) => { el.style.transform = `scaleX(${E(P(t, .5 + i * .6, .3))})`; }); };
  } },
  'bar-chart-days': { mount(host) {
    const q = Q(host, T("Anthropic's code changes <em>a day</em>", 'Pull requests merged') + card(80, 140, 800, 340, '', 'ch') + [['May', 2500, 'var(--sub)'], ['September', 6000, 'var(--accent)']].map((b, i) => `<div style="${AB}left:${200 + i * 300}px;bottom:${540 - 460}px;width:160px;text-align:center"><div class="bar" data-h="${b[1] / 6000 * 250}" style="height:0;background:${b[2]};border-radius:8px 8px 0 0"></div><div style="margin-top:8px;font:600 15px var(--bfont);color:var(--ink)">${b[0]}</div><div class="v" style="${AB}left:0;width:160px;font:800 24px var(--hfont);color:var(--ink)"></div></div>`).join(''));
    const bars = [...host.querySelectorAll('.bar')], vs = [...host.querySelectorAll('.v')], vals = [2500, 6000];
    return t => bars.forEach((b, i) => { const p = E(P(t, .4 + i * .7, .9)); b.style.height = p * b.dataset.h + 'px'; vs[i].style.top = `-${p * b.dataset.h + 34}px`; vs[i].textContent = Math.round(vals[i] * p).toLocaleString('en-US'); });
  } },
  'agents-row': { mount(host) {
    const q = Q(host, T('A 20-minute video, <em>20 agents at once</em>') + [...Array(20)].map((_, i) => `<div class="ag" style="${AB}left:${50 + (i % 10) * 86}px;top:${170 + Math.floor(i / 10) * 120}px;text-align:center">${mascot(60)}<div style="font:600 13px var(--bfont);color:var(--sub);margin-top:6px">${i + 1}</div></div>`).join('') + `<div id="cp" style="${AB}left:0;right:0;top:440px;text-align:center;font:600 18px var(--bfont);color:var(--sub)">20 agents, one minute each</div>`);
    const ag = [...host.querySelectorAll('.ag')], cp = q('#cp');
    return t => { ag.forEach((el, i) => { const p = POP(P(t, .3 + i * .07, .35)); el.style.opacity = Math.min(1, p * 3); el.style.transform = `scale(${p})`; }); cp.style.opacity = E(P(t, 2, .4)); };
  } },
  'headline-phrase': { mount(host) {
    const q = Q(host, `<div id="h" class="big" style="${AB}left:60px;right:60px;top:200px;text-align:center;font-size:58px;line-height:1.15">One long chat, at <em>API prices</em></div>`);
    const h = q('#h');
    return t => { rise(h, E(P(t, .1, .5)), 24); };
  } },
  'donut-share': { mount(host) {
    const q = Q(host, T('<em>27%</em> of my usage was subagents') + `<svg width="240" height="240" viewBox="0 0 200 200" style="${AB}left:360px;top:170px"><circle cx="100" cy="100" r="76" fill="none" style="stroke:var(--track)" stroke-width="22"/><circle id="arc" cx="100" cy="100" r="76" fill="none" style="stroke:var(--accent)" stroke-width="22" transform="rotate(-90 100 100)" stroke-dasharray="477.5" stroke-dashoffset="477.5"/><text id="pc" x="100" y="112" text-anchor="middle" style="font:var(--hw) 36px var(--hfont);fill:var(--ink)">0%</text></svg>`);
    const arc = q('#arc'), pc = q('#pc');
    return t => { const p = EIO(P(t, .4, 1.4)); arc.setAttribute('stroke-dashoffset', 477.5 * (1 - .27 * p)); pc.textContent = Math.round(27 * p) + '%'; };
  } },
  'before-after-pct': { mount(host) {
    const side = (x, lab, id, col) => card(x, 170, 400, 220, `<div style="${AB}left:30px;top:28px;font:500 16px var(--bfont);color:var(--sub)">${lab}</div><div id="${id}" class="big" style="${AB}left:30px;top:80px;font-size:96px;color:${col}">0%</div>`, id + 'c');
    const q = Q(host, T('Usage per task, <em>before and after</em>') + side(60, 'The week before', 'p1', 'var(--ink)') + side(500, 'After updating', 'p2', 'var(--accent)'));
    const a = q('#p1c'), b = q('#p2c'), n1 = q('#p1'), n2 = q('#p2');
    return t => { rise(a, E(P(t, .1, .5))); rise(b, E(P(t, .6, .5))); n1.textContent = (16.3 * E(P(t, .4, 1))).toFixed(1) + '%'; n2.textContent = (4.2 * E(P(t, 1.4, 1))).toFixed(1) + '%'; };
  } },
  'fix-index': { mount(host) {
    const ic = ['gauge', 'layers', 'eye', 'chat', 'x'];
    const tiles = [0, 1, 2, 3, 4].map(i => `<div class="tl" style="${AB}left:${40 + i * 180}px;top:130px;width:164px;height:230px;border-radius:16px;background:var(--card);border:1px solid var(--track)"><div style="${AB}left:14px;top:6px;font:italic 800 44px var(--hfont);color:var(--sub)">${i + 1}</div><div style="${AB}left:14px;top:80px;width:64px;height:64px;border-radius:14px;background:var(--tile);border:1px solid var(--track)"></div><div style="${AB}left:14px;top:164px;width:120px;height:10px;border-radius:5px;background:var(--track)"></div><div style="${AB}left:14px;top:184px;width:80px;height:10px;border-radius:5px;background:var(--track)"></div></div>`).join('');
    const src = ['Anthropic docs|Official', 'People who measured|Tested', 'My own logs|Measured'].map((s, i) => `<div class="sc" style="${AB}left:${140 + i * 260}px;top:400px;width:240px;height:60px;border-radius:12px;background:var(--card);border:1px solid var(--track);padding:10px 14px;box-sizing:border-box"><div style="font:600 14px var(--bfont);color:var(--ink)">${s.split('|')[0]}</div><div style="font:500 12px var(--bfont);color:var(--accent)">${s.split('|')[1]}</div></div>`).join('');
    const q = Q(host, T('Five <em>fixes</em>') + tiles + src);
    const tl = [...host.querySelectorAll('.tl')], sc = [...host.querySelectorAll('.sc')];
    return t => { tl.forEach((el, i) => { const p = E(P(t, .15 + i * .1, .6)); el.style.opacity = p; el.style.transform = `translateY(${(1 - p) * 16}px)`; const lit = P(t, 2.4, .5) * (i === 2 ? 1 : 0); el.style.borderColor = lit > 0 ? 'var(--accent)' : 'var(--track)'; el.style.boxShadow = `0 0 ${34 * lit}px var(--glow)`; el.style.opacity = i === 2 || P(t, 2.4, .5) === 0 ? p : p * (1 - .55 * P(t, 2.4, .5)); }); sc.forEach((el, i) => rise(el, E(P(t, 1.1 + i * .12, .5)), 12)); };
  } },
  'big-number': { mount(host) {
    const q = Q(host, `<div id="a" style="${AB}left:80px;top:150px;width:420px;height:260px;border-radius:20px;background:var(--card);border:1px solid var(--accent);box-shadow:0 0 40px var(--glow)"><div style="${AB}left:28px;top:28px;width:72px;height:72px;border-radius:16px;background:linear-gradient(135deg,var(--accent),var(--tint))"></div><div class="big" style="${AB}left:28px;top:112px;font-size:96px;line-height:1;font-style:italic">1</div><div style="${AB}left:28px;top:216px;font:600 24px var(--bfont);color:var(--ink)">Run <em>/usage</em></div></div><div id="b" style="${AB}left:540px;top:170px;width:340px;height:220px;border-radius:20px;background:var(--card);border:1px solid var(--track);opacity:.4"><div class="big" style="${AB}left:28px;top:28px;font-size:72px;color:var(--sub);font-style:italic">2</div></div>`);
    const a = q('#a'), b = q('#b');
    return t => { const p = EIO(P(t, 0, .7)); a.style.opacity = Math.min(1, p * 3); a.style.transform = `scale(${1.1 - .1 * p})`; a.style.boxShadow = `0 0 ${40 * p}px var(--glow)`; b.style.opacity = .4 * E(P(t, .3, .5)); };
  } },
  'bar-pair': { mount(host) {
    const names = ['Fable', 'Opus', 'Sonnet'];
    const q = Q(host, T('What one request cost, <em>on average</em>', 'My logs, last 7 days, at API list prices') + names.map((n, i) => `<div style="${AB}left:${150 + i * 240}px;top:150px;width:150px;height:260px;border-radius:12px;background:var(--card);border:1px solid var(--track)"></div><div style="${AB}left:${150 + i * 240}px;top:420px;width:150px;text-align:center;font:600 16px var(--bfont);color:var(--sub)">${n}</div>`).join('') + `<div id="b1" style="${AB}left:150px;bottom:130px;width:150px;height:0;border-radius:12px 12px 0 0;background:linear-gradient(#ff6b5e,#b83a30)"></div><div id="b2" style="${AB}left:390px;bottom:130px;width:150px;height:0;border-radius:12px 12px 0 0;background:#5f7a7a"></div><div id="v1" class="big" style="${AB}left:130px;width:190px;text-align:center;font-size:40px;color:#ff6b5e"></div><div id="v2" class="big" style="${AB}left:370px;width:190px;text-align:center;font-size:40px"></div><div id="pl" style="${AB}left:225px;top:96px;padding:4px 14px;border-radius:99px;background:var(--tile);border:1px solid var(--accent);font:700 16px var(--bfont);color:var(--accent);opacity:0">3.5x</div>`);
    const b1 = q('#b1'), b2 = q('#b2'), v1 = q('#v1'), v2 = q('#v2'), pl = q('#pl');
    return t => { const p1 = E(P(t, .15, .5)), p2 = E(P(t, .3, .5)), h1 = 250 * p1, h2 = 250 * .1 * p2; b1.style.height = h1 + 'px'; b2.style.height = h2 + 'px'; v1.style.top = (410 - h1 - 52) + 'px'; v2.style.top = (410 - h2 - 52) + 'px'; v1.textContent = (36.9 * p1).toFixed(1) + ' cents'; v2.textContent = (3.6 * p2).toFixed(1) + ' cents'; v1.style.fontSize = v2.style.fontSize = '28px'; pl.style.opacity = E(P(t, .8, .4)); };
  } },
  'cache-cards': { mount(host) {
    const lab = (x, txt, col) => `<div style="${AB}left:${x}px;top:130px;width:480px;text-align:center"><span style="display:inline-block;padding:4px 16px;border-radius:99px;border:1.5px solid ${col};color:${col};font:700 18px var(--bfont)">${txt}</span></div>`;
    const q = Q(host, `<div id="h" class="big" style="${AB}left:0;right:0;top:34px;text-align:center;font-size:42px">One long chat, at <em>API prices</em></div>` + card(60, 110, 400, 300, '', 'l') + card(500, 110, 400, 300, '', 'r') + `<div id="vs" style="${AB}left:456px;top:238px;width:48px;height:48px;border-radius:50%;background:var(--bg);border:1px solid var(--track);text-align:center;line-height:48px;font:italic 800 16px var(--hfont);color:var(--sub)">vs</div><div id="l2">${lab(60, 'Rewrite it cold', '#ff5d5d')}</div><div id="r2">${lab(500, 'Keep the cache warm', 'var(--accent)')}</div>`);
    const h = q('#h'), l = q('#l'), r = q('#r'), l2 = q('#l2'), r2 = q('#r2'), vs = q('#vs');
    return t => { rise(h, E(P(t, 0, .4)), 14); rise(l, E(P(t, .05, .35)), 24); l2.style.opacity = l.style.opacity; l2.style.transform = l.style.transform; rise(r, E(P(t, .15, .4)), 24); r2.style.opacity = r.style.opacity; r2.style.transform = r.style.transform; vs.style.transform = `scale(${POP(P(t, .3, .4))})`; };
  } },
  'claudemd-card': { mount(host) {
    const lines = ['# Precedence', '', 'When the instructions and the existing code disagree,', 'the code wins.'];
    const q = Q(host, T('Add <em>one line</em>') + `<div id="c" style="${AB}left:90px;top:170px;width:780px;height:200px;border-radius:12px;background:#141410;border:1px solid var(--track);overflow:hidden;box-shadow:0 20px 50px #000a"><div style="height:24px;background:#1c1c18;padding:0 14px;font:600 12px var(--bfont);color:var(--sub);line-height:24px"><span style="color:#ff5f57">&bull;</span> <span style="color:#febc2e">&bull;</span> <span style="color:#28c840">&bull;</span> &nbsp;~/.claude/CLAUDE.md</div>` + lines.map((s, i) => `<div class="ln" style="font:500 22px/34px 'JetBrains Mono',monospace;color:var(--ink);padding-left:50px;white-space:pre;position:relative"><span style="${AB}left:12px;color:#555">${i + 1}</span>${s}</div>`).join('') + '</div>');
    const c = q('#c'), ln = [...host.querySelectorAll('.ln')];
    return t => { rise(c, E(P(t, 0, .3)), 18); ln.forEach((el, i) => el.style.opacity = i == 3 ? E(P(t, .6, .4)) : E(P(t, .25 + i * .1, .3))); };
  } },
  'toast': { mount(host) {
    const q = Q(host, `<div id="t" style="${AB}left:90px;top:150px;width:780px;height:230px;border-radius:22px;background:#171713;border:1px solid #333;box-shadow:0 20px 50px #000a"><div style="${AB}left:36px;top:34px;width:34px;height:34px;border-radius:50%;border:2px solid var(--ink);text-align:center;line-height:30px;font:600 18px var(--bfont);color:var(--ink)">i</div><div id="tx" style="${AB}left:110px;top:28px;width:560px;font:500 24px/1.35 var(--bfont);color:var(--ink)">cache-keeper: "Herk-2 &middot; Open up my desk pet. I want to see how ...": 154k-token cache goes cold in 5m. Rewriting it costs about $1.23. open /board to keep it warm.</div><div style="${AB}right:36px;top:30px;font:300 34px var(--bfont);color:var(--ink)">&times;</div></div>`);
    const tt = q('#t');
    return t => { const p = E(P(t, 0, .4)); tt.style.opacity = p; tt.style.transform = `translateY(${(1 - p) * 20}px) scale(${.98 + .02 * p})`; };
  } },
  'usage-meter': { mount(host) {
    host.style.background = '#f4f0e6';
    const q = Q(host, `<div style="${AB}left:60px;top:70px;font:800 50px var(--hfont);color:#d57755">&#10033;</div><div style="${AB}left:130px;top:82px;font:600 28px var(--bfont);color:#1a1a1a">You've used</div><div id="n" style="${AB}left:60px;top:150px;font:700 150px/1 Fraunces,serif;color:#1a1a1a">0%</div><div style="${AB}left:60px;top:360px;width:840px;height:22px;border-radius:11px;background:#e3ded0"><div id="f" style="width:0;height:22px;border-radius:11px;background:#d57755"></div></div><div style="${AB}left:60px;top:400px;font:500 18px var(--bfont);color:#6b675e">Resets in a few hours</div>`);
    const n = q('#n'), f = q('#f');
    return t => { const p = EIO(P(t, .3, 1.3)); n.textContent = Math.round(52 * p) + '%'; f.style.width = 52 * p + '%'; };
  } },
  'sample': { mount(host) { host.innerHTML = T('One accent, one <em>point</em>', 'Sample in this combination') + `<div class="big" style="${AB}left:38px;top:150px;font-size:120px;line-height:1">42%</div><div style="${AB}left:42px;top:290px;font-size:15px;color:var(--sub)">of the story sits in one number</div><div style="${AB}left:38px;right:38px;top:350px;height:8px;background:var(--track);border-radius:4px"><div style="width:42%;height:8px;background:var(--accent);border-radius:4px"></div></div>`; } }
};

CREATORS.nate = {
  defaults: { font: 0, colour: 'coral', bg: 'flat', card: 'flat' },
  name: 'Nate Herk', title: 'Motion graphics library', fonts: FONT_DEFS, schemes: SCHEMES,
  catOrder: ['Headline', 'Compare', 'Data', 'Process', 'Terminal', 'Docs', 'Callout', 'Social', 'Mascot'],
  labSamples: ['compare-dim-bright', 'level-index', 'bar-chart-days', 'mode-flow'],
  refBase: '../creator-analysis/creators/nate-herk/ref_frames/',
  comps: COMPS, sample: { id: 'sample', mount: COMPS.sample.mount, dur: 0 }
};
