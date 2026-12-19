"""The accessibility statement and the privacy note, one version per language (shown inside the site)."""

def contact(l):
    L = {
        'he': ('ראיד פוקרא, רכז הנגישות', 'טלפון המשרד', 'דוא״ל', 'כתובת', 'רחוב הפלמ״ח 72, באר שבע'),
        'en': ('Raed Fuqara, accessibility coordinator', 'Office', 'Email', 'Address', '72 HaPalmach St., Be’er Sheva'),
        'ar': ('رائد فقرا، منسّق إتاحة الوصول', 'هاتف المكتب', 'البريد الإلكتروني', 'العنوان', 'شارع هبلماح 72، بئر السبع'),
        'ru': ('Раэд Фукара, координатор по доступности', 'Офис', 'Эл. почта', 'Адрес', 'ул. ха-Пальмах, 72, Беэр-Шева'),
    }[l]
    return (f'<ul><li>{L[0]}: <a href="tel:+972505763819" dir="ltr">050-576-3819</a></li>'
            f'<li>{L[1]}: <a href="tel:+97286235020" dir="ltr">08-623-5020</a></li>'
            f'<li>{L[2]}: <a href="mailto:rfuqara@gmail.com" dir="ltr">rfuqara@gmail.com</a></li>'
            f'<li>{L[3]}: <a href="{WAZE}" target="_blank" rel="noopener">{L[4]}</a></li></ul>')


# the office address opens in Waze (the app on a phone, the website elsewhere)
WAZE = 'https://waze.com/ul?q=' + __import__('urllib.parse').parse.quote('הפלמ"ח 72 באר שבע') + '&amp;navigate=yes'


