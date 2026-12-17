# Search engines: one page per language, with its own title, description and links to the others.
# SITE is the site's address. Leave it empty until the domain is bought; then set it (no slash at the end)
# and rebuild: canonical links, hreflang, sitemap.xml and the absolute URLs in the structured data are filled in.
SITE = 'https://architecturelines.com'

PAGES = {'he': 'index.html', 'en': 'en.html', 'ar': 'ar.html', 'ru': 'ru.html'}   # Hebrew is the main page
PATHS = {'he': '/', 'en': '/en', 'ar': '/ar', 'ru': '/ru'}   # Cloudflare Pages serves en.html at /en
DIR = {'he': 'rtl', 'ar': 'rtl', 'en': 'ltr', 'ru': 'ltr'}
OG_LOCALE = {'he': 'he_IL', 'en': 'en_US', 'ar': 'ar_IL', 'ru': 'ru_RU'}

TITLE = {
    'he': 'קווי הנדסה – אדריכלות והנדסת מבנים בבאר שבע ובצפון',
    'en': 'Architecture Lines – Architects &amp; Engineers in Be’er Sheva',
    'ar': 'Architecture Lines – مكتب هندسة معمارية وإنشائية في بئر السبع',
    'ru': 'Architecture Lines – архитектурное бюро в Беэр-Шеве',
}
DESC = {
    'he': 'משרד אדריכלות והנדסה בבאר שבע כבר יותר מ־25 שנה, עם סניף בבועינה נוג׳ידאת. תכנון בתים פרטיים ווילות, תוספות בנייה, בנייני מגורים, מבני ציבור והנדסת מבנים.',
    'en': 'Architecture and structural engineering studio in Be’er Sheva for more than 25 years, with a northern office in Bu’eine Nujeidat. Homes, villas, extensions, apartment and public buildings.',
    'ar': 'مكتب هندسة معمارية وإنشائية في بئر السبع منذ أكثر من 25 عامًا، وله فرع في بعينة نجيدات. تصميم بيوت وفلل وإضافات بناء وعمارات سكنية ومبانٍ عامة.',
    'ru': 'Бюро архитектуры и конструктивного проектирования в Беэр-Шеве более 25 лет, с офисом на севере в Буэйне-Нуджейдате. Дома, виллы, пристройки, жилые и общественные здания.',
}
NAME = {'he': 'קווי הנדסה', 'en': 'Architecture Lines', 'ar': 'Architecture Lines', 'ru': 'Architecture Lines'}
CITY = {'he': 'באר שבע', 'en': 'Be’er Sheva', 'ar': 'بئر السبع', 'ru': 'Беэр-Шева'}
STREET = {'he': 'רחוב הפלמ״ח 72', 'en': '72 HaPalmach St.', 'ar': 'شارع هبلماح 72', 'ru': 'ул. ха-Пальмах, 72'}
NORTH = {'he': 'בועינה נוג׳ידאת', 'en': 'Bu’eine Nujeidat', 'ar': 'بعينة نجيدات', 'ru': 'Буэйне-Нуджейдат'}
RAED = {'he': 'ראיד פוקרא', 'en': 'Raed Fuqara', 'ar': 'رائد فقرا', 'ru': 'Раэд Фукара'}
HARON = {'he': 'הארון פוקרא', 'en': 'Haron Fuqara', 'ar': 'هارون فقرا', 'ru': 'Харон Фукара'}
ARCH = {'he': 'אדריכל', 'en': 'Architect', 'ar': 'مهندس معماري', 'ru': 'Архитектор'}
SERVICES = {
    'he': ['תכנון אדריכלי', 'תכנון ותב״ע', 'מבני חינוך', 'הנדסת מבנים'],
    'en': ['Architectural design', 'Planning and zoning', 'Education buildings', 'Structural engineering'],
    'ar': ['التصميم المعماري', 'التخطيط والخرائط الهيكلية', 'المباني التعليمية', 'الهندسة الإنشائية'],
    'ru': ['Архитектурное проектирование', 'Планирование и градостроительные планы', 'Здания для образования', 'Конструктивное проектирование'],
}
LEGAL = {  # the small links to the accessibility statement and the privacy note
    'he': ('הצהרת נגישות', 'פרטיות'), 'en': ('Accessibility', 'Privacy'),
    'ar': ('بيان إتاحة الوصول', 'الخصوصية'), 'ru': ('Доступность', 'Конфиденциальность'),
}
