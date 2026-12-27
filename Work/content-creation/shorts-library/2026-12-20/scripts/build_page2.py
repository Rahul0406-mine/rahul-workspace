import json, sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
O = '/home/user/merge/out/'
anchors = {'nick': 'CREATORS.nick = {', 'harry': 'CREATORS.harry = {', 'nate': 'CREATORS.nate = {', 'greg': 'CREATORS.greg={'}
for k, a in anchors.items():
    assert s.count(a) == 1, (k, s.count(a))
    code = open(O + k + '.js', encoding='utf-8').read()
    s = s.replace(a, '/* short-form components, merged 2026-12-20 */' + code + '\n' + a)
SH = {k: json.load(open(O + k + '.paths.json', encoding='utf-8')) for k in anchors}
pre = r'''<script>
/* short-form components (36 shorts), merged into the four creator libraries 2026-12-20 */
(function(){
const SH = __SH__;
const ORDER = ['Hook','Caption','Layout','Overlay','Transition','Zoom','Emphasis'];
const fallback = (g, d) => ({ mount(host) { const r = (g.refs || [])[0]; host.innerHTML = '<div style="position:absolute;left:328px;top:0;width:304px;height:540px;background:#111;overflow:hidden">' + (r && d.refData[r] ? '<img style="width:100%;height:100%;object-fit:cover" src="' + d.refData[r] + '">' : '') + '<div style="position:absolute;left:0;right:0;bottom:0;padding:8px;font:600 13px Manrope,sans-serif;color:#fff;background:rgba(0,0,0,.6)">Reference frame, not rebuilt</div></div>'; return null; } });
Object.entries(SH).forEach(([k, o]) => {
  const d = DATA[k], cr = CREATORS[k]; if (!d || !cr) return;
  const s = o.shorts, have = new Set(d.graphics.graphics.map(g => g.id)), cats = [];
  Object.assign(d.refData, o.refData); d.refs = d.refs.concat(Object.keys(o.refData).filter(n => !d.refs.includes(n)));
  s.graphics.forEach(g => {
    if (have.has(g.id)) return;
    g.cat = 'Short: ' + g.cat; if (!cats.includes(g.cat)) cats.push(g.cat);
    d.graphics.graphics.push(g);
    let c = cr.comps[g.id]; if (!c || typeof c.mount !== 'function') c = cr.comps[g.id] = fallback(g, d);
    const m = c.mount; c.mount = function (host) { const sc = host.closest && host.closest('.screen'); if (sc && !sc.classList.contains('full')) { sc.classList.add('full'); host = sc.querySelector('.full-layer'); } return m.call(this, host); };
  });
  const rank = c => { const i = ORDER.indexOf(c.slice(7)); return i < 0 ? 99 : i; };
  cats.sort((a, b) => rank(a) - rank(b) || a.localeCompare(b)).forEach(c => { if (!cr.catOrder.includes(c)) cr.catOrder.push(c); });
  Object.entries(s.seen_in_existing || {}).forEach(([id, v]) => { const g = d.graphics.graphics.find(x => x.id === id); if (g) g.shorts_seen_in = (g.shorts_seen_in || []).concat(v.seen_in); });
  const e = d.editing;
  (e.transitions = e.transitions || []).push(...s.transitions.map(t => ({ ...t, name: 'Short: ' + t.name })));
  (e.face_cam_layouts = e.face_cam_layouts || []).push(...s.face_cam_layouts.filter(l => l.frames && l.frames.length).map(l => ({ ...l, name: 'Short: ' + l.name })));
  e.shorts = { per_video: s.editing_shorts, face_cam_layouts_without_frame: s.face_cam_layouts.filter(l => !(l.frames && l.frames.length)) };
  d.sound.shorts = s.sound_shorts;
  const f = d.frequency;
  (f.emphasis_methods = f.emphasis_methods || []).push(...s.emphasis_methods.map(m => ({ ...m, method: 'Short: ' + m.method })));
  (f.fonts = f.fonts || []).push(...s.fonts.map(x => ({ ...x, role: 'Short-form: ' + (x.role || '') })));
  f.shorts_colours = s.colours_shorts;
  d.graphics.shorts_not_rebuilt = s.not_rebuilt;
});
})();
</script>
'''
pre = pre.replace('__SH__', json.dumps(SH, ensure_ascii=False).replace('</', '<\\/'))
a = '<script>boot();</script>'
assert s.count(a) == 1
s = s.replace(a, pre + a)
open(dst, 'w', encoding='utf-8').write(s)
print(len(s) // 1024, 'KB')
