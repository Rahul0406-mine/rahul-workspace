/* Generic engine. Knows nothing about any creator: everything creator specific lives in CREATOR (components, fonts, colour schemes) and DATA (measured JSON). */
const refSrc = n => (CD && CD.refData && CD.refData[n]) || (CR.refBase + n);
const $ = (s, r = document) => r.querySelector(s);
const $$ = (s, r = document) => [...r.querySelectorAll(s)];
const C = (a, b, x) => Math.max(a, Math.min(b, x));
const P = (t, s, d) => C(0, 1, (t - s) / d);
const E = x => 1 - Math.pow(1 - x, 3);
const EIO = x => x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2;
const POP = x => { const c1 = 1.70158, c3 = c1 + 1; return x <= 0 ? 0 : x >= 1 ? 1 : 1 + c3 * Math.pow(x - 1, 3) + c1 * Math.pow(x - 1, 2); };
const L = (a, b, x) => a + (b - a) * x;
const pad = n => String(n).padStart(2, '0');
const fmt = t => t.toFixed(2) + ' s';
const h = (tag, cls, html, st) => { const e = document.createElement(tag); if (cls) e.className = cls; if (html != null) e.innerHTML = html; if (st) e.setAttribute('style', st); return e; };
function rng(seed) { return () => { seed |= 0; seed = seed + 0x6D2B79F5 | 0; let t = Math.imul(seed ^ seed >>> 15, 1 | seed); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
const T = (title, sub) => `<div class="t1">${title}</div>${sub ? `<div class="t2">${sub}</div>` : ''}`;

const IC_PLAY = '<svg viewBox="0 0 14 14"><path d="M3 1.5v11l9-5.5z"/></svg>';
const IC_PAUSE = '<svg viewBox="0 0 14 14"><path d="M2.5 1.5h3.2v11H2.5zM8.3 1.5h3.2v11H8.3z"/></svg>';

const CREATORS = {};     // each src/<key>.js registers CREATORS.<key>
const CKEYS = [['nick', 'Nick Saraev'], ['diandra', 'Diandra Escobar'], ['harry', 'Harry Long'], ['nate', 'Nate Herk'], ['greg', 'Greg Isenberg']];
const S = { cat: 'All', type: 'all', view: 'library', font: 25, colour: 'paper', bg: 'grain', card: 'lifted', slot: true, emph: 'colour', case: 'none', layout: 'right' };
let CR = null;           // active creator definition
let CD = null;           // active creator data
const inst = [];         // all live stage instances
let modalInst = null, modalIdx = 0, modalList = [];

function styleOf(o) { return { font: o.font, colour: o.colour, bg: o.bg, card: o.card, slot: o.slot, emph: o.emph, case: o.case, layout: o.layout }; }
function applyStyle(screen, st) {
  const f = CR.fonts[st.font], sc = CR.schemes[st.colour];
  screen.dataset.bg = st.bg; screen.dataset.card = st.card; screen.dataset.slot = st.slot ? 'on' : 'off';
  screen.dataset.emph = st.emph; screen.dataset.case = st.case; screen.dataset.layout = st.layout;
  const s = screen.style;
  s.setProperty('--hfont', `'${f.h}',sans-serif`); s.setProperty('--bfont', `'${f.b}',sans-serif`); s.setProperty('--hw', f.w || 700);
  for (const [k, v] of Object.entries(sc.vars)) s.setProperty('--' + k, v);
}

function mkStage(comp, opts = {}) {
  const stage = h('div', 'stage');
  const screen = h('div', 'screen');
  screen.innerHTML = '<div class="bgl"></div><div class="card"><div class="inner"></div></div><div class="slot">FACE CAM</div><div class="full-layer"></div>';
  stage.appendChild(screen);
  const full = comp.full;
  if (full) screen.classList.add('full');
  const host = $(full ? '.full-layer' : '.inner', screen);
  const i = { comp, stage, screen, host, t: 0, dur: comp.dur || 0, playing: false, visible: false, started: false, render: null, own: opts.style || null, scrub: null, tm: null, pp: null };
  const style = i.own || S;
  applyStyle(screen, style);
  const ro = new ResizeObserver(() => { stage.style.setProperty('--k', stage.clientWidth / 960); });
  ro.observe(stage);
  try { i.render = comp.mount(host) || null; } catch (e) { console.error('mount failed', comp.id, e); host.innerHTML = '<div style="padding:20px;color:#c00">mount error: ' + e.message + '</div>'; }
  if (i.render) i.render(0);
  inst.push(i);
  return i;
}

function bindUI(i, ctl) {
  i.scrub = $('.scrub', ctl); i.tm = $('.tm', ctl); i.pp = $('.pp', ctl);
  i.pp.innerHTML = IC_PAUSE;
  i.pp.onclick = e => { e.stopPropagation(); if (i.t >= i.dur) { i.t = 0; } i.playing = !i.playing; i.started = true; paintUI(i); };
  i.scrub.oninput = () => { i.playing = false; i.started = true; i.t = i.scrub.value / 1000 * i.dur; if (i.render) i.render(i.t); paintUI(i); };
  paintUI(i);
}
function paintUI(i) {
  if (!i.scrub) return;
  i.scrub.value = i.dur ? Math.round(i.t / i.dur * 1000) : 0;
  i.tm.textContent = fmt(i.t);
  i.pp.innerHTML = i.playing ? IC_PAUSE : IC_PLAY;
}
function restart(i) { i.t = 0; i.playing = true; i.started = true; if (i.render) i.render(0); paintUI(i); }

let last = performance.now();
function tick(now) {
  const dt = Math.min(.1, (now - last) / 1000); last = now;
  for (const i of inst) {
    if (!i.playing || !i.render || !i.stage.isConnected) continue;
    if (!i.visible && i !== modalInst) continue;
    i.t += dt;
    if (i.t >= i.dur) { i.t = i.dur; i.playing = false; }
    i.render(i.t); paintUI(i);
  }
  requestAnimationFrame(tick);
}
const io = new IntersectionObserver(es => es.forEach(e => {
  const i = e.target._inst; if (!i) return;
  i.visible = e.isIntersecting;
  if (e.isIntersecting && i.render && !i.started) { i.started = true; i.playing = true; }
  if (e.isIntersecting && i.started && i.t >= i.dur && i.dur) { /* entering again: replay */ restart(i); }
}), { threshold: .35 });

function allStyleRefresh() { inst.forEach(i => { if (!i.own) applyStyle(i.screen, S); }); paintHead(); paintLabSummary(); }

/* ---------- library ---------- */
function cats() { const m = new Map(); CR.graphics.forEach(g => m.set(g.cat, (m.get(g.cat) || 0) + 1)); return [...CR.catOrder.filter(c => m.has(c)).map(c => [c, m.get(c)])]; }
function filtered() { return CR.graphics.filter(g => (S.cat === 'All' || g.cat === S.cat) && (S.type === 'all' || g.type === S.type)); }
function paintHead() {
  const sc = CR.schemes[S.colour], f = CR.fonts[S.font];
  $('#ttl').textContent = CR.title;
  const bgn = { flat: 'flat', centre: 'centre glow', floor: 'floor wash', grain: 'grain' }[S.bg], cn = { none: 'no card', flat: 'flat card', lifted: 'lifted card', accent: 'accent line card', lit: 'lit edge card' }[S.card];
  $('#lead').textContent = `${CR.graphics.length} components from this creator's own videos, shown in the ${sc.name} colours, ${bgn} background, ${cn}, ${f.label}. Each motion graphic plays when it scrolls into view. Click a graphic to open it large with a scrubber.`;
}
function drawPills() {
  const p = $('#pills'); p.innerHTML = '';
  const mk = (n, c) => { const b = h('button', 'pill' + (S.cat === n ? ' on' : ''), `${n} <i>${c}</i>`); b.onclick = () => { S.cat = n; drawPills(); drawGrid(); }; p.appendChild(b); };
  mk('All', CR.graphics.length); cats().forEach(([n, c]) => mk(n, c));
  const tb = $('#typebar'); tb.innerHTML = '';
  [['all', 'All'], ['motion', 'Motion ' + CR.graphics.filter(g => g.type === 'motion').length], ['static', 'Static ' + CR.graphics.filter(g => g.type === 'static').length]].forEach(([k, l]) => {
    const b = h('button', 'pill' + (S.type === k ? ' on' : ''), l); b.style.padding = '6px 14px'; b.onclick = () => { S.type = k; drawPills(); drawGrid(); }; tb.appendChild(b);
  });
}
function confTag(c) { return `<span class="conf ${c}">${c}</span>`; }
function drawGrid() {
  const g = $('#grid'); inst.filter(i => !i.own && i.stage.parentElement && i.stage.closest('#grid')).forEach(i => { io.unobserve(i.stage); inst.splice(inst.indexOf(i), 1); });
  g.innerHTML = '';
  filtered().forEach((c, idx) => {
    const card = h('div', 'gcard');
    const i = mkStage(c); card.appendChild(i.stage); i.stage._inst = i; io.observe(i.stage);
    i.stage.onclick = () => openModal(idx);
    const m = h('div', 'meta', `<div class="nm"><b>${c.name}</b><span class="id mono">${c.cat} · ${c.ui_id}</span></div><p>${c.desc}</p>`);
    card.appendChild(m);
    if (c.type === 'motion') {
      const ctl = h('div', 'ctl', `<button class="pp"></button><input type="range" class="scrub" min="0" max="1000" value="0"><span class="tm mono">0.00 s</span>`);
      card.appendChild(ctl); bindUI(i, ctl);
    } else card.appendChild(h('div', 'statictag', `Static graphic · evidence: ${(c.anim_conf || 'seen')} ${c.refs && c.refs.length ? '· ref ' + c.refs[0] : ''}`));
    g.appendChild(card);
  });
}

/* ---------- modal ---------- */
function openModal(idx) {
  modalList = filtered(); modalIdx = idx; showModal();
  $('#modal').classList.add('open');
}
function showModal() {
  const c = modalList[modalIdx];
  if (modalInst) { inst.splice(inst.indexOf(modalInst), 1); }
  const ms = $('#mstage'); ms.innerHTML = '';
  modalInst = mkStage(c); ms.appendChild(modalInst.stage);
  modalInst.started = true; modalInst.playing = !!c.dur; modalInst.visible = true;
  const ctl = $('.mbar');
  const wrap = { querySelector: s => $(s, ctl) };
  modalInst.scrub = $('#mscrub'); modalInst.tm = $('#mtm'); modalInst.pp = $('#mpp');
  modalInst.pp.onclick = () => { if (modalInst.t >= modalInst.dur) modalInst.t = 0; modalInst.playing = !modalInst.playing; paintUI(modalInst); };
  modalInst.scrub.oninput = () => { modalInst.playing = false; modalInst.t = modalInst.scrub.value / 1000 * modalInst.dur; modalInst.render && modalInst.render(modalInst.t); paintUI(modalInst); };
  modalInst.scrub.disabled = !c.dur; paintUI(modalInst);
  $('#mnote').innerHTML = `<b>${c.name}</b> <span class="mono" style="color:#999">${c.ui_id}</span><br>${c.layout}<br><span class="note">Fonts: ${c.fonts}</span>` +
    `<div class="note" style="margin-top:8px">${(c.animation || []).map(a => `${a.at_s.toFixed(1)} s ${a.what} ${confTag(a.conf)}`).join('<br>')}</div>`;
  const cmp = $('#mwrap'); cmp.classList.toggle('cmp', $('#mcmp').classList.contains('cur'));
  paintCompare(c);
}
function paintCompare(c) {
  const ex = $('#mref'); if (ex) ex.remove();
  if (!$('#mcmp').classList.contains('cur')) return;
  const box = h('div', '', (c.refs || []).slice(0, 3).map(r => `<figure style="margin:0 0 8px"><img style="width:100%;display:block;border-radius:8px" src="${refSrc(r)}"><figcaption class="note">${r}</figcaption></figure>`).join(''));
  box.id = 'mref'; $('#mwrap').appendChild(box);
}
function closeModal() { $('#modal').classList.remove('open'); if (modalInst) { inst.splice(inst.indexOf(modalInst), 1); modalInst = null; } $('#mstage').innerHTML = ''; }

/* ---------- views ---------- */
const VIEWS = ['library', 'lab', 'edit', 'sound', 'freq', 'combo', 'src'];
function show(v) {
  S.view = v; VIEWS.forEach(n => $('#v-' + n).classList.toggle('on', n === v));
  $$('#nav1 .btn').forEach(b => b.classList.toggle('cur', b.dataset.v === v));
  if (v === 'lab') drawLab(); if (v === 'edit') drawEdit(); if (v === 'sound') drawSound(); if (v === 'freq') drawFreq(); if (v === 'combo') drawCombo(); if (v === 'src') drawSrc();
  window.scrollTo({ top: 0 });
}
function drawNav() {
  const n1 = $('#nav1'); n1.innerHTML = '';
  [['library', 'Library'], ['lab', 'Style lab'], ['edit', 'Editing'], ['sound', 'Sound'], ['freq', 'Frequency'], ['combo', 'Combinations'], ['src', 'Source copies']].forEach(([v, l]) => {
    const b = h('button', 'btn' + (S.view === v ? ' cur' : ''), l); b.dataset.v = v; b.onclick = () => show(v); n1.appendChild(b);
  });
  const n2 = $('#nav2'); n2.innerHTML = '';
  const slot = h('button', 'btn' + (S.slot ? ' on' : ''), `Face cam slot: ${S.slot ? 'on' : 'off'}`);
  slot.onclick = () => { S.slot = !S.slot; slot.className = 'btn' + (S.slot ? ' on' : ''); slot.textContent = `Face cam slot: ${S.slot ? 'on' : 'off'}`; allStyleRefresh(); if (S.view === 'lab') drawLab(); };
  const rs = h('button', 'btn', 'Restart all'); rs.onclick = () => inst.forEach(i => { if (i.render && i.stage.isConnected && (i.visible || i === modalInst)) restart(i); });
  n2.appendChild(slot); n2.appendChild(rs);
}

/* style lab */
function paintLabSummary() {
  const f = CR.fonts[S.font], sc = CR.schemes[S.colour];
  const bgn = { flat: 'Flat', centre: 'Centre glow', floor: 'Floor wash', grain: 'Grain' }[S.bg], cn = { none: 'No card', flat: 'Flat', lifted: 'Lifted', accent: 'Accent line', lit: 'Lit edge' }[S.card];
  const el = $('#sumline'); if (el) el.textContent = `Fonts ${S.font}: ${f.label} · Colour: ${sc.name} · Background: ${bgn} · Card: ${cn} · Emphasis: ${S.emph} · Case: ${S.case} · Layout: face cam ${S.layout} · Face cam slot: ${S.slot ? 'on' : 'off'}`;
}
function drawLab() {
  const l4 = $('#lab4'); inst.filter(i => i.stage.closest('#lab4')).forEach(i => inst.splice(inst.indexOf(i), 1)); l4.innerHTML = '';
  CR.labSamples.map(id => CR.graphics.find(g => g.id === id)).forEach(c => {
    const card = h('div', 'gcard'); const i = mkStage(c); i.stage._inst = i; io.observe(i.stage); card.appendChild(i.stage);
    const ctl = h('div', 'ctl', `<span class="mono" style="font-size:12px;color:#ccc;min-width:120px">${c.name}</span><button class="btn" style="padding:5px 10px;font-size:12px" data-r>Restart</button><button class="pp"></button><input type="range" class="scrub" min="0" max="1000" value="0"><span class="tm mono">0.00 s</span>`);
    card.appendChild(ctl); bindUI(i, ctl); $('[data-r]', ctl).onclick = () => restart(i); l4.appendChild(card);
  });
  const ct = $('#controls'); ct.innerHTML = '';
  const row = (label, key, opts) => {
    const r = h('div', 'ctrl', `<b>${label}</b>`); const o = h('div', 'opts');
    opts.forEach(([v, l, dot]) => { const b = h('button', 'opt' + (S[key] === v ? ' on' : ''), (dot ? `<span class="dot" style="background:${dot}"></span>` : '') + l); b.onclick = () => { S[key] = v; allStyleRefresh(); if (key === 'slot') drawNav(); drawLab(); }; o.appendChild(b); });
    r.appendChild(o); ct.appendChild(r);
  };
  row('Colour', 'colour', Object.entries(CR.schemes).map(([k, s]) => [k, s.name, s.dot]));
  row('Background', 'bg', [['flat', 'Flat'], ['centre', 'Centre glow'], ['floor', 'Floor wash'], ['grain', 'Grain']]);
  row('Card', 'card', [['none', 'No card'], ['flat', 'Flat'], ['lifted', 'Lifted'], ['accent', 'Accent line'], ['lit', 'Lit edge']]);
  row('Face cam slot', 'slot', [[false, 'Off'], [true, 'On']]);
  row('Emphasis', 'emph', [['colour', 'Accent colour'], ['underline', 'Underline'], ['highlight', 'Highlight'], ['italic', 'Italic accent'], ['bold', 'Heavy accent']]);
  row('Case', 'case', [['none', 'As written'], ['upper', 'Capitals']]);
  row('Layout', 'layout', [['right', 'Face cam right'], ['left', 'Face cam left']]);
  $('#fontnote').textContent = `${CR.fonts.length - 1} pairings plus the source font as number 0. Each tile shows the display font on the title and the text font on the label.`;
  const fg = $('#fonts'); fg.innerHTML = '';
  CR.fonts.forEach((f, k) => {
    const t = h('div', 'ft' + (S.font === k ? ' on' : ''), `<div><div class="ti" style="font-family:'${f.h}';font-weight:${f.w || 700}">Opus Five in Claude Code</div><div class="la" style="font-family:'${f.b}'">Effort setting · 43M comments</div></div><div class="nm"><span>${k}. ${f.label}</span><span>${f.cat}</span></div>`);
    t.onclick = () => { S.font = k; allStyleRefresh(); $$('.ft', fg).forEach((x, n) => x.classList.toggle('on', n === k)); };
    fg.appendChild(t);
  });
  paintLabSummary();
}
function pickJSON() { const f = CR.fonts[S.font], sc = CR.schemes[S.colour]; return JSON.stringify({ creator: CR.name, fontPairing: S.font, fonts: { display: f.h, text: f.b, weight: f.w || 700 }, colour: sc.name, accent: sc.vars.accent, background: S.bg, card: S.card, emphasis: S.emph, case: S.case, layout: S.layout, faceCamSlot: S.slot }, null, 2); }

/* generic panels */
const panel = (t, hint, body) => `<div class="panel"><h2>${t}</h2>${hint ? `<p class="hint">${hint}</p>` : ''}${body || ''}</div>`;
function drawSrc() {
  const v = $('#v-src');
  v.innerHTML = panel('Source copies', 'Frames taken straight from the video. Every component on the library page points back to one of these. Frame names carry the second they were taken at.', `<div class="refs">${CD.refs.map(r => `<figure><img loading="lazy" src="${refSrc(r)}"><figcaption class="mono">${r}</figcaption></figure>`).join('')}</div>`);
}

/* boot */
function boot() {
  const key = (location.hash || '#nick').slice(1); const ck = CREATORS[key] ? key : 'nick';
  CR = CREATORS[ck]; CD = DATA[ck]; Object.assign(S, CR.defaults || {});
  const fam = [...new Set(CR.fonts.flatMap(f => [f.h, f.b]))].map(f => 'family=' + f.replace(/ /g, '+') + ':wght@400;500;600;700;800').join('&');
  document.head.appendChild(Object.assign(document.createElement('link'), { rel: 'stylesheet', href: 'https://fonts.googleapis.com/css2?' + fam + '&display=swap' }));
  CR.graphics = CD.graphics.graphics.map(g => ({ ...g, ...CR.comps[g.id], full: g.type === 'static' }));
  const tabs = $('#ctabs');
  CKEYS.forEach(([k, n]) => {
    const on = k === ck, ready = !!CREATORS[k];
    const b = h('button', 'ctab' + (on ? ' active' : ''), n + (ready ? '' : '<small>queued</small>')); if (!ready) { b.disabled = true; } else if (!on) b.onclick = () => { location.hash = k; location.reload(); }; tabs.appendChild(b);
  });
  drawNav(); paintHead(); drawPills(); drawGrid();
  $('#mclose').onclick = closeModal; $('#modal').onclick = e => { if (e.target.id === 'modal') closeModal(); };
  $('#mprev').onclick = () => { modalIdx = (modalIdx + modalList.length - 1) % modalList.length; showModal(); };
  $('#mnext').onclick = () => { modalIdx = (modalIdx + 1) % modalList.length; showModal(); };
  $('#mcmp').onclick = () => { $('#mcmp').classList.toggle('cur'); showModal(); };
  document.addEventListener('keydown', e => { if (e.key === 'Escape') closeModal(); if ($('#modal').classList.contains('open')) { if (e.key === 'ArrowLeft') $('#mprev').click(); if (e.key === 'ArrowRight') $('#mnext').click(); } });
  $('#copy').onclick = () => { const t = pickJSON(); (navigator.clipboard ? navigator.clipboard.writeText(t) : Promise.reject()).catch(() => { const a = document.createElement('textarea'); a.value = t; document.body.appendChild(a); a.select(); document.execCommand('copy'); a.remove(); }); $('#copy').textContent = 'Copied'; setTimeout(() => $('#copy').textContent = 'Copy my pick', 1400); window.__lastPick = t; };
  $('#labrestart').onclick = () => inst.forEach(i => { if (i.stage.closest('#lab4')) restart(i); });
  $('#labsrc').onclick = () => show('src');
  CR.drawViews && CR.drawViews();
  requestAnimationFrame(tick);
}
