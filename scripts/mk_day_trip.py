#!/usr/bin/env python3
"""Build the unpublished White Desert day-trip draft page.

Everything factual here comes from Kareem's own pages and llms.txt: the route
sites, 370 km Cairo to Bahariya, 4x4, Bedouin guide, park permits, water and
tea, no deposit and payment after the trip, free cancellation, WhatsApp booking.
Nothing is invented: there is no price, no pickup time, no return time and no
meal promise, because none of those is established for a day trip yet.
"""
import re

SRC = '/tmp/site/white-desert-bahariya-adventure-3-days/index.html'
OUT = '/tmp/site/white-desert-day-trip/index.html'
URL = 'https://explorewhitedesert.com/white-desert-day-trip/'
WA = 'https://wa.me/201278220004?text=Hello%21%20I%20would%20like%20to%20ask%20about%20a%20one-day%20trip%20to%20the%20White%20Desert%20from%20Cairo.'
TITLE = 'White Desert day trip: one day, no camping'
DESC = ('The White Desert in one day: the Black Desert, Crystal Mountain, the Agabat valley and the '
        'chalk formations, with a Bedouin guide and a 4x4. No deposit, pay after the trip.')

h = open(SRC, encoding='utf-8').read()
head = h[:h.find('</head>')]

# --- head: strip alternates, retitle, noindex, own schema
head = re.sub(r'\s*<link rel="alternate"[^>]*>', '', head)
head = re.sub(r'<title>.*?</title>', '<title>%s</title>' % TITLE, head, count=1)
head = re.sub(r'<meta name="description" content="[^"]*">',
              '<meta name="description" content="%s">' % DESC, head, count=1)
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

trip = '''<script type="application/ld+json">{"@context":"https://schema.org","@graph":[{"@type":"TouristTrip","@id":"%(url)s#trip","name":"White Desert day trip from Cairo","description":"%(desc)s","touristType":["Adventure travelers","Couples","Solo travelers","Small groups"],"provider":{"@id":"https://explorewhitedesert.com/#business"},"itinerary":{"@type":"ItemList","itemListElement":[{"@type":"ListItem","position":1,"name":"Cairo to Bahariya Oasis","description":"The drive south-west out of Cairo, about 370 km, to Bahariya Oasis, the gateway to the White Desert."},{"@type":"ListItem","position":2,"name":"The Black Desert and Crystal Mountain","description":"Dark volcanic rock capping older sandstone, then the natural crystal formations at Crystal Mountain."},{"@type":"ListItem","position":3,"name":"The Agabat valley","description":"The valley on the way into the national park, in the 4x4."},{"@type":"ListItem","position":4,"name":"The White Desert","description":"Chalk limestone carved by wind into Mushroom Rock, Chicken Rock and the formations the desert is known for."},{"@type":"ListItem","position":5,"name":"Back to Cairo","description":"The return drive to Cairo the same day."}]}}]}</script>''' % {'url': URL, 'desc': DESC}
head = head + '<style>.reveal{opacity:1!important;transform:none!important;animation:none!important;visibility:visible!important}</style>' + trip

body_start = h.find('<body')
nav_start = h.find('<nav class="nav"', body_start)
nav_end = h.find('</nav>', nav_start) + len('</nav>')
body_open = h[body_start:nav_start]
nav = h[nav_start:nav_end]
foot_start = h.find('<footer')
footer = h[foot_start:]

# the sticky price bar lives in body_open; drop it, there is no price yet
body_open = re.sub(r'<div class="ewd-pb".*?</div></div></div>', '', body_open, flags=re.S)
body_open = re.sub(r'data-pb-price="[^"]*"', '', body_open)
body_open = re.sub(r'data-pb-sub="[^"]*"', '', body_open)
body_open = body_open.replace('data-trip-name="Three days from Cairo: two nights in the White Desert, a morning in Bahariya"',
                              'data-trip-name="White Desert day trip"')
body_open = re.sub(r'<a data-placement="trip-page" href="https://wa\.me/[^"]*"',
                   '<a data-placement="day-trip-page" href="%s"' % WA, body_open)

def wa(text, placement='day-trip-page'):
    return ('<a data-placement="%s" class="btn" href="%s">%s</a>' % (placement, WA, text))

