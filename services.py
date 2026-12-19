# Service pages for local search (one short page per service, en + ar), a services hub page
# per language, robots.txt and sitemap.xml. Run by build.py (services.build()).
# Pages live at /en/services/<slug>/ and /ar/services/<slug>/. All internal links are relative
# so the pages also work in a preview copy. Content rules: no prices, no claims that are not
# confirmed by the owner (see DESIGN.md and data/knowledge.json).
import os, json, html as _h
from urllib.parse import quote

SITE = "https://mmautocenter.ca"
K = json.load(open("data/knowledge.json", encoding="utf-8"))
BOOK = K["business"]["booking_url"]
TEL = K["business"]["phone_tel"]
PHONE = K["business"]["phone"]
ADDR = "1765 Shawson Dr, Unit 14, Mississauga, ON L4W 1N8"
MAPS = "https://www.google.com/maps/dir/?api=1&destination=1765+Shawson+Dr+Unit+14+Mississauga+ON"

# slug: {lang: (short name, title tag, meta description, h1, intro, [what we do], [faq (q, a)])}
SERVICES = {
 "oil-change": {
  "en": ("Oil change", "Oil Change in Mississauga | M&M Auto Center",
         "Engine oil and filter change in Mississauga at M&M Auto Center, 1765 Shawson Dr. Tell us your car and we confirm the price before any work.",
         "Oil change in Mississauga",
         "Regular oil and filter changes keep your engine healthy. Tell us your vehicle and we confirm the right oil, the price and a time that suits you.",
         ["Engine oil and filter change for your vehicle", "The oil type your car's maker recommends", "A quick look at fluids, belts and tires while your car is with us", "Price confirmed with you before we start"],
         [("Do I need an appointment?", "Booking ahead is best so your car is ready on time. You can book online any time, call, or send us a WhatsApp message."),
          ("How do I get a price?", "Tell us your vehicle (year, make, model or VIN). We confirm the price and availability before any work.")]),
  "ar": ("تغيير الزيت", "تغيير زيت السيارة في ميسيساجا | إم آند إم أوتو سنتر",
         "تغيير زيت المحرك والفلتر في ميسيساجا لدى إم آند إم أوتو سنتر، 1765 Shawson Dr. أخبرنا بسيارتك ونؤكد لك السعر قبل أي عمل.",
         "تغيير الزيت في ميسيساجا",
         "تغيير الزيت والفلتر بانتظام يحافظ على محرك سيارتك. أخبرنا بسيارتك ونؤكد لك نوع الزيت المناسب والسعر والموعد الذي يناسبك.",
         ["تغيير زيت المحرك والفلتر لسيارتك", "نوع الزيت الذي توصي به الشركة المصنّعة لسيارتك", "نظرة سريعة على السوائل والسيور والإطارات أثناء وجود سيارتك عندنا", "نؤكد لك السعر قبل أن نبدأ"],
         [("هل أحتاج إلى موعد؟", "الأفضل أن تحجز مسبقًا لتكون سيارتك جاهزة في وقتها. يمكنك الحجز أونلاين في أي وقت، أو الاتصال، أو مراسلتنا على واتساب."),
          ("كيف أعرف السعر؟", "أخبرنا بسيارتك (السنة والماركة والموديل أو رقم الشاسيه VIN)، ونؤكد لك السعر والتوفر قبل أي عمل.")]),
 },
 "brakes": {
  "en": ("Brake repair", "Brake Repair in Mississauga | M&M Auto Center",
         "Brake inspection and repair in Mississauga: pads, rotors and brake noises. M&M Auto Center, 1765 Shawson Dr. Price confirmed before any work.",
         "Brake repair in Mississauga",
         "Squealing, grinding, a soft pedal or a brake warning light? Bring your car in and we inspect the brakes, explain what we find and confirm the price before any work.",
         ["Brake inspection", "Brake pads and rotors", "Brake noises, vibration and pulling to one side", "Brake warning lights"],
         [("Is it safe to drive with noisy brakes?", "Brake noise can mean worn parts. If the pedal feels soft or the car pulls hard, do not drive it; call us and we tell you the safest way to get it checked."),
          ("How do I get a price?", "Tell us your vehicle and what you notice. We inspect, then confirm the price with you before any work.")]),
  "ar": ("إصلاح الفرامل", "إصلاح الفرامل في ميسيساجا | إم آند إم أوتو سنتر",
         "فحص وإصلاح الفرامل في ميسيساجا: التيل والديسكات وأصوات الفرامل. إم آند إم أوتو سنتر، 1765 Shawson Dr. نؤكد السعر قبل أي عمل.",
         "إصلاح الفرامل في ميسيساجا",
         "صوت صفير أو احتكاك، أو دواسة فرامل لينة، أو لمبة تحذير الفرامل؟ أحضر سيارتك ونفحص الفرامل ونشرح لك ما نجده ونؤكد السعر قبل أي عمل.",
         ["فحص الفرامل", "تيل الفرامل والديسكات", "أصوات الفرامل والاهتزاز وانحراف السيارة لجهة واحدة", "لمبات تحذير الفرامل"],
         [("هل القيادة آمنة مع صوت في الفرامل؟", "صوت الفرامل قد يعني أن قطعًا تآكلت. إذا كانت الدواسة لينة أو السيارة تنحرف بقوة فلا تقدها، واتصل بنا لنخبرك بأسلم طريقة لفحصها."),
          ("كيف أعرف السعر؟", "أخبرنا بسيارتك وبما تلاحظه، نفحصها ثم نؤكد لك السعر قبل أي عمل.")]),
 },
 "diagnostics": {
  "en": ("Diagnostics & check engine light", "Check Engine Light & Car Diagnostics in Mississauga | M&M Auto Center",
         "Check engine light, warning lights and electrical faults diagnosed in Mississauga. M&M Auto Center, 1765 Shawson Dr. English and Arabic.",
         "Car diagnostics and check engine light in Mississauga",
         "A warning light on the dash, or a fault you cannot explain? We find the cause, explain it in plain words and confirm the price of the repair before any work.",
         ["Check engine light and other warning lights", "Computer diagnosis of fault codes", "Electrical faults: lights, starting and charging problems", "A clear explanation before any repair"],
         [("Can I keep driving with the check engine light on?", "If the light is flashing, or the car runs badly or overheats, stop driving and call us. A steady light still needs checking soon."),
          ("Do you speak Arabic?", "Yes. We serve customers in English and Arabic.")]),
  "ar": ("التشخيص ولمبة المحرك", "لمبة المحرك وفحص السيارة بالكمبيوتر في ميسيساجا | إم آند إم أوتو سنتر",
         "تشخيص لمبة المحرك ولمبات التحذير والأعطال الكهربائية في ميسيساجا. إم آند إم أوتو سنتر، 1765 Shawson Dr. نخدمك بالعربية والإنجليزية.",
         "فحص السيارة بالكمبيوتر ولمبة المحرك في ميسيساجا",
         "لمبة تحذير على الطبلون، أو عطل لا تعرف سببه؟ نكتشف السبب ونشرحه لك بكلام بسيط ونؤكد سعر الإصلاح قبل أي عمل.",
         ["لمبة المحرك (Check Engine) ولمبات التحذير الأخرى", "فحص أكواد الأعطال بالكمبيوتر", "الأعطال الكهربائية: الأنوار ومشاكل التشغيل والشحن", "شرح واضح قبل أي إصلاح"],
         [("هل أستمر في القيادة ولمبة المحرك مضاءة؟", "إذا كانت اللمبة تومض، أو السيارة تعمل بشكل سيئ أو ترتفع حرارتها، فتوقف عن القيادة واتصل بنا. واللمبة الثابتة تحتاج فحصًا قريبًا أيضًا."),
          ("هل تتكلمون العربية؟", "نعم، نخدم عملاءنا بالعربية والإنجليزية.")]),
 },
 "tires": {
  "en": ("Tires & rims", "Tires, Rims & Seasonal Tire Swap in Mississauga | M&M Auto Center",
         "Buy tires or rims, or book a seasonal winter tire swap in Mississauga. M&M Auto Center, 1765 Shawson Dr. Price and stock confirmed with you.",
         "Tires, rims and seasonal tire swap in Mississauga",
         "Need new tires, rims, or your winter tires put on? Tell us your vehicle or tire size and we find options and confirm price and availability with you.",
         ["New tires and rims for your vehicle", "Seasonal swap: winter and summer tires", "Tire changes at your location in Mississauga (mobile service)", "Options for different budgets"],
         [("What do you need from me?", "Your vehicle (year, make, model) or the size written on your tire. We find matching options for you."),
          ("Can you change my tires at home or at work?", "Yes, in Mississauga. Send us a WhatsApp message with your car and location and we confirm timing.")]),
  "ar": ("إطارات وجنوط", "إطارات وجنوط وتبديل إطارات الشتاء في ميسيساجا | إم آند إم أوتو سنتر",
         "شراء إطارات أو جنوط، أو حجز تبديل إطارات الشتاء في ميسيساجا. إم آند إم أوتو سنتر، 1765 Shawson Dr. نؤكد لك السعر والتوفر.",
         "إطارات وجنوط وتبديل موسمي في ميسيساجا",
         "تحتاج إطارات جديدة أو جنوطًا، أو تركيب إطارات الشتاء؟ أخبرنا بسيارتك أو بمقاس الإطار ونجد لك خيارات ونؤكد السعر والتوفر.",
         ["إطارات وجنوط جديدة لسيارتك", "التبديل الموسمي: إطارات الشتاء والصيف", "تبديل الإطارات في موقعك داخل ميسيساجا (خدمة متنقلة)", "خيارات تناسب ميزانيات مختلفة"],
         [("ماذا تحتاجون مني؟", "بيانات سيارتك (السنة والماركة والموديل) أو المقاس المكتوب على الإطار، ونجد لك الخيارات المناسبة."),
          ("هل تبدّلون الإطارات في البيت أو العمل؟", "نعم، داخل ميسيساجا. أرسل لنا على واتساب نوع سيارتك وموقعك ونؤكد لك الموعد.")]),
 },
 "collision": {
  "en": ("Collision & body repair", "Collision & Body Repair in Mississauga | M&M Auto Center",
         "Collision, body and paint repair in Mississauga. We work with all insurance companies. M&M Auto Center, 1765 Shawson Dr.",
         "Collision and body repair in Mississauga",
         "After an accident we repair the body and paint and help with your insurance claim. We work with all insurance companies.",
         ["Body and paint repair after an accident", "Insurance claims: we work with all insurance companies", "Glass replacement", "Towing to our shop in Mississauga"],
         [("Do you work with my insurance company?", "We work with all insurance companies. Tell us your insurer and claim details and we guide you through the next steps."),
          ("Can you tow my car?", "Yes, we tow cars to our shop within Mississauga. Call or send us a WhatsApp message.")]),
  "ar": ("الحوادث والسمكرة", "إصلاح الحوادث والسمكرة والدهان في ميسيساجا | إم آند إم أوتو سنتر",
         "إصلاح الحوادث والسمكرة والدهان في ميسيساجا، ونتعامل مع كل شركات التأمين. إم آند إم أوتو سنتر، 1765 Shawson Dr.",
         "إصلاح الحوادث والسمكرة في ميسيساجا",
         "بعد الحادث نصلح السمكرة والدهان ونساعدك في مطالبة التأمين. نتعامل مع كل شركات التأمين.",
         ["إصلاح السمكرة والدهان بعد الحادث", "مطالبات التأمين: نتعامل مع كل شركات التأمين", "تبديل الزجاج", "سحب السيارة إلى ورشتنا داخل ميسيساجا"],
         [("هل تتعاملون مع شركة التأمين الخاصة بي؟", "نتعامل مع كل شركات التأمين. أخبرنا باسم شركتك وبيانات المطالبة ونرشدك إلى الخطوات التالية."),
          ("هل تسحبون السيارة؟", "نعم، نسحب السيارات إلى ورشتنا داخل ميسيساجا. اتصل بنا أو راسلنا على واتساب.")]),
 },
 "ac": {
  "en": ("A/C service", "Car A/C Repair & Service in Mississauga | M&M Auto Center",
         "Car air conditioning check, service and repair in Mississauga. M&M Auto Center, 1765 Shawson Dr. Price confirmed before any work.",
         "Car A/C service and repair in Mississauga",
         "A/C blowing warm air or making noise? We check the system, find the cause and confirm the price before any work.",
         ["A/C check and service", "Warm air, weak airflow or bad smells", "Leak and fault diagnosis", "Price confirmed before any repair"],
         [("How do I get a price?", "Tell us your vehicle and what the A/C is doing. We check it and confirm the price with you before any work.")]),
  "ar": ("صيانة التكييف", "صيانة وإصلاح تكييف السيارة في ميسيساجا | إم آند إم أوتو سنتر",
         "فحص وصيانة وإصلاح تكييف السيارة في ميسيساجا. إم آند إم أوتو سنتر، 1765 Shawson Dr. نؤكد السعر قبل أي عمل.",
         "صيانة وإصلاح تكييف السيارة في ميسيساجا",
         "التكييف يخرج هواءً ساخنًا أو يصدر صوتًا؟ نفحص النظام ونكتشف السبب ونؤكد لك السعر قبل أي عمل.",
         ["فحص وصيانة التكييف", "هواء ساخن أو ضعيف أو روائح كريهة", "تشخيص التسريب والأعطال", "نؤكد السعر قبل أي إصلاح"],
         [("كيف أعرف السعر؟", "أخبرنا بسيارتك وبما يحدث للتكييف، نفحصه ونؤكد لك السعر قبل أي عمل.")]),
 },
 "battery-mobile-service": {
  "en": ("Battery & mobile service", "Car Battery Replacement & Mobile Service in Mississauga | M&M Auto Center",
         "Car won't start? Battery testing and replacement at our shop or at your location in Mississauga, plus on-site tire changes and towing. M&M Auto Center.",
         "Car battery replacement and mobile service in Mississauga",
         "Car won't start? We test and replace batteries at our shop, or come to you in Mississauga for battery replacement, tire changes and towing to our shop.",
         ["Battery testing and replacement", "Battery replacement at your location in Mississauga", "Tire changes on site and towing to our shop", "Auto glass on site, by prior appointment only"],
         [("Do you come to me?", "Yes, within Mississauga for battery replacement, tire changes and towing. Nearby cities (Brampton, Etobicoke, Oakville, Milton): after 6 PM, by appointment."),
          ("How do I request mobile service?", "Send us a WhatsApp message or a text with your car and location, or call us. We confirm availability and timing.")]),
  "ar": ("البطارية والخدمة المتنقلة", "تبديل بطارية السيارة والخدمة المتنقلة في ميسيساجا | إم آند إم أوتو سنتر",
         "السيارة لا تشتغل؟ فحص وتبديل البطارية في الورشة أو في موقعك داخل ميسيساجا، وتبديل الإطارات في الموقع وسحب السيارة. إم آند إم أوتو سنتر.",
         "تبديل بطارية السيارة والخدمة المتنقلة في ميسيساجا",
         "السيارة لا تشتغل؟ نفحص البطارية ونبدّلها في الورشة، أو نأتي إليك داخل ميسيساجا لتبديل البطارية والإطارات وسحب السيارة إلى ورشتنا.",
         ["فحص البطارية وتبديلها", "تبديل البطارية في موقعك داخل ميسيساجا", "تبديل الإطارات في الموقع وسحب السيارة إلى ورشتنا", "الزجاج في الموقع بموعد مسبق فقط"],
         [("هل تأتون إليّ؟", "نعم، داخل ميسيساجا لتبديل البطارية والإطارات وسحب السيارة. المدن القريبة (برامبتون وإيتوبيكوك وأوكفيل وميلتون): بعد السادسة مساءً وبموعد."),
          ("كيف أطلب الخدمة المتنقلة؟", "أرسل لنا على واتساب أو برسالة نصية نوع سيارتك وموقعك، أو اتصل بنا، ونؤكد لك التوفر والموعد.")]),
 },
 "pre-purchase-inspection": {
  "en": ("Pre-purchase inspection", "Used Car Pre-Purchase Inspection in Mississauga | M&M Auto Center",
         "Buying a used car? Get a pre-purchase inspection in Mississauga before you pay. M&M Auto Center, 1765 Shawson Dr. English and Arabic.",
         "Used car pre-purchase inspection in Mississauga",
         "Buying a used car? We inspect it before you pay and tell you in plain words what we find, so you can decide with confidence.",
         ["Inspection of a used car before you buy it", "Engine, brakes, suspension, tires and body", "Warning lights and fault codes", "A clear explanation of what we find"],
         [("Can you inspect a car I found online?", "Yes. Tell us the car (year, make, model, mileage or VIN) and we arrange a time for the inspection."),
          ("Do you speak Arabic?", "Yes. We serve customers in English and Arabic.")]),
  "ar": ("فحص ما قبل الشراء", "فحص السيارة المستعملة قبل الشراء في ميسيساجا | إم آند إم أوتو سنتر",
         "تشتري سيارة مستعملة؟ افحصها قبل أن تدفع في ميسيساجا. إم آند إم أوتو سنتر، 1765 Shawson Dr. نخدمك بالعربية والإنجليزية.",
         "فحص السيارة المستعملة قبل الشراء في ميسيساجا",
         "تشتري سيارة مستعملة؟ نفحصها قبل أن تدفع ونخبرك بكلام بسيط بما وجدناه، لتقرر وأنت مطمئن.",
         ["فحص السيارة المستعملة قبل شرائها", "المحرك والفرامل والعفشة والإطارات والسمكرة", "لمبات التحذير وأكواد الأعطال", "شرح واضح لما وجدناه"],
         [("هل تفحصون سيارة وجدتها على الإنترنت؟", "نعم. أخبرنا بالسيارة (السنة والماركة والموديل والممشى أو رقم الشاسيه VIN) ونرتب موعدًا للفحص."),
          ("هل تتكلمون العربية؟", "نعم، نخدم عملاءنا بالعربية والإنجليزية.")]),
 },
}

