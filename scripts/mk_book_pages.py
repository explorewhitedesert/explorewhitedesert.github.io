#!/usr/bin/env python3
"""Build the localized booking pages from the English /book/ page.

Text comes from the per-locale dictionaries in /tmp/tr*.json. Nav and footer
links are pointed at that locale's own pages, the hreflang block covers every
locale that has a booking page, and the head/schema are localized.
"""
import html as H
import json
import os
import re
import urllib.parse

ROOT = '/tmp/site'
EN = os.path.join(ROOT, 'book/index.html')

TR = {}
for f in ['/tmp/tr1.json', '/tmp/tr2.json', '/tmp/tr3.json', '/tmp/tr4.json']:
    TR.update(json.load(open(f, encoding='utf-8')))

LOCALES = ['cs', 'da', 'fr', 'it', 'ja', 'ko', 'nl', 'no', 'pl', 'pt', 'ru', 'sv', 'tr', 'zh']
# every locale that will have a booking page after this run
BOOK_LOCALES = ['en', 'ar', 'de', 'es'] + LOCALES
LANG_CODE = {'en': 'EN', 'ar': 'AR', 'de': 'DE', 'es': 'ES', 'cs': 'CS', 'da': 'DA', 'fr': 'FR',
             'it': 'IT', 'ja': 'JA', 'ko': 'KO', 'nl': 'NL', 'no': 'NO', 'pl': 'PL', 'pt': 'PT',
             'ru': 'RU', 'sv': 'SV', 'tr': 'TR', 'zh': 'ZH'}
PROGRAM = {'cs': '/cs/bila-poust-safari-2-dny/', 'da': '/da/hvide-orken-safari-2-dage/',
           'fr': '/fr/safari-desert-blanc-2-jours/', 'it': '/it/safari-deserto-bianco-2-giorni/',
           'ja': '/ja/hakusabaku-safari-2nichi/', 'ko': '/ko/hayan-sagmak-safari-2il/',
           'nl': '/nl/witte-woestijn-safari-2-dagen/', 'pl': '/pl/biala-pustynia-safari-2-dni/',
           'pt': '/pt/safari-deserto-branco-2-dias/', 'ru': '/ru/safari-belaya-pustynya-2-dnya/',
           'sv': '/sv/vita-oknen-safari-2-dagar/', 'tr': '/tr/2-gunluk-beyaz-col-safari/',
           'zh': '/zh/baishamo-2tian-safari/'}
GALLERY = {'cs': '/cs/galerie/', 'da': '/da/galleri/', 'fr': '/fr/galerie/', 'it': '/it/galleria/',
           'ja': '/ja/gallery/', 'ko': '/ko/gallery/', 'nl': '/nl/galerij/', 'pl': '/pl/galeria/',
           'pt': '/pt/galeria/', 'ru': '/ru/galereya/', 'sv': '/sv/galleri/', 'tr': '/tr/galeri/',
           'zh': '/gallery/'}
REVIEWS = {'ja': '/ja/reviews/', 'ko': '/ko/reviews/', 'nl': '/nl/reviews/'}
TAG = {'cs': '#trips', 'da': '#trips', 'fr': '#trips', 'it': '#trips', 'ja': '#trips', 'ko': '#trips',
       'nl': '#trips', 'pl': '#trips', 'pt': '#trips', 'ru': '#trips', 'sv': '#trips', 'tr': '#trips',
       'zh': '#trips'}


def book_url(l):
    return 'https://explorewhitedesert.com/%s' % ('book/' if l == 'en' else '%s/book/' % l)


def rel_book_url(l):
    return '/book/' if l == 'en' else '/%s/book/' % l


def exists(*parts):
    return os.path.exists(os.path.join(ROOT, *parts))


def rewrite_links(h, l):
    if l == 'no':          # Norwegian has a single page; keep the English nav targets
        return h.replace('href="/book/"', 'href="/no/book/"')

    def sub(m):
        href = m.group(1)
        if href.startswith(('http', 'mailto', '#', 'tel:')):
            return m.group(0)
        mapping = {
            '/': '/%s/' % l,
            '/tours/': '/%s/tours/' % l,
            '/destination/': '/%s/destination/' % l,
            '/guides/how-to-book-white-desert-tour/': '/%s/guides/' % l,
            '/guides/': '/%s/guides/' % l,
            '/booking-policy/': '/%s/booking-policy/' % l,
            '/white-desert-safari-2-days/': PROGRAM.get(l, '/white-desert-safari-2-days/'),
            '/gallery/': GALLERY.get(l, '/gallery/'),
            '/reviews/': REVIEWS.get(l, '/reviews/'),
            '/book/': '/%s/book/' % l,
            '/#faq': '/%s/#faq' % l,
            '/#journey': '/%s/%s' % (l, TAG.get(l, '#journey')),
            '/#camp': '/%s/#camp' % l,
            '/about/': '/%s/about/' % l if exists(l, 'about') else '/about/',
            '/contact/': '/%s/contact/' % l if exists(l, 'contact') else '/contact/',
        }
        return 'href="%s"' % mapping.get(href, href)

    return re.sub(r'href="([^"]+)"', sub, h)


def replace_texts(h, d):
    parts = re.split(r'(<[^>]*>)', h)
    out = []
    for p in parts:
        if p.startswith('<'):
            out.append(p)
            continue
        raw = H.unescape(p)
        stripped = raw.strip()
        if stripped and stripped in d:
            lead = raw[:len(raw) - len(raw.lstrip())]
            trail = raw[len(raw.rstrip()):]
            out.append(lead + H.escape(d[stripped], quote=False) + trail)
        else:
            out.append(p)
    return ''.join(out)


