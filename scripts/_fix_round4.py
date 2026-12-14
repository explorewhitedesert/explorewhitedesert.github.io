# -*- coding: utf-8 -*-
"""Four fixes from the independent read of the live site.

1. Hub card prices now use each language's own wording from that language's
   2-day page price strip (Arabic: "من 125 دولارًا للشخص", not "من $125 للفرد").
2. The Arabic Gara card no longer says the price is on WhatsApp now that it
   shows a price.
3. The English destination filter chip reads "Hot springs" again.
4. The dark mushroom-rock frame leaves the photo grids: the 2-day pages show
   the same rock under a clear blue sky, and the Gara pages lose a duplicated
   first two tiles.

Run from the repo root: python3 scripts/_fix_round4.py
"""
import io, os, re, glob, html, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

TWODAY = {
 'en': 'white-desert-safari-2-days/index.html',
 'ar': 'ar/safari-al-sahra-al-bayda-yawman/index.html',
 'cs': 'cs/bila-poust-safari-2-dny/index.html',
 'da': 'da/hvide-orken-safari-2-dage/index.html',
 'de': 'de/weisse-wueste-safari-2-tage/index.html',
 'es': 'es/safari-desierto-blanco-2-dias/index.html',
 'fr': 'fr/safari-desert-blanc-2-jours/index.html',
 'it': 'it/safari-deserto-bianco-2-giorni/index.html',
 'ja': 'ja/hakusabaku-safari-2nichi/index.html',
 'ko': 'ko/hayan-sagmak-safari-2il/index.html',
 'nl': 'nl/witte-woestijn-safari-2-dagen/index.html',
 'pl': 'pl/biala-pustynia-safari-2-dni/index.html',
 'pt': 'pt/safari-deserto-branco-2-dias/index.html',
 'ru': 'ru/safari-belaya-pustynya-2-dnya/index.html',
 'sv': 'sv/vita-oknen-safari-2-dagar/index.html',
 'tr': 'tr/2-gunluk-beyaz-col-safari/index.html',
 'zh': 'zh/baishamo-2tian-safari/index.html',
}
FALLBACK_ALT = {
 'chalk-vista': 'The chalk formations of the White Desert',
 'mushroom-chicken-bluesky': 'The Mushroom and Chicken Rock under a clear blue sky',
 'campfire-tents': 'Tents and a campfire at the White Desert camp',
}
BASE = lambda s: re.sub(r'-\d{3,4}(-\d{3,4})?\.(webp|jpg|jpeg|png)(\?.*)?$', r'.\2', s.split('?')[0])


def read(p):
    return io.open(os.path.join(ROOT, p), encoding='utf-8').read()


def write(p, s):
    io.open(os.path.join(ROOT, p), 'w', encoding='utf-8').write(s)


def price_template(lang):
    """That language's own price wording, number swapped for {n}."""
    if lang == 'en':
        return 'From ${n} per person'
    s = read(TWODAY[lang])
    m = re.search(r'<div class="price-strip".*?</div>', s, re.S)
    seg = html.unescape(re.sub(r'<[^>]+>', ' ', m.group(0)))
    seg = re.sub(r'\s+', ' ', seg).strip()
    first = seg.split('·')[0].strip()
    if '125' not in first:
        return None
    return first.replace('125', '{n}')


def fix_prices():
    tpl = {lang: price_template(lang) for lang in TWODAY}
    for lang, t in sorted(tpl.items()):
        print('  %-3s %s' % (lang, t))
    changed = 0
    for f in sorted(glob.glob(os.path.join(ROOT, '**', 'tours', 'index.html'), recursive=True)):
        rel = os.path.relpath(f, ROOT)
        lang = rel.split(os.sep)[0] if rel.split(os.sep)[0] != 'tours' else 'en'
        t = tpl.get(lang)
        if not t:
            continue
        s = io.open(f, encoding='utf-8').read()
        def sub(m):
            inner = html.unescape(m.group(1))
            num = re.search(r'(\d{3})', inner)
            if not num:
                return m.group(0)
            return 'class="hprice">%s<' % t.format(n=num.group(1))
        new = re.sub(r'class="hprice">(.*?)<', sub, s, flags=re.S)
        if new != s:
            io.open(f, 'w', encoding='utf-8').write(new)
            changed += 1
    print('price files changed:', changed)


def fix_ar_gara():
    p = 'ar/tours/index.html'
    s = read(p)
    old = 'البرنامج، السعر على واتساب، الدفع بعد الرحلة'
    new = 'البرنامج، الدفع بعد الرحلة'
    if old in s:
        write(p, s.replace(old, new))
        print('AR Gara card: price-on-WhatsApp phrase removed')
    else:
        print('AR Gara card: phrase NOT found')


def fix_chip():
    p = 'tours/index.html'
    s = read(p)
    old = '<button data-f="dest" data-v="springs">Springs</button>'
    if old in s:
        write(p, s.replace(old, '<button data-f="dest" data-v="springs">Hot springs</button>'))
        print('chip: Hot springs restored')
    else:
        print('chip: NOT found')


def alt_of(s, src):
    m = re.search(r'<img[^>]*src="%s"[^>]*alt="([^"]*)"' % re.escape(src), s) or \
        re.search(r'alt="([^"]*)"[^>]*src="%s"' % re.escape(src), s)
    return m.group(1) if m else None


def fix_tiles():
    pages = []
    for f in glob.glob(os.path.join(ROOT, '**', 'index.html'), recursive=True):
        rel = os.path.relpath(f, ROOT)
        if 'class="pgrid' not in io.open(f, encoding='utf-8').read():
            continue
        pages.append(rel)
    n = 0
    for rel in sorted(pages):
        s = read(rel)
        tiles = re.findall(r'<a class="pg-t" href="([^"]+)">.*?</a>', s, re.S)
        if len(tiles) < 3:
            continue
        have = [BASE(t) for t in tiles[:3]]
        new = list(tiles[:3])
        def pick(cands, used):
            for c in cands:
                if '/img/%s.webp' % c not in used and ('/img/%s.webp' % c) in s:
                    return '/img/%s.webp' % c
            return None
        # duplicated tile 1/2
        if BASE(new[1]) == BASE(new[0]):
            r = pick(['chalk-vista', 'campfire-tents', 'mushroom-chicken-bluesky'], have)
            if r:
                new[1] = r; have[1] = BASE(r)
        # the dark mushroom frame
        for i in (1, 2):
            if 'mushroom-chicken-rock-golden' in new[i]:
                r = pick(['mushroom-chicken-bluesky', 'chalk-vista', 'campfire-tents'], have)
                if r:
                    new[i] = r; have[i] = BASE(r)
        if new == tiles[:3]:
            continue
        out, pos = s, 0
        for old_src, new_src in zip(tiles[:3], new):
            if old_src == new_src:
                continue
            alt = alt_of(s, new_src) or FALLBACK_ALT.get(BASE(new_src).replace('/img/', '').replace('.webp', ''), '')
            pat = re.compile(r'<a class="pg-t" href="%s"><img src="%s"[^>]*></a>' % (re.escape(old_src), re.escape(old_src)))
            rep = '<a class="pg-t" href="%s"><img src="%s" alt="%s" loading="lazy" decoding="async"></a>' % (new_src, new_src, alt)
            out2 = pat.sub(rep, out, count=1)
            if out2 == out:
                print('  tile swap MISSED', rel, old_src)
            out = out2
        if out != s:
            write(rel, out); n += 1
    print('grid pages changed:', n)


if __name__ == '__main__':
    fix_prices()
    fix_ar_gara()
    fix_chip()
    fix_tiles()
