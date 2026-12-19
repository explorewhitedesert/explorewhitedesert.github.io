# -*- coding: utf-8 -*-
"""First-screen fact strip on every homepage: price with the local estimate, the
trip length, pickup anywhere in Cairo, and paying after the trip.

The words are each page's own: the price, the trip length and the payment line are
read out of that page's price strip, so nothing is invented per language. The same
run takes the payment phrase out of the promise line under it, so the two lines do
not say the same thing twice. Run from the repo root: python3 scripts/hero_facts.py
"""
import io, os, re, html, glob

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSS_LINK = '<link rel="stylesheet" href="/css/ewd-hero-facts.css?v=20261219a">'

# pickup wording and the local estimate per page; the parenthetical style follows
# the price blocks on the same pages (full-width brackets for ja and zh)
LOC = {
 'index.html':          ('en', 'Pickup anywhere in Cairo, airport included', '', ', '),
 'de/index.html':       ('de', 'Abholung \u00fcberall in Kairo, auch am Flughafen', 'ca. 125 \u20ac', ', '),
 'fr/index.html':       ('fr', 'Prise en charge partout au Caire, a\u00e9roport compris', 'environ 125 \u20ac', ', '),
 'es/index.html':       ('es', 'Recogida en cualquier punto de El Cairo, aeropuerto incluido', 'unos 125 \u20ac', ', '),
 'it/index.html':       ('it', 'Prelievo in qualsiasi punto del Cairo, aeroporto incluso', 'circa 125 \u20ac', ', '),
 'pt/index.html':       ('pt', 'Recolha em qualquer ponto do Cairo, aeroporto inclu\u00eddo', 'cerca de 125 \u20ac', ', '),
 'nl/index.html':       ('nl', 'Ophalen overal in Ca\u00efro, ook op de luchthaven', 'ongeveer \u20ac125', ', '),
 'pl/index.html':       ('pl', 'Odbi\u00f3r w dowolnym miejscu w Kairze, tak\u017ce na lotnisku', 'oko\u0142o 560 z\u0142', ', '),
 'cs/index.html':       ('cs', 'Vyzvednut\u00ed kdekoli v K\u00e1hi\u0159e, v\u010detn\u011b leti\u0161t\u011b', 'p\u0159ibli\u017en\u011b 3 090 K\u010d', ', '),
 'da/index.html':       ('da', 'Afhentning overalt i Kairo, ogs\u00e5 i lufthavnen', 'cirka 940 kr.', ', '),
 'sv/index.html':       ('sv', 'Upph\u00e4mtning var som helst i Kairo, \u00e4ven p\u00e5 flygplatsen', 'cirka 1 420 kr', ', '),
 'ru/index.html':       ('ru', '\u0417\u0430\u0431\u0435\u0440\u0451\u043c \u0438\u0437 \u043b\u044e\u0431\u043e\u0433\u043e \u043c\u0435\u0441\u0442\u0430 \u0432 \u041a\u0430\u0438\u0440\u0435, \u0432\u043a\u043b\u044e\u0447\u0430\u044f \u0430\u044d\u0440\u043e\u043f\u043e\u0440\u0442', '\u043f\u0440\u0438\u043c\u0435\u0440\u043d\u043e 11 300 \u20bd', ', '),
 'ar/index.html':       ('ar', '\u0646\u0633\u062a\u0642\u0628\u0644\u0643 \u0645\u0646 \u0623\u064a \u0645\u0643\u0627\u0646 \u0641\u064a \u0627\u0644\u0642\u0627\u0647\u0631\u0629\u060c \u0628\u0645\u0627 \u0641\u064a \u0630\u0644\u0643 \u0627\u0644\u0645\u0637\u0627\u0631', '\u0646\u062d\u0648 7,310 \u062c.\u0645', '\u060c '),
 'ja/index.html':       ('ja', '\u30ab\u30a4\u30ed\u5e02\u5185\u3069\u3053\u3067\u3082\u304a\u8fce\u3048\u3001\u7a7a\u6e2f\u3082\u53ef', '\u7d04\u00a521,800', '\u3001'),
 'ko/index.html':       ('ko', '\uce74\uc774\ub85c \uc5b4\ub514\uc11c\ub4e0 \ud53d\uc5c5, \uacf5\ud56d \ud3ec\ud568', '\uc57d 181,600\uc6d0', ', '),
 'zh/index.html':       ('zh', '\u5f00\u7f57\u4efb\u610f\u5730\u70b9\u63a5\u9001\uff0c\u542b\u673a\u573a', '\u7ea6905\u5143', '\uff0c'),
 'tr/index.html':       ('tr', "Kahire'de her yerden al\u0131m, havaliman\u0131 dahil", 'yakla\u015f\u0131k \u20ba6.941', ', '),
}
FULLWIDTH = ('ja', 'zh')
SEP = '<span class="hf-sep">&middot;</span>'


def clean(s):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', s))).strip()


def run():
    for path, (lang, pickup, local, paysep) in LOC.items():
        f = os.path.join(ROOT, path)
        s = io.open(f, encoding='utf-8').read()
        if 'hero-facts' in s:
            print('skip (already has the strip):', path)
            continue
        ps = re.search(r'<div class="price-strip"[^>]*>([\s\S]*?)</div></div>', s)
        assert ps, 'no price strip on ' + path
        price = clean(re.search(r'<b>([\s\S]*?)</b>', ps.group(1)).group(1))
        days = clean(re.search(r'<span class="ps-mid">([\s\S]*?)</span>', ps.group(1)).group(1))
        days = re.sub(r'^\u00b7\s*', '', days).split(' \u00b7 ')[0].strip()
        pay = clean(re.search(r'<span class="ps-short">([\s\S]*?)</span>', ps.group(1)).group(1))
        pay = pay.replace(' \u00b7 ', paysep)
        small = ''
        if local:
            o, c = ('\uff08', '\uff09') if lang in FULLWIDTH else (' (', ')')
            small = '<small>%s%s%s</small>' % (o, local, c)
        strip = ('<p class="hero-facts"><b>%s</b>%s%s%s%s%s%s%s</p>'
                 % (price, small, SEP, days, SEP, pickup, SEP, pay))
        m = re.search(r'</h1>', s)
        assert m, 'no h1 on ' + path
        s = s[:m.end()] + '\n    ' + strip + s[m.end():]
        # the promise line under it loses its payment phrase: same words twice is a text error
        km = re.search(r'<p class="hero-kicker[^"]*">([\s\S]*?)</p>', s)
        assert km, 'no hero-kicker on ' + path
        parts = re.split(r'&middot;|\u00b7|&#183;', km.group(1))
        assert len(parts) == 3, 'unexpected promise line on %s: %r' % (path, km.group(1))
        newk = (parts[0].strip() + ' &middot; ' + parts[2].strip())
        s = s[:km.start()] + '<p class="hero-kicker hero-promise">%s</p>' % newk + s[km.end():]
        if CSS_LINK not in s:
            s = s.replace('</head>', CSS_LINK + '</head>', 1)
        io.open(f, 'w', encoding='utf-8').write(s)
        print('%-18s %s | %s | %s | %s | %s' % (path, price, local or '-', days, pickup[:26], pay[:34]))


if __name__ == '__main__':
    run()
