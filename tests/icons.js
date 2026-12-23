// Service icons: same icon per service on the site buttons and in the chat menu (test host, nothing saved).
// Run: cd tests && node icons.js
const fs = require('fs'); const path = require('path'); const { JSDOM } = require('jsdom');
let failures = 0; const check = (c, m) => { if (!c) failures++; console.log((c ? '  ✅ ' : '  ❌ ') + m); };
const wait = (ms) => new Promise((r) => setTimeout(r, ms));
function load(lang) {
  let html = fs.readFileSync(path.join(__dirname, '..', lang, 'index.html'), 'utf8');
  const js = fs.readFileSync(path.join(__dirname, '..', 'app.js'), 'utf8');
  html = html.replace(/<script src="\/app\.js[^"]*" defer><\/script>/, () => '<script>' + js + '</script>');
  return new JSDOM(html, { url: 'https://test.local/' + lang + '/', runScripts: 'dangerously', pretendToBeVisual: true, beforeParse(w) {
    w.fetch = () => Promise.resolve({ ok: true, json: () => Promise.resolve([]), text: () => Promise.resolve('') });
    w.scrollTo = () => {}; w.HTMLElement.prototype.scrollIntoView = () => {}; w.matchMedia = () => ({ matches: false, addListener() {}, removeListener() {} }); } }).window;
}
const norm = (svg) => (svg || '').replace(/<svg[^>]*>|<\/svg>/g, '');
(async () => {
  for (const lang of ['en', 'ar']) {
    const w = load(lang); const d = w.document; await wait(40);
    const btns = [...d.querySelectorAll('.svb')];
    check(btns.length === 12 && btns.every((b) => b.querySelector('svg path')), `[${lang}] 12 service buttons, each with an icon`);
    const site = {}; btns.forEach((b) => { site[b.dataset.s] = norm(b.querySelector('svg').outerHTML); });
    d.getElementById('fab').click(); await wait(40);
    [...d.querySelectorAll('#log .chips .chip')].find((c) => /Repair|إصلاح/.test(c.textContent)).click(); await wait(40);
    const more = [...d.querySelectorAll('#log .chips .chip')].find((c) => /More|أخرى/.test(c.textContent));
    const seen = {};
    const grab = () => [...d.querySelectorAll('#log .chips:last-child .chip')].forEach((c) => { const t = c.textContent.trim(); const id = Object.keys(site).find((k) => btns.find((b) => b.dataset.s === k).textContent.trim() === t); if (id) seen[id] = norm(c.querySelector('svg') && c.querySelector('svg').outerHTML); });
    grab(); if (more) { more.click(); await wait(40); grab(); }
    const ids = Object.keys(site).filter((k) => k !== 'tires' || seen[k]);
    const same = ids.filter((k) => seen[k] && seen[k] === site[k]);
    check(same.length >= 11, `[${lang}] chat menu uses the same icon as the site for ${same.length} services`);
    const w2 = load(lang); const d2 = w2.document; await wait(40);
    d2.querySelector('.svb[data-s="brakes"]').click(); await wait(60);
    const txt = [...d2.querySelectorAll('#log .b')].map((e) => e.textContent).join(' ');
    check(/VIN|الشاسيه/.test(txt) && !/what we offer|هذه خدماتنا/.test(txt), `[${lang}] tapping Brakes opens the chat and asks for the car`);
    const w3 = load(lang); const d3 = w3.document; await wait(40);
    d3.querySelector('.svb[data-s="battery"]').click(); await wait(60);
    const qb = JSON.parse(d3.getElementById('mmcfg').textContent).T.q_battery; check([...d3.querySelectorAll('#log .b')].some((e) => e.textContent.trim() === qb), `[${lang}] tapping Battery opens the battery chat`);
  }
  console.log(failures ? `\n${failures} check(s) failed.` : '\nAll icon checks pass.'); process.exit(failures ? 1 : 0);
})();