UI = {
 "en": dict(lang="en", dir="ltr", home="Home", services="Services", other="العربية", book="Book online",
            wa="WhatsApp us", call=f"Call {PHONE}", what="What we do", how="How it works",
            how_steps=["Tell us your car (year, make, model or VIN) and what you need.", "We confirm the price and availability with you before any work.", "Book a time that suits you, or bring the car in."],
            faq="Common questions", visit="Visit us", hours="Hours",
            hours_lines=["Monday to Thursday: 9:30 AM to 6:00 PM", "Friday: 9:30 AM to 12:00 PM and 2:00 to 6:00 PM", "Saturday: 9:30 AM to 4:00 PM", "Sunday: Closed"],
            lang_line="We speak English and Arabic.", dirs="Get directions", note="Prices are never final until we confirm them with you.",
            others="Other services", hub_title="Auto Repair Services in Mississauga | M&M Auto Center",
            hub_desc="Auto repair services at M&M Auto Center, 1765 Shawson Dr, Mississauga: oil change, brakes, diagnostics, tires, collision, A/C, batteries and pre-purchase inspections.",
            hub_h1="Our auto repair services in Mississauga", hub_intro="Pick a service to see what we do. We confirm the price and availability with you before any work.",
            wa_msg="Hi M&M Auto Center, I need: {s}. My car: ___"),
 "ar": dict(lang="ar", dir="rtl", home="الرئيسية", services="الخدمات", other="English", book="احجز أونلاين",
            wa="راسلنا على واتساب", call=f"اتصل {PHONE}", what="ماذا نقدّم", how="كيف نعمل",
            how_steps=["أخبرنا بسيارتك (السنة والماركة والموديل أو رقم الشاسيه VIN) وبما تحتاجه.", "نؤكد لك السعر والتوفر قبل أي عمل.", "احجز الوقت المناسب لك، أو أحضر السيارة."],
            faq="أسئلة شائعة", visit="زورونا", hours="مواعيد العمل",
            hours_lines=["الاثنين إلى الخميس: 9:30 صباحًا إلى 6:00 مساءً", "الجمعة: 9:30 صباحًا إلى 12:00 ظهرًا، ثم 2:00 إلى 6:00 مساءً", "السبت: 9:30 صباحًا إلى 4:00 عصرًا", "الأحد: مغلق"],
            lang_line="نتكلم العربية والإنجليزية.", dirs="الاتجاهات على الخريطة", note="الأسعار ليست نهائية حتى نؤكدها لك.",
            others="خدمات أخرى", hub_title="خدمات إصلاح السيارات في ميسيساجا | إم آند إم أوتو سنتر",
            hub_desc="خدمات إصلاح السيارات لدى إم آند إم أوتو سنتر، 1765 Shawson Dr، ميسيساجا: تغيير الزيت والفرامل والتشخيص والإطارات والحوادث والتكييف والبطاريات وفحص ما قبل الشراء.",
            hub_h1="خدمات إصلاح السيارات في ميسيساجا", hub_intro="اختر خدمة لترى ما نقدّمه. نؤكد لك السعر والتوفر قبل أي عمل.",
            wa_msg="مرحبًا إم آند إم أوتو سنتر، أحتاج: {s}. سيارتي: ___"),
}

