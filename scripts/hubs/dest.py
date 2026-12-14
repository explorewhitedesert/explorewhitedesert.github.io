# -*- coding: utf-8 -*-
"""Two destination pages the site was missing: /gara-cave/ and /hot-springs/.

Both are English-only, the way several of the site's other destination pages
are (/white-desert/, /bahariya-oasis-tour/, /white-desert-national-park/). Every
fact below is taken from pages already on the site: the Gara Cave day from
/white-desert-safari-3-days-gara-cave/, the springs from /bahariya-oasis-tour/,
/guides/bahariya-oasis-guide/, /guides/cairo-to-white-desert/ and the review
quoted on /reviews/.

Run from the repo root: python3 scripts/hubs/dest.py
"""
import io, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.dirname(HERE))
import build as B
import cards

BASE = B.BASE

PAGES = {}

PAGES['gara-cave'] = dict(
    title='The Gara Cave, Egypt: what the cave day is like | Explore White Desert',
    desc='The Gara Cave is the day that makes our 3-day trip different: limestone formations, a longer day on your feet, and access we confirm before you book.',
    h1='The Gara Cave: the day that makes the 3-day trip different',
    lede='The cave is one day of the three, and it is the reason people choose the Gara trip over the other 3-day program. Here is what that day is, what it asks of you, and what we cannot promise.',
    img='/img/prog-gara-cave.webp',
    alt='Inside the Gara Cave, limestone formations in the White Desert area',
    sections=[
        ('The cave is one day of the three',
         'After breakfast at camp you leave for the Gara Cave area. The day is built around the cave and the desert around it, with scenic stops on the way and lunch during the expedition rather than back at the car. You are back at camp in the late afternoon, and the light on the way back is the light photographers wait for.'),
        ('What you see inside and outside it',
         'Limestone formations in the cave, and open desert outside it: the same country you crossed on day one, seen from a different road, with more open ground, fewer formations, and long stretches where the only thing to look at is the colour of the sand and the shape of the horizon.'),
        ('The honest part: access',
         'The cave is the part of the trip that depends on conditions outside our control. Access is subject to road conditions, permits and local regulations, and we confirm the route and the timing with you before you book rather than on the morning. If the cave cannot be reached on your dates we tell you, rather than drive you at it and hope. The rest of the trip still runs, and the desert around the cave is not a consolation prize.'),
        ('What the day asks of you',
         'It is a longer day on your feet than the camp days: in and out of the 4x4, walking to the cave, and walking again at the stops. That is not difficult walking, but it is more than sitting by a fire. If anyone in your group has a knee, a back or a heart condition that limits a day out, tell us when you book and we will plan the day honestly with you.'),
        ('What to bring',
         'A torch, which is useful at camp and more useful underground. Shoes that can take sand and a little walking. A warm layer for the evening, and a power bank, because there is nothing to plug into.'),
        ('Who it suits',
         'Photographers, walkers, and people who like the idea of a cave more than the idea of a fourth viewpoint. It also suits families with older children who can handle a longer day out. If the cave is the reason you are looking at the three-day trips, this is the one. If you are choosing between them for no particular reason, the Explorer is the simpler trip: one less thing that depends on permits.'),
    ],
    cta=('See the Gara Cave trip', '/white-desert-safari-3-days-gara-cave/',
         'The middle day of the 3-day White Desert and Gara Cave trip, from Cairo with pickup at any address in the city.',
         ('The 2-day trip instead', '/white-desert-safari-2-days/')),
)

PAGES['hot-springs'] = dict(
    title='Hot springs in Bahariya Oasis: where they are and how to see them',
    desc='The warm springs around Bawiti and El Heiz, the hot spring pools local families use, and the cold spring on the desert route: what each one is.',
    h1='The hot springs of Bahariya Oasis',
    lede='Bahariya is a working oasis and the water under it comes up warm. The springs are one of the reasons the oasis is worth more than a lunch stop, and they are a different thing from the cold spring further down the desert route.',
    img='/img/k26-hot-spring-guests.webp',
    alt='Guests at a warm spring in Bahariya Oasis, Egypt',
    sections=[
        ('Bahariya is a working oasis, and the water comes up warm',
         'Bawiti, the main town, sits in a bowl of palm groves and hot springs. The warm water feeds the orchards and the pools, and the hot spring pools in the oasis are where local families spend Friday afternoons. It is not a spa and there is no promenade: it is a pool of warm water in a working town, used by the people who live there.'),
        ('El Heiz, on the road south',
         'El Heiz is the stop on the road where the warm and cold springs sit together, and where you stretch your legs on the way to the desert. It is a short stop on the route rather than a detour, and it is the easiest place to feel the warm water without giving up a morning.'),
        ('The cold spring is a different thing',
         'The spring most guests remember is the cold one: a natural spring hidden in the dunes, cold even in summer, and a swim people talk about afterwards. It is on the 2-day route after the Black Desert and before Crystal Mountain, and it has nothing to do with the warm springs in town.'),
        ('Where it fits in your trip',
         'The oasis is where the 4x4, the guide and the kitchen come from, so every trip passes through it. On the 2-day trip you see it for lunch while the 4x4 is loaded. If you want time in the oasis rather than a pass-through, the 3-day White Desert and Bahariya trip gives the last morning to the palm grove, the old oasis, the salt lake and English Mountain. If the springs are the reason you are coming, tell us before you book and we will say honestly how much time the day allows, and whether a stop on the drive back is the better way to do it.'),
        ('Practical',
         'If you plan to get in, bring a towel and a change of clothes. The guide handles the stops and nothing here is booked separately, the same as the rest of the route.'),
    ],
    cta=('The 3-day trip with the oasis morning', '/white-desert-bahariya-adventure-3-days/',
         'Two nights in the White Desert and a morning in Bahariya: palm grove, old oasis, salt lake and English Mountain.',
         ('The 2-day trip', '/white-desert-safari-2-days/')),
)


