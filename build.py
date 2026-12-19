"""Builds the site into dist/: one page per language (index.html = Hebrew, en/ar/ru.html),
with the words of that language already in the page, so search engines read them without running scripts.
Also writes the fonts, GSAP, robots.txt, sitemap.xml, vercel.json (security headers), favicon,
the accessibility statement and the privacy note."""
import json, re, shutil, os, hashlib, base64, html as H
from xml.sax.saxutils import escape
import i18n, seo, hero_house
from projects_data import P, CATS

OUT = 'dist'
g = json.load(open('glyphs.json'))
vb = ' '.join(map(str, g['vb']))
glyphs = ''.join(f'<path class="gl" data-x="{x["x"]:.1f}" d="{x["d"]}"/>' for x in g['glyphs'])
im = json.load(open('projects/images.json'))
projs = [dict(id=k, title=t, place=pl, cat=c, text=tx,
              imgs=[dict(f=f"./projects/{k}/{x['f']}", s=f"./projects/{k}/s/{x['f']}", w=x['w'], h=x['h'], before=x['before']) for x in im[k]],
              cover=f'./projects/{k}/cover.jpg') for k, (t, pl, c, tx) in P.items()]
cats = [dict(id=i, name=n, ids=ids) for i, n, ids in CATS]


def lang_data(li):
    ui = {k: v[li] for k, v in i18n.UI.items()}
    cs = {k: v[li] for k, v in i18n.CATS.items()}
    proj = {}
    for k, (tt, pl, c, tx) in P.items():
        place = i18n.PLACES[pl][li]
        if li == 0: proj[k] = dict(title=tt, place=place, text=tx)
        else:
            t2, x2 = i18n.PROJ[k][li - 1]; proj[k] = dict(title=t2, place=place, text=x2)
    svc = [dict(t=s['t'][li], cap=s['cap'][li], p=s['p'][li], li=s['li'][li]) for s in i18n.SVC]
    steps = [[a[li], p[li]] for a, p in i18n.STEPS]
    return dict(ui=ui, cats=cs, proj=proj, svc=svc, steps=steps)


I18N = {l: lang_data(li) for li, l in enumerate(i18n.LANGS)}
SITE = seo.SITE.rstrip('/')
import fonts as _f, tempfile
_tmp = tempfile.mkdtemp(); _f.write(_tmp)
FONTCSS = re.sub(r'\s+', ' ', open(_tmp + '/fonts.css').read()).replace('url(./', 'url(./fonts/')
MAINFONT = {'he': 'heebo-hebrew-400-normal.woff2', 'ar': 'readex-pro-arabic-300-normal.woff2', 'en': 'inter-tight-latin-400-normal.woff2', 'ru': 'inter-tight-cyrillic-400-normal.woff2'}
url = lambda l: SITE + seo.PATHS[l]


