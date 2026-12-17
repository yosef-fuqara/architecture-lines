"""The accessibility statement and the privacy note (Hebrew, with a short English version below)."""
import seo

PAGE = '''<!DOCTYPE html>
<html lang="he" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} – קווי הנדסה</title>
<meta name="robots" content="index, follow">
<meta name="description" content="{desc}">
{canon}
<link rel="icon" href="./favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="./fonts/fonts.css">
<style>
@view-transition{{navigation:auto}}::view-transition-old(root){{animation:.35s cubic-bezier(.4,0,.2,1) both vtOut}}::view-transition-new(root){{animation:.5s cubic-bezier(.16,1,.3,1) both vtIn}}@keyframes vtOut{{to{{opacity:0}}}}@keyframes vtIn{{from{{opacity:0}}}}
main{{animation:pgIn .6s cubic-bezier(.16,1,.3,1) both}}@keyframes pgIn{{from{{opacity:0;transform:translateY(14px)}}}}
body{{margin:0;background:#fff;color:#111;font:400 18px/1.6 "Heebo","Inter Tight",system-ui,sans-serif}}
main{{max-width:760px;margin:0 auto;padding:56px 22px 80px}}
a{{color:#111}} a:hover{{color:#E0502A}} :focus-visible{{outline:2px solid #E0502A;outline-offset:3px}}
.back{{display:inline-block;margin-bottom:40px;color:#6a6a6a;text-decoration:none}}
h1{{font-weight:500;font-size:clamp(34px,5vw,52px);line-height:1.1;letter-spacing:-.02em;margin:0 0 12px}}
h2{{font-weight:500;font-size:24px;margin:40px 0 8px}}
.date{{color:#6a6a6a;margin:0 0 32px}}
ul{{padding-inline-start:22px}} li{{margin:4px 0}}
section[lang=en]{{direction:ltr;text-align:left;margin-top:64px;padding-top:32px;border-top:1px solid #e5e5e5;font-family:"Inter Tight",system-ui,sans-serif}}
</style>
</head>
<body>
<main>
<a class="back" href="./">&#8594; חזרה לאתר</a>
{body}
</main>
<script>(function(){{var b=document.querySelector('.back');try{{var r=document.referrer&&new URL(document.referrer);if(r&&r.origin===location.origin&&history.length>1)b.addEventListener('click',function(e){{e.preventDefault();history.back();}});}}catch(e){{}}}})();</script>
</body>
</html>
'''

CONTACT = '''<ul>
<li>ראיד פוקרא, רכז הנגישות: <a href="tel:+972505763819" dir="ltr">050-576-3819</a></li>
<li>טלפון המשרד: <a href="tel:+97286235020" dir="ltr">08-623-5020</a></li>
<li>דוא״ל: <a href="mailto:rfuqara@gmail.com" dir="ltr">rfuqara@gmail.com</a></li>
<li>כתובת: רחוב הפלמ״ח 72, באר שבע</li>
</ul>'''