CSS = """*{box-sizing:border-box}body{margin:0;font-family:system-ui,"Segoe UI",Tahoma,Arial,sans-serif;color:#0B1F3A;background:#F4F6FA;line-height:1.6}
a{color:#16406E}header{background:#0B1F3A;color:#fff;padding:12px 20px;display:flex;justify-content:space-between;align-items:center;gap:12px;flex-wrap:wrap}
header a{color:#fff;text-decoration:none;font-weight:700}header .lt span{color:#FF7A1A}header nav{display:flex;gap:16px;font-size:15px}
.hero{background:linear-gradient(135deg,#0B1F3A,#16406E);color:#fff;padding:32px 20px}.hero>div{max-width:820px;margin:0 auto}
.crumb{font-size:14px;margin:0 0 10px;color:#CBD5E1}.crumb a{color:#CBD5E1}h1{margin:0 0 10px;font-size:30px;line-height:1.2}.hero p{margin:0 0 18px;font-size:17px;color:#E2E8F0}
.cta{display:flex;flex-wrap:wrap;gap:10px}.btn{display:inline-block;padding:12px 18px;border-radius:10px;font-weight:700;text-decoration:none}
.b1{background:#FF7A1A;color:#0B1F3A}.b2{border:1px solid #CBD5E1;color:#fff}.b3{background:#10B981;color:#0B1F3A}
main{max-width:820px;margin:0 auto;padding:24px 20px 40px}section{background:#fff;border-radius:14px;padding:20px;margin:0 0 16px;box-shadow:0 6px 18px #0b1f3a14}
h2{margin:0 0 10px;font-size:21px}ul,ol{margin:0;padding-inline-start:22px}li{margin:4px 0}details{border-top:1px solid #E2E8F0;padding:10px 0}summary{font-weight:700;cursor:pointer}
.note{font-size:14px;color:#475569}.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:10px;list-style:none;padding:0}
.grid a{display:block;background:#F4F6FA;border:1px solid #E2E8F0;border-radius:10px;padding:12px 14px;font-weight:700;text-decoration:none;color:#0B1F3A}
footer{text-align:center;padding:18px;font-size:14px;color:#475569}"""


