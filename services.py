# Service pages (en at /<slug>/, ar at /ar/<slug>/). Run by build.py.
# Content: "## " headings, "- " bullets, "? " question + "= " answer pairs (FAQ). No prices: quote only.
import os, json, html as _h

BASE = "https://mmautocenter.ca"
TEL = "+16474480876"
BOOK = "https://portal.ari.app/booking?FBProject=ARI&shopID=ZM83fAGtsSaZeTPLvxw3cTJLCYq1&version=v.15.9.20"
ADDR = {"en": "1765 Shawson Dr, Unit 14, Mississauga, ON L4W 1N8", "ar": "1765 Shawson Dr, Unit 14, Mississauga, ON L4W 1N8"}
HOURS = {"en": "Mon-Thu 9:30 AM-6:00 PM · Fri 9:30 AM-12:00 PM and 2:00-6:00 PM · Sat 9:30 AM-4:00 PM · Sun closed",
         "ar": "الإثنين-الخميس 9:30 ص - 6:00 م · الجمعة 9:30 ص - 12:00 م و 2:00 - 6:00 م · السبت 9:30 ص - 4:00 م · الأحد مغلق"}

PAGES = {
 "winter-tires": {
  "en": ("Winter Tires in Mississauga", "Winter tires, rims and seasonal tire swaps in Mississauga. Send your tire size or vehicle and we confirm price and availability.", "Winter tires", """
Getting ready for snow and ice? We sell winter tires and rims and do seasonal tire swaps at our shop in Mississauga. Tell us your tire size or your vehicle, and we confirm the price and availability with you before you come in.
## What we offer
- New winter tires for cars, SUVs and light trucks
- Rims, or tires and rims together as a set
- Seasonal swap: we put your winter set on, and your summer set back on in spring
- Tire changeover: mounting and balancing tires on your rims
- On-site tire changes in Mississauga through our mobile service
## What we need for a quote
- Your tire size (for example 205/55R16), found on the side of your current tire, or
- Your vehicle year, make and model, or the 17-character VIN
- For rims, the bolt pattern if you know it
## Warranty
Tires we sell are covered against manufacturing defects according to the manufacturer's warranty terms.
## Common questions
? When should I put winter tires on?
= A common rule in Canada is to switch once temperatures stay around 7°C or colder, because all-season rubber gets hard in the cold. Book early in the fall, before the first snow.
? Do winter tires lower my insurance?
= Many Ontario insurers offer a discount for winter tires. Ask your insurer what applies to your policy.
? Do you post tire prices online?
= No. Prices depend on the size, brand and your vehicle, so we confirm the exact price and availability with you first.
"""),
  "ar": ("إطارات الشتاء في ميسيساجا", "إطارات شتوية وجنوط وتبديل موسمي للإطارات في ميسيساجا. أرسل مقاس الإطار أو بيانات سيارتك ونؤكد لك السعر والتوفر.", "إطارات الشتاء", """
هل تستعد للثلج والجليد؟ نبيع الإطارات الشتوية والجنوط ونقوم بالتبديل الموسمي للإطارات في ورشتنا في ميسيساجا. أرسل لنا مقاس الإطار أو بيانات سيارتك، ونؤكد لك السعر والتوفر قبل حضورك.
## خدماتنا
- إطارات شتوية جديدة للسيارات وسيارات الدفع الرباعي والشاحنات الخفيفة
- جنوط، أو إطارات وجنوط معًا كطقم كامل
- التبديل الموسمي: نركّب الطقم الشتوي، ونعيد الطقم الصيفي في الربيع
- تغيير الإطارات على الجنوط: تركيب وموازنة (balancing)
- تبديل الإطارات في مكانك داخل ميسيساجا عن طريق الخدمة المتنقلة
## نحتاج منك لعرض السعر
- مقاس الإطار (مثلًا 205/55R16) المكتوب على جانب الإطار الحالي، أو
- سنة السيارة والماركة والموديل، أو رقم الشاسيه (VIN) المكوّن من 17 خانة
- للجنوط: نمط المسامير (bolt pattern) إن كنت تعرفه
## الضمان
الإطارات التي نبيعها مضمونة ضد عيوب الصناعة حسب شروط ضمان الشركة المصنعة.
## أسئلة شائعة
? متى أركّب الإطارات الشتوية؟
= القاعدة الشائعة في كندا هي التبديل عندما تستقر الحرارة عند 7 درجات أو أقل، لأن مطاط الإطارات العادية يتصلّب في البرد. احجز مبكرًا في الخريف قبل أول ثلج.
? هل تقلل الإطارات الشتوية سعر التأمين؟
= كثير من شركات التأمين في أونتاريو تقدم خصمًا للإطارات الشتوية. اسأل شركة التأمين عمّا ينطبق على وثيقتك.
? هل تنشرون أسعار الإطارات على الموقع؟
= لا. يختلف السعر حسب المقاس والماركة وسيارتك، لذلك نؤكد لك السعر والتوفر بدقة أولًا.
"""),
 },
 "mobile-service": {
  "en": ("Mobile Car Service in Mississauga", "Mobile battery replacement, on-site tire changes and towing to our shop in Mississauga. Nearby cities after 6 PM by appointment.", "Mobile service", """
Stuck at home or at work? We come to you in Mississauga for battery replacement and tire changes, and we tow your car to our shop when it needs more work.
## What we do on site
- Battery testing and replacement at your location
- Tire changes on site, including winter tire swaps
- Towing to our shop in Mississauga
- Auto glass replacement on site, by prior appointment only
## Where we go
- All of Mississauga, including Port Credit, Streetsville, Meadowvale, Erin Mills, Churchill Meadows, Cooksville, Malton, Clarkson and City Centre
- Nearby cities (Brampton, Etobicoke, Oakville, Milton): after 6 PM, by appointment only
## How to request it
- Send us a WhatsApp message or call with your car and your street or intersection
- We confirm availability, timing and the price with you before we come
## Common questions
? How fast can you come?
= It depends on the time and where you are. Message or call us and we confirm the timing with you right away.
? Can you do glass on the same day?
= Auto glass on site is by prior appointment only, because we need to order the right glass for your car.
"""),
  "ar": ("خدمة السيارات المتنقلة في ميسيساجا", "تبديل البطارية في مكانك، وتغيير الإطارات، وسحب السيارة إلى الورشة في ميسيساجا. المدن القريبة بعد 6 مساءً بموعد.", "الخدمة المتنقلة", """
هل تعطلت سيارتك في البيت أو العمل؟ نأتي إليك في ميسيساجا لتبديل البطارية وتغيير الإطارات، ونسحب السيارة إلى الورشة إذا احتاجت عملًا أكبر.
## ما نقوم به في موقعك
- فحص البطارية وتبديلها في موقعك
- تغيير الإطارات في موقعك، ومنها تركيب الإطارات الشتوية
- سحب السيارة إلى ورشتنا في ميسيساجا
- تبديل الزجاج في موقعك بموعد مسبق فقط
## المناطق
- كل ميسيساجا، ومنها Port Credit و Streetsville و Meadowvale و Erin Mills و Churchill Meadows و Cooksville و Malton و Clarkson و City Centre
- المدن القريبة (Brampton و Etobicoke و Oakville و Milton): بعد الساعة 6 مساءً وبموعد مسبق فقط
## كيف تطلب الخدمة
- أرسل لنا رسالة واتساب أو اتصل بنا، واذكر نوع سيارتك والشارع أو التقاطع
- نؤكد لك التوفر والموعد والسعر قبل أن نأتي
## أسئلة شائعة
? كم تستغرقون للوصول؟
= يعتمد ذلك على الوقت وموقعك. راسلنا أو اتصل بنا ونؤكد لك الموعد فورًا.
? هل يمكن تبديل الزجاج في نفس اليوم؟
= تبديل الزجاج في موقعك بموعد مسبق فقط، لأننا نطلب الزجاج المناسب لسيارتك.
"""),
 },
 "auto-repair": {
  "en": ("Auto Repair and Maintenance in Mississauga", "Oil changes, brakes, diagnostics, A/C, batteries, electrical and collision repair in Mississauga, in English and Arabic.", "Auto repair", """
From an oil change to a check-engine light, we repair and maintain your car at our shop in Mississauga. We speak English and Arabic, and we confirm the price with you before any work starts.
## Our services
- Engine oil and filter change
- Brake inspection and repair
- Diagnostics and check-engine light
- A/C check and service
- Battery testing and replacement
- Electrical faults and repairs
- Collision and body repair, including insurance claims
- Windshield and glass replacement
- Interior and exterior detailing
## How it works
- Tell us what your car needs in the chat, by WhatsApp or by phone, or book online
- We confirm the price and the appointment with you
- We do the work and explain what we did
## Warranty
Parts we sell are covered against manufacturing defects according to the manufacturer's warranty terms.
## Common questions
? What do you need to give me a quote?
= Your vehicle year, make and model, or the 17-character VIN, and a short description of what you need.
? Which languages do you speak?
= English and Arabic.
"""),
  "ar": ("صيانة وإصلاح السيارات في ميسيساجا", "تغيير زيت، فرامل، فحص كمبيوتر، تكييف، بطاريات، كهرباء، وإصلاح حوادث في ميسيساجا، بالعربي والإنجليزي.", "الصيانة والإصلاح", """
من تغيير الزيت إلى ضوء المحرك، نصلح سيارتك ونقوم بصيانتها في ورشتنا في ميسيساجا. نتحدث العربية والإنجليزية، ونؤكد لك السعر قبل بدء أي عمل.
## خدماتنا
- تغيير زيت المحرك والفلتر
- فحص الفرامل وإصلاحها
- الفحص الكمبيوتري وضوء المحرك (Check Engine)
- فحص وصيانة التكييف
- فحص البطارية وتبديلها
- أعطال الكهرباء وإصلاحها
- إصلاح الحوادث والسمكرة، ومعاها مطالبات التأمين
- تبديل الزجاج الأمامي وزجاج السيارة
- تلميع وتنظيف داخلي وخارجي
## كيف نعمل
- أخبرنا بما تحتاجه سيارتك عبر الشات أو واتساب أو الهاتف، أو احجز أونلاين
- نؤكد لك السعر والموعد
- ننجز العمل ونشرح لك ما قمنا به
## الضمان
قطع الغيار التي نبيعها مضمونة ضد عيوب الصناعة حسب شروط ضمان الشركة المصنعة.
## أسئلة شائعة
? ماذا تحتاجون لإعطائي عرض سعر؟
= سنة السيارة والماركة والموديل، أو رقم الشاسيه (VIN) المكوّن من 17 خانة، ووصفًا مختصرًا لما تحتاجه.
? ما اللغات التي تتحدثونها؟
= العربية والإنجليزية.
"""),
 },
 "auto-parts": {
  "en": ("Auto Parts in Mississauga", "Find auto parts and filters for your vehicle in Mississauga. Send your VIN or vehicle and we confirm price and availability.", "Auto parts", """
Looking for a part? Send us your vehicle and what you need, and we find the right part for your car and confirm the price and availability with you.
## What we can find
- Filters, brake parts, batteries and other service parts
- Parts for repairs we do at the shop
- Parts you want to pick up and install yourself
## What we need
- The 17-character VIN, or your vehicle year, make and model
- The part name or a short description. A photo of the old part helps
## Warranty
Parts we sell are covered against manufacturing defects according to the manufacturer's warranty terms.
## Common questions
? Why do you ask for my VIN?
= The VIN tells us the exact engine and trim of your car, so we order the part that fits the first time.
? Can you install the part for me?
= Yes. Book a repair and we install it at our shop.
"""),
  "ar": ("قطع غيار السيارات في ميسيساجا", "قطع غيار وفلاتر لسيارتك في ميسيساجا. أرسل رقم الشاسيه أو بيانات سيارتك ونؤكد لك السعر والتوفر.", "قطع الغيار", """
هل تبحث عن قطعة غيار؟ أرسل لنا بيانات سيارتك وما تحتاجه، ونجد لك القطعة المناسبة ونؤكد لك السعر والتوفر.
## ما يمكننا توفيره
- فلاتر وقطع فرامل وبطاريات وقطع صيانة أخرى
- قطع للإصلاحات التي نقوم بها في الورشة
- قطع تستلمها وتركّبها بنفسك
## ما نحتاجه منك
- رقم الشاسيه (VIN) المكوّن من 17 خانة، أو سنة السيارة والماركة والموديل
- اسم القطعة أو وصفًا مختصرًا لها، وتساعد صورة القطعة القديمة
## الضمان
قطع الغيار التي نبيعها مضمونة ضد عيوب الصناعة حسب شروط ضمان الشركة المصنعة.
## أسئلة شائعة
? لماذا تطلبون رقم الشاسيه؟
= يحدد رقم الشاسيه نوع المحرك والفئة بدقة، فنطلب القطعة المناسبة من المرة الأولى.
? هل يمكنكم تركيب القطعة؟
= نعم. احجز موعد إصلاح ونركّبها لك في الورشة.
"""),
 },
 "pre-purchase-inspection": {
  "en": ("Pre-Purchase Car Inspection in Mississauga", "Buying a used car? We inspect it before you buy, in Mississauga, and explain what we find in English or Arabic.", "Pre-purchase inspection", """
Buying a used car? Bring it to us before you pay. We inspect the car and tell you what we find, so you know what you are buying.
## Why it matters
- Find problems the seller may not mention
- Know about repairs the car will need soon
- Use what we find when you talk about the price
## How it works
- Tell us the car you are thinking of buying (year, make, model or VIN)
- Book a time and bring the car to our shop in Mississauga
- We inspect it and explain the results in English or Arabic
## Our background
Our family has been in the car business since 1952, and we have been a licensed used car dealer since 2011.
## Common questions
? Can the seller bring the car?
= Yes. The buyer or the seller can bring it. We explain the results to you.
? How much does it cost?
= Message or call us with the car and we confirm the price before you book.
"""),
  "ar": ("فحص السيارة قبل الشراء في ميسيساجا", "هل ستشتري سيارة مستعملة؟ نفحصها قبل الشراء في ميسيساجا، ونشرح لك النتيجة بالعربية أو الإنجليزية.", "فحص قبل الشراء", """
هل ستشتري سيارة مستعملة؟ أحضرها لنا قبل أن تدفع. نفحص السيارة ونخبرك بما وجدناه، لتعرف ما الذي تشتريه.
## لماذا هو مهم
- تكتشف مشكلات قد لا يذكرها البائع
- تعرف الإصلاحات التي ستحتاجها السيارة قريبًا
- تستخدم نتيجة الفحص عند التفاوض على السعر
## كيف نعمل
- أخبرنا بالسيارة التي تنوي شراءها (السنة والماركة والموديل أو رقم الشاسيه)
- احجز موعدًا وأحضر السيارة إلى ورشتنا في ميسيساجا
- نفحصها ونشرح لك النتيجة بالعربية أو الإنجليزية
## خبرتنا
عائلتنا في مجال السيارات منذ 1952، ونحن تاجر سيارات مستعملة مرخّص منذ 2011.
## أسئلة شائعة
? هل يمكن للبائع إحضار السيارة؟
= نعم، يمكن للمشتري أو البائع إحضارها، ونشرح لك النتيجة.
? كم تكلفة الفحص؟
= راسلنا أو اتصل بنا بنوع السيارة ونؤكد لك السعر قبل الحجز.
"""),
 },
}
ORDER = list(PAGES)