def page(slug, d):
    sh = B.shell('en')
    url = '/%s/' % slug
    full = BASE + url
    cluster = [('en', full), ('en-US', full), ('en-GB', full), ('en-AU', full), ('x-default', full)]
    body = ['<div class="wrap">']
    body.append('<div class="crumbs"><a href="%s">%s</a> &rsaquo; <a href="/destination/">%s</a> &rsaquo; %s</div>'
                % (sh['home_href'], B.esc(sh['home_label']), B.esc(cards.EN['nav_dest']), B.esc(d['h1'])))
    body.append('<h1>%s</h1>' % B.esc(d['h1']))
    body.append('<p class="lede">%s</p>' % B.esc(d['lede']))
    body.append('<div class="hero" style="margin:26px 0 8px"><img src="%s" alt="%s" width="1080" height="810" '
                'style="width:100%%;border-radius:16px;display:block" loading="eager"></div>' % (d['img'], B.esc(d['alt'])))
    for h2, text in d['sections']:
        body.append('<h2>%s</h2>' % B.esc(h2))
        body.append('<p>%s</p>' % B.esc(text))
    label, link, line, alt = d['cta']
    body.append('<div class="cta" style="background:#17130f;color:#fbf7f0;padding:34px 26px;border-radius:18px;margin:36px 0 10px">'
                '<h2 style="color:#fbf7f0;margin-top:0">%s</h2><p style="color:#d8cfc4">%s</p>'
                '<a class="btn" style="background:#198844;color:#fff!important;text-decoration:none;display:inline-block;'
                'padding:14px 24px;border-radius:999px;font-weight:800" href="%s">%s</a> '
                '<a style="color:#fbf7f0;margin-left:16px;font-weight:700" href="%s">%s &rarr;</a></div>'
                % (B.esc(d['h1']), B.esc(line), link, B.esc(label), alt[1], B.esc(alt[0])))
    body.append('</div>')
    jl = {"@context": "https://schema.org", "@graph": [
        {"@type": "TouristAttraction", "name": d['h1'], "url": full, "description": d['desc'],
         "image": BASE + d['img'], "isPartOf": {"@id": BASE + "/#business"},
         "touristType": ["couples", "families", "photographers"]},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": sh['home_label'], "item": BASE + sh['home_href']},
            {"@type": "ListItem", "position": 2, "name": "Destinations", "item": BASE + "/destination/"},
            {"@type": "ListItem", "position": 3, "name": d['h1'], "item": full}]}]}
    head = B.build_head(sh, 'en', url, d['title'], d['desc'], jl, cluster=cluster)
    msg = 'Hello! I was reading "%s" on explorewhitedesert.com and I would like to ask about dates and the price.' % d['h1']
    top = B.re.sub(r'https://wa\.me/201278220004\?text=[^"&]*&utm_source=website&utm_medium=whatsapp&utm_campaign=[^"]*',
                   B.wa_link('en', url, msg), sh['top'])
    tail = B.re.sub(r'https://wa\.me/201278220004\?text=[^"&]*&utm_source=website&utm_medium=whatsapp&utm_campaign=[^"]*',
                    B.wa_link('en', url, msg), sh['tail'])
    top = B.re.sub(r'<body[^>]*>', lambda m: '<body data-trip-name="%s">' % B.esc(d['h1']), top, count=1)
    return url, head + top + '\n'.join(body) + '\n' + tail


def main():
    made = []
    for slug, d in PAGES.items():
        url, html = page(slug, d)
        B.write(url.strip('/') + '/index.html', html)
        made.append(url)
    print('destination pages written:', made)


if __name__ == '__main__':
    main()
