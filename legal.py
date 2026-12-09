# Privacy Policy and Terms of Use pages (en at /privacy-policy/ and /terms/, ar under /ar/).
# Content is plain text with "## " headings and "- " bullets. Run by build.py.
import os, html as _h

UPDATED = {"en": "December 9, 2026", "ar": "9 ديسمبر 2026"}
CONTACT = "info@mmautocenter.ca · (647) 448-0876 · 1765 Shawson Dr, Unit 14, Mississauga, ON L4W 1N8"

PAGES = {
 "privacy-policy": {
  "en": ("Privacy Policy", """
## 1. Who we are
M&M Auto Center ("we", "us") sells auto parts and tires and provides car repair and maintenance services in Mississauga, Ontario. This policy explains how we handle personal information on mmautocenter.ca, our website chatbot, our social media pages and the tools we use to publish content to them.
## 2. What we collect
- Information you give us: your name, phone number, email address, vehicle details and service requests when you book, message us, or use the chatbot.
- Messages: what you send us by website chat, phone, text, WhatsApp, email or social media.
- Technical data: basic data your browser sends (IP address, device and browser type, pages visited), collected through standard website logs and anonymous usage measurement.
## 3. How we use it
- To answer questions, give quotes, book appointments and provide services.
- To contact you about your booking or vehicle.
- To improve our website and services.
- To meet legal, tax and accounting obligations.
We do not sell your personal information.
## 4. Social media publishing tools
We use our own internal tools to publish our business's own posts to our Facebook, Instagram, TikTok and Google Business Profile accounts after a manual review by the owner. These tools access only the accounts we own. They do not collect personal information from other users, and we do not use them to read, store or sell data about people who view or interact with our posts.
## 5. Sharing
We share information only with service providers that help us run the business (for example website hosting, booking and messaging tools, payment processors), only as needed, and with authorities when the law requires it.
## 6. Storage and security
We keep information only as long as needed for the purposes above or as the law requires, and we use reasonable safeguards to protect it. Some providers may store data outside Canada; when they do, it is subject to the laws of that country.
## 7. Your choices
You can ask to see, correct or delete your personal information, or withdraw consent to marketing messages, by contacting info@mmautocenter.ca. We handle personal information in line with Canada's Personal Information Protection and Electronic Documents Act (PIPEDA).
## 8. Changes
We may update this policy. The "last updated" date above shows the latest version.
"""),
  "ar": ("سياسة الخصوصية", """
## 1. من نحن
M&M Auto Center ("نحن") تبيع قطع غيار السيارات والإطارات وتقدم خدمات إصلاح وصيانة السيارات في ميسيساجا، أونتاريو. توضح هذه السياسة كيف نتعامل مع بياناتك الشخصية على موقع mmautocenter.ca وفي المساعد الآلي (الشات) وعلى صفحاتنا في وسائل التواصل الاجتماعي وفي الأدوات التي نستخدمها لنشر المحتوى عليها.
## 2. ما البيانات التي نجمعها
- بيانات تعطيها لنا: اسمك ورقم هاتفك وبريدك الإلكتروني وبيانات سيارتك وطلب الخدمة عندما تحجز أو تراسلنا أو تستخدم الشات.
- الرسائل: ما ترسله لنا عبر شات الموقع أو الهاتف أو الرسائل النصية أو واتساب أو البريد الإلكتروني أو وسائل التواصل.
- بيانات تقنية: بيانات أساسية يرسلها المتصفح (عنوان IP ونوع الجهاز والمتصفح والصفحات التي زرتها) من سجلات الموقع العادية وقياس الاستخدام دون هوية.
## 3. كيف نستخدمها
- للرد على أسئلتك وإعطاء عروض الأسعار وحجز المواعيد وتقديم الخدمة.
- للتواصل معك بخصوص حجزك أو سيارتك.
- لتحسين موقعنا وخدماتنا.
- للالتزام بالمتطلبات القانونية والضريبية والمحاسبية.
نحن لا نبيع بياناتك الشخصية.
## 4. أدوات النشر على وسائل التواصل
نستخدم أدوات داخلية خاصة بنا لنشر منشورات نشاطنا التجاري على حساباتنا في فيسبوك وإنستجرام وتيك توك وGoogle Business Profile بعد مراجعة يدوية من المالك. هذه الأدوات تصل فقط إلى الحسابات التي نملكها، ولا تجمع بيانات شخصية من مستخدمين آخرين، ولا نستخدمها لقراءة أو حفظ أو بيع بيانات من يشاهد منشوراتنا أو يتفاعل معها.
## 5. مشاركة البيانات
نشارك البيانات فقط مع مزودي الخدمات الذين يساعدوننا في تشغيل العمل (مثل استضافة الموقع وأدوات الحجز والمراسلة ومعالجة الدفع) وبالقدر اللازم فقط، ومع الجهات الرسمية عندما يفرض القانون ذلك.
## 6. الحفظ والأمان
نحتفظ بالبيانات فقط طوال المدة اللازمة للأغراض السابقة أو التي يفرضها القانون، ونستخدم وسائل حماية معقولة. قد يحفظ بعض المزودين البيانات خارج كندا، وفي هذه الحالة تخضع لقوانين تلك الدولة.
## 7. حقوقك
يمكنك طلب الاطلاع على بياناتك الشخصية أو تصحيحها أو حذفها، أو إلغاء موافقتك على الرسائل التسويقية، بمراسلة info@mmautocenter.ca. نتعامل مع البيانات الشخصية وفق قانون حماية المعلومات الشخصية والوثائق الإلكترونية الكندي (PIPEDA).
## 8. التعديلات
قد نحدّث هذه السياسة. تاريخ "آخر تحديث" أعلاه يوضح أحدث نسخة.
"""),
 },
 "terms": {
  "en": ("Terms of Use", """
## 1. Acceptance
By using mmautocenter.ca, our chatbot or our social media pages, you agree to these terms.
## 2. Information and prices
We try to keep information, availability and prices on our website and posts accurate. Quotes from the chatbot or our team are estimates until we confirm them for your vehicle. Final prices are confirmed before work starts.
## 3. Bookings
Appointments are confirmed when we confirm them by message or phone. Please let us know if you need to cancel or reschedule.
## 4. Warranty
Parts and tires we sell are covered against manufacturing defects according to the manufacturer's warranty terms. Ask us for the details for your specific product.
## 5. Our content
Text, photos and videos on our website and social media belong to M&M Auto Center or are used with permission. Please don't copy them for commercial use without our permission.
## 6. Third-party platforms
Our social media pages are hosted on third-party platforms (Facebook, Instagram, TikTok, Google). Your use of those platforms is also subject to their own terms and policies.
## 7. Limitation of liability
To the extent the law allows, we are not responsible for indirect losses from using our website or social media content. Nothing here limits rights you have under Ontario consumer protection law.
## 8. Governing law
These terms are governed by the laws of Ontario and the federal laws of Canada that apply there.
## 9. Contact
""" + CONTACT),
  "ar": ("شروط الاستخدام", """
## 1. الموافقة
باستخدامك موقع mmautocenter.ca أو الشات أو صفحاتنا على وسائل التواصل، فأنت توافق على هذه الشروط.
## 2. المعلومات والأسعار
نحرص على أن تكون المعلومات والتوفر والأسعار على موقعنا ومنشوراتنا دقيقة. الأسعار التي يعطيها الشات أو فريقنا تقديرية حتى نؤكدها لسيارتك، ويتم تأكيد السعر النهائي قبل بدء العمل.
## 3. الحجوزات
يكون الموعد مؤكدًا عندما نؤكده لك برسالة أو بالهاتف. من فضلك أبلغنا إذا احتجت إلغاء الموعد أو تغييره.
## 4. الضمان
قطع الغيار والإطارات التي نبيعها مضمونة ضد عيوب الصناعة حسب شروط ضمان الشركة المصنعة. اسألنا عن تفاصيل الضمان للمنتج الخاص بك.
## 5. محتوانا
النصوص والصور والفيديوهات على موقعنا ووسائل التواصل مملوكة لـ M&M Auto Center أو مستخدمة بإذن. من فضلك لا تنسخها لاستخدام تجاري دون إذننا.
## 6. منصات الطرف الثالث
صفحاتنا على وسائل التواصل موجودة على منصات أخرى (فيسبوك وإنستجرام وتيك توك وجوجل). استخدامك لهذه المنصات يخضع أيضًا لشروطها وسياساتها.
## 7. حدود المسؤولية
في الحدود التي يسمح بها القانون، لسنا مسؤولين عن الخسائر غير المباشرة الناتجة عن استخدام موقعنا أو محتوانا على وسائل التواصل. لا شيء هنا يقلل من حقوقك بموجب قانون حماية المستهلك في أونتاريو.
## 8. القانون المطبق
تخضع هذه الشروط لقوانين مقاطعة أونتاريو والقوانين الفيدرالية الكندية المطبقة فيها.
## 9. التواصل
""" + CONTACT),
 },
}
UI = {"en": {"upd": "Last updated", "home": "Home", "other": "العربية", "lang": "en", "dir": "ltr"},
      "ar": {"upd": "آخر تحديث", "home": "الرئيسية", "other": "English", "lang": "ar", "dir": "rtl"}}
