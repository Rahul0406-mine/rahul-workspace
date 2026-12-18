/* per-creator demo look: Nick keeps his original look, others use their own first font pairing and default colour scheme */
function demoLook() {
  if (CR.name === 'Nick Saraev') return { nick: true, f: { h: 'Manrope', w: 700 }, bgc: '#0d0d0d', ink: '#fff', accent: '#e53913', card: '#fff', cardInk: '#111', wipeFont: 'Chakra Petch', wipeW: 700 };
  const f = CR.fonts[(CR.defaults && CR.defaults.font) || 0], sc = CR.schemes[(CR.defaults && CR.defaults.colour) || Object.keys(CR.schemes)[0]], v = sc.vars;
  const flat = c => /gradient/.test(c) ? sc.dot : c;
  return { nick: false, f: { h: f.h, w: f.w || 700 }, bgc: /gradient/.test(v.bg) ? v.bg : v.bg, ink: v.ink, accent: v.accent, card: v.card, cardInk: v.ink, wipeFont: f.h, wipeW: f.w || 700 };
}
/* Views driven only by the measured JSON in DATA. No creator specific code. */
const conf = c => `<span class="conf ${c}">${c}</span>`;
const pct = x => Math.round(x * 100) + '%';
let beep = null;
function tickSound() { try { beep = beep || new (window.AudioContext || window.webkitAudioContext)(); const o = beep.createOscillator(), g = beep.createGain(); o.frequency.value = 1400; g.gain.setValueAtTime(.12, beep.currentTime); g.gain.exponentialRampToValueAtTime(.0001, beep.currentTime + .05); o.connect(g); g.connect(beep.destination); o.start(); o.stop(beep.currentTime + .06); } catch (e) { } }