def _url(lang, slug=None):
    return f"/{lang}/services/" + (f"{slug}/" if slug else "")


def _e(s):
    return _h.escape(s, quote=True)


def _page(lang, title, desc, canon_slug, breadcrumb_name, h1, intro, body, ld, svc_name):
    u = UI[lang]
    other = "ar" if lang == "en" else "en"
    # relative paths: page at /{lang}/services/{slug}/ (depth 3) or hub /{lang}/services/ (depth 2)
    up = "../../../" if canon_slug else "../../"
    home = f"{up}{lang}/"
    hub = "../" if canon_slug else "./"
    other_href = f"{up}{other}/services/" + (f"{canon_slug}/" if canon_slug else "")
    wa = "https://wa.me/16474480876?text=" + quote(u["wa_msg"].format(s=svc_name))
    crumb = f'<a href="{home}">{u["home"]}</a> › <a href="{hub}">{u["services"]}</a>' + (f" › {_e(breadcrumb_name)}" if canon_slug else "")
    return f'''<!doctype html><html lang="{lang}" dir="{u["dir"]}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{_e(title)}</title><meta name="description" content="{_e(desc)}">
<link rel="canonical" href="{SITE}{_url(lang, canon_slug)}"><link rel="alternate" hreflang="en" href="{SITE}{_url("en", canon_slug)}"><link rel="alternate" hreflang="ar" href="{SITE}{_url("ar", canon_slug)}"><link rel="alternate" hreflang="x-default" href="{SITE}{_url("en", canon_slug)}">
<meta property="og:title" content="{_e(title)}"><meta property="og:description" content="{_e(desc)}"><meta property="og:url" content="{SITE}{_url(lang, canon_slug)}"><meta property="og:type" content="website"><meta property="og:image" content="{SITE}/img/family-1952.jpg">
<style>{CSS}</style><script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script></head><body>
<header><a class="lt" href="{home}">M&amp;M <span>Auto Center</span></a><nav><a href="{hub}">{u["services"]}</a><a href="tel:{TEL}">{PHONE}</a><a href="{other_href}">{u["other"]}</a></nav></header>
<div class="hero"><div><p class="crumb">{crumb}</p><h1>{_e(h1)}</h1><p>{_e(intro)}</p>
<div class="cta"><a class="btn b1" href="{_e(BOOK)}" target="_blank" rel="noopener">{u["book"]}</a><a class="btn b3" href="{_e(wa)}" target="_blank" rel="noopener">{u["wa"]}</a><a class="btn b2" href="tel:{TEL}">{u["call"]}</a></div></div></div>
<main>{body}
<section><h2>{u["visit"]}</h2><p><b>M&amp;M Auto Center</b><br>{_e(ADDR)}<br><a href="tel:{TEL}">{PHONE}</a> · <a href="{MAPS}" target="_blank" rel="noopener">{u["dirs"]}</a></p>
<p><b>{u["hours"]}</b></p><ul>{"".join(f"<li>{_e(x)}</li>" for x in u["hours_lines"])}</ul><p>{u["lang_line"]}</p><p class="note">{u["note"]}</p></section>
</main><footer>M&amp;M Auto Center · {_e(ADDR)} · {PHONE}</footer></body></html>'''


