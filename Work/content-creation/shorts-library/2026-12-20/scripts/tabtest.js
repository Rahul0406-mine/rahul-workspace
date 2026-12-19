const {JSDOM, VirtualConsole} = require('/home/user/tools/node_modules/jsdom');
const fs = require('fs'); const html = fs.readFileSync(process.argv[2], 'utf8'); const hash = process.argv[3] || '';
const vc = new VirtualConsole(); const errs = []; vc.on('error', (...a) => errs.push(a.map(String).join(' ').slice(0, 300))); vc.on('jsdomError', e => errs.push('JSDOM ' + String(e.message || e).slice(0, 300)));
const dom = new JSDOM(html, { url: 'https://example.test/' + hash, runScripts: 'dangerously', pretendToBeVisual: true, virtualConsole: vc, beforeParse(w) { w.ResizeObserver = class { observe() {} disconnect() {} unobserve() {} }; w.IntersectionObserver = class { observe() {} unobserve() {} disconnect() {} }; w.scrollTo = () => {}; w.HTMLCanvasElement.prototype.getContext = () => null; } });
setTimeout(() => {
  const d = dom.window.document, out = { errs: errs.slice(), tabs: [], checks: [] };
  const all = [...d.querySelectorAll('#ctabs .ctab, #ctabs .ctsep')].map(b => (b.classList.contains('ctsep') ? '| ' : '') + b.textContent); out.tabs = all;
  const lf = d.getElementById('lf'), app = d.getElementById('app');
  out.initialActive = [...d.querySelectorAll('#ctabs .ctab.active')].map(b => b.textContent);
  [...d.querySelectorAll('#ctabs .ctab')].filter(b => !b.disabled).forEach(b => {
    const name = b.textContent; if (['Nick Saraev','Diandra Escobar','Harry Long','Nate Herk','Greg Isenberg'].includes(name)) return; // motion tabs reload the page
    b.click(); const on = [...d.querySelectorAll('#lf .lfpage.on')]; const act = [...d.querySelectorAll('#ctabs .ctab.active')].map(x => x.textContent);
    out.checks.push([name, on.length, on[0] ? (on[0].querySelector('h1') || {}).textContent : null, act.join('+'), lf.style.display, app.style.display]);
  });
  out.errsAfter = errs.slice(out.errs.length);
  console.log(JSON.stringify(out, null, 1)); process.exit(0);
}, 2500);