function drawEdit() {
  const e = CD.editing, v = $('#v-edit'), segs = Object.entries(e.segments), mx = Math.max(...segs.map(([, s]) => s.cuts_per_min));
  v.innerHTML =
    panel('Cut rhythm', e.caveat + ' ' + e.rhythm_by_segment_note,
      segs.map(([k, s]) => `<div class="brow"><div><b>${k.replace(/_/g, ' ')}</b><div class="note">${s.what} · ${s.start} to ${s.end} s</div></div><div class="bar"><i style="width:${s.cuts_per_min / mx * 100}%"></i></div><div class="mono">${s.cuts_per_min}/min</div></div><div class="note" style="margin:-2px 0 6px 0">${s.cuts} cuts, median shot ${s.median_shot_s} s, speech ${s.wpm} words per minute ${conf(s.conf)} <button class="btn" style="padding:3px 10px;font-size:12px" data-play="${k}">Play rhythm</button></div>`).join('') +
      `<div class="row" style="margin:14px 0 8px;align-items:center"><label class="note"><input type="checkbox" id="tickon"> tick on every cut</label></div><div class="demo" id="rdemo" style="background:#161616"><div id="rcount" class="mono" style="color:#ddd;font-size:15px;position:absolute;left:14px;top:12px">press a Play button</div><div id="rblock" style="width:30%;height:44%;border-radius:12px;background:var(--accent);transition:none"></div></div>`) +
    panel('Shot types', 'Share of seconds by type across the whole tutorial. Mostly screen share because it is a how-to, so it says little about his edit style.',
      Object.entries(e.whole_video.shot_type_share_by_time).map(([k, x]) => `<div class="brow"><div>${k}</div><div class="bar"><i style="width:${x * 100}%"></i></div><div class="mono">${pct(x)}</div></div>`).join('') + conf('measured')) +
    panel('Transitions', 'Blur wipe length was read off 5 frame per second frames (0.4 s). Drag to try other lengths.',
      `<div class="demo" id="tdemo" style="${demoLook().nick ? '' : 'background:' + demoLook().bgc}"><div id="ta" style="position:absolute;inset:8%;border-radius:14px;background:${demoLook().card};color:${demoLook().cardInk};display:grid;place-items:center;font:${demoLook().wipeW} 34px '${demoLook().wipeFont}'">Card one</div><div id="tb" style="position:absolute;inset:8%;border-radius:14px;background:${demoLook().card};color:${demoLook().accent};display:grid;place-items:center;font:${demoLook().wipeW} 34px '${demoLook().wipeFont}';opacity:0;filter:blur(18px)">Card two</div></div>
       <div class="row" style="margin:12px 0;align-items:center"><button class="btn" id="tplay">Play wipe</button><input type="range" class="scrub" id="tdur" min="100" max="1000" value="400" style="max-width:260px"><span class="mono" id="tdl">0.40 s</span></div>` +
      e.transitions.map(t => `<div class="note">• ${t.name}${t.duration_s ? ' · ' + t.duration_s + ' s' : ''} ${conf(t.conf)}<br><span style="color:#777">${t.evidence}</span></div>`).join('')) +
    panel('Face cam layouts', 'Reference frames for each layout, with the box measured on the 1280 by 720 frame where available.',
      `<div class="refs">${e.face_cam_layouts.map(l => `<figure><img src="${refSrc(l.frames[0])}"><figcaption><b>${l.name}</b> ${conf(l.conf)}<br>${l.where}${l.box_1280x720 ? '<br>box x y w h: ' + l.box_1280x720.join(', ') : ''}</figcaption></figure>`).join('')}</div>`) +
    panel('Captions', e.captions.style + ' ' + '', `<div class="demo" id="cdemo" style="background:${demoLook().bgc}"><div id="cword" style="font:${demoLook().f.w} 56px '${demoLook().f.h}';color:${demoLook().ink};text-align:center;letter-spacing:-.01em"></div></div><div class="row" style="margin:12px 0"><button class="btn" id="cplay">Play captions</button><span class="note">Words and times come from his real transcript (first 12 s of the tutorial). Style from the short clip: ${e.captions.conf}. Demo uses ${CR.name === 'Nick Saraev' ? 'a closest-match font' : 'this creator\'s own first font pairing (' + CR.fonts[(CR.defaults && CR.defaults.font) || 0].label + ') and colours'}.</span></div>`) +
    panel('Camera moves and grading', '', `<div class="kv"><div>Zoom seconds</div><div>${e.camera_moves.zoom_seconds} of ${e.whole_video.duration_s} s ${conf('measured')}</div><div>Punch-in jumps</div><div>${e.camera_moves.punch_in_jumps} ${conf('measured')}</div><div>Note</div><div>${e.camera_moves.note}</div>${e.grading_and_backgrounds.map(g => `<div>${g.name}</div><div>${g.hex ? `<span class="sw"><span><i style="background:${g.hex}"></i>${g.hex}</span></span> ` : ''}${g.use} ${conf(g.conf)}</div>`).join('')}</div>`);
  $$('[data-play]', v).forEach(b => b.onclick = () => playRhythm(e.segments[b.dataset.play]));
  $('#tdur').oninput = () => $('#tdl').textContent = ($('#tdur').value / 1000).toFixed(2) + ' s';
  $('#tplay').onclick = () => {
    const d = $('#tdur').value / 1000 * 1000, a = $('#ta'), b = $('#tb'); const t0 = performance.now();
    const st = n => { const p = C(0, 1, (n - t0) / d); a.style.filter = `blur(${p * 18}px)`; a.style.opacity = 1 - p; b.style.filter = `blur(${(1 - p) * 18}px)`; b.style.opacity = p; if (p < 1) requestAnimationFrame(st); else setTimeout(() => { a.style.filter = ''; a.style.opacity = 1; b.style.opacity = 0; b.style.filter = 'blur(18px)'; }, 700); };
    requestAnimationFrame(st);
  };
  $('#cplay').onclick = playCaptions;
}
let rtimer = [];
function playRhythm(s) {
  rtimer.forEach(clearTimeout); rtimer = [];
  const cols = ['#e53913', '#2d6cdf', '#16a34a', '#f2b705', '#9333ea', '#0ea5e9'], blk = $('#rblock'), cnt = $('#rcount'), tick = $('#tickon').checked;
  const times = [0, ...s.cut_times_s];
  times.forEach((t, n) => rtimer.push(setTimeout(() => { blk.style.background = cols[n % cols.length]; blk.style.width = (24 + (n % 3) * 10) + '%'; blk.style.height = (36 + (n % 2) * 16) + '%'; cnt.textContent = `shot ${n + 1} of ${times.length} · at ${t.toFixed(2)} s`; if (tick && n) tickSound(); }, t * 1000)));
  rtimer.push(setTimeout(() => cnt.textContent = `done · ${s.cuts} cuts in ${s.end - s.start} s`, (s.end - s.start) * 1000));
}
function playCaptions() {
  const w = CD.captionWords, el = $('#cword'); el.textContent = ''; const g = []; for (let i = 0; i < w.length; i += 2) g.push([w.slice(i, i + 2).map(x => x[0]).join(' ').toLowerCase().replace(/[.,]/g, ''), w[i][1], w[Math.min(i + 1, w.length - 1)][2]]);
  const L = demoLook(), paint = txt => { if (L.nick) { el.textContent = txt; return; } const p = txt.split(' '); const last = p.pop(); el.innerHTML = (p.length ? p.join(' ') + ' ' : '') + `<span style="color:${L.accent}">${last}</span>`; };
  g.forEach(([txt, a, b]) => { setTimeout(() => { paint(txt); el.dataset.t = txt; }, a * 1000); setTimeout(() => { if (el.dataset.t === txt) { el.textContent = ''; el.dataset.t = ''; } }, b * 1000 + 120); });
}

