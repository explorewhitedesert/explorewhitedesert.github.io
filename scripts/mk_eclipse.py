#!/usr/bin/env python3
"""Build the unpublished total solar eclipse 2027 draft page.

Eclipse facts come from the Wikipedia article "Solar eclipse of August 2, 2027":
total eclipse on Monday 2 August 2027, duration at maximum 383 s (6 min 23 s),
greatest eclipse 10:07:50 UTC at 25.5N 33.2E, path width 258 km, path across the
Strait of Gibraltar, Spain, Morocco, Algeria, Tunisia, Libya, Luxor in Egypt,
then Saudi Arabia. Commercial terms are Kareem's own. No price, no itinerary.
"""
import re

SRC = '/tmp/site/white-desert-bahariya-adventure-3-days/index.html'
OUT = '/tmp/site/solar-eclipse-2027/index.html'
URL = 'https://explorewhitedesert.com/solar-eclipse-2027/'
WA = 'https://wa.me/201278220004?text=Hello%21%20I%20would%20like%20to%20ask%20about%20the%20total%20solar%20eclipse%20of%202%20August%202027.'
TITLE = 'Total solar eclipse in Egypt, 2 August 2027'
DESC = ('On Monday 2 August 2027 the Moon covers the Sun over Egypt for up to 6 minutes 23 seconds, '
        'with Luxor under the centre of the path. What we can arrange, and what we will not promise.')

h = open(SRC, encoding='utf-8').read()
head = h[:h.find('</head>')]
head = re.sub(r'\s*<link rel="alternate"[^>]*>', '', head)
head = re.sub(r'<title>.*?</title>', '<title>%s</title>' % TITLE, head, count=1)
head = re.sub(r'<meta name="description" content="[^"]*">',
              '<meta name="description" content="%s">' % DESC.replace('"', '&quot;'), head, count=1)
head = re.sub(r'<link rel="canonical" href="[^"]*">',
              '<link rel="canonical" href="%s">\n<meta name="robots" content="noindex,nofollow">' % URL, head, count=1)
for prop, val in [('og:title', TITLE), ('og:description', DESC), ('og:url', URL)]:
    head = re.sub(r'<meta property="%s" content="[^"]*">' % prop,
                  '<meta property="%s" content="%s">' % (prop, val.replace('"', '&quot;')), head, count=1)
for name in ['twitter:title', 'twitter:description']:
    val = TITLE if 'title' in name else DESC
    head = re.sub(r'<meta name="%s" content="[^"]*">' % name,
                  '<meta name="%s" content="%s">' % (name, val.replace('"', '&quot;')), head, count=1)
head = re.sub(r'<script type="application/ld\+json">.*?</script>', '', head, flags=re.S)

trip = '''<script type="application/ld+json">{"@context":"https://schema.org","@graph":[{"@type":"TouristTrip","@id":"%(url)s#trip","name":"Total solar eclipse in Egypt, 2 August 2027","description":"%(desc)s","provider":{"@id":"https://explorewhitedesert.com/#business"},"itinerary":{"@type":"ItemList","itemListElement":[{"@type":"ListItem","position":1,"name":"The eclipse","description":"A total solar eclipse on Monday 2 August 2027, with up to 6 minutes 23 seconds of totality at maximum and greatest eclipse at 10:07:50 UTC."},{"@type":"ListItem","position":2,"name":"The path","description":"Totality runs from the eastern Atlantic across the Strait of Gibraltar, Spain, Morocco, Algeria, Tunisia, Libya and Egypt, then Saudi Arabia."},{"@type":"ListItem","position":3,"name":"Where in Egypt","description":"Luxor, in southern Egypt, sits under the centre of the path, where the band of totality is 258 km wide."},{"@type":"ListItem","position":4,"name":"The White Desert","description":"Bahariya Oasis is about 480 km north-west of the path, so the White Desert sees a partial eclipse, not totality."}]}}]}</script>''' % {'url': URL, 'desc': DESC}
head = head + '<style>.reveal{opacity:1!important;transform:none!important;animation:none!important;visibility:visible!important}</style>' + trip

body_start = h.find('<body')
nav_start = h.find('<nav class="nav"', body_start)
nav_end = h.find('</nav>', nav_start) + len('</nav>')
body_open = h[body_start:nav_start]
nav = h[nav_start:nav_end]
footer = h[h.find('<footer'):]

body_open = re.sub(r'<div class="ewd-pb".*?</div></div></div>', '', body_open, flags=re.S)
body_open = re.sub(r'data-pb-price="[^"]*"', '', body_open)
body_open = re.sub(r'data-pb-sub="[^"]*"', '', body_open)
body_open = body_open.replace('data-trip-name="Three days from Cairo: two nights in the White Desert, a morning in Bahariya"',
                              'data-trip-name="Total solar eclipse in Egypt, 2 August 2027"')