content = '''
<section style="padding:34px 0 6px"><div class="wrap reveal">
<p class="eyebrow">One day in the desert</p>
<h1>The White Desert in one day</h1>
<p class="lede">A day trip covers the desert in daylight: the Black Desert, Crystal Mountain, the Agabat valley and the chalk formations, with a Bedouin guide and a 4x4. Most guests do it out of Bahariya Oasis. If you are coming from Cairo it is a long day, and we will tell you honestly whether it fits.</p>
<p style="margin:18px 0 0;font-weight:700;color:#5b5245">One day &middot; no camping &middot; pay after the trip</p>
<p style="margin:22px 0 0">%(wa1)s</p>
</div></section>

<section id="program" style="background:var(--white)"><div class="wrap reveal">
<h2>What the day covers</h2>
<div class="tl">
<div class="tl-stop"><div class="when">Bahariya Oasis</div><p>The gateway to the White Desert, and where most day trips start. From Cairo it is about 370 km, the same road the overnight trips take every week.</p></div>
<div class="tl-stop"><div class="when">The Black Desert</div><p>Dark volcanic rock capping older sandstone. It is not an active volcano, whatever the photos suggest.</p></div>
<div class="tl-stop"><div class="when">Crystal Mountain</div><p>The natural crystal formations, a short stop on the way in.</p></div>
<div class="tl-stop"><div class="when">The Agabat valley</div><p>The valley that leads into the national park, in the 4x4.</p></div>
<div class="tl-stop"><div class="when">The White Desert</div><p>Chalk limestone carved by wind into Mushroom Rock, Chicken Rock and the formations the desert is known for.</p></div>
<div class="tl-stop"><div class="when">Back the same day</div><p>No camp to set up and nothing to pack. The light in the middle of the day is flat, so the sunset and the stars are what the overnight trips are for.</p></div>
</div>
</div></section>

<section class="included" id="included"><div class="wrap reveal">
<h2>What is in the price</h2>
<div style="display:grid;gap:26px;grid-template-columns:repeat(auto-fit,minmax(240px,1fr))" class="inc-two">
<div><h3 style="font-size:1.12rem">Included</h3><ul class="inc-grid reveal">
<li>The 4x4 from Cairo and back</li>
<li>A Bedouin guide with you all day</li>
<li>The White Desert National Park permits</li>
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
<details><summary>Is there camping on the day trip?</summary><p>No. You are back the same day, with no camp to set up. The camping, the sunset and the stars are on the two-day trip and the longer ones. We wrote about the trade-off in <a href="/guides/white-desert-day-trip-vs-overnight/">day trip or overnight</a>.</p></details>
<details><summary>Can I do it from Cairo in one day?</summary><p>It is a long day: Bahariya Oasis, the gateway to the desert, is about 370 km south-west of Cairo, each way, and the last stretch is off the tarmac in the 4x4. Most day trips start in Bahariya. Tell us where you are staying and we will say honestly what fits.</p></details>
<details><summary>When do I pay?</summary><p>After the trip. Nothing is paid before it: no deposit, no card. If you cancel you owe nothing.</p></details>
<details><summary>Where do you pick up?</summary><p>At any address in Cairo. Send the address on WhatsApp when you book and we confirm the pickup time with you.</p></details>
<details><summary>How do I book?</summary><p>On WhatsApp at +20 127 822 0004, answered within 10 minutes, 24 hours a day. Send your date and how many of you there are.</p></details>
</div></section>

<section id="gallery" style="margin:44px 0 8px"><div class="wrap reveal">
<h2>Out there</h2>
<div class="rphotos" style="display:grid;gap:12px;grid-template-columns:repeat(auto-fit,minmax(150px,1fr))">
<figure style="margin:0"><img src="/img/white-formations-field-hero-480.webp" alt="The chalk formations of the White Desert" width="480" height="320" loading="lazy" style="width:100%%;height:auto;border-radius:12px"><figcaption>The chalk field</figcaption></figure>
<figure style="margin:0"><img src="/img/white-chalk-field-mounds-480.webp" alt="Mounds of white chalk in the White Desert" width="480" height="320" loading="lazy" style="width:100%%;height:auto;border-radius:12px"><figcaption>Mushroom country</figcaption></figure>
<figure style="margin:0"><img src="/img/black-desert-mountain-480.webp" alt="The Black Desert near Bahariya Oasis" width="480" height="320" loading="lazy" style="width:100%%;height:auto;border-radius:12px"><figcaption>The Black Desert</figcaption></figure>
<figure style="margin:0"><img src="/img/agabat-valley-from-ridge-480.webp" alt="The Agabat valley seen from the ridge" width="480" height="320" loading="lazy" style="width:100%%;height:auto;border-radius:12px"><figcaption>The Agabat valley</figcaption></figure>
</div>
</div></section>

<section class="cta-band"><div class="wrap reveal"><h2>One day, no camp, no deposit</h2><p>Send us your date on WhatsApp and we answer with the price and the open dates.</p>%(wa2)s</div></section>
''' % {'wa1': wa('Ask about the day trip on WhatsApp'), 'wa2': wa('Book on WhatsApp')}

page = head + '</head>\n' + body_open + nav + content + footer
open(OUT, 'w', encoding='utf-8').write(page)
print('written', OUT, len(page), 'bytes')
for k in ['noindex', 'day-trip', '<title>', 'ld+json']:
    print(' ', k, page.count(k))