ACC = {
'he': '''<h2>הצהרת נגישות</h2><p class="lv-date">עודכנה בדצמבר 2026</p>
<p>אנחנו ב״קווי הנדסה״ רוצים שכל אחד יוכל להשתמש באתר בקלות, גם אנשים עם מוגבלות. האתר הותאם בהתאם לתקנות שוויון זכויות לאנשים עם מוגבלות (התאמות נגישות לשירות), התשע״ג–2013, ולתקן הישראלי ת״י 5568, המבוסס על הנחיות WCAG 2.0 ברמה AA.</p>
<h3>מה עשינו באתר</h3><ul>
<li>אפשר לנווט באתר במקלדת. הקישורים והכפתורים מסומנים במסגרת כשמגיעים אליהם.</li>
<li>האתר זמין בעברית, ערבית, אנגלית ורוסית, וכל שפה מוצגת בכיוון הקריאה שלה.</li>
<li>לתמונות יש טקסט חלופי, וצבעי הטקסט עומדים ביחס הניגודיות הנדרש.</li>
<li>כשבמערכת ההפעלה מוגדר ״הפחתת תנועה״, האנימציות באתר מבוטלות.</li>
<li>הסרטונים באתר שקטים, בלי דיבור ובלי מידע שצריך לשמוע.</li>
<li>האתר מתאים את עצמו למחשב, לטאבלט ולטלפון, ואפשר להגדיל את הטקסט בדפדפן.</li></ul>
<h3>מה עדיין לא מושלם</h3><p>האתר משתמש באנימציות ובמעברים בין עמודים. בדקנו אותו בעצמנו, אבל ייתכן שיש חלקים שעדיין לא נגישים במלואם. אם נתקלתם בבעיה, נשמח לשמוע ולתקן.</p>
<h3>נגישות המשרדים</h3><p>למידע על הנגישות הפיזית של המשרדים בבאר שבע ובבועינה נוג׳ידאת, ועל התאמות לפגישה, פנו אלינו לפני ההגעה ונשמח לעזור.</p>
<h3>פנייה בנושא נגישות</h3>''',
'en': '''<h2>Accessibility statement</h2><p class="lv-date">Updated December 2026</p>
<p>At Architecture Lines we want everyone, including people with disabilities, to be able to use this site easily. It was adapted under the Israeli Equal Rights for Persons with Disabilities (Accessibility Adjustments for Service) Regulations, 2013, and Israeli Standard 5568, which is based on WCAG 2.0 level AA.</p>
<h3>What we did</h3><ul>
<li>The site can be used with a keyboard; links and buttons show a clear outline when they are reached.</li>
<li>It is available in Hebrew, Arabic, English and Russian, each in its own reading direction.</li>
<li>Images have text alternatives, and text colours meet the required contrast.</li>
<li>When the system is set to reduce motion, the animations are turned off.</li>
<li>The videos are silent, with no speech or information you need to hear.</li>
<li>The site adapts to computers, tablets and phones, and text can be enlarged in the browser.</li></ul>
<h3>What is not perfect yet</h3><p>The site uses animation and transitions between pages. We tested it ourselves, but some parts may not yet be fully accessible. If you run into a problem, please tell us and we will fix it.</p>
<h3>Our offices</h3><p>For information on the physical accessibility of our offices in Be’er Sheva and Bu’eine Nujeidat, or on arrangements for a meeting, please contact us before you come and we will be glad to help.</p>
<h3>Contact about accessibility</h3>''',
'ar': '''<h2>بيان إتاحة الوصول</h2><p class="lv-date">حُدِّث في كانون الأول 2026</p>
<p>نريد في Architecture Lines أن يتمكّن الجميع من استخدام الموقع بسهولة، بمن فيهم الأشخاص ذوو الإعاقة. جرى ملاءمة الموقع وفق أنظمة المساواة في الحقوق للأشخاص ذوي الإعاقة (ملاءمات إتاحة الوصول للخدمة) لسنة 2013، والمعيار الإسرائيلي 5568 المبني على إرشادات WCAG 2.0 بمستوى AA.</p>
<h3>ما قمنا به</h3><ul>
<li>يمكن تصفّح الموقع بلوحة المفاتيح، وتظهر حول الروابط والأزرار حدود واضحة عند الوصول إليها.</li>
<li>الموقع متاح بالعبرية والعربية والإنجليزية والروسية، وكل لغة تُعرض باتجاه قراءتها.</li>
<li>للصور نص بديل، وألوان النص تفي بنسبة التباين المطلوبة.</li>
<li>عند تفعيل «تقليل الحركة» في النظام، تتوقف الحركات في الموقع.</li>
<li>مقاطع الفيديو صامتة، بلا كلام ولا معلومات تحتاج إلى سماعها.</li>
<li>يتلاءم الموقع مع الحاسوب والجهاز اللوحي والهاتف، ويمكن تكبير النص في المتصفح.</li></ul>
<h3>ما لم يكتمل بعد</h3><p>يستخدم الموقع حركات وانتقالات بين الصفحات. فحصناه بأنفسنا، لكن قد تكون هناك أجزاء غير متاحة بالكامل بعد. إن واجهتم مشكلة، يسعدنا أن نسمع منكم ونصلحها.</p>
<h3>إتاحة المكاتب</h3><p>للاستفسار عن إتاحة الوصول في مكتبينا في بئر السبع وبعينة نجيدات، أو عن ترتيبات خاصة للاجتماع، تواصلوا معنا قبل الوصول ويسعدنا أن نساعد.</p>
<h3>للتواصل بشأن إتاحة الوصول</h3>''',
'ru': '''<h2>Заявление о доступности</h2><p class="lv-date">Обновлено в декабре 2026</p>
<p>Мы в Architecture Lines хотим, чтобы сайтом мог легко пользоваться каждый, в том числе люди с ограниченными возможностями. Сайт адаптирован в соответствии с израильскими Правилами о равных правах людей с инвалидностью (адаптация услуг) 2013 года и израильским стандартом 5568, основанным на WCAG 2.0 уровня AA.</p>
<h3>Что мы сделали</h3><ul>
<li>Сайтом можно пользоваться с клавиатуры; ссылки и кнопки выделяются рамкой при переходе к ним.</li>
<li>Сайт доступен на иврите, арабском, английском и русском, каждый язык — в своём направлении чтения.</li>
<li>У изображений есть текстовые описания, цвета текста соответствуют требуемому контрасту.</li>
<li>Если в системе включено «уменьшение движения», анимации отключаются.</li>
<li>Видео на сайте без звука, в них нет речи или информации, которую нужно услышать.</li>
<li>Сайт подстраивается под компьютер, планшет и телефон, текст можно увеличить в браузере.</li></ul>
<h3>Что ещё не идеально</h3><p>На сайте есть анимации и переходы между страницами. Мы проверили его сами, но некоторые части могут быть доступны не полностью. Если вы столкнулись с проблемой, сообщите нам, и мы её исправим.</p>
<h3>Доступность офисов</h3><p>Чтобы узнать о физической доступности наших офисов в Беэр-Шеве и Буэйне-Нуджейдате или договориться об условиях встречи, свяжитесь с нами заранее — мы будем рады помочь.</p>
<h3>Обращения по вопросам доступности</h3>''',
}

