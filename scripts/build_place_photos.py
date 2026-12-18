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

DEFAULT_BOX = ('<span style="font-weight:700">See it yourself.</span> Two days and one '
               'night in the White Desert from Cairo, with the mushroom and chicken rocks '
               'on the way in: 4x4, Bedouin guide, camp and all meals included. You pay '
               'after the trip, and cancelling costs nothing.')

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
    'crystal-mountain': {
        'dir': 'crystal-mountain-photos',
        'url': 'https://explorewhitedesert.com/crystal-mountain-photos/',
        'title': 'Crystal Mountain, White Desert: photographs of the quartz ridge',
        'desc': ('Photographs of Crystal Mountain (Gebel al-Kristal) beside the road between '
                 'Bahariya and the White Desert: the dripped quartz rock, the ridge and the '
                 'sand around it, taken on our own trips.'),
        'h1': 'Crystal Mountain in photographs',
        'intro': ('Crystal Mountain is a low ridge of quartz beside the road between Bahariya '
                  'and the White Desert. It is not a mountain in any real sense and it takes '
                  'ten minutes, but it is the one stop where you can put your hand on the '
                  'crystal: the face of the rock has dripped into columns of it.'),
        'photos': [
            ('/img/crystal/cm-crystal-960.webp', 928, 1238,
             'The dripped crystal rock, its face hung with columns of crystal'),
            ('/img/bahariya-crystal-mountain.webp', 1200, 354,
             'The whole crystal ridge in a wide panorama, a lone visitor on the sand'),
            ('/img/crystal/cm-rock-960.webp', 960, 432,
             'A guest standing on top of the crystal ridge, the desert open behind'),
            ('/img/crystal/cm-top-960.webp', 923, 1245,
             'A guest on the crystal ridge under a heavy sky, the plain behind'),
        ],
        'where': ('Crystal Mountain stands on the tarmac between Bahariya and the White '
                  'Desert, about forty minutes out of Bawiti, so every trip passes it. More on '
                  '<a href="/crystal-mountain/">Crystal Mountain</a>, '
                  '<a href="/bahariya-oasis-photos/">Bahariya Oasis in photographs</a> and '
                  '<a href="/white-desert/">the White Desert</a>.'),
        'wa_campaign': 'crystal-mountain',
        'wa_text': ('Hello%21%20I%20saw%20the%20photos%20of%20Crystal%20Mountain%20on'
                    '%20explorewhitedesert.com%20and%20I%20would%20like%20to%20ask'
                    '%20about%20dates%20and%20the%20price.'),
    },
    'gara-cave': {
        'dir': 'gara-cave-photos',
        'url': 'https://explorewhitedesert.com/gara-cave-photos/',
        'title': 'The Gara Cave (Djara) in photographs',
        'desc': ('Photographs inside the Gara Cave, also called Djara: the stalactite ceiling, '
                 'the flowstone columns, the lit chambers and the dry pool floor, from our '
                 'three-day trips from Cairo.'),
        'h1': 'The Gara Cave in photographs',
        'intro': ('The Gara Cave, which most people here call Djara, is the one day of the '
                  'three-day trip that has nothing to do with sand. You walk down into a '
                  'chamber of stalactites and flowstone that runs a long way back, lit so you '
                  'can see it. These are photographs from inside it.'),
        'photos': [
            ('/img/gara/djara-arms-out.webp', 720, 540,
             'Arms out in the lit chamber, stalactites hanging above and lights along the floor'),
            ('/img/gara/djara-ceiling-1080.webp', 1080, 811,
             'The cave ceiling: white crystal stalactites with an orange-lit wall behind'),
            ('/img/gara/djara-column.webp', 720, 900,
             'A column of flowstone lit from the floor, curtains of stalactites behind it'),
            ('/img/gara/djara-curtain.webp', 720, 960,
             'A white folded column against the orange drapery of the cave wall'),
            ('/img/gara/gara-pool-corridor-1600.webp', 1237, 929,
             'A corridor of stalactites over the rippled floor of the dry pool'),
            ('/img/gara/gara-stalactite-wall-1600.webp', 1238, 928,
             'The wall of stalactites in the main chamber, lit orange'),
        ],
        'where': ('The cave is the extra day on the three-day trip, reached from the White '
                  'Desert side. More on <a href="/gara-cave/">the Gara Cave</a>, '
                  '<a href="/white-desert-safari-3-days-gara-cave/">the three-day programme</a> '
                  'and <a href="/white-desert/">the White Desert</a>.'),
        'box_text': ('<span style="font-weight:700">See it yourself.</span> Three days and two '
                     'nights from Cairo with the cave day: 4x4, Bedouin guide, camp and all '
                     'meals included. You pay after the trip, and cancelling costs nothing.'),
        'box_link': '/white-desert-safari-3-days-gara-cave/',
        'box_label': 'See the three-day programme',
        'wa_campaign': 'gara-cave',
        'wa_text': ('Hello%21%20I%20saw%20the%20photos%20of%20the%20Gara%20Cave%20on'
                    '%20explorewhitedesert.com%20and%20I%20would%20like%20to%20ask'
                    '%20about%20dates%20and%20the%20price.'),
    },
    'camp': {
        'dir': 'white-desert-camp-photos',
        'url': 'https://explorewhitedesert.com/white-desert-camp-photos/',
        'title': 'A night in the White Desert camp, in photographs',
        'desc': ('Photographs of a night at our camp in the White Desert: the fires at dusk, '
                 'guests round the fire, the tents lit up, and the Milky Way over the chalk '
                 'after the lights go out.'),
        'h1': 'The camp at night, in photographs',
        'intro': ('The camp goes up in the chalk before sunset and comes down after breakfast. '
                  'Between those two, there is the fire, dinner, and then the sky, which is the '
                  'reason most people remember the night more than the day. These are '
                  'photographs from our own camps.'),
        'photos': [
            ('/img/camp/camp-dusk-fires-960.webp', 959, 1198,
             'The fire baskets lit at dusk, chairs set round them, chalk formations behind'),
            ('/img/camp/camp-fire-guests-960.webp', 928, 1238,
             'Guests sitting round the fire after sunset, a bright planet overhead'),
            ('/img/camp-tent-lit-night-960.webp', 928, 1238,
             'The big tent lit up at night, the moon rising over the fire beyond it'),
            ('/img/camp/camp-dinner-960.webp', 960, 720,
             'The kitchen tent lit from inside after dark, its door propped open'),
            ('/img/campfire-colorful-tents-780.webp', 780, 781,
             'The fire lit in front of the row of dome tents, the chalk wall behind'),
            ('/img/camp/camp-tents-bluehour-960.webp', 959, 1198,
             'The tents under a sky full of stars, the fire still going'),
            ('/img/camp/milkyway-tent-960.webp', 960, 1025,
             'A lit tent under the Milky Way, chalk rocks standing round it'),
        ],
        'where': ('The camp is wherever the day ends, somewhere in the chalk south of the '
                  'road. More on <a href="/white-desert/">the White Desert</a>, '
                  '<a href="/white-desert-photos/">the desert in photographs</a> and '
                  '<a href="/white-desert-safari-2-days/">the two-day programme</a>.'),
        'wa_campaign': 'white-desert-camp',
        'wa_text': ('Hello%21%20I%20saw%20the%20photos%20of%20the%20camp%20at%20night%20on'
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
            + '<p style="margin:0 0 10px">__BOXTEXT__</p>\n'
            + '<p style="margin:0"><a data-placement="in-text" href="__WA__" rel="noopener" style="color:#158443;font-weight:700">Ask about dates on WhatsApp</a> &middot; <a href="__BOXLINK__">__BOXLABEL__</a></p>\n'
            + '</div>\n\n<h2>Where they are</h2>\n<p>__WHERE__</p>\n</div>\n')
    body = (body.replace('__H1A__', html.escape(p['h1']))
                .replace('__H1__', html.escape(p['h1']))
                .replace('__INTRO__', html.escape(p['intro']))
                .replace('__WA__', wa)
                .replace('__BOXTEXT__', p.get('box_text', DEFAULT_BOX))
                .replace('__BOXLINK__', p.get('box_link', '/white-desert-safari-2-days/'))
                .replace('__BOXLABEL__', p.get('box_label', 'See the two-day programme'))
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
