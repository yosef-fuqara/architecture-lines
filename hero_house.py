"""The opening of the home page: an architect's line drawing of the house becomes the photograph.

Everything that tunes the opening lives here:
  CONFIG  the images, the crops for each kind of screen, the timeline (in seconds), stroke widths, the push-in
  LINES   the drawing, traced by hand from the photograph in its own pixel coordinates (1922 x 818),
          so drawing, photograph and masks share one coordinate system inside one SVG.
build.py writes the SVG into the page (__HOUSE_SVG__) and CONFIG as JSON (__HOUSE_CFG__).
"""
import json

CONFIG = {
    'w': 1922, 'h': 818,
    'img': {
        'full': './img/house/house-full.webp',             # the photograph, for landscape screens
        'tone': './img/house/house-tone.webp',             # its shadows and tones only, half size: the first wash
        'tall': './img/house/house-tall.webp',             # portrait screens: the middle of the photograph, with more sky above
        'tallTone': './img/house/house-tall-tone.webp',    #   and more ground below, so the house fills a phone screen
        'tallRect': [496, -500, 1016, 2050],               # where it sits in the photograph's coordinates: x, y, w, h
    },
    # what must stay in view, and where the crop centres, on each kind of screen (x, y, w, h in photograph pixels)
    'full': {'focus': [470, 40, 1330, 725], 'focal': [1133, 420]},   # a little sky above the tall wall, the base below
    'tallView': {'focus': [595, 95, 820, 660], 'focal': [1005, 425], 'bias': 0.40},   # bias: the house sits a little above the middle
    'tallMaxAspect': 1.0,                                  # screens at most this wide for their height get the tall picture
    'origin': [1020, 430], 'ellipse': 2.2, 'rEnd': 1800,  # the reveal grows from the central wall outwards
    'stroke': {'p': 1.4, 's': 0.85},                       # screen pixels, the same at every size
    'push': {'desktop': 1.05, 'mobile': 1.03},
    'pushFaster': 2.8,                                       # the move toward the house after the opening: this many times faster
    # before the drawing: one sentence in the middle of the white page
    'say': {'he': 'כאן הקווים הופכים לבתים.', 'en': 'Where lines become buildings.', 'ar': 'هنا تصبح الخطوط بيوتًا.', 'ru': 'Здесь линии становятся домами.'},
    'sayTimes': [0.0, 0.9, 2.3, 2.9],                      # rises in, (holds), leaves, the drawing starts (seconds, real time)
    # after the opening: the studio's films follow the house, each one gliding in as the last one glides away
    # a film is a path, or {'src': large screens, 'small': phones}. All from Pexels (free licence, no credit required):
    # s1 6615508 compass, s3 6615523 blue plans, s5 6615304 plans on the desk, s2 8725793 floor plan, s6 6283047 drawing at the desk, s4 6282954 set square
    'films': [{'src': './img/films/s1-1080.mp4', 'small': './img/films/s1-720.mp4'},
              {'src': './img/films/s3-1080.mp4', 'small': './img/films/s3-720.mp4'},
              {'src': './img/films/s5-1080.mp4', 'small': './img/films/s5-720.mp4'},
              {'src': './img/films/s2-1080.mp4', 'small': './img/films/s2-720.mp4'},
              {'src': './img/films/s6-1080.mp4', 'small': './img/films/s6-720.mp4'},
              {'src': './img/films/s4-1080.mp4', 'small': './img/films/s4-720.mp4'}],
    'lightFilms': [3],                                     # bright films (by place in the list, from 0): the words stay black over them
    'posters': ['./img/films/s1.jpg', './img/films/s3.jpg', './img/films/s5.jpg', './img/films/s2.jpg', './img/films/s6.jpg', './img/films/s4.jpg'],
    'houseHold': 0.2, 'houseAgain': 3.0, 'fade': 1.6,      # seconds: the house after the opening, the house when it comes round again, each change
    'speed': 5 / 7,                                        # the whole opening plays at this rate: 5/7 makes the 5 s timeline last 7 s
    'tl': {
        'dot': [0.0, 0.1],                 # P1: a small orange point on white ...
        'first': [0.04, 0.30],             # ... and the first line, the tall central wall, from the ground up
        'groups': {                        # P2: start, stagger
            'blade': [0.30, 0.07], 'roof': [0.40, 0.07], 'facade': [0.52, 0.04], 'entrance': [0.74, 0.05],
            'columns': [0.82, 0.035], 'windows': [0.90, 0.028], 'balcony': [0.98, 0.06], 'base': [1.00, 0.05],
        },
        'drawEnd': 1.48,
        'tone': [1.50, 2.15],              # P3: shadows and tones first ...
        'color': [1.72, 2.50],             # ... then materials, windows, stone, and last the surroundings
        'inkOutS': [1.70, 2.15], 'inkOutP': [1.90, 2.40],   # the drawn lines give way to the real edges
        'ui': [2.00, 0.70, 0.06],          # P4: start, duration, stagger
        'veil': [2.00, 2.80],
        'push': [2.30, 4.30],              # P5
    },
}