PRIV = {
'he': '''<h2>פרטיות</h2><p class="lv-date">עודכן בדצמבר 2026</p>
<p>האתר של ״קווי הנדסה״ הוא אתר תדמית. אין בו טפסים, הרשמה או אזור אישי, והוא לא אוסף מכם פרטים אישיים.</p>
<h3>עוגיות ומעקב</h3><p>האתר לא משתמש בעוגיות (Cookies), בכלי סטטיסטיקה או בפרסום ממוקד. הגופנים והקבצים נטענים מהשרת של האתר עצמו, ולא משירותים חיצוניים.</p>
<p>הדפדפן שלכם שומר רק שני דברים קטנים, וזה נשאר אצלכם במכשיר: את השפה שבחרתם, ואת העובדה שכבר ראיתם את אנימציית הפתיחה בביקור הנוכחי.</p>
<h3>כשאתם פונים אלינו</h3><p>אם תפנו אלינו בוואטסאפ, בטלפון או בדוא״ל, נשתמש בפרטים שתמסרו רק כדי לחזור אליכם ולטפל בפנייה. לא נמסור אותם לאחרים. השימוש בוואטסאפ ובשירותי הדוא״ל כפוף גם למדיניות הפרטיות של החברות שמפעילות אותם.</p>
<h3>אחסון האתר</h3><p>האתר מאוחסן אצל חברת Vercel. כמו כל שרת אינטרנט, היא רושמת נתונים טכניים בסיסיים, כמו כתובת IP וזמן הביקור, לצורך אבטחה ותפעול.</p>
<h3>שאלות</h3>''',
'en': '''<h2>Privacy</h2><p class="lv-date">Updated December 2026</p>
<p>The Architecture Lines website is a studio portfolio. It has no forms, sign-up or personal area, and it does not collect personal details from you.</p>
<h3>Cookies and tracking</h3><p>The site uses no cookies, analytics or targeted advertising. Its fonts and files load from the site’s own server, not from outside services.</p>
<p>Your browser keeps only two small things, and they stay on your device: the language you chose, and that you have already seen the opening animation during this visit.</p>
<h3>When you contact us</h3><p>If you contact us by WhatsApp, phone or email, we use the details you give us only to reply and handle your request. We do not pass them on. WhatsApp and email services are also subject to the privacy policies of the companies that run them.</p>
<h3>Hosting</h3><p>The site is hosted by Vercel. Like any web server, it records basic technical data, such as IP address and time of visit, for security and operation.</p>
<h3>Questions</h3>''',
'ar': '''<h2>الخصوصية</h2><p class="lv-date">حُدِّثت في كانون الأول 2026</p>
<p>موقع Architecture Lines هو موقع تعريفي بالمكتب. لا توجد فيه نماذج أو تسجيل أو منطقة شخصية، ولا يجمع منكم أي معلومات شخصية.</p>
<h3>ملفات تعريف الارتباط والتتبّع</h3><p>لا يستخدم الموقع ملفات تعريف الارتباط (Cookies) ولا أدوات إحصاء ولا إعلانات موجّهة. تُحمَّل الخطوط والملفات من خادم الموقع نفسه، لا من خدمات خارجية.</p>
<p>يحفظ متصفّحكم أمرين صغيرين فقط، ويبقيان على جهازكم: اللغة التي اخترتموها، وأنكم شاهدتم حركة الافتتاح في هذه الزيارة.</p>
<h3>عندما تتواصلون معنا</h3><p>إذا تواصلتم معنا عبر واتساب أو الهاتف أو البريد الإلكتروني، نستخدم التفاصيل التي تقدّمونها فقط للرد عليكم ومعالجة طلبكم، ولا ننقلها إلى أي جهة أخرى. يخضع استخدام واتساب وخدمات البريد أيضًا لسياسات الخصوصية لدى الشركات المشغّلة لها.</p>
<h3>استضافة الموقع</h3><p>الموقع مستضاف لدى شركة Vercel. وكأي خادم إنترنت، تسجّل بيانات تقنية أساسية مثل عنوان IP ووقت الزيارة، لأغراض الأمان والتشغيل.</p>
<h3>أسئلة</h3>''',
'ru': '''<h2>Конфиденциальность</h2><p class="lv-date">Обновлено в декабре 2026</p>
<p>Сайт Architecture Lines — это сайт-портфолио бюро. На нём нет форм, регистрации или личного кабинета, и он не собирает ваши персональные данные.</p>
<h3>Cookies и отслеживание</h3><p>Сайт не использует cookies, системы аналитики или таргетированную рекламу. Шрифты и файлы загружаются с собственного сервера сайта, а не со сторонних сервисов.</p>
<p>Ваш браузер хранит только две мелочи, и они остаются на вашем устройстве: выбранный язык и то, что вы уже видели вступительную анимацию в этом визите.</p>
<h3>Когда вы обращаетесь к нам</h3><p>Если вы пишете нам в WhatsApp, звоните или отправляете письмо, мы используем ваши данные только для ответа и работы с обращением и никому их не передаём. На WhatsApp и почтовые сервисы также распространяются политики конфиденциальности их владельцев.</p>
<h3>Хостинг</h3><p>Сайт размещён на Vercel. Как любой веб-сервер, он записывает основные технические данные, например IP-адрес и время посещения, для безопасности и работы.</p>
<h3>Вопросы</h3>''',
}


def acc(l): return ACC[l] + contact(l)
def priv(l): return PRIV[l] + contact(l)