UI = {"en": {"home": "Home", "other": "العربية", "lang": "en", "dir": "ltr", "book": "Book online", "wa": "WhatsApp us", "call": "Call (647) 448-0876",
             "more": "Our services", "hours": "Hours", "addr": "Address", "faq": "Common questions", "wamsg": "Hi M&M Auto Center, I have a question about: "},
      "ar": {"home": "الرئيسية", "other": "English", "lang": "ar", "dir": "rtl", "book": "احجز أونلاين", "wa": "راسلنا واتساب", "call": "اتصل \u2066(647) 448-0876\u2069",
             "more": "خدماتنا", "hours": "المواعيد", "addr": "العنوان", "faq": "أسئلة شائعة", "wamsg": "مرحبًا M&M Auto Center، عندي سؤال عن: "}}

def link(lang, slug): return f"/{slug}/" if lang == "en" else f"/ar/{slug}/"

def footer_links(lang):
    return " · ".join(f'<a href="{link(lang, s)}">{PAGES[s][lang][2]}</a>' for s in ORDER)

def _body(text, lang):
    out, ul, faq, q = [], False, [], None
    for ln in text.strip().splitlines():
        ln = ln.strip()
        if not ln: continue
        if ln.startswith("- "):
            if not ul: out.append("<ul>"); ul = True
            out.append(f"<li>{_h.escape(ln[2:])}</li>"); continue
        if ul: out.append("</ul>"); ul = False
        if ln.startswith("## "): out.append(f"<h2>{_h.escape(ln[3:])}</h2>")
        elif ln.startswith("? "): q = ln[2:]
        elif ln.startswith("= "):
            faq.append((q, ln[2:]))
            out.append(f"<details><summary>{_h.escape(q)}</summary><p>{_h.escape(ln[2:])}</p></details>")
        else: out.append(f"<p>{_h.escape(ln)}</p>")
    if ul: out.append("</ul>")
    return "\n".join(out), faq

