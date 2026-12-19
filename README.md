# Architecture Lines — website source

Static site, four languages (Hebrew main, English, Arabic, Russian). No framework, no backend.

## Build

Needs Node 18+ and Python 3.10+.

```
npm ci
python3 build.py
```

The site is written to `dist/`: `index.html` (Hebrew), `en.html`, `ar.html`, `ru.html`, assets, `robots.txt`,
`sitemap.xml`, and the host configuration (`_headers`, `_redirects` for Cloudflare Pages; `vercel.json` for Vercel).

## Preview locally

```
python3 tools/cf_preview.py      # then open http://localhost:4600/
```

It applies `_headers` and `_redirects` and serves `/en` from `en.html`, like Cloudflare Pages.

## Cloudflare Pages settings

- Build command: `npm ci && python3 build.py`
- Build output directory: `dist`
- Production domain: set in `seo.py` (`SITE`), currently `https://architecturelines.com`

## Where things are

- `template.html` — the page: markup, styles, scripts
- `i18n.py` — all interface text in the four languages
- `projects_data.py`, `projects/` — projects and their photos
- `hero_house.py` — the home page opening (line drawing → photograph): timeline, crops per screen, stroke widths, push-in, and the drawing itself
- `img/house/` — the home photograph (full, phone crop, tonal wash); the untouched original is in `img/house/source/` and is not published
- `legal_text.py` — accessibility statement and privacy note, per language
- `seo.py` — domain, titles, descriptions, page addresses
- `build.py`, `fonts.py` — the build
- `static/` — favicon, app icon, share image