def head(l):
    t, d = seo.TITLE[l], seo.DESC[l]
    out = [f'<title>{t}</title>',
           f'<meta name="description" content="{H.escape(d)}">',
           '<meta name="robots" content="index, follow, max-image-preview:large">',
           '<meta name="theme-color" content="#ffffff">',
           '<meta name="format-detection" content="telephone=no">',
           '<link rel="icon" href="./favicon.svg" type="image/svg+xml">',
           '<link rel="icon" href="./favicon-32.png" sizes="32x32" type="image/png">',
           '<link rel="apple-touch-icon" href="./apple-touch-icon.png">',
           '<style>' + FONTCSS + '</style>',
           f'<link rel="preload" href="./fonts/{MAINFONT[l]}" as="font" type="font/woff2" crossorigin>',
           # the home page's photograph: the band crop on portrait screens, the whole picture elsewhere, and its tonal wash
           '<link rel="preload" href="./img/house/house-tall.webp" as="image" type="image/webp" media="(max-aspect-ratio: 1/1)" fetchpriority="high">',
           '<link rel="preload" href="./img/house/house-tall-tone.webp" as="image" type="image/webp" media="(max-aspect-ratio: 1/1)">',
           '<link rel="preload" href="./img/house/house-full.webp" as="image" type="image/webp" media="(min-aspect-ratio: 1001/1000)" fetchpriority="high">',
           '<link rel="preload" href="./img/house/house-tone.webp" as="image" type="image/webp" media="(min-aspect-ratio: 1001/1000)">',
           f'<meta property="og:type" content="website">',
           f'<meta property="og:site_name" content="Architecture Lines">',
           f'<meta property="og:title" content="{t}">',
           f'<meta property="og:description" content="{H.escape(d)}">',
           f'<meta property="og:locale" content="{seo.OG_LOCALE[l]}">',
           '<meta name="twitter:card" content="summary_large_image">']
    out += [f'<meta property="og:locale:alternate" content="{seo.OG_LOCALE[x]}">' for x in seo.PAGES if x != l]
    if SITE:
        out += [f'<link rel="canonical" href="{url(l)}">',
                f'<meta property="og:url" content="{url(l)}">',
                f'<meta property="og:image" content="{SITE}/og.jpg">',
                '<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">']
        out += [f'<link rel="alternate" hreflang="{x}" href="{url(x)}">' for x in seo.PAGES]
        out.append(f'<link rel="alternate" hreflang="x-default" href="{url("he")}">')
    else:
        out.append('<meta property="og:image" content="./og.jpg">')
    # the language of this page is fixed; an old ?lang= link is sent to the right page
    # language links: clean addresses (/en) on the live site; the file names (en.html) when opened elsewhere, e.g. a local preview
    out.append('<script>window.LANG="%s";(function(){var live=/(^|\\.)architecturelines\\.com$|\\.pages\\.dev$/.test(location.hostname),P=%s,o={};'
               'for(var k in P)o[k]=P[k]===""?"./":"./"+P[k]+(live?"":".html");window.PAGES=o;try{var q=new URLSearchParams(location.search).get("lang");'
               'if(q&&q!==window.LANG&&o[q])location.replace(o[q]+location.hash);}catch(e){}})();</script>'
               % (l, json.dumps({k: ('' if v == 'index.html' else v[:-5]) for k, v in seo.PAGES.items()})))
    out.append('<script type="application/ld+json">' + json.dumps(ld(l), ensure_ascii=False) + '</script>')
    return '\n'.join(out)


def ld(l):
    base = SITE or None
    studio = {
        '@type': ['ProfessionalService', 'LocalBusiness'],
        'name': seo.NAME[l],
        'alternateName': [x for x in ['Architecture Lines', 'קווי הנדסה', 'A.L Studio'] if x != seo.NAME[l]],
        'slogan': 'Where Lines Become Buildings',
        'description': seo.DESC[l],
        'telephone': '+972-8-623-5020',
        'faxNumber': '+972-73-741-3619',
        'email': 'rfuqara@gmail.com',
        'address': {'@type': 'PostalAddress', 'streetAddress': seo.STREET[l], 'addressLocality': seo.CITY[l], 'addressCountry': 'IL'},
        'areaServed': [{'@type': 'Place', 'name': seo.CITY[l]}, {'@type': 'Place', 'name': seo.NORTH[l]}],
        'knowsLanguage': ['he', 'ar', 'en', 'ru'],
        'founder': [{'@type': 'Person', 'name': seo.RAED[l], 'jobTitle': seo.ARCH[l]}, {'@type': 'Person', 'name': seo.HARON[l]}],
        'department': {'@type': 'ProfessionalService', 'name': f'{seo.NAME[l]} – {seo.NORTH[l]}', 'telephone': '+972-50-576-3819',
                       'address': {'@type': 'PostalAddress', 'addressLocality': seo.NORTH[l], 'addressCountry': 'IL'}},
        'hasOfferCatalog': {'@type': 'OfferCatalog', 'name': seo.NAME[l],
                            'itemListElement': [{'@type': 'Offer', 'itemOffered': {'@type': 'Service', 'name': s}} for s in seo.SERVICES[l]]},
    }
    if base:
        studio.update({'@id': base + '/#studio', 'url': url(l), 'image': base + '/og.jpg', 'logo': base + '/apple-touch-icon.png'})
    page = {'@type': 'WebSite', 'name': seo.NAME[l], 'inLanguage': l}
    if base: page.update({'@id': base + '/#website', 'url': base + '/', 'publisher': {'@id': base + '/#studio'}})
    work = {'@type': 'ItemList', 'name': I18N[l]['ui'].get('nav.projects', 'Projects'),
            'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'item': dict(
                {'@type': 'CreativeWork', 'name': H.unescape(re.sub('<[^>]+>', ' ', d['title'])).strip(),
                 'description': H.unescape(re.sub('<[^>]+>', ' ', d['text'])).strip(),
                 'contentLocation': {'@type': 'Place', 'name': H.unescape(d['place'])}, 'creator': {'@id': base + '/#studio'} if base else {'@type': 'Organization', 'name': seo.NAME[l]}},
                **({'image': f"{base}/projects/{k}/01.jpg"} if base else {}))} for i, (k, d) in enumerate(I18N[l]['proj'].items())]}
    return {'@context': 'https://schema.org', '@graph': [studio, page, work]}