CSS = """body{margin:0;font-family:system-ui,-apple-system,Segoe UI,Roboto,"Noto Sans Arabic",Arial,sans-serif;color:#1b2430;background:#f6f7f9;line-height:1.65}
header{background:#0B1F3A;color:#fff;padding:14px 20px;display:flex;justify-content:space-between;align-items:center;gap:12px}
header a{color:#fff;text-decoration:none;font-weight:600}main{max-width:780px;margin:0 auto;padding:28px 20px 40px;background:#fff}
h1{margin:0 0 10px;font-size:28px;color:#0B1F3A;line-height:1.25}h2{font-size:20px;margin:28px 0 8px;color:#0B1F3A}
.cta{display:flex;flex-wrap:wrap;gap:10px;margin:18px 0 6px}.cta a{display:inline-block;padding:11px 16px;border-radius:10px;background:#0B1F3A;color:#fff;text-decoration:none;font-weight:600}
.cta a.wa{background:#1f8f4e}.cta a.alt{background:#fff;color:#0B1F3A;border:2px solid #0B1F3A}
details{border:1px solid #e3e6ea;border-radius:10px;padding:10px 14px;margin:8px 0}summary{cursor:pointer;font-weight:600}
.biz{background:#f6f7f9;border-radius:10px;padding:14px 16px;margin-top:28px;font-size:15px}.more{margin-top:22px;font-size:15px}.more a{color:#0B1F3A}
footer{text-align:center;padding:18px;font-size:14px;color:#5b6573}footer a{color:#0B1F3A}"""

