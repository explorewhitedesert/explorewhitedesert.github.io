#!/usr/bin/env python3
"""Build the unpublished Siwa Oasis draft page.

Destination facts come from the Siwa Oasis article on Wikipedia (location between
the Qattara Depression and the Great Sand Sea, 50 km from the Egypt-Libya border,
560 km from Cairo, about 200 springs, two large salt lakes, date palms and olives,
the oracle of Amun at Aghurmi, Cleopatra's Bath, Lake Aftnas, Shali old town,
Gabal Al-Dakrour). Commercial terms are Kareem's own, from his pages and llms.txt.
There is no price, no duration and no photograph, because none of those is
established for Siwa.
"""
import re

SRC = '/tmp/site/white-desert-bahariya-adventure-3-days/index.html'
OUT = '/tmp/site/siwa-oasis/index.html'
URL = 'https://explorewhitedesert.com/siwa-oasis/'
WA = 'https://wa.me/201278220004?text=Hello%21%20I%20would%20like%20to%20ask%20about%20a%20trip%20to%20Siwa%20Oasis.'
TITLE = 'Siwa Oasis tour: springs, salt lakes and the oracle of Amun'
DESC = ('Siwa Oasis in Egypt\'s Western Desert: about 200 springs, two salt lakes, the oracle of Amun '
        'and the old town of Shali, 560 km from Cairo. A Bedouin guide and a 4x4. Pay after the trip.')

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

trip = '''<script type="application/ld+json">{"@context":"https://schema.org","@graph":[{"@type":"TouristTrip","@id":"%(url)s#trip","name":"Siwa Oasis","description":"%(desc)s","touristType":["Adventure travelers","Couples","Solo travelers","Small groups"],"provider":{"@id":"https://explorewhitedesert.com/#business"},"itinerary":{"@type":"ItemList","itemListElement":[{"@type":"ListItem","position":1,"name":"Shali, the old town","description":"The old mud-brick town inside the oasis, eroded by the rare rain; only its mosque has been repaired and is still in use."},{"@type":"ListItem","position":2,"name":"The oracle of Amun at Aghurmi","description":"The ruins of the temple that gave Siwa its ancient name, Oasis of Amun-Ra."},{"@type":"ListItem","position":3,"name":"Cleopatra's Bath","description":"An antique natural spring in the oasis."},{"@type":"ListItem","position":4,"name":"Lake Aftnas and the salt lakes","description":"Lake Aftnas at the edge of the oasis, and the two large salt lakes fed by drainage water from the farms."},{"@type":"ListItem","position":5,"name":"The springs and the groves","description":"About 200 natural springs, and thousands of date palms and olives."},{"@type":"ListItem","position":6,"name":"The Great Sand Sea","description":"The dunes that run west from the oasis toward the Libyan plateau."}]}}]}</script>''' % {'url': URL, 'desc': DESC}
head = head + '<style>.reveal{opacity:1!important;transform:none!important;animation:none!important;visibility:visible!important}</style>' + trip

body_start = h.find('<body')
nav_start = h.find('<nav class="nav"', body_start)
nav_end = h.find('</nav>', nav_start) + len('</nav>')
body_open = h[body_start:nav_start]
nav = h[nav_start:nav_end]
foot_start = h.find('<footer')
footer = h[foot_start:]

body_open = re.sub(r'<div class="ewd-pb".*?</div></div></div>', '', body_open, flags=re.S)
body_open = re.sub(r'data-pb-price="[^"]*"', '', body_open)
body_open = re.sub(r'data-pb-sub="[^"]*"', '', body_open)
body_open = body_open.replace('data-trip-name="Three days from Cairo: two nights in the White Desert, a morning in Bahariya"',
                              'data-trip-name="Siwa Oasis"')
body_open = re.sub(r'<a data-placement="trip-page" href="https://wa\.me/[^"]*"',
                   '<a data-placement="siwa-page" href="%s"' % WA, body_open)

def wa(text, placement='siwa-page'):
    return '<a data-placement="%s" class="btn" href="%s">%s</a>' % (placement, WA, text)