LINES = [
    ('blade', 'p', [(1008, 104), (1008, 690)]),
    ('blade', 'p', [(1031, 104), (1031, 690)]),
    ('blade', 'p', [(1008, 104), (1031, 104)]),
    ('blade', 'p', [(1008, 104), (944, 214), (944, 440)]),
    ('blade', 's', [(986, 196), (986, 620)]),
    ('roof', 'p', [(944, 214), (605, 192), (605, 232), (944, 252)]),
    ('roof', 'p', [(605, 232), (639, 338), (639, 362)]),
    ('roof', 's', [(640, 256), (943, 256)]),
    ('roof', 'p', [(1031, 215), (1256, 232), (1256, 268), (1031, 260)]),
    ('roof', 'p', [(1256, 250), (1430, 262), (1430, 300), (1256, 292)]),
    ('facade', 's', [(608, 362), (668, 362), (668, 680)]),
    ('facade', 'p', [(608, 362), (608, 680)]),
    ('facade', 's', [(670, 445), (965, 450)]),
    ('facade', 'p', [(555, 425), (608, 425)]),
    ('facade', 'p', [(555, 425), (555, 680)]),
    ('facade', 'p', [(488, 484), (555, 484)]),
    ('facade', 'p', [(488, 484), (488, 680)]),
    ('facade', 's', [(1031, 380), (1238, 380), (1238, 432), (1031, 432)]),
    ('facade', 's', [(1088, 275), (1088, 380)]),
    ('facade', 's', [(1212, 275), (1212, 380)]),
    ('facade', 'p', [(1290, 460), (1440, 460)]),
    ('facade', 'p', [(1440, 398), (1488, 398), (1488, 670)]),
    ('facade', 'p', [(1440, 398), (1440, 680)]),
    ('facade', 'p', [(1488, 460), (1700, 463), (1780, 469), (1780, 680)]),
    ('entrance', 's', [(1235, 360), (1235, 680)]),
    ('entrance', 's', [(1258, 362), (1258, 680)]),
    ('entrance', 's', [(1276, 362), (1276, 680)]),
    ('entrance', 'p', [(1290, 360), (1290, 680)]),
    ('entrance', 'p', [(1132, 670), (1132, 488), (1210, 488), (1210, 670)]),
    ('entrance', 's', [(1132, 523), (1172, 523), (1172, 670)]),
    ('columns', 's', [(720, 448), (720, 680)]),
    ('columns', 's', [(773, 448), (773, 680)]),
    ('columns', 's', [(823, 448), (823, 680)]),
    ('columns', 's', [(873, 448), (873, 680)]),
    ('columns', 's', [(920, 449), (920, 680)]),
    ('columns', 's', [(966, 450), (966, 680)]),
    ('windows', 's', [(702, 335), (783, 335), (783, 410), (702, 410), (702, 335)]),
    ('windows', 's', [(828, 338), (882, 338), (882, 437), (828, 437), (828, 338)]),
    ('windows', 's', [(1050, 275), (1088, 275), (1088, 380)]),
    ('windows', 's', [(1140, 330), (1196, 330), (1196, 383), (1140, 383), (1140, 330)]),
    ('windows', 's', [(672, 530), (718, 530), (718, 635), (672, 635), (672, 530)]),
    ('windows', 's', [(772, 530), (822, 530), (822, 635), (772, 635), (772, 530)]),
    ('windows', 's', [(873, 530), (920, 530), (920, 635), (873, 635), (873, 530)]),
    ('windows', 's', [(1050, 437), (1088, 437), (1088, 625), (1050, 625), (1050, 437)]),
    ('windows', 's', [(1342, 540), (1432, 540), (1432, 600), (1342, 600), (1342, 540)]),
    ('windows', 's', [(1548, 545), (1690, 545), (1690, 665), (1548, 665), (1548, 545)]),
    ('balcony', 's', [(693, 262), (955, 275), (940, 317), (693, 305), (693, 262)]),
    ('balcony', 's', [(1238, 315), (1422, 327)]),
    ('base', 'p', [(542, 700), (1165, 700)]),
    ('base', 'p', [(542, 700), (542, 745), (1165, 740)]),
    ('base', 's', [(1165, 680), (1300, 680), (1360, 718), (1360, 730), (1165, 733)]),
    ('base', 's', [(1170, 696), (1325, 696)]),
    ('base', 's', [(1170, 712), (1345, 712)]),
    ('base', 'p', [(1535, 680), (1850, 680)]),
    ('base', 's', [(1535, 680), (1535, 715), (1850, 715)]),
]