ACCESS = '''<h1>הצהרת נגישות</h1>
<p class="date">עודכנה בדצמבר 2026</p>
<p>אנחנו ב״קווי הנדסה״ רוצים שכל אחד יוכל להשתמש באתר בקלות, גם אנשים עם מוגבלות. האתר הותאם בהתאם לתקנות שוויון זכויות לאנשים עם מוגבלות (התאמות נגישות לשירות), התשע״ג–2013, ולתקן הישראלי ת״י 5568, המבוסס על הנחיות WCAG 2.0 ברמה AA.</p>
<h2>מה עשינו באתר</h2>
<ul>
<li>אפשר לנווט באתר במקלדת. הקישורים והכפתורים מסומנים במסגרת כשמגיעים אליהם.</li>
<li>האתר זמין בעברית, ערבית, אנגלית ורוסית, וכל שפה מוצגת בכיוון הקריאה שלה.</li>
<li>לתמונות יש טקסט חלופי, וצבעי הטקסט עומדים ביחס הניגודיות הנדרש.</li>
<li>כשבמערכת ההפעלה מוגדר ״הפחתת תנועה״, האנימציות באתר מבוטלות.</li>
<li>הסרטונים באתר שקטים, בלי דיבור ובלי מידע שצריך לשמוע.</li>
<li>האתר מתאים את עצמו למחשב, לטאבלט ולטלפון, ואפשר להגדיל את הטקסט בדפדפן.</li>
</ul>
<h2>מה עדיין לא מושלם</h2>
<p>האתר משתמש באנימציות ובמעברים בין עמודים. בדקנו אותו בעצמנו, אבל ייתכן שיש חלקים שעדיין לא נגישים במלואם. אם נתקלתם בבעיה, נשמח לשמוע ולתקן.</p>
<h2>נגישות המשרדים</h2>
<p>למידע על הנגישות הפיזית של המשרדים בבאר שבע ובבועינה נוג׳ידאת, ועל התאמות לפגישה, פנו אלינו לפני ההגעה ונשמח לעזור.</p>
<h2>פנייה בנושא נגישות</h2>
{contact}
<section lang="en">
<h2>Accessibility statement</h2>
<p>Architecture Lines wants everyone to be able to use this site. It was built to follow the Israeli accessibility regulations (2013) and Israeli Standard 5568, based on WCAG 2.0 level AA: keyboard navigation with visible focus, text alternatives for images, sufficient colour contrast, no animation when the system asks for reduced motion, and silent videos. If something does not work for you, please contact Raed Fuqara at +972-50-576-3819 or rfuqara@gmail.com and we will fix it.</p>
</section>'''

PRIVACY = '''<h1>פרטיות</h1>
<p class="date">עודכן בדצמבר 2026</p>
<p>האתר של ״קווי הנדסה״ הוא אתר תדמית. אין בו טפסים, הרשמה או אזור אישי, והוא לא אוסף מכם פרטים אישיים.</p>
<h2>עוגיות ומעקב</h2>
<p>האתר לא משתמש בעוגיות (Cookies), בכלי סטטיסטיקה או בפרסום ממוקד. הגופנים והקבצים נטענים מהשרת של האתר עצמו, ולא משירותים חיצוניים.</p>
<p>הדפדפן שלכם שומר רק שני דברים קטנים, וזה נשאר אצלכם במכשיר: את השפה שבחרתם, ואת העובדה שכבר ראיתם את אנימציית הפתיחה בביקור הנוכחי.</p>
<h2>כשאתם פונים אלינו</h2>
<p>אם תפנו אלינו בוואטסאפ, בטלפון או בדוא״ל, נשתמש בפרטים שתמסרו רק כדי לחזור אליכם ולטפל בפנייה. לא נמסור אותם לאחרים. השימוש בוואטסאפ ובשירותי הדוא״ל כפוף גם למדיניות הפרטיות של החברות שמפעילות אותם.</p>
<h2>אחסון האתר</h2>
<p>האתר מאוחסן אצל חברת Vercel. כמו כל שרת אינטרנט, היא רושמת נתונים טכניים בסיסיים, כמו כתובת IP וזמן הביקור, לצורך אבטחה ותפעול.</p>
<h2>שאלות</h2>
{contact}
<section lang="en">
<h2>Privacy</h2>
<p>This is a brochure site: it has no forms or accounts and does not collect personal data. It uses no cookies, analytics or ads, and loads its fonts and files from its own server. Your browser keeps only your chosen language and whether you have already seen the opening animation. If you contact us by WhatsApp, phone or email, we use your details only to reply. The site is hosted by Vercel, which keeps basic technical logs (such as IP address) for security.</p>
</section>'''


def build():
    site = seo.SITE.rstrip('/')
    out = {}
    for f, title, desc, body in [
        ('accessibility.html', 'הצהרת נגישות', 'הצהרת הנגישות של משרד האדריכלות והנדסה קווי הנדסה, באר שבע.', ACCESS),
        ('privacy.html', 'פרטיות', 'מדיניות הפרטיות של אתר קווי הנדסה: בלי עוגיות, בלי מעקב ובלי איסוף פרטים.', PRIVACY),
    ]:
        canon = f'<link rel="canonical" href="{site}/{f}">' if site else ''
        out[f] = PAGE.format(title=title, desc=desc, canon=canon, body=body.format(contact=CONTACT))
    return out
