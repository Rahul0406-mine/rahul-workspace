const {JSDOM, VirtualConsole} = require('/home/user/tools/node_modules/jsdom');
const fs = require('fs');
const file = process.argv[2], key = process.argv[3] || 'nick', mode = process.argv[4] || 'shorts';
const html = fs.readFileSync(file, 'utf8');
const vc = new VirtualConsole(); const errs = [];
vc.on('error', (...a) => errs.push(a.map(String).join(' ').slice(0, 300)));
vc.on('jsdomError', e => errs.push('JSDOM ' + String(e.message || e).slice(0, 300)));
const dom = new JSDOM(html, { url: 'https://example.test/#' + key, runScripts: 'dangerously', pretendToBeVisual: true, virtualConsole: vc,
  beforeParse(w) {
    w.ResizeObserver = class { observe() {} disconnect() {} unobserve() {} };
    w.IntersectionObserver = class { constructor(cb) { this.cb = cb } observe() {} unobserve() {} disconnect() {} };
    w.matchMedia = () => ({ matches: false, addListener() {}, addEventListener() {} });
    w.HTMLCanvasElement.prototype.getContext = function () { return new Proxy({}, { get: (t, p) => p === 'canvas' ? this : (p === 'measureText' ? () => ({ width: 10 }) : (typeof p === 'string' && /^(create|get)/.test(p) ? () => new Proxy({}, { get: () => () => {} }) : () => {})), set: () => true }); };
    w.HTMLMediaElement.prototype.play = () => Promise.resolve(); w.HTMLMediaElement.prototype.pause = () => {};
    w.scrollTo = () => {};
  } });
setTimeout(() => {
  const w = dom.window;
  const out = { key, loadErrors: errs.slice() };
  try {
    const CR = w.eval('CR');
    out.creator = CR.name; out.graphics = CR.graphics.length; out.cats = w.eval('cats()');
    const sel = CR.graphics.filter(g => mode === 'all' || String(g.id).startsWith('sh-') || g.form === 'short');
    out.tested = sel.length; const bad = [];
    errs.length = 0;
    sel.forEach(g => {
      try { const i = w.eval('mkStage')(g); if (i.render) [0, 0.5, 1, 2, 3, g.dur || 3].forEach(t => i.render(t));
        if (i.host.innerHTML.includes('mount error')) bad.push(g.id + ': ' + i.host.textContent.slice(0, 120)); }
      catch (e) { bad.push(g.id + ': ' + String(e.message).slice(0, 150)); }
    });
    out.bad = bad; out.mountErrors = errs.slice(0, 15);
    // views
    const vErr = [];
    ['lab', 'edit', 'sound', 'freq', 'combo', 'src', 'library'].forEach(v => { try { w.eval('show')(v); } catch (e) { vErr.push(v + ': ' + e.message); } });
    out.viewErrors = vErr;
    out.tabs = [...w.document.querySelectorAll('#ctabs .ctab, #ctabs .ctsep')].map(b => b.textContent);
  } catch (e) { out.fatal = String(e.stack).slice(0, 500); }
  console.log(JSON.stringify(out, null, 1).slice(0, 6000));
  process.exit(0);
}, 3000);