function drawSound() {
  const s = CD.sound, v = $('#v-sound');
  v.innerHTML = panel('Loudness over the tutorial', 'Median loudness per 10 seconds, with the edited stretches marked. Dips are silences between speech.', `<canvas id="loud" width="1100" height="260"></canvas><div class="note" id="loudkey"></div>`) +
    panel('What the sound does', '', `<div class="kv">
    <div>Voice level</div><div>${s.voice_db_median} dB median ${conf('measured')}</div>
    <div>Gaps between speech</div><div>${s.gap_db_median} dB median, quietest ${s.quietest_gap_db} dB ${conf('measured')}</div>
    <div>Music</div><div>${s.music.continuous_bed_found ? 'bed found' : 'No continuous music bed.'} ${s.music.evidence} ${conf(s.music.conf)}</div>
    <div>Sound effects</div><div>${s.sound_effects.strong_onsets_outside_speech} strong sounds outside speech, ${s.sound_effects['within_0.4s_of_a_cut']} within 0.4 s of a cut, ${s.sound_effects.in_final_intro} in the final intro. ${s.sound_effects.note} ${conf(s.sound_effects.conf)}</div>
    <div>Speaking pace</div><div>${s.wpm_overall} words per minute overall, ${s.wpm_while_speaking} while speaking ${conf('measured')}</div>
    <div>Tempo</div><div>${s.tempo_bpm_estimate} bpm. ${s.tempo_note} ${conf(s.tempo_conf)}</div></div>`) +
    panel('Limits', '', s.limits.map(x => `<div class="note">• ${x}</div>`).join('')) +
    panel('Strong non-speech sounds', 'Seconds into the video. Listen to these in the source if the type matters.', `<div class="sw">${s.onset_times_s.map(t => `<span class="mono">${t.toFixed(0)}s</span>`).join('')}</div>`);
  const cv = $('#loud'), x = cv.getContext('2d'), d = s.loudness_10s_median_db, W = cv.width, H = cv.height, mn = -60, mxv = -10;
  x.fillStyle = '#111'; x.fillRect(0, 0, W, H);
  const dur = d.length * 10, X = t => 40 + t / dur * (W - 60), Y = db => H - 28 - (db - mn) / (mxv - mn) * (H - 50);
  x.strokeStyle = '#2a2a2a'; x.fillStyle = '#777'; x.font = '12px JetBrains Mono,monospace';
  [-50, -40, -30, -20].forEach(db => { x.beginPath(); x.moveTo(40, Y(db)); x.lineTo(W - 20, Y(db)); x.stroke(); x.fillText(db + '', 6, Y(db) + 4); });
  Object.entries(CD.editing.segments).filter(([k]) => !k.startsWith('v2_')).forEach(([k, g]) => { x.fillStyle = 'rgba(252,90,44,.28)'; x.fillRect(X(g.start), 10, Math.max(3, X(g.end) - X(g.start)), H - 38); });
  x.strokeStyle = '#fc5a2c'; x.lineWidth = 1.6; x.beginPath(); d.forEach((db, i) => { const px = X(i * 10), py = Y(Math.max(mn, db)); i ? x.lineTo(px, py) : x.moveTo(px, py); }); x.stroke();
  x.fillStyle = '#777'; for (let m = 0; m <= dur / 60; m += 10) x.fillText(m + ' min', X(m * 60) - 12, H - 8);
  $('#loudkey').textContent = 'Orange bands: ' + Object.entries(CD.editing.segments).filter(([k]) => !k.startsWith('v2_')).map(([k, g]) => `${k.replace(/_/g, ' ')} (${g.start} to ${g.end} s)`).join(', ');
}