ITEM = re.compile(r'(<(\w+)\b[^>]*?\sdata-t="([^"]+)"[^>]*>)(.*?)(</\2>)', re.S)


YEAR = __import__('datetime').date.today().year
LOGO = ('<svg viewBox="80 50 150 106" fill="none" stroke="currentColor" stroke-width="5" aria-hidden="true">'
        '<path d="M88 148 L122 58 L156 148 Z" stroke-linejoin="miter"/><path d="M174 58 V148 H222" stroke-linecap="square"/>'
        '<circle cx="210" cy="72" r="9" fill="var(--accent)" stroke="none"/></svg>')


# the office in Be'er Sheva, 72 HaPalmach St.: opens in Waze (the app on a phone, the website elsewhere)
WAZE = 'https://waze.com/ul?q=' + __import__('urllib.parse').parse.quote('הפלמ"ח 72 באר שבע') + '&amp;navigate=yes'
PIN = ('<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 21s-6.5-6.1-6.5-11a6.5 6.5 0 0 1 13 0c0 4.9-6.5 11-6.5 11Z" fill="none" '
       'stroke="currentColor" stroke-width="2"/><circle cx="12" cy="10" r="2.3" fill="currentColor"/></svg>')


def credit(l):
    # the maker's mark: a small link to YoSite, black on the light page and white on the dark one
    return ('<a class="sf-yo" href="https://www.yositeweb.com" target="_blank" rel="noopener">'
            '<span data-t="f.by">Website by</span>'
            '<img class="k" src="./img/brand/yosite-k.png" alt="" width="22" height="21" loading="lazy">'
            '<img class="w" src="./img/brand/yosite-w.png" alt="" width="22" height="21" loading="lazy"><b>YoSite</b></a>')


def foot(l):
    # the footer at the end of the long pages (About, Services, a project, the legal pages)
    n = seo.NAME[l]
    views = [('home', 'nav.home'), ('projects', 'nav.projects'), ('services', 'nav.services'), ('about', 'nav.about'), ('contact', 'nav.contact')]
    return ('<footer class="sfoot">'
            f'<div class="sf-top"><a class="sf-brand" href="#home" data-view="home" aria-label="{n}">{LOGO}<span><b>{n}</b>'
            + ('<i>Architecture Lines</i>' if l == 'he' else '') + '</span></a>'
            '<p class="sf-tag" data-t="f.tag">Architecture &amp; engineering</p></div>'
            '<div class="sf-cols">'
            '<div><span class="label" data-t="f.nav">Pages</span>'
            + ''.join(f'<a href="#{v}" data-view="{v}" data-t="{k}">{v}</a>' for v, k in views) + '</div>'
            '<div><span class="label" data-t="nav.contact">Contact</span>'
            '<a href="tel:+97286235020" data-t="f.office">Office</a>'
            '<a href="https://wa.me/972505763819" target="_blank" rel="noopener" data-t="f.wa">WhatsApp</a>'
            '<a href="mailto:rfuqara@gmail.com" dir="ltr">rfuqara@gmail.com</a>'
            '<span data-t="ct.fax">Fax</span></div>'
            '<div><span class="label" data-t="f.offices">Offices</span>'
            f'<a class="sf-map" href="{WAZE}" target="_blank" rel="noopener">{PIN}<span data-t="ct.address">Be’er Sheva</span></a>'
            '<span data-t="ct.north">North</span></div>'
            '</div>'
            f'<div class="sf-bot"><span class="sf-c">© {YEAR} {n}. <span data-t="f.rights">All rights reserved.</span></span>'
            '<span class="legal">__LEGAL__</span>' + credit(l) + '</div>'
            '</footer>')