body_open = re.sub(r'<a data-placement="trip-page" href="https://wa\.me/[^"]*"',
                   '<a data-placement="eclipse-page" href="%s"' % WA, body_open)

def wa(text, placement='eclipse-page'):
    return '<a data-placement="%s" class="btn" href="%s">%s</a>' % (placement, WA, text)

content = '''
<section style="padding:34px 0 6px"><div class="wrap reveal">
<p class="eyebrow">Monday 2 August 2027</p>
<h1>Total solar eclipse in Egypt</h1>
<p class="lede">On Monday 2 August 2027 the Moon covers the Sun over Egypt for up to 6 minutes 23 seconds, one of the longest totals this century. The centre of the path crosses southern Egypt at Luxor. We are a White Desert team, and the White Desert is not in that path, so read what follows before you book anything with us.</p>
<p style="margin:18px 0 0;font-weight:700;color:#5b5245">2 August 2027 &middot; up to 6 min 23 s &middot; Luxor, not Bahariya</p>
<p style="margin:22px 0 0">%(wa1)s</p>
</div></section>

<section id="program" style="background:var(--white)"><div class="wrap reveal">
<h2>What happens that morning</h2>
<div class="tl">
<div class="tl-stop"><div class="when">The eclipse</div><p>A total solar eclipse: the Moon covers the Sun completely and day turns to dark for anyone standing inside the narrow band of totality.</p></div>
<div class="tl-stop"><div class="when">How long</div><p>Up to 6 minutes 23 seconds at the point of greatest eclipse, which falls at 10:07:50 UTC.</p></div>
<div class="tl-stop"><div class="when">The band</div><p>Totality is only visible inside a band about 258 km wide. Outside it, you see a partial eclipse and nothing goes dark.</p></div>
<div class="tl-stop"><div class="when">The path</div><p>From the eastern Atlantic across the Strait of Gibraltar, Spain, Morocco, Algeria, Tunisia, Libya and Egypt, then on to Saudi Arabia.</p></div>
<div class="tl-stop"><div class="when">Where in Egypt</div><p>Luxor, in the south, sits under the centre of the path.</p></div>
</div>
</div></section>

<section class="included" id="included"><div class="wrap reveal">
<h2>Honest about the White Desert</h2>
<p>Bahariya Oasis, where we live and run every trip, is about 480 km north-west of the path. From the White Desert you would see the light go strange and a bite taken out of the Sun, but you would not see totality, and we will not sell you a White Desert trip as an eclipse trip.</p>
<p>What we can do is tell you honestly what we can arrange for Luxor and what we cannot, and put you with people we trust there. Send us how many of you there are and what you want from the trip.</p>
<div class="note-price reveal"><b>You pay after the trip. Nothing is paid before it: no deposit, no card. If you cancel you owe nothing: see our <a href="/booking-policy/" style="color:var(--accent-dark);font-weight:700">booking and cancellation policy</a>.</b></div>
</div></section>

<section id="faq" class="faq"><div class="wrap reveal">
<h2>Before you book</h2>
<details><summary>When exactly is the eclipse?</summary><p>Monday 2 August 2027. The point of greatest eclipse is at 10:07:50 UTC, which is early afternoon in Egypt, and totality lasts up to 6 minutes 23 seconds there.</p></details>
<details><summary>Where in Egypt should I be?</summary><p>Luxor, in southern Egypt, is under the centre of the path. Totality is only visible inside a band about 258 km wide, so being near the centre line is what buys you the full six minutes.</p></details>
<details><summary>Can I watch it from the White Desert?</summary><p>No, not totality. Bahariya Oasis is about 480 km north-west of the path, so from the White Desert you get a partial eclipse. We would rather tell you that now than take your money and have you watch the sky dim.</p></details>
<details><summary>What does it cost?</summary><p>The price is agreed in writing on WhatsApp before you travel, and nothing is paid in advance.</p></details>
<details><summary>How do I book?</summary><p>On WhatsApp at +20 127 822 0004, answered within 10 minutes, 24 hours a day. Tell us how many of you there are and what you want to do around the eclipse.</p></details>
</div></section>

<section class="cta-band"><div class="wrap reveal"><h2>2 August 2027 is a fixed date</h2><p>Send us a message on WhatsApp and we will tell you honestly what we can arrange, and what we cannot.</p>%(wa2)s</div></section>
''' % {'wa1': wa('Ask about the eclipse on WhatsApp'), 'wa2': wa('Talk to us on WhatsApp')}

page = head + '</head>\n' + body_open + nav + content + footer
open(OUT, 'w', encoding='utf-8').write(page)
print('written', OUT, len(page), '| noindex', page.count('noindex'), '| ld+json', page.count('ld+json'))
