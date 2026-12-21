import json, sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
O = '/home/user/merge/out/'
anchors = {'nick': 'CREATORS.nick = {', 'harry': 'CREATORS.harry = {', 'nate': 'CREATORS.nate = {', 'greg': 'CREATORS.greg={'}
for k, a in anchors.items():
    assert s.count(a) == 1, (k, s.count(a))
    s = s.replace(a, '/* short-form components, merged 2026-12-20 */' + open(O + k + '.js', encoding='utf-8').read() + '\n' + a)
SH = {k: json.load(open(O + k + '.paths.json', encoding='utf-8')) for k in anchors}
pre = r'''<script>
/* short-form component libraries (36 shorts), 2026-12-20. Open with #sh-greg, #sh-nate, #sh-nick or #sh-harry; long-form libraries stay as they were. */
(function(){
const SH = __SH__;
const m = /^#sh-(greg|nate|nick|harry)$/.exec(location.hash); if (!m) return;
const k = m[1], o = SH[k], d = DATA[k], cr = CREATORS[k]; if (!d || !cr) return;
document.body.classList.add('shortmode'); window.SHORT_KEY = k;
const ORDER = ['Hook','Caption','Layout','Overlay','Transition','Zoom','Emphasis'];
const s = o.shorts, cats = [];
const fallback = g => ({ mount(host) { const r = (g.refs || [])[0]; host.innerHTML = '<div style="position:absolute;left:328px;top:0;width:304px;height:540px;background:#111;overflow:hidden">' + (r && o.refData[r] ? '<img style="width:100%;height:100%;object-fit:cover" src="' + o.refData[r] + '">' : '') + '<div style="position:absolute;left:0;right:0;bottom:0;padding:8px;font:600 13px Manrope,sans-serif;color:#fff;background:rgba(0,0,0,.6)">Reference frame, not rebuilt</div></div>'; return null; } });
s.graphics.forEach(g => {
  if (!cats.includes(g.cat)) cats.push(g.cat);
  let c = cr.comps[g.id]; if (!c || typeof c.mount !== 'function') c = cr.comps[g.id] = fallback(g);
  const mt = c.mount; c.mount = function (host) { const sc = host.closest && host.closest('.screen'); if (sc && !sc.classList.contains('full')) { sc.classList.add('full'); host = sc.querySelector('.full-layer'); } return mt.call(this, host); };
});
const rank = c => { const i = ORDER.indexOf(c); return i < 0 ? 99 : i; };
d.graphics = Object.assign({}, d.graphics, { graphics: s.graphics, shorts_not_rebuilt: s.not_rebuilt });
d.refData = o.refData; d.refs = Object.keys(o.refData);
d.editing = Object.assign({}, d.editing, { transitions: s.transitions, face_cam_layouts: s.face_cam_layouts.filter(l => l.frames && l.frames.length), shorts: s.editing_shorts });
d.sound = Object.assign({}, d.sound, { shorts: s.sound_shorts });
d.frequency = Object.assign({}, d.frequency, { emphasis_methods: s.emphasis_methods, fonts: s.fonts, shorts_colours: s.colours_shorts });
cr.catOrder = cats.sort((a, b) => rank(a) - rank(b) || a.localeCompare(b));
cr.labSamples = s.graphics.filter(g => g.type === 'motion').slice(0, 4).map(g => g.id);
cr.title = 'Short-form component library';
CREATORS['sh-' + k] = cr; DATA['sh-' + k] = d;
const st = document.createElement('style'); st.textContent = 'body.shortmode #nav1 .btn[data-v=edit],body.shortmode #nav1 .btn[data-v=sound],body.shortmode #nav1 .btn[data-v=freq],body.shortmode #nav1 .btn[data-v=combo]{display:none}'; document.head.appendChild(st);
})();
</script>
'''
pre = pre.replace('__SH__', json.dumps(SH, ensure_ascii=False).replace('</', '<\\/'))
a = '<script>boot();</script>'
assert s.count(a) == 1
s = s.replace(a, pre + a)
open(dst, 'w', encoding='utf-8').write(s)
print(len(s) // 1024, 'KB')
