import json, sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
A = json.load(open('/home/user/merge/tabs/pages_auto.json')); M = json.load(open('/home/user/merge/tabs/pages_manual.json'))
short = [['sfplay', 'Short-form playbook', A['sfplay'][1]]] + [[k, A[k][0] + ' shorts', A[k][1]] for k in ['sfgreg', 'sfnate', 'sfnick', 'sfharry']]
both = [['edit', M['edit'][0], M['edit'][1]], ['script', M['script'][0], M['script'][1]]]
code = '''
/* short-form study tabs, editing and script-writing styles, added 2026-12-20 */
(() => {
const SHORT = __S__, BOTH = __B__;
const add = (k, n, body, before) => { lf.insertAdjacentHTML('beforeend', '<div class="lfpage" data-lf="' + k + '">' + body + '</div>'); const b = document.createElement('button'); b.className = 'ctab'; b.textContent = n; b.onclick = () => open(k); btns[k] = b; tabs.insertBefore(b, before || null); };
SHORT.forEach(([k, n, body]) => add(k, n, body, btns.short));
BOTH.forEach(([k, n, body]) => add(k, n, body, btns.mistakes));
lf.addEventListener('click', e => { const m = e.target.closest && e.target.closest('[data-motion]'); if (m) { location.hash = m.dataset.motion; location.reload(); } });
})();
'''.replace('__S__', json.dumps(short, ensure_ascii=False).replace('</', '<\\/')).replace('__B__', json.dumps(both, ensure_ascii=False).replace('</', '<\\/'))
anchor = '})();\nconst start = location.hash.slice(1)'
assert s.count(anchor) == 1
s = s.replace(anchor, code + anchor)
open(dst, 'w', encoding='utf-8').write(s)
print(len(s)//1024, 'KB')