LINKS = {"en": {"privacy-policy": "/privacy-policy/", "terms": "/terms/"},
         "ar": {"privacy-policy": "/ar/privacy-policy/", "terms": "/ar/terms/"}}
LABEL = {"en": {"privacy-policy": "Privacy Policy", "terms": "Terms of Use"},
         "ar": {"privacy-policy": "سياسة الخصوصية", "terms": "شروط الاستخدام"}}

def footer_links(lang):
    return " · ".join(f'<a href="{LINKS[lang][p]}">{LABEL[lang][p]}</a>' for p in ("privacy-policy", "terms"))

def _body(text):
    out, ul = [], False
    for ln in text.strip().splitlines():
        ln = ln.strip()
        if not ln: continue
        if ln.startswith("- "):
            if not ul: out.append("<ul>"); ul = True
            out.append(f"<li>{_h.escape(ln[2:])}</li>"); continue
        if ul: out.append("</ul>"); ul = False
        if ln.startswith("## "): out.append(f"<h2>{_h.escape(ln[3:])}</h2>")
        else: out.append(f"<p>{_h.escape(ln)}</p>")
    if ul: out.append("</ul>")
    return "\n".join(out)

CSS = """body{margin:0;font-family:system-ui,-apple-system,Segoe UI,Roboto,"Noto Sans Arabic",Arial,sans-serif;color:#1b2430;background:#f6f7f9;line-height:1.65}
header{background:#0B1F3A;color:#fff;padding:14px 20px;display:flex;justify-content:space-between;align-items:center;gap:12px}
header a{color:#fff;text-decoration:none;font-weight:600}main{max-width:780px;margin:0 auto;padding:28px 20px 48px;background:#fff}
h1{margin:0 0 4px;font-size:28px;color:#0B1F3A}h2{font-size:19px;margin:26px 0 6px;color:#0B1F3A}.upd{color:#5b6573;font-size:14px;margin:0 0 18px}
.biz{font-size:15px;color:#33404f}footer{text-align:center;padding:18px;font-size:14px;color:#5b6573}footer a{color:#0B1F3A}"""