function drawFreq() {
  const f = CD.frequency, v = $('#v-freq'), n = {};
  CR.graphics.forEach(g => { n[g.cat] = (n[g.cat] || 0) + 1; });
  const sw = a => `<div class="sw">${a.map(([c, p]) => `<span><i style="background:${c}"></i><span class="mono">${c}</span> ${pct(p)}</span>`).join('')}</div>`;
  v.innerHTML = panel('Fonts', '', f.fonts.map(x => `<div class="kv" style="margin-bottom:8px"><div>${x.name}</div><div>${x.role}${x.count_in_final_intro_graphics != null ? ' · used in ' + x.count_in_final_intro_graphics + ' of 6 final intro graphics' : ''} ${conf(x.conf)}${x.note ? '<br><span class="note">' + x.note + '</span>' : ''}</div></div>`).join('')) +
    panel('Colours', 'Share of picture, quantised to 24 levels, so the accent hue is lost in the average. The exact accent was sampled from the frame instead.',
      `<div class="kv"><div>Accent (sampled)</div><div><span class="sw"><span><i style="background:${f.accent.hex}"></i>${f.accent.hex}</span></span> ${f.accent.role} ${conf(f.accent.conf)}</div>${Object.keys(f).filter(k => k.startsWith('colours_')).map(k => `<div>${(f.colour_labels && f.colour_labels[k]) || ({ colours_final_intro_seconds_2539_to_2575: 'Final intro, 2539 to 2575 s', colours_published_video_165_230: 'Published video, 165 to 230 s' })[k] || k.slice(8).replace(/_/g, ' ')}</div><div>${sw(f[k])}</div>`).join('')}</div>`) +
    panel('Emphasis methods', '', f.emphasis_methods.map(m => `<div class="note">• ${m.method} ${conf(m.conf)}</div>`).join('')) +
    panel('His library tool', 'Counts shown on his own page.', `<div class="kv"><div>Templates</div><div>${f.style_lab.templates}</div><div>Font pairings</div><div>${f.style_lab.font_pairings}</div><div>Colour schemes</div><div>${f.style_lab.colour_schemes}</div><div>Backgrounds</div><div>${f.style_lab.backgrounds}</div><div>Card styles</div><div>${f.style_lab.card_styles}</div><div>Categories</div><div>${Object.entries(f.style_lab.categories).map(([k, c]) => `${k} ${c}`).join(', ')}</div></div>`) +
    panel('Rebuilt in this library', '', `<div class="kv">${Object.entries(n).map(([k, c]) => `<div>${k}</div><div>${c}</div>`).join('')}<div>Motion / static</div><div>${CR.graphics.filter(g => g.type === 'motion').length} / ${CR.graphics.filter(g => g.type === 'static').length}</div></div>`);
}

function drawCombo() {
  const cc = CD.combinations, v = $('#v-combo');
  v.innerHTML = panel('Ten suggested combinations', cc.scope_note + ' Each one sets font pairing, colour, background, card, emphasis, case and layout. "Use in style lab" loads it into every graphic.', '<div class="combo" id="cgrid"></div>');
  inst.filter(i => i.stage.closest('#cgrid')).forEach(i => inst.splice(inst.indexOf(i), 1));
  cc.combinations.forEach(c => {
    const card = h('div', 'gcard'), st = styleOf(c);
    const i = mkStage(CR.sample, { style: st }); card.appendChild(i.stage);
    const f = CR.fonts[c.font];
    card.appendChild(h('div', 'meta', `<div class="nm"><b>${c.name}</b><span>${conf(c.evidence)}</span></div><p>${c.why}</p><div class="note"><b>Font</b> ${c.font}. ${f.label} · <b>Colour</b> ${CR.schemes[c.colour].name} · <b>Emphasis</b> ${c.emphasis} · <b>Case</b> ${c.case} · <b>Layout</b> face cam ${c.layout}<br><b>Best for</b> ${c.best_for}<br><b>Closest to</b> ${c.closest}</div>`));
    const b = h('div', 'ctl', '<button class="btn">Use in style lab</button>'); $('.btn', b).onclick = () => { Object.assign(S, styleOf(c)); S.emph = c.emphasis; drawNav(); allStyleRefresh(); show('lab'); }; card.appendChild(b);
    $('#cgrid').appendChild(card);
  });
}
function styleOf(o) { return { font: o.font, colour: o.colour, bg: o.bg, card: o.card, slot: o.slot, emph: o.emphasis || o.emph, case: o.case, layout: o.layout }; }