def build():
    import urllib.parse as up
    for slug in ORDER:
        for lang in ("en", "ar"):
            title, desc, short, text = PAGES[slug][lang]
            u, other = UI[lang], ("ar" if lang == "en" else "en")
            path, body_faq = link(lang, slug), _body(text, lang)
            body, faq = body_faq
            url = BASE + path
            wa = "https://wa.me/16474480876?text=" + up.quote(u["wamsg"] + short)
            ld = [{"@context": "https://schema.org", "@type": "Service", "name": title, "serviceType": short, "description": desc, "url": url,
                   "areaServed": [{"@type": "City", "name": n} for n in ["Mississauga", "Brampton", "Oakville", "Milton", "Etobicoke"]],
                   "provider": {"@type": "AutoRepair", "name": "M&M Auto Center", "url": BASE + "/" + lang + "/", "telephone": "+1-647-448-0876",
                                "address": {"@type": "PostalAddress", "streetAddress": "1765 Shawson Dr, Unit 14", "addressLocality": "Mississauga",
                                            "addressRegion": "ON", "postalCode": "L4W 1N8", "addressCountry": "CA"}}},
                  {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
                      {"@type": "ListItem", "position": 1, "name": u["home"], "item": BASE + "/" + lang + "/"},
                      {"@type": "ListItem", "position": 2, "name": short, "item": url}]}]
            if faq:
                ld.append({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
                    {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]})
            others = " · ".join(f'<a href="{link(lang, s)}">{PAGES[s][lang][2]}</a>' for s in ORDER if s != slug)
            doc = f'''<!doctype html><html lang="{u["lang"]}" dir="{u["dir"]}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{_h.escape(title)} | M&amp;M Auto Center</title><meta name="description" content="{_h.escape(desc)}">
<link rel="canonical" href="{url}"><link rel="alternate" hreflang="en" href="{BASE}{link("en", slug)}"><link rel="alternate" hreflang="ar" href="{BASE}{link("ar", slug)}"><link rel="alternate" hreflang="x-default" href="{BASE}{link("en", slug)}">
<meta property="og:type" content="website"><meta property="og:site_name" content="M&amp;M Auto Center"><meta property="og:title" content="{_h.escape(title)}"><meta property="og:description" content="{_h.escape(desc)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{BASE}/img/family-1952.jpg"><meta name="twitter:card" content="summary_large_image">
<style>{CSS}</style>{"".join('<script type="application/ld+json">' + json.dumps(x, ensure_ascii=False) + '</script>' for x in ld)}</head><body>
<header><a href="/{lang}/">M&amp;M Auto Center · {u["home"]}</a><a href="{link(other, slug)}">{u["other"]}</a></header>
<main><h1>{_h.escape(title)}</h1>
{body}
<div class="cta"><a href="{BOOK}" target="_blank" rel="noopener">{u["book"]}</a><a class="wa" href="{wa}" target="_blank" rel="noopener">{u["wa"]}</a><a class="alt" href="tel:{TEL}">{u["call"]}</a></div>
<div class="biz"><b>M&amp;M Auto Center</b><br>{u["addr"]}: {ADDR[lang]}<br>{u["hours"]}: {HOURS[lang]}</div>
<p class="more"><b>{u["more"]}:</b> {others}</p>
</main><footer>{footer_links(lang)}</footer></body></html>'''
            d = path.strip("/")
            os.makedirs(d, exist_ok=True)
            open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(doc)

if __name__ == "__main__":
    build()
