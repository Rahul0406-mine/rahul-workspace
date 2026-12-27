const {JSDOM, VirtualConsole} = require('/home/user/tools/node_modules/jsdom');
const fs = require('fs'); const html = fs.readFileSync(process.argv[2], 'utf8'); const hash = process.argv[3] || '';
const vc = new VirtualConsole(); const errs = []; vc.on('error', (...a) => errs.push(a.map(String).join(' ').slice(0, 300))); vc.on('jsdomError', e => errs.push('JSDOM ' + String(e.message || e).slice(0, 300)));
const dom = new JSDOM(html, { url: 'https://example.test/' + hash, runScripts: 'dangerously', pretendToBeVisual: true, virtualConsole: vc, beforeParse(w) { w.ResizeObserver = class { observe() {} disconnect() {} unobserve() {} }; w.IntersectionObserver = class { observe() {} unobserve() {} disconnect() {} }; w.scrollTo = () => {}; w.HTMLCanvasElement.prototype.getContext = () => null; } });
setTimeout(() => {
  const w = dom.window, d = w.document, out = { hash, errs: errs.slice() };
  const row = () => [...d.querySelectorAll('#ctabs > *')].map(b => (b.classList.contains('ctsep') ? '|' : '') + b.textContent + (b.classList.contains('active') ? '*' : '')).join(' ');
  const area = () => [...d.querySelectorAll('.areasw button.on')].map(b => b.textContent).join();
  out.start = [area(), row()]; out.app = d.getElementById('app').style.display; out.lf = d.getElementById('lf').style.display;
  try { out.lib = w.eval('[CR.name, CR.title, CR.graphics.length, cats().map(c=>c[0]).join(",")]'); } catch (e) { out.lib = String(e); }
  out.ttl = d.getElementById('ttl').textContent; out.nav = [...d.querySelectorAll('#nav1 .btn')].map(b => b.textContent + (w.getComputedStyle(b).display === 'none' ? '(hidden)' : '')).join(',');
  out.clicks = [];
  const lfTabs = () => [...d.querySelectorAll('#ctabs .ctab')].filter(b => !['Nick Saraev','Diandra Escobar','Harry Long','Nate Herk','Greg Isenberg'].includes(b.textContent) || d.querySelector('.areasw .on').textContent === 'x');
  for (const a of ['Long form', 'Short form']) {
    [...d.querySelectorAll('.areasw button')].find(b => b.textContent === a).click();
    const names = [...d.querySelectorAll('#ctabs .ctab')].map(b => b.textContent);
    const seen = new Set();
    [...d.querySelectorAll('#ctabs .ctab')].forEach((b, i) => {
      const sepBefore = []; let p = b.previousElementSibling; while (p && !p.classList.contains('ctsep')) p = p.previousElementSibling; const grp = p ? p.textContent : '';
      if (grp === 'Component libraries') return;
      b.click(); const on = [...d.querySelectorAll('#lf .lfpage.on')];
      out.clicks.push([area(), grp, b.textContent, on.length, on[0] && on[0].querySelector('h1') ? on[0].querySelector('h1').textContent : null, [...d.querySelectorAll('#ctabs .ctab.active')].length]);
    });
  }
  out.errsAfter = errs.slice(out.errs.length);
  try { w.eval('show')('lab'); w.eval('show')('src'); w.eval('show')('library'); out.views = 'ok'; } catch (e) { out.views = String(e.message); }
  out.errsEnd = errs.slice();
  console.log(JSON.stringify(out, null, 1)); process.exit(0);
}, 2500);
