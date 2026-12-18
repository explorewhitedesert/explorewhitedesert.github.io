#!/usr/bin/env python3
"""Build a photo page for one place on the trip.

Same page as the White Desert one, which Kareem approved: his own photographs
in the homepage's slider, one at a time, swipe on a phone, arrows and dots on a
desktop, caption under the photo, booking box underneath. The CSS and the
slider script are imported from build_white_desert_photos.py rather than
copied, so the pages cannot drift apart.

Each page is built from a page that already has the site's header, menu,
footer and scripts, so it matches the rest of the site exactly. No existing
page is touched.

A page is only built for a place with enough real photographs of it, and every
caption describes the picture it sits under. Nothing is cropped, resized or
colour-graded.

Run from the repo root:  python3 scripts/build_place_photos.py <slug>
"""
import html
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_white_desert_photos as base  # noqa: E402  (CSS, JS, sub1 helper)

TEMPLATE = 'white-desert/index.html'

PLACES = {
    'mushroom-rock': {
        'dir': 'mushroom-rock-white-desert',
        'url': 'https://explorewhitedesert.com/mushroom-rock-white-desert/',
        'title': 'Mushroom Rock, White Desert: the mushroom and chicken formations',
        'desc': ('Photographs of the Mushroom Rock and Chicken Rock in the White '
                 'Desert, Egypt: the two chalk formations by day, at golden hour and '
                 'in silhouette at sunset, from our own trips out of Cairo.'),
        'h1': 'Mushroom Rock in the White Desert',
        'intro': ('Two chalk formations standing on the same low ledge south of '
                  'Bahariya: the Mushroom Rock, a boulder balanced on a narrow stem, '
                  'and the smaller Chicken Rock beside it. Every trip passes them, '
                  'and most people photograph them twice - once in the afternoon and '
                  'once as the sun goes down behind them.'),
        'photos': [
            ('/img/chicken-mushroom-daylight.webp', 1080, 810,
             'The chicken rock and the mushroom rock side by side by daylight'),
            ('/img/mushroom-chicken-rock-clean.webp', 928, 1238,
             'The two formations on their chalk ledge under a deep blue sky, sand in front'),
            ('/img/mushroom-chicken-bluesky.webp', 928, 1238,
             "Close up of the mushroom rock's cap against a blue sky, a wisp of cloud behind it"),
            ('/img/mushroom-chicken-golden-wide.webp', 1080, 810,
             'The chicken and the mushroom rock side by side in golden light'),
            ('/img/golden-mushroom.webp', 1024, 1280,
             'The mushroom rock at golden hour, the whole formation lit warm'),
            ('/img/mushroom-rock-sunset-pano.webp', 1170, 664,
             'The rocks at dusk, the viewing fence and the 4x4s parked at their base'),
            ('/img/sunset-mushroom-silhouette-sun.webp', 959, 1198,
             'The mushroom and chicken rocks silhouetted against the setting sun, chalk ground in front'),
            ('/img/mushroom-rock-dusk-silhouette.webp', 1024, 1280,
             'The mushroom rock in silhouette at dusk'),
        ],
        'where': ('They stand in the White Desert National Park, on the road south '
                  'from Bahariya Oasis towards Farafra, at the point where the chalk '
                  'starts. More on <a href="/white-desert/">the White Desert</a>, the '
                  'drive through <a href="/agabat-valley/">the Agabat valley</a>, and '
                  '<a href="/white-desert-photos/">more photographs of the desert</a>.'),
        'wa_campaign': 'mushroom-rock',
        'wa_text': ('Hello%21%20I%20saw%20the%20photos%20of%20Mushroom%20Rock%20on'
                    '%20explorewhitedesert.com%20and%20I%20would%20like%20to%20ask'
                    '%20about%20dates%20and%20the%20price.'),
    },
    'bahariya': {
        'dir': 'bahariya-oasis-photos',
        'url': 'https://explorewhitedesert.com/bahariya-oasis-photos/',
        'title': 'Bahariya Oasis in photographs: palms, the salt lake and the ruins',
        'desc': ('Photographs of Bahariya Oasis, Egypt: the palm groves, the salt lake, the '
                 'English Mountain, the Temple of Alexander, Gebel Dist and the painted tombs, '
                 'taken on our own trips between Cairo and the White Desert.'),
        'h1': 'Bahariya Oasis in photographs',
        'intro': ('Every trip south from Cairo comes through Bahariya. The oasis floor is palm '
                  'grove for as far as you can see, the escarpment stands behind it, and the '
                  'ruins and tombs around Bawiti are older than almost anything else on the '
                  'route. These are the places we stop at on the way in.'),
        'photos': [
            ('/img/bahariya/palm-groves.webp', 674, 485,
             'Palm groves filling the floor of the oasis, the desert escarpment behind them'),
            ('/img/bahariya/salt-lake.webp', 480, 640,
             'A wooden boat and a yellow pedal boat moored on the salt lake at dusk'),
            ('/img/bahariya/english-mountain.webp', 687, 446,
             'The stone ruins on top of the English Mountain at sunset, cloud across the sky'),
            ('/img/bahariya-temple-alexander.webp', 1200, 900,
             'The mudbrick walls of the Temple of Alexander, the palm groves of the oasis behind them'),
            ('/img/bahariya-gebel-dist.webp', 1200, 900,
             'Gebel Dist in the late afternoon, its layered flanks half in shadow'),
            ('/img/bahariya-qarat-qasr-salim.webp', 1200, 900,
             'Painted figures and hieroglyphs on the wall of a tomb at Qarat Qasr Salim'),
            ('/img/bahariya-golden-mummies.webp', 1200, 900,
             'A gilded mummy mask from the Golden Mummies found at Bahariya'),
        ],
        'where': ('Bahariya is about four hours south-west of Cairo by road, and the last town '
                  'before the desert. The White Desert starts an hour past it: more on '
                  '<a href="/white-desert/">the White Desert</a>, '
                  '<a href="/crystal-mountain/">Crystal Mountain</a>, and '
                  '<a href="/white-desert-photos/">photographs of the desert itself</a>.'),
        'wa_campaign': 'bahariya-oasis',
        'wa_text': ('Hello%21%20I%20saw%20the%20photos%20of%20Bahariya%20Oasis%20on'
                    '%20explorewhitedesert.com%20and%20I%20would%20like%20to%20ask'
                    '%20about%20dates%20and%20the%20price.'),
    },
}


