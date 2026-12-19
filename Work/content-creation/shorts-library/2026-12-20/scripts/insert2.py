import json, sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
A = json.load(open('/home/user/merge/tabs/pages_auto.json')); M = json.load(open('/home/user/merge/tabs/pages_manual2.json'))
pages = [[k, A[k][1]] for k in ['sfplay', 'sfgreg', 'sfnate', 'sfnick', 'sfharry']] + [[k, M[k][1]] for k in ['ledit', 'lscript', 'sedit', 'sscript']]
code = r'''
/* Long form and Short form areas, short-form study tabs, editing and script-writing styles: added 2026-12-20 */
(() => {
const PAGES = __P__;
PAGES.forEach(([k, body]) => lf.insertAdjacentHTML('beforeend', '<div class="lfpage" data-lf="' + k + '">' + body + '</div>'));
const mk = (k, n) => { const b = document.createElement('button'); b.className = 'ctab'; b.textContent = n; b.onclick = () => open(k); btns[k] = b; return b; };
[['sfplay', 'Playbook'], ['sfgreg', 'Greg Isenberg'], ['sfnate', 'Nate Herk'], ['sfnick', 'Nick Saraev'], ['sfharry', 'Harry Long'], ['ledit', 'Editing styles'], ['lscript', 'Script-writing styles'], ['sedit', 'Editing styles'], ['sscript', 'Script-writing styles']].forEach(([k, n]) => mk(k, n));
btns.copy.textContent = 'Copywriting'; btns.short.textContent = 'Copywriting';
const shKey = (/^#sh-(greg|nate|nick|harry)$/.exec(location.hash) || [])[1];
const shortLib = [['greg', 'Greg Isenberg'], ['nate', 'Nate Herk'], ['nick', 'Nick Saraev'], ['harry', 'Harry Long']].map(([k, n]) => { const b = document.createElement('button'); b.className = 'ctab' + (k === shKey ? ' active' : ''); b.textContent = n; b.onclick = () => { if (k === shKey && lf.style.display === 'none') return; if (k === shKey) { lf.style.display = 'none'; app.style.display = ''; Object.values(btns).forEach(x => x.classList.remove('active')); b.classList.add('active'); hash('sh-' + k); return; } location.hash = 'sh-' + k; location.reload(); }; return b; });
const AREAS = {
  long: [['Guides', [btns.play, btns.ledit, btns.lscript, btns.copy, btns.iter, btns.mistakes]], ['Creators', [btns.andres, btns.chuck, btns.ailabs, btns.jordan, btns.tim]], ['Component libraries', motion]],
  short: [['Guides', [btns.sfplay, btns.sedit, btns.sscript, btns.short, btns.mistakes]], ['Creators', [btns.sfgreg, btns.sfnate, btns.sfnick, btns.sfharry]], ['Component libraries', shortLib]]
};
const SHORT_PAGES = ['sfplay', 'sfgreg', 'sfnate', 'sfnick', 'sfharry', 'sedit', 'sscript', 'short'];
const sw = document.createElement('div'); sw.className = 'areasw';
sw.innerHTML = '<button data-a="long">Long form</button><button data-a="short">Short form</button>';
tabs.before(sw);
const css = document.createElement('style'); css.textContent = '.areasw{display:flex;gap:4px;margin:0 0 14px;padding:4px;background:var(--pill);border:1px solid var(--line);border-radius:999px;width:max-content}.areasw button{padding:9px 20px;border-radius:999px;font-size:15px;font-weight:700;color:var(--muted)}.areasw button.on{background:var(--accent);color:#111}#ctabs .ctsep{margin-left:8px}';
document.head.appendChild(css);
let area = null;
function setArea(a) {
  if (a === area) return; area = a;
  sw.querySelectorAll('button').forEach(b => b.classList.toggle('on', b.dataset.a === a));
  tabs.innerHTML = '';
  AREAS[a].forEach(([label, list]) => { const sp = document.createElement('span'); sp.className = 'ctsep'; sp.textContent = label; tabs.appendChild(sp); list.forEach(b => b && tabs.appendChild(b)); });
}
const _open = open;
open = k => { _open(k); shortLib.forEach(b => b.classList.remove('active')); if (k !== 'mistakes') setArea(SHORT_PAGES.includes(k) ? 'short' : 'long'); };
sw.addEventListener('click', e => { const b = e.target.closest('button'); if (!b || b.dataset.a === area) return; setArea(b.dataset.a); open(b.dataset.a === 'short' ? 'sfplay' : 'play'); });
lf.addEventListener('click', e => { const m = e.target.closest && e.target.closest('[data-motion]'); if (m) { location.hash = m.dataset.motion; location.reload(); } });
const lk = location.hash.startsWith('#lf-') ? location.hash.slice(4) : '';
setArea(shKey || SHORT_PAGES.includes(lk) ? 'short' : 'long');
})();
'''.replace('__P__', json.dumps(pages, ensure_ascii=False).replace('</', '<\\/'))
anchor = '})();\nconst start = location.hash.slice(1)'
assert s.count(anchor) == 1
s = s.replace(anchor, code + anchor)
open(dst, 'w', encoding='utf-8').write(s)
print(len(s)//1024, 'KB')