def _d(pts):
    return 'M' + ' L'.join(f'{x} {y}' for x, y in pts)


def ordered():
    """the pen does not always go the same way: some lines are drawn from their other end"""
    out = []
    for i, (g, w, pts) in enumerate(LINES):
        pts = list(pts)
        if i == 0:
            pts = pts[::-1]                                  # the first line rises from the ground
        elif pts[0] == pts[-1]:
            k = (i * 3) % (len(pts) - 1)                     # a closed outline starts at another corner
            pts = pts[k:-1] + pts[:k] + [pts[k]]
            if i % 2: pts = pts[::-1]
        elif (i * 7) % 3 == 0:
            pts = pts[::-1]
        out.append((g, w, pts))
    return out


def svg():
    W, H = CONFIG['w'], CONFIG['h']
    ox, oy = CONFIG['origin']; e = CONFIG['ellipse']
    gt = f'translate({ox} {oy}) scale({e} 1) translate({-ox} {-oy})'
    grad = lambda i: (f'<radialGradient id="{i}" gradientUnits="userSpaceOnUse" cx="{ox}" cy="{oy}" r="{CONFIG["rEnd"]}" gradientTransform="{gt}">'
                      '<stop offset="0" stop-color="#fff"/><stop offset=".55" stop-color="#fff"/><stop offset="1" stop-color="#000"/></radialGradient>')
    paths = ''.join(f'<path class="{w}" data-g="{g}" d="{_d(p)}"/>' for g, w, p in ordered())
    fx, fy = LINES[0][2][-1]
    return (
        f'<svg class="hx-svg" viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMid slice" focusable="false" aria-hidden="true">'
        '<defs>' + grad('hxRT') + grad('hxRC') +
        f'<mask id="hxMT" maskUnits="userSpaceOnUse" x="0" y="-600" width="{W}" height="{H + 1300}"><rect y="-600" width="{W}" height="{H + 1300}" fill="url(#hxRT)"/></mask>'
        f'<mask id="hxMC" maskUnits="userSpaceOnUse" x="0" y="-600" width="{W}" height="{H + 1300}"><rect y="-600" width="{W}" height="{H + 1300}" fill="url(#hxRC)"/></mask>'
        '</defs>'
        '<g>'
        f'<g class="hx-photo"><image class="hx-tone" x="0" y="0" width="{W}" height="{H}" preserveAspectRatio="none" mask="url(#hxMT)"/>'
        f'<image class="hx-col" x="0" y="0" width="{W}" height="{H}" preserveAspectRatio="none" mask="url(#hxMC)"/></g>'
        f'<g class="hx-ink">{paths}</g>'
        f'<circle class="hx-dot" cx="{fx}" cy="{fy}" r="4"/>'
        '</g></svg>'
    )


def film_edges():
    # the colour at the top and bottom edge of each film (its poster, cropped as on a phone), so the phone's
    # status bar and the strip behind Safari's toolbar can take the film's colour instead of staying white.
    # [top, bottom] plain, and [top, bottom] under the dark shade that sits over the films behind white words.
    import os
    cache = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'img', 'films', 'edges.json')
    try:
        from PIL import Image
    except ImportError:                 # a build machine without Pillow uses the colours worked out last time
        return json.load(open(cache))
    out = []
    for src in CONFIG['posters']:
        path = os.path.join(os.path.dirname(os.path.abspath(__file__)), src.lstrip('./'))
        im = Image.open(path).convert('RGB'); w, h = im.size
        cw = min(w, round(h * 390 / 844)); x0 = (w - cw) // 2
        band = max(2, h // 30)
        def avg(y0, y1):
            px = im.crop((x0, y0, x0 + cw, y1)).resize((1, 1), Image.BOX).getpixel((0, 0))
            return px
        t, b = avg(0, band), avg(h - band, h)
        mix = lambda c, a: '#%02x%02x%02x' % tuple(round(v * (1 - a) + d * a) for v, d in zip(c, (12, 11, 10)))
        out.append([mix(t, 0), mix(b, 0), mix(t, .32), mix(b, .55)])
    try: json.dump(out, open(cache, 'w'))
    except OSError: pass
    return out


def cfg_json():
    return json.dumps(dict(CONFIG, edges=film_edges()), separators=(',', ':'))