def real_dim(path, fallback):
    try:
        from PIL import Image
        return Image.open('.' + path).size
    except Exception:
        return fallback


def build(slug):
    p = PLACES[slug]
    src = open(TEMPLATE, encoding='utf-8').read()
    cut = src.index('<div class="wrap">')
    foot = src.index('<footer>')
    head, tail = src[:cut], src[foot:]

    def sub1(pattern, repl, text, flags=re.S):
        new, n = re.subn(pattern, repl, text, count=1, flags=flags)
        assert n == 1, pattern
        return new

    head = sub1(r'<title>.*?</title>', '<title>%s</title>' % html.escape(p['title']), head)
    head = sub1(r'<meta name="description" content="[^"]*">',
                '<meta name="description" content="%s">' % html.escape(p['desc'], quote=True), head)
    head = sub1(r'<link rel="canonical" href="[^"]*">',
                '<link rel="canonical" href="%s">' % p['url'], head)
    head = re.sub(r'<link rel="alternate" hreflang="[^"]*" href="[^"]*">\s*', '', head)
    head = sub1(r'<meta property="og:title" content="[^"]*">',
                '<meta property="og:title" content="%s">' % html.escape(p['title'], quote=True), head)
    head = sub1(r'<meta property="og:description" content="[^"]*">',
                '<meta property="og:description" content="%s">' % html.escape(p['desc'], quote=True), head)
    head = sub1(r'<meta property="og:url" content="[^"]*">',
                '<meta property="og:url" content="%s">' % p['url'], head)
    head = sub1(r'<meta property="og:image" content="[^"]*">',
                '<meta property="og:image" content="https://explorewhitedesert.com%s">' % p['photos'][0][0], head)
    head = sub1(r'<meta name="twitter:title" content="[^"]*">',
                '<meta name="twitter:title" content="%s">' % html.escape(p['title'], quote=True), head)
    head = sub1(r'<meta name="twitter:description" content="[^"]*">',
                '<meta name="twitter:description" content="%s">' % html.escape(p['desc'], quote=True), head)
    head = sub1(r'<meta name="twitter:image" content="[^"]*">',
                '<meta name="twitter:image" content="https://explorewhitedesert.com%s">' % p['photos'][0][0], head)
    head = sub1(r'<meta name="twitter:image:alt" content="[^"]*">',
                '<meta name="twitter:image:alt" content="%s">' % html.escape(p['photos'][0][3], quote=True), head)
    head = re.sub(r'<script type="application/ld\+json">.*?</script>', '', head, flags=re.S)

    gallery = {
        '@context': 'https://schema.org',
        '@type': 'ImageGallery',
        'name': p['title'],
        'description': p['desc'],
        'url': p['url'],
        'inLanguage': 'en',
        'isPartOf': {'@id': 'https://explorewhitedesert.com/#business'},
        'image': [{'@type': 'ImageObject',
                   'contentUrl': 'https://explorewhitedesert.com' + ph[0],
                   'caption': ph[3], 'width': ph[1], 'height': ph[2]} for ph in p['photos']],
    }
    head = head.replace('</head>', '<script type="application/ld+json">%s</script>\n</head>'
                        % json.dumps(gallery, ensure_ascii=False))

    slides = []
    for n, (src_, w, h, cap) in enumerate(p['photos']):
        w, h = real_dim(src_, (w, h))
        slides.append(
            '<figure class="ph-slide%s" data-cap="%s"><img src="%s" width="%d" height="%d" alt="%s" loading="%s"></figure>'
            % (' is-on' if n == 0 else '', html.escape(cap, quote=True), src_, w, h,
               html.escape(cap, quote=True), 'eager' if n == 0 else 'lazy'))

    dots = ''.join('<button type="button" aria-label="Photo %d"%s></button>'
                   % (n + 1, ' aria-current="true"' if n == 0 else '') for n in range(len(p['photos'])))

    wa = ('https://wa.me/201278220004?text=' + p['wa_text'] +
          '&utm_source=website&utm_medium=whatsapp&utm_campaign=' + p['wa_campaign'])

    body = ('<div class="wrap">\n<h1>__H1__</h1>\n<div class="ph-intro">\n<p>__INTRO__</p>\n</div>\n'
            + base.CSS
            + '\n<div class="ph-carousel" id="phCarousel" aria-roledescription="carousel" aria-label="Photographs of __H1A__">\n'
            + '<div class="ph-stage" id="phStage">\n'
            + '\n'.join(slides)
            + '\n</div>\n<p class="ph-cap" id="phCap"></p>\n<div class="ph-bar">\n'
            + '<button type="button" class="ph-arrow" id="phPrev" aria-label="Previous photo">&#8249;</button>\n'
            + '<div class="ph-dots" id="phDots">' + dots + '</div>\n'
            + '<button type="button" class="ph-arrow" id="phNext" aria-label="Next photo">&#8250;</button>\n'
            + '<span class="ph-count" id="phCount" aria-hidden="true">1 / ' + str(len(p['photos'])) + '</span>\n'
            + '</div>\n</div>\n\n'
            + '<div style="max-width:780px;margin:26px auto;padding:16px 20px;background:#fff;border:1px solid rgba(43,28,16,.12);border-radius:14px;text-align:center">\n'
            + '<p style="margin:0 0 10px"><span style="font-weight:700">See it yourself.</span> Two days and one night in the White Desert from Cairo, with the mushroom and chicken rocks on the way in: 4x4, Bedouin guide, camp and all meals included. You pay after the trip, and cancelling costs nothing.</p>\n'
            + '<p style="margin:0"><a data-placement="in-text" href="__WA__" rel="noopener" style="color:#158443;font-weight:700">Ask about dates on WhatsApp</a> &middot; <a href="/white-desert-safari-2-days/">See the two-day programme</a></p>\n'
            + '</div>\n\n<h2>Where they are</h2>\n<p>__WHERE__</p>\n</div>\n')
    body = (body.replace('__H1A__', html.escape(p['h1']))
                .replace('__H1__', html.escape(p['h1']))
                .replace('__INTRO__', html.escape(p['intro']))
                .replace('__WA__', wa)
                .replace('__WHERE__', p['where']))

    page = head + body + tail
    if '</body>' in tail:
        page = page.replace('</body>', base.JS + '\n</body>')
    else:
        page += base.JS
    os.makedirs(p['dir'], exist_ok=True)
    open(os.path.join(p['dir'], 'index.html'), 'w', encoding='utf-8').write(page)
    print('wrote %s/index.html %d bytes, %d slides' % (p['dir'], len(page), len(p['photos'])))


if __name__ == '__main__':
    build(sys.argv[1] if len(sys.argv) > 1 else 'mushroom-rock')
