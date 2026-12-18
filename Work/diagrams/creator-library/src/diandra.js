/* Diandra Escobar: components, fonts and colour schemes. Nothing here is shared with any other creator. */
const FONT_DEFS = [
  ['Inter', 'Inter', 'Sans', 800, 'Inter 800 + Inter'], ['Inter Tight', 'Inter', 'Sans', 800, 'Inter Tight + Inter'], ['Archivo', 'Archivo', 'Sans', 800, 'Archivo + Archivo'], ['Hanken Grotesk', 'Hanken Grotesk', 'Sans', 800, 'Hanken Grotesk + Hanken Grotesk'],
  ['Manrope', 'Manrope', 'Sans', 800, 'Manrope + Manrope'], ['Plus Jakarta Sans', 'Plus Jakarta Sans', 'Sans', 800, 'Plus Jakarta Sans + Plus Jakarta Sans'], ['Red Hat Display', 'Red Hat Text', 'Sans', 800, 'Red Hat Display + Red Hat Text'], ['Montserrat', 'Inter', 'Sans', 800, 'Montserrat + Inter']
].map(([h, b, cat, w, label]) => ({ h, b, cat, w, label }));

const lightVars = (accent, tint) => ({ bg: '#f1ece0', card: '#ffffff', ink: '#101010', sub: '#6b6a64', accent, tint, track: '#ddd6c6', tile: '#f7f4ec', glow: '#faf7f0' });
const darkVars = accent => ({ bg: '#071a1c', card: '#0e2a2c', ink: '#ffffff', sub: '#8fb4b4', accent, tint: `color-mix(in srgb, ${accent} 20%, #0e2a2c)`, track: '#1d4244', tile: '#123234', glow: `color-mix(in srgb, ${accent} 38%, #071a1c)` });
const SCHEMES = {
  teal: { name: 'Teal', dot: '#4ecfcd', vars: darkVars('#4ecfcd') },
  cream: { name: 'Cream', dot: '#1f9f9c', vars: lightVars('#1f9f9c', '#d9efee') }
};

const Q = (host, html) => { host.innerHTML = html; return s => host.querySelector(s); };
const GRID = 'background-image:linear-gradient(rgba(78,207,205,.10) 1px,transparent 1px),linear-gradient(90deg,rgba(78,207,205,.10) 1px,transparent 1px);background-size:40px 40px';