def render(l):
    li = i18n.LANGS.index(l)
    ui = I18N[l]['ui']
    s = open('template.html').read()
    s = (s.replace('__VB__', vb).replace('__GLYPHS__', glyphs).replace('__CARDS__', '[]')
          .replace('__PROJECTS__', json.dumps(projs)).replace('__CATS__', json.dumps(cats))
          .replace('__I18N__', json.dumps({l: I18N[l]}, ensure_ascii=False))
          .replace('__LANG__', l).replace('__DIR__', seo.DIR[l]).replace('__HEAD__', head(l))
          .replace('__HOUSE_SVG__', hero_house.svg()).replace('__HOUSE_CFG__', hero_house.cfg_json()))
    s = s.replace('__FOOT__', foot(l)).replace('__CREDIT__', credit(l))
    cut = s.index('<script src="./js/gsap')          # words of the page, before the scripts
    body = ITEM.sub(lambda m: m.group(1) + (ui.get(m.group(3), m.group(4))) + m.group(5), s[:cut])
    body = re.sub(r'(alt=")[^"]*("[^>]*data-ta="([^"]+)")', lambda m: m.group(1) + H.escape(ui.get(m.group(3), '')) + m.group(2), body)
    legal = seo.LEGAL[l]
    import legal_text
    body = body.replace('__LEGAL__', f'<a href="#accessibility" data-legal="accessibility">{legal[0]}</a><a href="#privacy" data-legal="privacy">{legal[1]}</a>')
    body = body.replace('__ACC__', legal_text.acc(l)).replace('__PRIV__', legal_text.priv(l)).replace('__LEGALNAME__', legal[0])
    return body + s[cut:]


def copytree(src, dst):
    if os.path.isdir(dst): shutil.rmtree(dst)
    shutil.copytree(src, dst)


def inline_hashes(pages):
    hs = set()
    for s in pages:
        for m in re.finditer(r'<script(?![^>]*\bsrc=)(?![^>]*ld\+json)[^>]*>(.*?)</script>', s, re.S):
            hs.add("'sha256-" + base64.b64encode(hashlib.sha256(m.group(1).encode()).digest()).decode() + "'")
    return sorted(hs)