def build(l):
    KEYS = json.load(open('/tmp/book_keys.json', encoding='utf-8'))
    d = {KEYS[int(k)]: v for k, v in TR[l].items() if k.isdigit()}
    meta = TR[l]['meta']
    alts = meta['alts']
    h = open(EN, encoding='utf-8').read()

    h = h.replace('<html lang="en">', '<html lang="%s">' % l)

    # head
    h = h.replace('<title>Book a White Desert trip from Cairo | Explore White Desert</title>',
                  '<title>%s</title>' % H.escape(meta['title'], quote=False))
    h = re.sub(r'<meta name="description" content="[^"]*">',
               '<meta name="description" content="%s">' % H.escape(meta['desc'], quote=True), h, count=1)
    h = re.sub(r'<meta property="og:description" content="[^"]*">',
               '<meta property="og:description" content="%s">' % H.escape(meta['desc'], quote=True), h, count=1)
    h = re.sub(r'<meta name="twitter:description" content="[^"]*">',
               '<meta name="twitter:description" content="%s">' % H.escape(meta['desc'], quote=True), h, count=1)
    for prop in ['og:title', 'twitter:title', 'twitter:image:alt']:
        h = re.sub(r'<meta property="%s" content="[^"]*">' % prop,
                   '<meta property="%s" content="%s">' % (prop, H.escape(meta['title'], quote=True)), h, count=1)
    h = h.replace('<link rel="canonical" href="https://explorewhitedesert.com/book/">',
                  '<link rel="canonical" href="%s">' % book_url(l))
    h = h.replace('<meta property="og:url" content="https://explorewhitedesert.com/book/">',
                  '<meta property="og:url" content="%s">' % book_url(l))

    # hreflang block: replace only the hreflang link tags, so nothing else in the head is touched
    tags = list(re.finditer(r'<link rel="alternate" hreflang="[^"]+" href="[^"]+">\n?', h))
    assert tags, l
    at = tags[0].start()
    h = re.sub(r'<link rel="alternate" hreflang="[^"]+" href="[^"]+">\n?', '', h)
    block = ''.join('<link rel="alternate" hreflang="%s" href="%s">\n' % (x, book_url(x))
                    for x in BOOK_LOCALES)
    block += '<link rel="alternate" hreflang="x-default" href="https://explorewhitedesert.com/book/">\n'
    h = h[:at] + block + h[at:]

    # WhatsApp prefill: replace the whole message first, then any bare title quotes
    old_title = 'Two%20days%20and%20one%20night%20in%20the%20White%20Desert'
    old_msg = ('Hello%21%20I%20was%20reading%20%22' + old_title +
               '%22%20on%20explorewhitedesert.com%20and%20I%20would%20like%20to%20ask%20about%20dates%20and%20the%20price.')
    new_msg = urllib.parse.quote(meta['wa'], safe='')
    h = h.replace(old_msg, new_msg)
    h = h.replace(old_title, urllib.parse.quote(TR[l]['11'], safe=''))

    # TouristTrip schema and the body's trip label
    h = h.replace('"name":"White Desert from Cairo: 2 Days / 1 Night Camping"',
                  '"name":%s' % json.dumps(meta['trip_name'], ensure_ascii=False))
    h = h.replace('"description":"Two days and one night in the White Desert from Cairo, with pickup at your address and payment after the trip."',
                  '"description":%s' % json.dumps(meta['trip_desc'], ensure_ascii=False))
    h = h.replace('"url":"https://explorewhitedesert.com/book/"', '"url":"%s"' % book_url(l))
    h = h.replace('data-trip-name="White Desert from Cairo: 2 Days / 1 Night Camping"',
                  'data-trip-name="%s"' % H.escape(meta['trip_name'], quote=True))

    # language switcher: rebuild only the inner list, keep the globe and the current code
    sw = '<details class="langdd"><summary>'
    i = h.find(sw)
    if i > 0:
        j = h.find('</details>', i)
        block = h[i:j]
        links = ''.join('<a href="%s"%s>%s</a>' % (rel_book_url(x), ' class="on"' if x == l else '', LANG_CODE[x])
                        for x in BOOK_LOCALES)
        block = re.sub(r'<span class="langs">.*?</span>', '<span class="langs">' + links + '</span>', block, flags=re.S)
        block = re.sub(r'(</svg>)\s*[A-Z]{2}\s*(</summary>)', r'\1 %s\2' % LANG_CODE[l], block)
        h = h[:i] + block + h[j:]

    # alt texts, in document order
    idx = [0]

    def alt_sub(m):
        if idx[0] < len(alts):
            v = alts[idx[0]]
            idx[0] += 1
            return 'alt="%s"' % H.escape(v, quote=True)
        return m.group(0)

    h = re.sub(r'alt="(?:A mushroom-shaped chalk formation[^"]*|Camp under the stars|Dinner at camp|'
               r'On the ridge above Agabat|Tea on the fire|Tent and 4x4 at sunset|'
               r'The Chicken and Mushroom rocks|The Milky Way over camp|'
               r'The white chalk formations[^"]*)"', alt_sub, h)

    # aria labels
    h = h.replace('aria-label="Book on WhatsApp"', 'aria-label="%s"' % H.escape(meta['book_aria'], quote=True))
    h = h.replace('aria-label="Cookies"', 'aria-label="%s"' % H.escape(meta['cookies_aria'], quote=True))
    h = h.replace('aria-label="Menu"', 'aria-label="%s"' % H.escape(meta['menu'], quote=True))

    # visible text
    h = replace_texts(h, d)

    # links last, so the mapping sees the original hrefs
    h = rewrite_links(h, l)

    out = os.path.join(ROOT, l, 'book', 'index.html')
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, 'w', encoding='utf-8').write(h)
    return out


if __name__ == '__main__':
    for l in LOCALES:
        print('built', build(l))