const COMPS = {
  'teal-grid-facecam': { mount(host) {
    const q = Q(host, `<div style="position:absolute;inset:0;${GRID}"></div><div id="cam" style="position:absolute;left:38px;top:34px;width:230px;height:230px;border-radius:28px;background:var(--tile);border:2px solid var(--accent);box-shadow:0 0 28px var(--glow)"></div><div id="pill" class="big" style="position:absolute;left:300px;top:200px;padding:12px 26px;border-radius:30px;background:var(--tint);border:2px solid var(--accent);font-size:26px;color:var(--ink)">&#10022; Your <span class="acc">authority</span></div>`);
    const cam = q('#cam'), pill = q('#pill');
    return t => { const a = E(P(t, 0, 0.6)), b = E(P(t, 1, 0.7)); cam.style.opacity = a; cam.style.transform = `scale(${0.9 + 0.1 * a})`; pill.style.opacity = b; pill.style.transform = `translateY(${(1 - b) * 60}px)`; };
  } },
  'numbered-reveal': { mount(host) {
    const q = Q(host, `<div style="position:absolute;inset:0;${GRID}"></div><div id="post" style="position:absolute;left:38px;top:60px;width:300px;height:340px;border-radius:14px;background:var(--card);padding:20px"><div style="height:12px;width:60%;background:var(--track);border-radius:6px"></div><div style="height:10px;margin-top:18px;background:var(--track);border-radius:5px"></div><div style="height:10px;margin-top:12px;width:85%;background:var(--track);border-radius:5px"></div><div style="height:130px;margin-top:22px;background:var(--tile);border-radius:10px"></div></div><div id="num" class="big acc" style="position:absolute;left:400px;top:90px;font-size:200px;line-height:1">4</div><div id="lab" class="big" style="position:absolute;left:410px;top:310px;font-size:44px">Namejacking</div>`);
    const post = q('#post'), num = q('#num'), lab = q('#lab');
    return t => { const a = E(P(t, 0.2, 0.6)), b = POP(P(t, 0.8, 0.5)), c = E(P(t, 1.3, 0.5)); post.style.opacity = a; post.style.transform = `translateX(${(1 - a) * -80}px)`; num.style.opacity = Math.min(1, b); num.style.transform = `scale(${b})`; lab.style.opacity = c; lab.style.transform = `translateX(${(1 - c) * 30}px)`; };
  } },
  'cyan-caps-lowerthird': { mount(host) {
    const q = Q(host, `<div style="position:absolute;inset:0;background:linear-gradient(180deg,var(--tile),var(--bg))"></div><div id="l1" style="position:absolute;left:48px;top:340px;font-size:26px;color:var(--ink);font-family:var(--bfont)">Thought leader, not</div><div id="l2" class="big acc" style="position:absolute;left:46px;top:376px;font-size:58px;letter-spacing:1px;text-transform:uppercase">The authority paradox</div>`);
    const l1 = q('#l1'), l2 = q('#l2');
    return t => { const a = E(P(t, 0, 0.5)), b = E(P(t, 0.5, 0.6)); l1.style.opacity = a; l2.style.opacity = b; l2.style.transform = `translateY(${(1 - b) * 24}px)`; };
  } },
  'glass-card-stack': { mount(host) {
    const cards = [0, 1, 2, 3, 4, 5].map(i => `<div class="gc" style="position:absolute;left:${430 + i * 22}px;top:${70 + i * 52}px;width:300px;height:110px;border-radius:16px;background:rgba(78,207,205,.14);border:1px solid rgba(78,207,205,.5);box-shadow:0 0 22px var(--glow);backdrop-filter:blur(6px)"></div>`).join('');
    const q = Q(host, `<div style="position:absolute;inset:0;${GRID}"></div><div class="big" style="position:absolute;left:44px;top:170px;font-size:92px;line-height:1"><span class="acc">6</span> FORMATS</div><div style="position:absolute;left:48px;top:290px;font-size:22px;color:var(--sub)">that are broad by nature</div>${cards}`);
    const gcs = [...host.querySelectorAll('.gc')];
    return t => gcs.forEach((g, i) => { const a = E(P(t, 0.6 + i * 0.25, 0.5)); g.style.opacity = a; g.style.transform = `translateY(${(1 - a) * -60}px)`; });
  } },
  'viral-white-title': { mount(host) {
    const q = Q(host, `<div style="position:absolute;inset:0;background:#ffffff"></div><div id="t" style="position:absolute;left:0;right:0;top:170px;text-align:center;font-family:var(--hfont);font-weight:900;font-size:190px;color:#111;letter-spacing:-4px">VIRAL</div>`);
    return () => {};
  } },
  'post-card-row': { mount(host) {
    const views = [['28,731', -38], ['225,326', -34], ['228,049', -30], ['145,375', -24], ['29,995', -18], ['104,471', -12], ['41,664', -6], ['35,873', 0]];
    const cards = views.map(([n, r], i) => `<div style="position:absolute;left:${20 + i * 112}px;top:${120 + i * 6}px;width:104px;height:300px;transform:perspective(700px) rotateY(${r}deg);transform-origin:left center"><div class="big" style="font-size:19px;line-height:1">${n}</div><div style="font-size:11px;color:var(--sub)">impressions</div><div style="margin-top:8px;height:236px;border-radius:10px;background:rgba(255,255,255,.88);padding:8px"><div style="height:7px;width:70%;background:#c9d4d4;border-radius:4px"></div><div style="height:6px;margin-top:8px;background:#dde5e5;border-radius:3px"></div><div style="height:130px;margin-top:10px;background:#9bbdbd;border-radius:6px"></div></div></div>`).join('');
    Q(host, `<div style="position:absolute;inset:0;background:var(--bg)"></div><div style="position:absolute;inset:0;${GRID}"></div>${cards}`);
    return () => {};
  } },
  'profile-numbered-circle': { mount(host) {
    Q(host, `<div style="position:absolute;inset:0;background:radial-gradient(ellipse at center,#f4f4f4 40%,#cfcfcf 100%)"></div><div style="position:absolute;left:150px;top:150px;width:660px;height:190px;border-radius:22px;border:4px solid #e0457f;background:#fff;box-shadow:0 0 28px rgba(224,69,127,.35)"><div style="position:absolute;left:24px;top:18px;font:700 22px var(--bfont);color:#222">About</div><div style="position:absolute;left:24px;top:56px;font:16px var(--bfont);color:#444">Content changed my business' trajectory and my life.</div><div style="position:absolute;left:24px;top:124px;font:600 15px var(--bfont);color:#333">Top skills</div><div style="position:absolute;left:24px;top:148px;font:14px var(--bfont);color:#555">Marketing Strategy &bull; Content Marketing &bull; Demand Generation</div></div><div style="position:absolute;left:118px;top:112px;width:70px;height:70px;border-radius:50%;background:var(--accent);color:#06302f;font:800 40px/70px var(--hfont);text-align:center;box-shadow:0 0 22px var(--accent)">5</div>`);
    return () => {};
  } },
  'message-annotation-boxes': { mount(host) {
    const bx = (top, h, c, txt) => `<div style="position:absolute;left:180px;top:${top}px;width:400px;height:${h}px;border:2px solid ${c};font:15px var(--bfont);color:#222;padding:3px 6px">${txt}</div>`;
    Q(host, `<div style="position:absolute;inset:0;background:radial-gradient(ellipse at center,#f0f0ec 45%,#c9c9c2 100%)"></div><div style="position:absolute;left:150px;top:70px;font:700 17px var(--bfont);color:#111">Diandra Escobar</div><div style="position:absolute;left:180px;top:120px;font:15px var(--bfont);color:#222">Hi Daniel,</div>${bx(160, 44, '#c0392b', 'I never said thanks for connecting. Appreciate it!')}${bx(216, 44, '#c9a21a', 'Saw your post about opening the Austin office. Congrats!')}${bx(272, 60, '#2f5fc4', "One thing I noticed: you're hiring five reps, and the careers page still shows last year's roles.")}<div class="big" style="position:absolute;left:650px;top:166px;font-size:26px;color:#a52a2a">Thank you</div><div class="big" style="position:absolute;left:650px;top:218px;font-size:26px;color:#a08a12">Personal connection</div><div class="big" style="position:absolute;left:650px;top:270px;font-size:26px;color:#1f4fb0">Relevant observation</div>`);
    return () => {};
  } },
  'chat-bubbles': { mount(host) {
    const q = Q(host, `<div style="position:absolute;inset:0;background:radial-gradient(ellipse at 30% 40%,var(--tile),var(--bg))"></div><div id="b1" style="position:absolute;left:40px;top:80px;width:340px;padding:16px 18px;border-radius:16px;background:#0a0a0a;border:1px solid #333"><div style="display:flex;align-items:center;gap:10px"><div style="width:30px;height:30px;border-radius:50%;background:var(--accent)"></div><span style="font:600 14px var(--bfont);color:#ddd">Diandra Escobar</span></div><div style="margin-top:12px;font:700 24px/1.2 var(--bfont);color:#fff">Thanks for stopping by my profile, Tom.</div></div><div id="b2" style="position:absolute;left:300px;top:250px;width:460px;padding:18px 20px;border-radius:16px;background:#fff"><div style="font:15px var(--bfont);color:#222">The buyer's tells usually look less exciting:</div><div style="position:relative;margin-top:14px;height:16px"><div id="hl" style="position:absolute;left:0;top:0;height:16px;width:0;background:var(--accent);border-radius:3px"></div></div><div style="height:9px;margin-top:10px;width:90%;background:#dcdcdc;border-radius:4px"></div><div style="height:9px;margin-top:8px;width:80%;background:#dcdcdc;border-radius:4px"></div></div>`);
    const b1 = q('#b1'), b2 = q('#b2'), hl = q('#hl');
    return t => { const a = POP(P(t, 0.2, 0.5)), b = E(P(t, 1.2, 0.6)), c = E(P(t, 2, 1)); b1.style.opacity = Math.min(1, a); b1.style.transform = `scale(${a})`; b2.style.opacity = b; b2.style.transform = `translateY(${(1 - b) * 40}px)`; hl.style.width = c * 100 + '%'; };
  } },
  'intent-ladder': { mount(host) {
    const names = ['ACCEPTED REQUESTS', 'POST ENGAGEMENT', 'PROFILE VIEWS', 'CONNECTION REQUESTS'];
    const rows = names.map((n, i) => `<div class="rg" style="position:absolute;left:340px;top:${120 + i * 78}px;width:150px;height:56px"><div style="position:absolute;left:0;right:0;top:34px;height:14px;border-radius:5px;background:var(--accent);box-shadow:0 0 18px var(--glow)"></div><div style="position:absolute;left:24px;right:24px;top:6px;height:26px;background:#050c0d;border:1px solid var(--track);color:#fff;font:700 10px/26px var(--hfont);text-align:center">${n}</div></div><div class="rg big" style="position:absolute;left:530px;top:${126 + i * 78}px;font-size:34px">${4 - i} <span class="acc" style="font-size:24px">${'&#9733;'.repeat(4 - i)}</span></div>`).join('');
    const q = Q(host, `<div style="position:absolute;inset:0;${GRID}"></div><div class="big acc" style="position:absolute;left:0;right:0;top:24px;text-align:center;font-size:48px;text-transform:uppercase">The intent ladder</div><div style="position:absolute;left:350px;top:112px;width:12px;height:340px;background:var(--accent);opacity:.8"></div><div style="position:absolute;left:468px;top:112px;width:12px;height:340px;background:var(--accent);opacity:.8"></div>${rows}`);
    const rg = [...host.querySelectorAll('.rg')];
    return t => rg.forEach((g, i) => { const k = 3 - Math.floor(i / 2), a = E(P(t, 0.4 + k * 0.5, 0.5)); g.style.opacity = a; });
  } },
  'chess-minimum': { mount(host) {
    const pcs = ['&#9820;', '&#9818;', '&#9821;', '&#9822;', '&#9820;', '&#9823;'].map((g, i) => `<div class="pc" style="position:absolute;left:${130 + i * 100}px;top:190px;font-size:150px;line-height:1;color:#1b2424;text-shadow:0 0 18px var(--accent),0 3px 0 #000">${g}</div>`).join('');
    const q = Q(host, `<div style="position:absolute;inset:0;${GRID}"></div><div id="tt" class="big" style="position:absolute;left:0;right:0;top:50px;text-align:center;font-size:54px;text-shadow:0 0 18px var(--accent)">The daily minimum</div>${pcs}<div style="position:absolute;left:110px;top:350px;width:600px;height:20px;border-radius:6px;background:rgba(255,255,255,.12)"></div>`);
    const pc = [...host.querySelectorAll('.pc')], tt = q('#tt');
    return t => { tt.style.opacity = E(P(t, 0, 0.5)); pc.forEach((p, i) => { const a = E(P(t, 0.5 + i * 0.2, 0.5)); p.style.opacity = a; p.style.transform = `translateY(${(1 - a) * 50}px)`; }); };
  } },
  'you-arrows': { mount(host) {
    const lab = ['News', 'Brand', 'Person'];
    const bs = lab.map((n, i) => `<div class="lb big" style="position:absolute;left:60px;top:${90 + i * 100}px;width:220px;height:62px;line-height:62px;padding-left:22px;font-size:36px;background:linear-gradient(90deg,var(--tint),var(--tile));border:1px solid var(--accent);box-shadow:0 0 18px var(--glow)">${n}</div>`).join('');
    const q = Q(host, `<div style="position:absolute;inset:0;${GRID}"></div>${bs}<svg id="ar" style="position:absolute;left:290px;top:100px" width="260" height="300" viewBox="0 0 260 300" fill="none" stroke="var(--ink)" stroke-width="2"><path d="M0 20 C80 40 140 20 230 110" stroke-dasharray="320" stroke-dashoffset="320"></path><path d="M0 120 C80 140 140 130 230 140" stroke-dasharray="320" stroke-dashoffset="320"></path><path d="M0 220 C80 230 140 200 230 170" stroke-dasharray="320" stroke-dashoffset="320"></path></svg><svg id="fg" style="position:absolute;left:560px;top:90px" width="170" height="290" viewBox="0 0 170 290" fill="none" stroke="var(--ink)" stroke-width="4" stroke-linecap="round"><circle cx="85" cy="38" r="30"></circle><path d="M85 68 V170 M85 90 L40 150 M85 90 L130 150 M85 170 L45 250 M85 170 L125 250"></path></svg><div class="big" id="yu" style="position:absolute;left:600px;top:390px;font-size:34px">You</div>`);
    const lb = [...host.querySelectorAll('.lb')], paths = [...host.querySelectorAll('#ar path')], fg = q('#fg'), yu = q('#yu');
    return t => { lb.forEach((l, i) => { const a = E(P(t, i * 0.3, 0.5)); l.style.opacity = a; l.style.transform = `translateX(${(1 - a) * -40}px)`; }); paths.forEach((p, i) => p.style.strokeDashoffset = 320 * (1 - E(P(t, 1 + i * 0.3, 0.9)))); const f = E(P(t, 0.8, 0.7)); fg.style.opacity = f; yu.style.opacity = f; };
  } },
  'round-keys-keyboard': { mount(host) {
    const rows = [[22, 80], [21, 92], [19, 120], [17, 150], [13, 200]];
    const keys = rows.map(([n, x], r) => Array.from({ length: n }, (_, i) => `<div style="position:absolute;left:${x + i * 36}px;top:${40 + r * 40}px;width:30px;height:30px;border-radius:50%;background:radial-gradient(circle at 40% 35%,#8edbd7,#2b8d8a);box-shadow:0 0 8px rgba(78,207,205,.4)"></div>`).join('')).join('');
    Q(host, `<div style="position:absolute;inset:0;background:var(--bg)"></div><div style="position:absolute;inset:0;${GRID}"></div>${keys}<div class="big" style="position:absolute;left:0;right:0;top:420px;text-align:center;font-size:36px">and your <span class="acc" style="text-transform:uppercase">connections' connections.</span></div>`);
    return () => {};
  } },
  'blackboard-funnel': { mount(host) {
    Q(host, `<div style="position:absolute;inset:0;background:var(--bg)"></div><div style="position:absolute;inset:0;${GRID}"></div><div style="position:absolute;left:150px;top:36px;width:660px;height:470px;border-radius:18px;background:#fafafa;box-shadow:0 0 30px rgba(0,0,0,.5)"><div style="position:absolute;left:46px;top:14px;font:600 15px var(--bfont);color:#222">Diandra Escobar</div><div style="position:absolute;left:12px;top:44px;right:12px;bottom:12px;border-radius:8px;background:#2a2d2d;overflow:hidden"><div style="position:absolute;left:20px;top:200px;width:200px;height:200px;border-radius:50%;background:radial-gradient(circle at 50% 30%,#8b6b5a,#2d3d4d)"></div><svg style="position:absolute;left:300px;top:20px" width="320" height="380" viewBox="0 0 320 380" fill="none" stroke="#f4f4f4" stroke-width="3"><path d="M10 40 H300 L170 360 Z"></path><path d="M30 90 H290 M60 150 H260"></path></svg><div style="position:absolute;left:350px;top:34px;font:700 34px var(--hfont);color:#f4f4f4;letter-spacing:2px">GROWTH</div><div style="position:absolute;left:360px;top:96px;font:700 30px var(--hfont);color:#f4f4f4">AUTHORITY</div><div style="position:absolute;left:420px;top:156px;font:700 30px var(--hfont);color:#f4f4f4">SA</div></div></div>`);
    return () => {};
  } },
  'light-grey-posts': { mount(host) {
    const post = (l, t, w, h, inner) => `<div style="position:absolute;left:${l}px;top:${t}px;width:${w}px;height:${h}px;border-radius:12px;background:#fff;box-shadow:0 6px 22px rgba(0,0,0,.25);overflow:hidden;padding:10px"><div style="display:flex;gap:8px;align-items:center"><div style="width:22px;height:22px;border-radius:50%;background:#c9d4d4"></div><div style="height:7px;width:90px;background:#d9d9d9;border-radius:4px"></div></div>${inner}</div>`;
    Q(host, `<div style="position:absolute;inset:0;background:radial-gradient(ellipse at center,#e6e6e6,#c4c4c4)"></div>${post(110, 70, 230, 390, `<div style="margin-top:10px;height:260px;border-radius:8px;background:#1b1646;color:#fff;padding:14px"><div class="big" style="font-size:36px;line-height:1.05">Apple Raises Prices</div></div>`)}${post(370, 70, 230, 390, `<div style="margin-top:10px;height:250px;border-radius:8px;background:linear-gradient(135deg,#3a47c9,#2a8ea3)"></div><div style="height:8px;margin-top:12px;background:#e0e0e0;border-radius:4px"></div>`)}${post(630, 70, 220, 185, `<div style="margin-top:10px;height:100px;border-radius:8px;background:#1a1a1a"></div>`)}${post(630, 275, 220, 185, `<div style="margin-top:10px;height:100px;border-radius:8px;background:#e8eef6;color:#c0392b;font:900 20px/100px var(--hfont);text-align:center">SHUTTING DOWN</div>`)}`);
    return () => {};
  } },
  'level-stairs': { mount(host) {
    const names = ['CONNECTION REQUEST', 'PROFILE VIEW', 'POST ENGAGEMENT'];
    const q = Q(host, `<div style="position:absolute;inset:0;${GRID}"></div><div id="lv" class="big" style="position:absolute;left:44px;top:90px;font-size:30px;letter-spacing:1px">LEVEL 2</div><div id="bb" style="position:absolute;left:40px;top:150px;width:300px;padding:14px 16px;border-radius:14px;background:#0a0a0a;border:1px solid #333;font:700 22px/1.2 var(--bfont);color:#fff">Thanks for stopping by my profile, Tom.</div>${names.map((n, i) => `<div class="st" style="position:absolute;left:420px;width:360px;top:${50 + i * 150}px;text-align:center"><div class="big" style="font-size:${i == 1 ? 54 : 36}px;line-height:1;color:${i == 1 ? 'var(--accent)' : 'var(--ink)'}">${n}</div><div style="margin:10px auto 0;width:${i == 1 ? 300 : 260}px;height:16px;border-radius:50%;background:var(--accent);box-shadow:0 0 26px var(--glow);opacity:${i == 1 ? 1 : .6}"></div></div>`).join('')}`);
    const st = [...host.querySelectorAll('.st')], bb = q('#bb'), lv = q('#lv');
    return t => { lv.style.opacity = E(P(t, 0, 0.4)); const a = E(P(t, 0.6, 0.6)); bb.style.opacity = a; bb.style.transform = `translateY(${(1 - a) * 30}px)`; st.forEach((s, i) => { const b = E(P(t, 0.2 + i * 0.4, 0.6)); s.style.opacity = b; s.style.transform = `translateY(${(1 - b) * 40}px)`; }); };
  } },
  'plus-bullets': { mount(host) {
    const items = ['Skills', 'Job history', 'Certifications'];
    const q = Q(host, `<div style="position:absolute;inset:0;background:linear-gradient(90deg,var(--bg),var(--tile))"></div>${items.map((n, i) => `<div class="pb" style="position:absolute;left:430px;top:${130 + i * 80}px;display:flex;align-items:center;gap:18px"><div style="width:34px;height:34px;border-radius:50%;border:2px solid var(--accent);color:var(--accent);text-align:center;font-size:20px;line-height:32px;box-shadow:0 0 16px var(--glow)">&#10022;</div><div class="big" style="font-size:34px;text-shadow:0 0 14px var(--glow)">${n}</div></div>`).join('')}`);
    const pb = [...host.querySelectorAll('.pb')];
    return t => pb.forEach((p, i) => { const a = E(P(t, 0.3 + i * 0.6, 0.5)); p.style.opacity = a; p.style.transform = `translateX(${(1 - a) * 40}px)`; });
  } },
  'stat-chart-card': { mount(host) {
    /* measured Bkx6G s15-21: card slides in from left, settled s16; "Reach up 226%" s16, "Engagement up 327%" s17 */
    const q = Q(host, `<div style="position:absolute;inset:0;background:linear-gradient(180deg,var(--tile),var(--bg))"></div><div id="card" style="position:absolute;left:38px;top:70px;width:330px;height:190px;border-radius:16px;background:#1d2a2b;border:1px solid var(--track);padding:14px"><div style="font-size:13px;color:var(--sub);font-family:var(--bfont)">Content performance</div><div class="big" style="font-size:26px;margin-top:2px">89,894 <span style="font-size:12px;color:var(--sub)">impressions</span></div><svg viewBox="0 0 300 90" style="width:100%;height:90px;margin-top:6px"><polyline id="ln" points="0,70 40,66 80,68 120,58 160,62 200,48 240,40 300,14" fill="none" stroke="#e8e8e8" stroke-width="2.5" stroke-dasharray="340" stroke-dashoffset="340"/><path id="ar" d="M170 80 C220 70 260 50 292 12 M292 12 l-14 3 M292 12 l-2 14" fill="none" stroke="#ff4d4d" stroke-width="3.5" stroke-linecap="round"/></svg></div><div id="b1" class="big" style="position:absolute;left:44px;top:290px;font-size:34px;display:flex;gap:12px;align-items:center"><span style="width:10px;height:10px;border-radius:50%;background:#fff"></span><span>Reach up <span class="acc">226%</span></span></div><div id="b2" class="big" style="position:absolute;left:44px;top:344px;font-size:34px;display:flex;gap:12px;align-items:center"><span style="width:10px;height:10px;border-radius:50%;background:#fff"></span><span>Engagement up <span class="acc">327%</span></span></div>`);
    const card = q('#card'), b1 = q('#b1'), b2 = q('#b2'), ln = q('#ln'), ar = q('#ar');
    return t => { const a = E(P(t, 0, 0.8)), b = E(P(t, 0.9, 0.5)), c = E(P(t, 1.9, 0.5)), d = E(P(t, 0.6, 1.2)), e = E(P(t, 1.8, 0.4));
      card.style.opacity = a; card.style.transform = `translateX(${(1 - a) * -380}px)`; ln.style.strokeDashoffset = 340 * (1 - d); ar.style.opacity = e;
      b1.style.opacity = b; b1.style.transform = `translateX(${(1 - b) * -30}px)`; b2.style.opacity = c; b2.style.transform = `translateX(${(1 - c) * -30}px)`; };
  } },
  'five-node-diagram': { mount(host) {
    /* measured Bkx6G s178-183: hard cut to teal scanline field, card top-centre, five pills hang by curves, composition drifts up, pills spread then bunch (inferred easing) */
    const names = ['Name', 'Headline', 'Company', 'Industry', 'Title'];
    const q = Q(host, `<div style="position:absolute;inset:0;background:radial-gradient(ellipse at 50% 35%,var(--glow),var(--bg) 75%)"></div><div style="position:absolute;inset:0;background:repeating-linear-gradient(0deg,rgba(255,255,255,.04) 0 1px,transparent 1px 4px)"></div><div id="wrap" style="position:absolute;inset:0"><svg id="sv" viewBox="0 0 640 440" style="position:absolute;inset:0;width:100%;height:100%"></svg><div id="pc" style="position:absolute;left:230px;top:20px;width:180px;height:120px;border-radius:12px;background:color-mix(in srgb,var(--accent) 45%,transparent);border:2px solid var(--accent);box-shadow:0 0 24px var(--glow);padding:10px"><div style="display:flex;gap:8px;align-items:center"><div style="width:26px;height:26px;border-radius:50%;background:var(--accent)"></div><div style="flex:1;height:8px;border-radius:4px;background:var(--ink);opacity:.6"></div></div><div style="height:7px;margin-top:10px;border-radius:4px;background:var(--ink);opacity:.4"></div><div style="height:7px;margin-top:6px;width:70%;border-radius:4px;background:var(--ink);opacity:.4"></div><div style="height:30px;margin-top:8px;border-radius:6px;background:var(--ink);opacity:.18"></div></div>${names.map((n, i) => `<div class="pl big" style="position:absolute;top:240px;padding:6px 16px;border-radius:20px;font-size:17px;background:color-mix(in srgb,var(--accent) 45%,transparent);border:2px solid var(--accent);box-shadow:0 0 14px var(--glow)">${n}</div>`).join('')}<div id="t1" class="big acc" style="position:absolute;left:0;right:0;top:330px;text-align:center;font-size:36px;letter-spacing:2px;white-space:nowrap">THE FIVE FIELDS</div><div id="t2" class="big" style="position:absolute;left:0;right:0;top:376px;text-align:center;font-size:22px">that travel with your posts</div></div>`);
    const wrap = q('#wrap'), sv = q('#sv'), pl = [...host.querySelectorAll('.pl')], t1 = q('#t1'), t2 = q('#t2'), pc = q('#pc');
    const spread = [60, 170, 280, 390, 500], bunch = [110, 200, 290, 380, 470];
    return t => { const a = E(P(t, 0, 0.5)), drift = E(P(t, 0.5, 4)), sp = E(P(t, 3, 0.8)), n = Math.floor(P(t, 0.3, 1.0) * 15);
      wrap.style.opacity = a; wrap.style.transform = `translateY(${-14 * drift}px) scale(${1 + 0.03 * drift})`; pc.style.opacity = E(P(t, 0.1, 0.5));
      let d = ''; pl.forEach((p, i) => { const b = E(P(t, 0.5 + i * 0.25, 0.5)), x = spread[i] * (1 - sp) + bunch[i] * sp - 50; p.style.left = x + 'px'; p.style.opacity = b; p.style.transform = `translateY(${(1 - b) * -30}px)`; d += `<path d="M320 140 C320 190 ${x + 50} 190 ${x + 50} 240" fill="none" stroke="#4ecfcd" stroke-opacity="${.7 * b}" stroke-width="2"/>`; });
      sv.innerHTML = d; const s1 = 'THE FIVE FIELDS'; t1.textContent = s1.slice(0, Math.max(0, Math.min(s1.length, n))); t2.style.opacity = E(P(t, 1.4, 0.5)); };
  } },
  'compass-crowd': { mount(host) {
    /* measured Gs7ij s235-242: 20 avatars in 4x5 grid, flow to two streams, compass grows centre, four hand-drawn criteria circles */
    const labs = ['1. Job title', '2. Industry', '3. Company size', '4. Region'], cx = [[40, 20], [330, 20], [40, 280], [330, 280]];
    const av = Array.from({ length: 20 }, (_, i) => `<div class="av" style="position:absolute;width:30px;height:30px;border-radius:50%;background:#7fa7a4;opacity:.9"></div>`).join('');
    const q = Q(host, `<div style="position:absolute;inset:0;background:radial-gradient(ellipse at center,#e3ebe6,#aebdb8 80%,#53625e)"></div>${av}<div id="cp" style="position:absolute;left:280px;top:150px;width:100px;height:100px;border-radius:50%;background:#2f7fe0;display:flex;align-items:center;justify-content:center"><div style="width:60px;height:60px;border-radius:50%;border:4px solid #fff;display:flex;align-items:center;justify-content:center"><div style="width:0;height:0;border-left:8px solid transparent;border-right:8px solid transparent;border-bottom:26px solid #fff;transform:rotate(40deg)"></div></div></div><div id="cl" class="big" style="position:absolute;left:0;width:660px;text-align:center;top:112px;font-size:20px;color:#000">Sales Navigator</div>${labs.map((l, i) => `<div class="cc" style="position:absolute;left:${cx[i][0]}px;top:${cx[i][1] + 40}px;width:260px;height:110px;border:4px solid #1f4a38;border-radius:50% 46% 52% 48%;opacity:0"><div class="big" style="position:absolute;left:14px;top:-18px;background:#cfdad4;padding:0 8px;font-size:20px;color:#1f4a38">${l}</div></div>`).join('')}`);
    const avs = [...host.querySelectorAll('.av')], cp = q('#cp'), cl = q('#cl'), cc = [...host.querySelectorAll('.cc')];
    return t => { const g = E(P(t, 1, 1.2)), k = POP(P(t, 1, 1.2)), s = E(P(t, 3.5, 1.2));
      avs.forEach((a, i) => { const r = i % 4, c = Math.floor(i / 4), gx = 150 + r * 90, gy = 40 + c * 70, side = i % 2 ? 1 : -1, sx = 330 + side * (190 + (c % 2) * 40), sy = 20 + c * 70, qx = cc[i % 4] ? 0 : 0;
        const tx = 40 + (i % 4 < 2 ? 0 : 290) + 40 + (c % 3) * 55, ty = 60 + (i % 2) * 260 + (c % 2) * 40; const x = gx * (1 - g) + sx * g, y = gy * (1 - g) + sy * g, x2 = x * (1 - s) + (tx + 20) * s, y2 = y * (1 - s) + (ty + 40) * s; a.style.left = x2 + 'px'; a.style.top = y2 + 'px'; });
      cp.style.opacity = Math.min(1, g * 2); cp.style.transform = `scale(${0.2 + 0.8 * k})`; cl.style.opacity = g; cc.forEach((c, i) => { const b = E(P(t, 4.2 + i * 0.5, 0.5)); c.style.opacity = b; c.style.transform = `scale(${0.9 + 0.1 * b})`; }); };
  } },
  'analogue-clock': { mount(host) {
    /* measured Gs7ij s597-601: caption types, "24" cyan, clock pops in right/bottom, "HOURS" bold cyan, hard cut s601 */
    const q = Q(host, `<div style="position:absolute;inset:0;background:linear-gradient(180deg,var(--tile),var(--bg))"></div><div id="c1" class="big" style="position:absolute;left:40px;top:300px;font-size:34px;white-space:nowrap"></div><div id="c2" class="big" style="position:absolute;left:40px;top:350px;font-size:44px;white-space:nowrap"></div><div id="ck" style="position:absolute;right:50px;top:230px;width:150px;height:170px"><svg viewBox="0 0 150 170" width="150" height="170"><circle cx="34" cy="26" r="18" fill="#1f4a38"/><circle cx="116" cy="26" r="18" fill="#1f4a38"/><circle cx="75" cy="100" r="62" fill="#1f4a38"/><circle cx="75" cy="100" r="52" fill="#f4efe2"/><g fill="#1f4a38" font-family="serif" font-size="12" text-anchor="middle"><text x="75" y="58">XII</text><text x="122" y="104">III</text><text x="75" y="150">VI</text><text x="28" y="104">IX</text></g><line id="mh" x1="75" y1="100" x2="75" y2="62" stroke="#1f4a38" stroke-width="4" stroke-linecap="round"/><line id="hh" x1="75" y1="100" x2="75" y2="78" stroke="#1f4a38" stroke-width="5" stroke-linecap="round"/></svg></div>`);
    const c1 = q('#c1'), c2 = q('#c2'), ck = q('#ck'), mh = q('#mh'), hh = q('#hh'), s1 = 'If a live conversation goes quiet,';
    return t => { const n = Math.floor(P(t, 0, 1.3) * s1.length); c1.textContent = s1.slice(0, n);
      const w = P(t, 1.5, 0.6), h = P(t, 2.4, 0.4), k = POP(P(t, 2, 0.5));
      c2.innerHTML = w > 0 ? `wait <span class="acc">${h > 0 ? '24 HOURS' : '24'}</span>` : ''; c2.style.opacity = w > 0 ? 1 : 0;
      ck.style.opacity = Math.min(1, k * 2); ck.style.transform = `scale(${(0.4 + 0.6 * k) * (1 + 0.15 * E(h))})`; mh.setAttribute('transform', `rotate(${t * 180} 75 100)`); hh.setAttribute('transform', `rotate(${t * 15} 75 100)`); };
  } },
  'outro-url': { mount(host) {
    /* measured Bkx6G s1365-1369: screenshot card top-left changes about every 1 s, URL fixed bottom-left cyan glow caps */
    const pages = [['#fff', '#101010', 'Turn your expertise into pipeline'], ['#0b2223', '#fff', ''], ['#fff', '#101010', 'From 0 to $1M in 3 Years'], ['#0e3a3c', '#fff', "Why your LinkedIn isn't working (yet)"]];
    const q = Q(host, `<div style="position:absolute;inset:0;background:linear-gradient(180deg,var(--tile),var(--bg))"></div><div id="pg" style="position:absolute;left:38px;top:40px;width:240px;height:150px;border-radius:12px;padding:18px;overflow:hidden"><div id="pt" class="big" style="font-size:20px;line-height:1.15"></div></div><div id="url" class="big acc" style="position:absolute;left:38px;top:215px;font-size:30px;letter-spacing:2px;text-shadow:0 0 16px var(--accent)">DISTINCTIVA.IO</div>`);
    const pg = q('#pg'), pt = q('#pt'), url = q('#url');
    return t => { const a = E(P(t, 0, 0.4)), i = Math.min(3, Math.floor(Math.max(0, t) / 1)), p = pages[i]; pg.style.background = p[0]; pg.style.color = p[1]; pt.textContent = p[2]; pg.style.opacity = a; pg.style.transform = `translateY(${(1 - a) * 20}px)`; url.style.opacity = E(P(t, 0.2, 0.4)); };
  } },
  'floating-words': { mount(host) {
    /* measured Bkx6G s309-316: "The system can read" + cyan glow MEANING; s311 first word enters from left, s312 three words with bars, holds about 4 s */
    const q = Q(host, `<div style="position:absolute;inset:0;background:linear-gradient(180deg,var(--tile),var(--bg))"></div><div id="l1" class="big" style="position:absolute;left:40px;top:90px;font-size:30px;white-space:nowrap">The system can read</div><div id="l2" class="big acc" style="position:absolute;left:40px;top:130px;font-size:56px;text-shadow:0 0 20px var(--accent)">MEANING</div><div id="row" class="big" style="position:absolute;left:0;right:0;top:300px;display:flex;justify-content:center;gap:0;font-size:36px;text-shadow:0 0 14px rgba(255,255,255,.4)"><span class="w">buzzword</span><span class="bar" style="margin:0 20px;width:2px;background:var(--sub)"></span><span class="w">buzzword</span><span class="bar" style="margin:0 20px;width:2px;background:var(--sub)"></span><span class="w">buzzword</span></div>`);
    const l1 = q('#l1'), l2 = q('#l2'), w = [...host.querySelectorAll('.w')], bar = [...host.querySelectorAll('.bar')];
    return t => { l1.style.opacity = E(P(t, 0, 0.4)); l2.style.opacity = E(P(t, 0.3, 0.5)); l2.style.transform = `scale(${0.9 + 0.1 * E(P(t, 0.3, 0.5))})`;
      w.forEach((x, i) => { const b = E(P(t, 2 + i * 0.5, 0.45)); x.style.opacity = b; x.style.transform = `translateX(${(1 - b) * -60}px)`; x.style.color = i === 0 && t < 3.2 ? 'var(--sub)' : 'var(--ink)'; });
      bar.forEach((x, i) => { x.style.opacity = E(P(t, 2.4 + i * 0.5, 0.3)); }); };
  } },
  'sample': { mount(host) { host.innerHTML = T('One accent, one <em>point</em>', 'Sample in this combination') + `<div class="big" style="position:absolute;left:38px;top:150px;font-size:120px;line-height:1">42%</div><div style="position:absolute;left:42px;top:290px;font-size:15px;color:var(--sub)">of the story sits in one number</div><div style="position:absolute;left:38px;right:38px;top:350px;height:8px;background:var(--track);border-radius:4px"><div style="width:42%;height:8px;background:var(--accent);border-radius:4px"></div></div>`; } }
};

CREATORS.diandra = {
    defaults: { font: 0, colour: 'teal', bg: 'flat', card: 'flat', slot: true, emph: 'colour', case: 'none', layout: 'left' },
    name: 'Diandra Escobar', title: 'Motion graphics library', fonts: FONT_DEFS, schemes: SCHEMES,
    catOrder: ['Layout', 'List', 'Text', 'Explain', 'Screenshot', 'Icon'],
    labSamples: ['teal-grid-facecam', 'numbered-reveal', 'cyan-caps-lowerthird', 'glass-card-stack'],
    refBase: '../creator-analysis/creators/diandra-escobar/ref_frames/',
    comps: COMPS, sample: { id: 'sample', mount: COMPS.sample.mount, dur: 0 }
};
