// Checks for the Dec 23 2026 mystery-shopper fixes (test host, nothing is saved).
// Run: cd tests && node mystery.js   (exit code 1 = something is broken)
const fs = require('fs');
const path = require('path');
const { JSDOM } = require('jsdom');
let failures = 0;
const fail = (m) => { failures++; console.log('  ❌ ' + m); };
const ok = (m) => console.log('  ✅ ' + m);
const check = (c, m) => (c ? ok(m) : fail(m));
const wait = (ms) => new Promise((r) => setTimeout(r, ms));

function load(lang, isoNow) {
  let html = fs.readFileSync(path.join(__dirname, '..', lang, 'index.html'), 'utf8');
  const appJs = fs.readFileSync(path.join(__dirname, '..', 'app.js'), 'utf8');
  html = html.replace(/<script src="\/app\.js[^"]*" defer><\/script>/, () => '<script>' + appJs + '</script>');
  const dom = new JSDOM(html, {
    url: 'https://test.local/' + lang + '/', runScripts: 'dangerously', pretendToBeVisual: true,
    beforeParse(w) {
      if (isoNow) { const fixed = new Date(isoNow).getTime(); const RD = w.Date; w.Date = class extends RD { constructor(...a) { super(...(a.length ? a : [fixed])); } static now() { return fixed; } }; }
      w.fetch = () => Promise.resolve({ ok: true, json: () => Promise.resolve([]), text: () => Promise.resolve('') });
      w.scrollTo = () => {}; w.HTMLElement.prototype.scrollIntoView = () => {};
      w.matchMedia = () => ({ matches: false, addListener() {}, removeListener() {} });
    },
  });
  return dom.window;
}
const bots = (d) => [...d.getElementById('log').children].filter((e) => e.className === 'b').map((e) => e.textContent.trim());
const chipsText = (d) => [...d.querySelectorAll('#log .chips')].map((e) => e.textContent.trim()).join(' | ');

(async () => {
  // Wed Dec 23 2026 01:45 Toronto (closed) = 06:45 UTC
  const NIGHT = '2026-12-23T06:45:00Z';
  for (const lang of ['en', 'ar']) {
    const w = load(lang, NIGHT); const d = w.document; await wait(40);
    const ost = d.getElementById('ost').textContent;
    check(/9:30/.test(ost), `[${lang}] closed topbar shows next opening: "${ost}"`);
    check(!d.getElementById('albar'), `[${lang}] no alert bar at the top`);
    check(!!d.querySelector('.hero .rt1'), `[${lang}] Google rating near the top buttons`);
    check(!!d.querySelector('#mobile details.agd summary'), `[${lang}] areas behind "Choose your area"`);
    d.querySelector('.hero .go.big').click(); await wait(60);
    const b = bots(d).join(' / ');
    check(!/what we offer|هذه خدماتنا/.test(b), `[${lang}] main button: no dangling "what we offer" line`);
    check((d.querySelectorAll('#log .chips .chip').length) >= 5, `[${lang}] main button opens the service menu (${d.querySelectorAll('#log .chips .chip').length} buttons)`);
  }
  // AR phone is isolated left-to-right
  const arHtml = fs.readFileSync(path.join(__dirname, '..', 'ar', 'index.html'), 'utf8');
  check(!/[^\u2066](\(647\) 448-0876)/.test(arHtml), '[ar] every "(647) 448-0876" is shown left-to-right');
  // urgent button, closed
  for (const lang of ['en', 'ar']) {
    const w = load(lang, NIGHT); const d = w.document; await wait(40);
    d.getElementById('fab').click(); await wait(40);
    const first = d.querySelector('#log .chips .chip');
    check(first && /problem|مشكلة/.test(first.textContent), `[${lang}] first menu button is the urgent one: "${first && first.textContent}"`);
    first.click(); await wait(60);
    const b = bots(d).join(' / ');
    check(/9:30/.test(b) && /911/.test(b), `[${lang}] urgent at night says when we open + 911 line`);
    check(!d.querySelector('#log a[href^="tel:"]'), `[${lang}] urgent at night does not push a call to a closed shop`);
    check(!!d.querySelector('#log a[href^="https://wa.me/"]'), `[${lang}] urgent offers WhatsApp`);
  }
  // urgent, open (Thu Dec 24 2026 11:00 Toronto = 16:00 UTC)
  { const w = load('en', '2026-12-24T16:00:00Z'); const d = w.document; await wait(40);
    check(/Open now/.test(d.getElementById('ost').textContent), '[en] open hours: topbar says Open now');
    d.getElementById('fab').click(); await wait(40);
    d.querySelector('#log .chips .chip').click(); await wait(60);
    check(!!d.querySelector('#log a[href^="tel:"]'), '[en] urgent while open shows Call now');
  }
  // Friday prayer break: Fri Dec 25 12:30 Toronto = 17:30 UTC
  { const w = load('en', '2026-12-25T17:30:00Z'); const d = w.document; await wait(40);
    check(/today at 2:00 PM/.test(d.getElementById('ost').textContent), '[en] Friday break: "opens today at 2:00 PM"'); }
  // Saturday after close: Sat Dec 26 17:00 Toronto -> Monday
  { const w = load('ar', '2026-12-26T22:00:00Z'); const d = w.document; await wait(40);
    check(/الاثنين/.test(d.getElementById('ost').textContent), '[ar] Saturday evening: opens Monday: ' + d.getElementById('ost').textContent); }
  // typed "tow" -> urgent; tire help line; booking WhatsApp
  { const w = load('en', NIGHT); const d = w.document; await wait(40);
    d.getElementById('fab').click(); await wait(40);
    d.getElementById('m').value = 'I need a tow, my car broke down';
    d.getElementById('f').dispatchEvent(new w.Event('submit', { cancelable: true })); await wait(60);
    check(/911/.test(bots(d).join(' ')), '[en] typed "tow" goes to the urgent path'); }
  for (const lang of ['en', 'ar']) {
    const w = load(lang, NIGHT); const d = w.document; await wait(40);
    d.querySelector('.card#tires .go').click(); await wait(60);
    check(/Seasonal swap:|التبديل الموسمي:/.test(bots(d).join(' ')), `[${lang}] tires: swap vs changeover explained`);
    const w2 = load(lang, NIGHT); const d2 = w2.document; await wait(40);
    d2.querySelector('.card#book .go').click(); await wait(60);
    const bb = bots(d2).join(' / ');
    check(!/what we offer|هذه خدماتنا/.test(bb), `[${lang}] book card: no dangling line`);
    check(!!d2.querySelector('#log a[href^="https://wa.me/"]') && (lang === 'en' || /الإنجليزية/.test(bb)), `[${lang}] booking offers WhatsApp${lang === 'ar' ? ' and says the page is English' : ''}`);
  }
  console.log(failures ? `\n${failures} check(s) failed.` : '\nAll mystery-shopper checks pass.');
  process.exit(failures ? 1 : 0);
})();