if __name__ == '__main__':
    if os.path.isdir(OUT): shutil.rmtree(OUT)
    os.makedirs(OUT + '/js'); os.makedirs(OUT + '/fonts')
    pages = {}
    for l, f in seo.PAGES.items():
        pages[f] = render(l)
    for f, s in pages.items(): open(f'{OUT}/{f}', 'w').write(s)
    # the extra pages
    # assets the pages use
    os.makedirs(OUT + '/img/house')            # the home page's photograph (the original stays in img/house/source)
    for f in ['house-full.webp', 'house-tone.webp', 'house-tall.webp', 'house-tall-tone.webp']: shutil.copy('img/house/' + f, OUT + '/img/house/')
    copytree('img/films', OUT + '/img/films')   # the films that follow the house
    copytree('img/brand', OUT + '/img/brand')   # the site maker's mark, in the footer
    shutil.copy('img/line-house.jpg', OUT + '/img/')
    copytree('projects', OUT + '/projects'); copytree('team', OUT + '/team')
    for x in ['images.json']:
        p = f'{OUT}/projects/{x}'
        if os.path.exists(p): os.remove(p)
    shutil.copy('node_modules/gsap/dist/gsap.min.js', OUT + '/js/')
    import fonts; fonts.write(OUT + '/fonts')
    for f in ['favicon.svg', 'favicon-32.png', 'apple-touch-icon.png', 'og.jpg']: shutil.copy('static/' + f, OUT + '/')
    open(OUT + '/CREDITS.txt', 'w').write(open('CREDITS.txt').read())
    # robots and sitemap
    robots = 'User-agent: *\nAllow: /\n'
    if SITE:
        robots += f'\nSitemap: {SITE}/sitemap.xml\n'
        urls = []
        for l in seo.PAGES:
            alts = ''.join(f'\n    <xhtml:link rel="alternate" hreflang="{x}" href="{escape(url(x))}"/>' for x in seo.PAGES)
            alts += f'\n    <xhtml:link rel="alternate" hreflang="x-default" href="{escape(url("he"))}"/>'
            urls.append(f'  <url>\n    <loc>{escape(url(l))}</loc>{alts}\n  </url>')
        open(OUT + '/sitemap.xml', 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + '\n'.join(urls) + '\n</urlset>\n')
    open(OUT + '/robots.txt', 'w').write(robots)
    # 404 page: without it Cloudflare Pages answers unknown paths with the homepage (status 200)
    open(OUT + '/404.html', 'w').write(
        '<!DOCTYPE html>\n<html lang="he" dir="rtl"><head><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width, initial-scale=1">'
        '<meta name="robots" content="noindex"><title>404 – קווי הנדסה</title>'
        '<link rel="icon" href="/favicon.svg" type="image/svg+xml">'
        '<style>html,body{margin:0;height:100%;background:#fff;color:#111;font-family:system-ui,-apple-system,"Segoe UI",Arial,sans-serif}'
        'main{min-height:100%;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:18px;text-align:center;padding:24px;box-sizing:border-box}'
        'b{font-size:clamp(64px,14vw,140px);font-weight:300;letter-spacing:-.04em;line-height:1}'
        'i{display:block;width:10px;height:10px;border-radius:50%;background:#E0502A}'
        'p{margin:0;font-size:18px}a{color:#111;font-size:15px;border-bottom:1px solid #E0502A;text-decoration:none;padding-bottom:2px}'
        'nav{display:flex;gap:22px;flex-wrap:wrap;justify-content:center}</style></head>'
        '<body><main><i></i><b>404</b><p>העמוד לא נמצא · Page not found</p>'
        '<nav><a href="/">לדף הבית</a><a href="/en">Home</a><a href="/ar" dir="rtl">الرئيسية</a><a href="/ru">Главная</a></nav>'
        '</main></body></html>\n')
    # security headers for Vercel
    csp = ("default-src 'self'; script-src 'self' " + ' '.join(inline_hashes(pages.values())) +
           "; style-src 'self' 'unsafe-inline'; img-src 'self' data: blob:; media-src 'self'; font-src 'self'; "
           "connect-src 'self'; object-src 'none'; base-uri 'self'; form-action 'self'; frame-ancestors 'none'; upgrade-insecure-requests")
    sec = [{'key': 'Content-Security-Policy', 'value': csp},
           {'key': 'X-Content-Type-Options', 'value': 'nosniff'},
           {'key': 'X-Frame-Options', 'value': 'DENY'},
           {'key': 'Referrer-Policy', 'value': 'strict-origin-when-cross-origin'},
           {'key': 'Strict-Transport-Security', 'value': 'max-age=63072000; includeSubDomains; preload'},
           {'key': 'Permissions-Policy', 'value': 'camera=(), microphone=(), geolocation=(), payment=(), usb=(), interest-cohort=()'},
           {'key': 'Cross-Origin-Opener-Policy', 'value': 'same-origin'}]
    cache = [{'key': 'Cache-Control', 'value': 'public, max-age=2592000'}]
    vercel = {'cleanUrls': False, 'trailingSlash': False,
              'headers': [{'source': '/(.*)', 'headers': sec},
                          {'source': '/(img|projects|team|fonts|js)/(.*)', 'headers': cache}],
              'redirects': [{'source': '/he', 'destination': '/', 'permanent': True},
                            ]}
    open(OUT + '/vercel.json', 'w').write(json.dumps(vercel, indent=2))
    # Cloudflare Pages: the same rules as _headers and _redirects
    hdr = ['/*'] + [f'  {h["key"]}: {h["value"]}' for h in sec]
    for pre in ['img', 'projects', 'team', 'fonts', 'js']:
        hdr += ['', f'/{pre}/*'] + [f'  {h["key"]}: {h["value"]}' for h in cache]
    open(OUT + '/_headers', 'w').write('\n'.join(hdr) + '\n')
    red = ['/he / 301', '/index.html / 301', '/index / 301'] + [f'/{l}.html /{l} 301' for l in ['en', 'ar', 'ru']]
    open(OUT + '/_redirects', 'w').write('\n'.join(red) + '\n')
    print({f: len(s) for f, s in pages.items()})