content = '''
<section style="padding:34px 0 6px"><div class="wrap reveal">
<p class="eyebrow">The Western Desert</p>
<h1>Siwa Oasis</h1>
<p class="lede">Siwa sits between the Qattara Depression and the Great Sand Sea, 50 km from the Libyan border and 560 km from Cairo: about 200 natural springs, two large salt lakes, thousands of date palms and olives, the ruins of the oracle of Amun, and the old mud-brick town of Shali. We take guests out there with a Bedouin guide and a 4x4.</p>
<p style="margin:18px 0 0;font-weight:700;color:#5b5245">Bedouin guide &middot; 4x4 &middot; pay after the trip</p>
<p style="margin:22px 0 0">%(wa1)s</p>
</div></section>

<section id="program" style="background:var(--white)"><div class="wrap reveal">
<h2>What is out there</h2>
<div class="tl">
<div class="tl-stop"><div class="when">Shali, the old town</div><p>The mud-brick town inside the oasis, slowly eroded by the rare rain. Only one building in it, the mosque, has been repaired and is still in use.</p></div>
<div class="tl-stop"><div class="when">The oracle of Amun at Aghurmi</div><p>The ruins of the temple that gave Siwa its ancient name, Oasis of Amun-Ra, and the reason travellers have come here for two thousand years.</p></div>
<div class="tl-stop"><div class="when">Cleopatra's Bath</div><p>An antique natural spring in the oasis.</p></div>
<div class="tl-stop"><div class="when">Lake Aftnas and the salt lakes</div><p>Lake Aftnas at the edge of the oasis, and the two large salt lakes fed by drainage water from the farms.</p></div>
<div class="tl-stop"><div class="when">The springs and the groves</div><p>About 200 natural springs, and thousands of date palms and olives around them.</p></div>
<div class="tl-stop"><div class="when">The Great Sand Sea</div><p>The dunes that run west from the oasis toward the Libyan plateau.</p></div>
</div>
</div></section>

<section class="included" id="included"><div class="wrap reveal">
<h2>What you travel with</h2>
<div style="display:grid;gap:26px;grid-template-columns:repeat(auto-fit,minmax(240px,1fr))" class="inc-two">
<div><h3 style="font-size:1.12rem">With you</h3><ul class="inc-grid reveal">
<li>A 4x4 and its driver</li>
<li>A Bedouin guide all day</li>
<li>Water and tea in the car</li>
</ul></div>
<div><h3 style="font-size:1.12rem">Not included</h3><ul class="inc-grid reveal">
<li>Personal extras and souvenirs</li>
<li>Tips to the team</li>
<li>Travel insurance</li>
</ul></div>
</div>
<div class="note-price reveal"><b>You pay after the trip. Nothing is paid before it: no deposit, no card. If you cancel you owe nothing: see our <a href="/booking-policy/" style="color:var(--accent-dark);font-weight:700">booking and cancellation policy</a>.</b></div>
</div></section>

<section id="faq" class="faq"><div class="wrap reveal">
<h2>Before you book</h2>
<details><summary>How far is Siwa from Cairo?</summary><p>560 km, in the Western Desert, with the Great Sand Sea on one side and the Qattara Depression on the other. The oasis itself is about 50 km from the Libyan border. It is a long way, so tell us how many days you have and we will say honestly what fits.</p></details>
<details><summary>How many days does it take?</summary><p>That depends on what you want to see and how much driving you want in one go. Send us your dates on WhatsApp and we will set out a route rather than guess at one here.</p></details>
<details><summary>What does it cost?</summary><p>The price is agreed in writing on WhatsApp before you travel, and nothing is paid in advance.</p></details>
<details><summary>When do I pay?</summary><p>After the trip. Nothing is paid before it: no deposit, no card. If you cancel you owe nothing.</p></details>
<details><summary>How do I book?</summary><p>On WhatsApp at +20 127 822 0004, answered within 10 minutes, 24 hours a day. Tell us your dates, how many of you there are and where you are staying.</p></details>
</div></section>

<section class="cta-band"><div class="wrap reveal"><h2>Siwa, at the far end of the desert</h2><p>Send us your dates on WhatsApp and we will tell you what fits and what it costs.</p>%(wa2)s</div></section>
''' % {'wa1': wa('Ask about Siwa on WhatsApp'), 'wa2': wa('Book on WhatsApp')}

page = head + '</head>\n' + body_open + nav + content + footer
open(OUT, 'w', encoding='utf-8').write(page)
print('written', OUT, len(page))
for k in ['noindex', 'siwa', '<title>', 'ld+json']:
    print(' ', k, page.count(k))