def build():
    for page, langs in PAGES.items():
        for lang, (title, text) in langs.items():
            u, other = UI[lang], ("ar" if lang == "en" else "en")
            path = LINKS[lang][page]
            doc = f'''<!doctype html><html lang="{u["lang"]}" dir="{u["dir"]}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} | M&amp;M Auto Center</title><meta name="description" content="{title} - M&amp;M Auto Center, Mississauga">
<link rel="canonical" href="https://mmautocenter.ca{path}"><link rel="alternate" hreflang="en" href="https://mmautocenter.ca{LINKS["en"][page]}"><link rel="alternate" hreflang="ar" href="https://mmautocenter.ca{LINKS["ar"][page]}">
<style>{CSS}</style></head><body>
<header><a href="/{lang}/">M&amp;M Auto Center · {u["home"]}</a><a href="{LINKS[other][page]}">{u["other"]}</a></header>
<main><h1>{title}</h1><p class="upd">{u["upd"]}: {UPDATED[lang]}</p>
<p class="biz"><b>M&amp;M Auto Center</b><br>{_h.escape(CONTACT)}</p>
{_body(text)}
</main><footer>{footer_links(lang)}</footer></body></html>'''
            d = path.strip("/")
            os.makedirs(d, exist_ok=True)
            open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(doc)

if __name__ == "__main__":
    build()