def _business():
    return {"@type": "AutoRepair", "name": "M&M Auto Center", "url": SITE + "/", "telephone": "+1-647-448-0876",
            "address": {"@type": "PostalAddress", "streetAddress": "1765 Shawson Dr, Unit 14", "addressLocality": "Mississauga",
                        "addressRegion": "ON", "postalCode": "L4W 1N8", "addressCountry": "CA"}}


def build():
    urls = []
    for lang in ("en", "ar"):
        u = UI[lang]
        # service pages
        for slug, data in SERVICES.items():
            name, title, desc, h1, intro, what, faq = data[lang]
            others = "".join(f'<li><a href="../{s}/">{_e(SERVICES[s][lang][0])}</a></li>' for s in SERVICES if s != slug)
            body = (f'<section><h2>{u["what"]}</h2><ul>{"".join(f"<li>{_e(x)}</li>" for x in what)}</ul></section>'
                    f'<section><h2>{u["how"]}</h2><ol>{"".join(f"<li>{_e(x)}</li>" for x in u["how_steps"])}</ol></section>'
                    f'<section><h2>{u["faq"]}</h2>{"".join(f"<details><summary>{_e(q)}</summary><p>{_e(a)}</p></details>" for q, a in faq)}</section>'
                    f'<section><h2>{u["others"]}</h2><ul class="grid">{others}</ul></section>')
            page_url = SITE + _url(lang, slug)
            ld = {"@context": "https://schema.org", "@graph": [
                {"@type": "Service", "name": name, "serviceType": name, "url": page_url, "areaServed": {"@type": "City", "name": "Mississauga"},
                 "provider": _business(), "description": desc},
                {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]},
                {"@type": "BreadcrumbList", "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": u["home"], "item": f"{SITE}/{lang}/"},
                    {"@type": "ListItem", "position": 2, "name": u["services"], "item": SITE + _url(lang)},
                    {"@type": "ListItem", "position": 3, "name": name, "item": page_url}]}]}
            doc = _page(lang, title, desc, slug, name, h1, intro, body, ld, name)
            d = os.path.join(lang, "services", slug)
            os.makedirs(d, exist_ok=True)
            open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(doc)
            urls.append(_url(lang, slug))
        # hub page
        links = "".join(f'<li><a href="{s}/">{_e(SERVICES[s][lang][0])}</a></li>' for s in SERVICES)
        body = f'<section><h2>{u["services"]}</h2><ul class="grid">{links}</ul></section>'
        ld = {"@context": "https://schema.org", **_business(), "url": SITE + _url(lang)}
        doc = _page(lang, u["hub_title"], u["hub_desc"], None, u["services"], u["hub_h1"], u["hub_intro"], body, ld, u["services"])
        d = os.path.join(lang, "services")
        os.makedirs(d, exist_ok=True)
        open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(doc)
        urls.append(_url(lang))
    # sitemap.xml and robots.txt for the live site
    allu = ["/en/", "/ar/"] + sorted(urls) + ["/privacy-policy/", "/terms/", "/ar/privacy-policy/", "/ar/terms/"]
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + \
         "".join(f"  <url><loc>{SITE}{p}</loc></url>\n" for p in allu) + "</urlset>\n"
    open("sitemap.xml", "w", encoding="utf-8").write(sm)
    open("robots.txt", "w", encoding="utf-8").write(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")


def home_links(lang):
    """Small list of links to the service pages, shown on the home page."""
    u = UI[lang]
    items = "".join(f'<a href="services/{s}/">{_e(SERVICES[s][lang][0])}</a>' for s in SERVICES)
    return f'<section class="svcl" id="svc-pages"><h2>{u["hub_h1"]}</h2><div class="ag">{items}</div></section>'


if __name__ == "__main__":
    build()
