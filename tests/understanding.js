// M&M chat understanding test: types real customer messages into the chat (test host,
// nothing is saved) and checks the bot routes them to the right place.
// Run: cd tests && node understanding.js   (exit code 1 = something is broken)
const fs = require('fs');
const path = require('path');
const { JSDOM } = require('jsdom');

let failures = 0;
const fail = (m) => { failures++; console.log('  ❌ ' + m); };
const ok = (m) => console.log('  ✅ ' + m);
const wait = (ms) => new Promise((r) => setTimeout(r, ms));

function load(lang) {
  let html = fs.readFileSync(path.join(__dirname, '..', lang, 'index.html'), 'utf8');
  // the page loads /app.js from the server; inline it here so jsdom runs it
  const appJs = fs.readFileSync(path.join(__dirname, '..', 'app.js'), 'utf8');
  html = html.replace(/<script src="\/app\.js[^"]*" defer><\/script>/, () => '<script>' + appJs + '</script>');
  const dom = new JSDOM(html, {
    url: 'https://test.local/' + lang + '/',
    runScripts: 'dangerously',
    pretendToBeVisual: true,
    beforeParse(w) {
      w.fetch = (u) => {
        if (String(u).indexOf('vpic.nhtsa') >= 0) {
          return Promise.resolve({ ok: true, json: () => Promise.resolve({ Results: [{ Make: 'HONDA', ModelYear: '2018', Model: 'Civic' }] }) });
        }
        return Promise.resolve({ ok: true, json: () => Promise.resolve([]), text: () => Promise.resolve('') });
      };
      w.scrollTo = () => {}; w.HTMLElement.prototype.scrollIntoView = () => {};
      w.matchMedia = () => ({ matches: false, addListener() {}, removeListener() {} });
    },
  });
  return dom.window;
}

async function chat(lang, messages) {
  const w = load(lang);
  const d = w.document;
  await wait(30);
  d.getElementById('fab').click();
  await wait(30);
  const log = d.getElementById('log');
  let mark = log.children.length;
  const replies = [];
  for (const m of messages) {
    if (m.startsWith('CLICK:')) {
      const b = [...log.querySelectorAll('.chips .chip')].reverse().find((x) => x.textContent.trim() === m.slice(6));
      if (b) b.click(); else replies.push('(no chip ' + m.slice(6) + ')');
    } else {
      d.getElementById('m').value = m;
      d.getElementById('f').dispatchEvent(new w.Event('submit', { cancelable: true }));
    }
    await wait(60);
    const added = [...log.children].slice(mark);
    mark = log.children.length;
    replies.push(added.filter((e) => e.className === 'b').map((e) => e.textContent.trim()).join(' / ') +
      ' [chips: ' + added.filter((e) => e.className === 'chips').map((e) => e.textContent.trim()).join(', ') + ']');
  }
  return replies;
}

const CASES = [
  // [lang, messages, index of reply to check, must match, must NOT match, label]
  ['en', ['How much is an oil change for a 2018 Honda Civic?'], 0, /name/i, /which part/i, 'oil change goes to service, car taken from the sentence'],
  ['en', ['I need a part', 'can I book for tomorrow morning?'], 1, /book online/i, /which car|year, make/i, 'customer can switch to booking mid-question'],
  ['en', ['start over'], 0, /start over|help you/i, /would love to help/i, 'start over works'],
  ['en', ['my brakes squeak when I stop, 2015 Toyota Corolla'], 0, /name/i, /which part/i, 'brake noise goes to service with car'],
  ['en', ['blah blah something odd'], 0, /leave your number/i, /^$/, 'unknown message offers a callback'],
  ['en', ['blah blah something odd', 'CLICK:Call me about this'], 1, /number/i, /^$/, 'callback path asks for the phone'],
  ['en', ['is the winter check free?'], 0, /free until March 31/i, /^$/, 'winter check question'],
  ['en', ['I need winter tires'], 0, /which one|looking for/i, /which part/i, 'tires go to the tire flow'],
  ['ar', ['السيارة تطلع صوت صفير لما أدوس فرامل'], 0, /سيارتك|السنة/, /يسعدني مساعدتك/, 'Arabic brake noise goes to service'],
  ['ar', ['كم سعر تغيير الزيت لتويوتا كامري 2019'], 0, /اسمك/, /القطعة/, 'Arabic oil change with car'],
  ['ar', ['ابدأ من جديد'], 0, /من جديد/, /^$/, 'Arabic start over'],
  ['ar', ['كلام غير واضح هنا'], 0, /اترك رقمك/, /^$/, 'Arabic unknown message offers a callback'],
  ['en', ['when are you open?'], 0, /Hours/i, /^$/, 'hours still work'],
  ['en', ['CLICK:Free Winter Safety Check'], 0, /free until March 31/i, /^$/, 'winter chip is first and works'],
  ['en', ['I need a part', 'brake pads'], 1, /which car|year, make/i, /^$/, 'brake pads typed in the part flow stays a part request'],
  ['en', ['I need a part', 'oil change'], 1, /which car|year, make/i, /^$/, 'oil change typed in the part flow switches to service'],
  ['en', ['my car makes a grinding noise, VIN 2HGFC2F59JH512345'], 0, /2018 HONDA Civic/i, /^$/, 'VIN inside a sentence is decoded'],
  ['en', ['I need an alternator', '2016 Ford Escape'], 1, /name/i, /^$/, 'part flow still works'],
];

(async () => {
  for (const [lang, msgs, idx, must, mustNot, label] of CASES) {
    const r = await chat(lang, msgs);
    const got = r[idx] || '';
    if (!must.test(got) || (mustNot.source !== '^$' && mustNot.test(got))) fail(`[${lang}] ${label}\n      typed: ${msgs.join(' → ')}\n      bot: ${got.slice(0, 220)}`);
    else ok(`[${lang}] ${label}`);
  }
  console.log(failures ? `\n${failures} problem(s) found.` : '\nAll understanding checks pass.');
  process.exit(failures ? 1 : 0);
})();
