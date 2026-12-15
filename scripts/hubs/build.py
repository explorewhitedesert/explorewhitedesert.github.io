# -*- coding: utf-8 -*-
"""Build /tours/, /destination/ and /tour-types/ in English and in all 16
language sections, in the site's existing design language.

The shell (head boilerplate, top strip, header, mobile menu panel, footer,
sticky bar, cookie bar, scripts) is taken from a page that already has it, in
that language, so nothing is re-designed. Only the head's page-specific meta,
the hreflang cluster and the content area are new.

Run from the repo root: python3 scripts/hubs/build.py
"""
import glob, io, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.dirname(HERE))
import lang_a, lang_b, cards, msgs

ROOT = os.path.dirname(os.path.dirname(HERE))
BASE = 'https://explorewhitedesert.com'
SHELL_EN = 'crystal-mountain/index.html'
HUBS = ('tours', 'destination', 'tour-types')


def read(path):
    with io.open(os.path.join(ROOT, path), encoding='utf-8') as fh:
        return fh.read()


def write(path, text):
    full = os.path.join(ROOT, path)
    d = os.path.dirname(full)
    if d and not os.path.isdir(d):
        os.makedirs(d)
    with io.open(full, 'w', encoding='utf-8') as fh:
        fh.write(text)


def altmap(path):
    """language -> localized path, read from the English page's own hreflang."""
    try:
        src = read(path.strip('/') + '/index.html')
    except IOError:
        return {}
    out = {}
    for lang, url in re.findall(r'<link rel="alternate" hreflang="([a-zA-Z-]+)" href="([^"]+)">', src):
        if len(lang) == 2:
            out[lang] = url.replace(BASE, '')
    return out


def plain(html):
    t = re.sub(r'<(script|style)[^>]*>.*?</\1>', ' ', html, flags=re.S)
    t = re.sub(r'<[^>]+>', ' ', t)
    t = t.replace('&amp;', '&').replace('&rsquo;', "'").replace('&#8217;', "'")
    t = t.replace('&nbsp;', ' ').replace('&middot;', '.')
    return re.sub(r'\s+', ' ', t)


def page_title_desc(path):
    try:
        src = read(path.strip('/') + '/index.html')
    except IOError:
        return None
    t = re.search(r'<title>(.*?)</title>', src, re.S)
    d = re.search(r'<meta name="description" content="(.*?)">', src, re.S)
    return (t.group(1).strip() if t else ''), (d.group(1).strip() if d else '')


def price_line(path):
    """Only a price the target page already shows, in that page's own words."""
    try:
        src = read(path.strip('/') + '/index.html')
    except IOError:
        return ''
    text = plain(src)
    for m in re.finditer(r'(?:from\s+)?\$\s?125[^.!?]{0,45}', text, re.I):
        chunk = m.group(0)
        low = chunk.lower()
        if 'person' in low:
            return chunk[:low.index('person') + 6].strip(' .,;:')
    return ''


def esc(s):
    return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;').replace('"', '&quot;')


# ---------------------------------------------------------------- shell

MARKERS = ('<div class="ewd-top">', 'id="ewdNavPanel"', '<div class="sticky"')
SHELL_CACHE = {}


def shell_source(lang):
    """A page in this language that already carries the whole shell."""
    if lang in SHELL_CACHE:
        return SHELL_CACHE[lang]
    if lang == 'en':
        cands = [SHELL_EN, 'guides/index.html', 'index.html']
    else:
        cands = ['%s/guides/index.html' % lang, '%s/index.html' % lang]
        cands += sorted(glob.glob('%s/*/index.html' % lang))
    for path in cands:
        try:
            src = read(path)
        except IOError:
            continue
        if all(m in src for m in MARKERS):
            SHELL_CACHE[lang] = (path, src)
            return SHELL_CACHE[lang]
    raise SystemExit('no shell page found for %s' % lang)


def shell(lang):
    path, src = shell_source(lang)
    head_end = src.index('</head>') + len('</head>')
    nav_end = src.index('</nav>', head_end) + len('</nav>')
    ends = [x for x in (src.find('<div class="wrap foot">', nav_end),
                        src.find('<footer', nav_end),
                        src.find('<div class="waCta">', nav_end)) if x > 0]
    if not ends:
        raise SystemExit('shell %s has no tail' % path)
    tail_at = min(ends)
    wrap = src.find('<div class="wrap">', nav_end)
    if wrap < 0 or wrap > tail_at:
        wrap = tail_at
    home = re.search(r'<div class="crumbs"><a href="([^"]+)">(.*?)</a>', src, re.S)
    top = src[head_end:wrap]
    # A shell page whose body starts inside an unclassed <nav> (the older markup opens <nav>
    # before <div class="wrap"> and never closes it) would carry that opening tag into the hub
    # and swallow the whole page: the header rule that hides the duplicate link row then hides
    # everything. Any nav tag left unclosed in the shell's top slice is dropped here.
    while top.count('<nav') > top.count('</nav>'):
        i = top.rfind('<nav')
        j = top.find('>', i) + 1
        top = top[:i] + top[j:]
    # some languages only have a tour page to borrow the shell from: its programme hero
    # (photo band, offer line, tour headline) does not belong on a hub page
    top = re.sub(r'<header class="subhero">.*?</header>', '', top, flags=re.S)
    return dict(src=src, head=src[:head_end], top=top, tail=src[tail_at:],
                home_href=home.group(1) if home else ('/' if lang == 'en' else '/%s/' % lang),
                home_label=re.sub(r'<[^>]+>', '', home.group(2)).strip() if home else 'Home')


def wa_link(lang, page_url, message):
    from urllib.parse import quote
    camp = page_url.strip('/').replace('/', '-') or 'home'
    return ('https://wa.me/201278220004?text=' + quote(message) +
            '&utm_source=website&utm_medium=whatsapp&utm_campaign=' + camp)


# ---------------------------------------------------------------- head

def hub_url(lang, kind):
    return BASE + '/' + (cards.PREFIX[lang] + kind + '/').lstrip('/')


def build_head(sh, lang, url, title, desc, jsonld, cluster=None):
    head = sh['head']
    full = BASE + url
    kind = url.strip('/').split('/')[-1]
    lines = []
    if cluster is None:
        if lang == 'en':
            for extra in ('en-US', 'en-GB', 'en-AU'):
                lines.append('<link rel="alternate" hreflang="%s" href="%s">' % (extra, full))
        for l in cards.ORDER:
            lines.append('<link rel="alternate" hreflang="%s" href="%s">' % (l, hub_url(l, kind)))
        lines.append('<link rel="alternate" hreflang="x-default" href="%s">' % hub_url('en', kind))
    else:
        for l, u in cluster:
            lines.append('<link rel="alternate" hreflang="%s" href="%s">' % (l, u))
    block = '\n'.join(lines) + '\n'
    head = re.sub(r'<title>.*?</title>', lambda m: '<title>%s</title>' % esc(title), head, count=1, flags=re.S)
    head = re.sub(r'<meta name="description" content=".*?">',
                  lambda m: '<meta name="description" content="%s">' % esc(desc), head, count=1, flags=re.S)
    head = re.sub(r'<meta property="og:description" content=".*?">',
                  lambda m: '<meta property="og:description" content="%s">' % esc(desc), head, count=1, flags=re.S)
    head = re.sub(r'<link rel="canonical" href=".*?">',
                  lambda m: '<link rel="canonical" href="%s">' % full, head, count=1)
    head = re.sub(r'(<link rel="alternate" hreflang="[^"]*" href="[^"]*">\s*)+',
                  lambda m: block, head, count=1)
    head = re.sub(r'<meta property="og:title" content=".*?">',
                  lambda m: '<meta property="og:title" content="%s">' % esc(title), head, count=1)
    head = re.sub(r'<meta property="og:url" content=".*?">',
                  lambda m: '<meta property="og:url" content="%s">' % full, head, count=1)
    head = re.sub(r'<meta name="twitter:title" content=".*?">',
                  lambda m: '<meta name="twitter:title" content="%s">' % esc(title), head, count=1)
    head = re.sub(r'<meta name="twitter:description" content=".*?">',
                  lambda m: '<meta name="twitter:description" content="%s">' % esc(desc), head, count=1)
    head = re.sub(r'<meta name="twitter:image:alt" content=".*?">',
                  lambda m: '<meta name="twitter:image:alt" content="%s">' % esc(title), head, count=1)
    head = re.sub(r'<script type="application/ld\+json">.*?</script>',
                  lambda m: '<script type="application/ld+json">%s</script>' % json.dumps(jsonld, ensure_ascii=False),
                  head, count=1, flags=re.S)
    return head


# ---------------------------------------------------------------- cards

DEST_KEYS = ['white-desert', 'bahariya', 'black-desert', 'crystal-mountain', 'gara-cave', 'agabat-valley', 'hot-springs']


def card_html(lang, entry, kind, alt, price, L):
    if kind == 'tours':
        key, en_url, days, dest_keys, title, desc, img = entry
        days, dests = str(days), ' '.join(dest_keys)
    else:
        key, en_url, title, desc, img = entry
        days, dests = '', ''
    amap = alt.get(en_url, {})
    url = amap.get(lang) or en_url
    if lang != 'en' and amap.get(lang):
        t, d = page_title_desc(url)
        title = re.sub(r'\s*\|\s*Explore White Desert\s*$', '', t or '') or title
        desc = d or desc
    if amount:
        # a card that shows a price no longer tells the reader the price is on WhatsApp
        desc = desc.replace('السعر على واتساب، ', '').replace('السعر على واتساب', '')
        desc = desc.replace('price on WhatsApp, ', '').replace('price on WhatsApp', '')
    if len(desc) > 165:
        desc = desc[:162].rsplit(' ', 1)[0] + '...'
    attrs = ''
    if days:
        attrs += ' data-days="%s"' % days
    if dests:
        attrs += ' data-dest="%s"' % dests
    amount = msgs.PROGRAM_PRICE.get(key)
    p = '<p class="hprice">%s</p>' % esc(L['price_tmpl'] % amount) if amount else ''
    badge = ''
    dnum = int(days) if days else 2
    if dnum in L['days_badge']:
        badge = '<span class="hdays">%s</span>' % esc(L['days_badge'][dnum])
    if lang != 'en' and not amap.get(lang):
        # the page exists only in English: say so on the card, not after the click
        badge += '<span class="hlang-badge" aria-hidden="true">EN</span>'
        desc = '<span class="hlang">%s</span>' % esc(L['en_only'])
    return ('<a class="hub-card"%s href="%s"><span class="hub-thumb"><img width="1080" height="810" src="%s" '
            'alt="%s" loading="lazy">%s</span>'
            '<div class="b"><h3>%s</h3><p>%s</p>%s</div></a>'
            % (attrs, url, img, esc(title), badge, esc(title), desc, p))


def grid(items):
    return '<div class="hub-grid">\n' + '\n'.join(items) + '\n</div>'


FILTER_CSS = """<style id="hub-css">
.hub-filters{margin:22px 0 8px;display:flex;flex-wrap:wrap;gap:10px 26px;align-items:center}
.hub-filters .frow{display:flex;flex-wrap:wrap;gap:8px;align-items:center}
.hub-filters .flab{font-size:.72rem;letter-spacing:.12em;text-transform:uppercase;font-weight:800;color:#5b5245}
.hub-filters button{font:inherit;font-size:.9rem;font-weight:600;border:1px solid rgba(23,19,15,.18);background:#fffdf9;color:inherit;padding:8px 14px;border-radius:999px;cursor:pointer;line-height:1}
.hub-filters button.on{background:#17130f;border-color:#17130f;color:#fbf7f0}
.hub-filters .fcount{font-size:.85rem;color:#5b5245;margin:0 0 0 auto}
.hub-grid{display:grid;gap:22px;grid-template-columns:repeat(3,minmax(0,1fr));align-items:start;margin:18px 0 6px}
@media(max-width:699px){.hub-grid{grid-template-columns:1fr}}
.hub-card{display:flex;flex-direction:column;min-width:0;text-decoration:none;color:inherit}
.hub-card img{width:100%;height:auto;aspect-ratio:4/3;object-fit:cover;border-radius:14px;display:block}
.hub-card .b{display:flex;flex-direction:column;gap:6px;padding:12px 2px 0}
.hub-card h3{font-family:var(--serif,Georgia,serif);font-weight:500;font-size:1.02rem;line-height:1.28;margin:0;color:inherit}
.hub-card p{margin:0;font-size:.92rem;line-height:1.45;color:#5b5245}
.hub-card .hprice{margin-top:2px;font-weight:800;color:#b8501c}
.hub-card .hlang{font-size:.82rem;font-weight:700;color:#8a7f70}
.hub-thumb{position:relative;display:block}
.hdays{position:absolute;bottom:10px;inset-inline-end:10px;background:rgba(251,247,240,.94);color:#17130f;font:800 .76rem/1 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif;letter-spacing:.02em;padding:8px 11px;border-radius:999px;box-shadow:0 2px 10px rgba(0,0,0,.18)}
.hlang-badge{position:absolute;top:10px;inset-inline-start:10px;background:rgba(12,10,8,.82);color:#fff;font:800 .72rem/1 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif;letter-spacing:.1em;padding:7px 9px;border-radius:8px}
.hub-empty{flex:1 1 100%;margin:16px 0 0;padding:18px 20px;background:#fffdf9;border:1px solid rgba(23,19,15,.14);border-radius:14px}
.hub-empty p{margin:0 0 10px;font-weight:600}
.hub-reset{font:inherit;font-weight:700;background:#17130f;color:#fbf7f0;border:0;border-radius:999px;padding:10px 18px;cursor:pointer}
.hub-card[hidden]{display:none!important}
.hub-sub{margin-top:34px}
@media(max-width:760px){.hub-filters{gap:8px 14px}.hub-filters .fcount{margin:0}}
</style>"""


FILTER_JS = """<script>(function(){var b=document.querySelectorAll('.hub-filters button');
if(!b.length)return;var c=[].slice.call(document.querySelectorAll('#hubGrid .hub-card'));
var cnt=document.getElementById('hubCount'),empty=document.getElementById('hubEmpty'),rst=document.getElementById('hubReset');
var f={days:'all',dest:'all'};
function apply(){var n=0;c.forEach(function(el){var ok=true;
if(f.days!=='all'&&el.getAttribute('data-days')!==f.days)ok=false;
if(ok&&f.dest!=='all'&&(el.getAttribute('data-dest')||'').split(' ').indexOf(f.dest)<0)ok=false;
el.hidden=!ok;if(ok)n++;});
if(cnt){var t=(n===1?cnt.getAttribute('data-one'):cnt.getAttribute('data-many'))||'';
cnt.textContent=t.replace('{n}',n);}
if(empty)empty.hidden=n>0;}
function pick(g,v){f[g]=v;b.forEach(function(x){if(x.getAttribute('data-f')===g)x.classList.toggle('on',x.getAttribute('data-v')===v)});apply();}
b.forEach(function(btn){btn.addEventListener('click',function(){pick(btn.getAttribute('data-f'),btn.getAttribute('data-v'));});});
if(rst)rst.addEventListener('click',function(){pick('days','all');pick('dest','all');});
apply();})();</script>"""


def filter_block(L, dests_labels, total):
    days = L['days']
    out = ['<div class="hub-filters" role="group">']
    out.append('<div class="frow"><span class="flab">%s</span>' % esc(L.get('lbl_length', 'Length')))
    out.append('<button data-f="days" data-v="all" class="on">%s</button>' % esc(L['all']))
    for n in ('2', '3'):
        out.append('<button data-f="days" data-v="%s">%s %s</button>' % (n, n, esc(days)))
    out.append('</div>')
    out.append('<div class="frow"><span class="flab">%s</span>' % esc(L.get('lbl_dest', 'Destination')))
    out.append('<button data-f="dest" data-v="all" class="on">%s</button>' % esc(L['all']))
    for key, label in dests_labels:
        out.append('<button data-f="dest" data-v="%s">%s</button>' % (key, esc(label)))
    out.append('</div>')
    out.append('<p class="fcount" id="hubCount" data-many="%s" data-one="%s">%s</p>' % (
        esc(L.get('lbl_count', '{n} trips')), esc(L.get('count_one', '{n} trip')),
        (L.get('lbl_count', '{n} trips') if total != 1 else L.get('count_one', '{n} trip')).replace('{n}', str(total))))
    out.append('<div class="hub-empty" id="hubEmpty" hidden><p>%s</p>'
               '<button type="button" class="hub-reset" id="hubReset">%s</button></div>'
               % (esc(L.get('no_match', 'No trips match this combination.')), esc(L.get('reset', 'Show all'))))
    out.append('</div>')
    return '\n'.join(out)


# per-language labels the hubs need and the card copy does not supply
LBL = {
 'en': ('Length', 'Destination', '{n} trips', 'Ways to go'),
 'de': ('Dauer', 'Ziel', '{n} Reisen', 'Reisearten'),
 'fr': ('Durée', 'Destination', '{n} voyages', 'Types de voyage'),
 'es': ('Duración', 'Destino', '{n} viajes', 'Tipos de viaje'),
 'it': ('Durata', 'Destinazione', '{n} viaggi', 'Tipi di viaggio'),
 'pt': ('Duração', 'Destino', '{n} viagens', 'Tipos de viagem'),
 'nl': ('Duur', 'Bestemming', '{n} reizen', 'Soorten reizen'),
 'ar': ('المدة', 'الوجهة', '{n} رحلات', 'أنواع الرحلات'),
 'ru': ('Длительность', 'Место', '{n} поездок', 'Форматы'),
 'pl': ('Czas trwania', 'Miejsce', '{n} wyjazdów', 'Rodzaje wyjazdów'),
 'sv': ('Längd', 'Resmål', '{n} resor', 'Restyper'),
 'da': ('Varighed', 'Rejsemål', '{n} ture', 'Rejseformer'),
 'cs': ('Délka', 'Místo', '{n} zájezdů', 'Typy cest'),
 'tr': ('Süre', 'Bölge', '{n} tur', 'Tur türleri'),
 'ja': ('日数', '目的地', '{n}件のツアー', '旅のスタイル'),
 'ko': ('기간', '여행지', '투어 {n}개', '여행 스타일'),
 'zh': ('天数', '目的地', '{n} 条行程', '行程类型'),
}


ENGLISH_NOTE = {
 'de': 'auf Englisch', 'fr': 'en anglais', 'es': 'en inglés', 'it': 'in inglese',
 'pt': 'em inglês', 'nl': 'in het Engels', 'ar': 'بالإنجليزية', 'ru': 'на английском',
 'pl': 'po angielsku', 'sv': 'på engelska', 'da': 'på engelsk', 'cs': 'v angličtině',
 'tr': 'İngilizce', 'ja': '英語ページ', 'ko': '영어 페이지', 'zh': '英文页面',
}


def langdata(lang):
    if lang == 'en':
        L = dict(cards.EN)
    else:
        L = dict((lang_a.D.get(lang) or lang_b.D.get(lang)))
        for k, v in cards.EN.items():
            L.setdefault(k, v)
    L['lbl_length'], L['lbl_dest'], L['lbl_count'], L['lbl_types'] = LBL[lang]
    L['dates_heading'] = msgs.DATES_HEADING[lang]
    L['wa_message'] = msgs.WA[lang]
    L['no_match'] = msgs.NO_MATCH[lang]
    L['reset'] = msgs.RESET[lang]
    L['en_only'] = msgs.EN_ONLY[lang]
    L['count_one'] = msgs.COUNT_ONE[lang]
    L['springs'] = msgs.SPRINGS[lang]
    L['days_badge'] = msgs.DAYS[lang]
    L['price_tmpl'] = msgs.PRICE[lang]
    return L


def jsonld(kind, L, url, items):
    full = BASE + url
    return {"@context": "https://schema.org", "@graph": [
        {"@type": "CollectionPage", "name": L['h1'], "url": full, "description": L['desc'],
         "inLanguage": kind[1], "isPartOf": {"@id": BASE + "/#business"}},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": L['home_label'], "item": BASE + L['home_href']},
            {"@type": "ListItem", "position": 2, "name": L['h1'], "item": full}]},
        {"@type": "ItemList", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "url": BASE + it[0], "name": it[1]}
            for i, it in enumerate(items)]},
    ]}


def build_page(lang, kind, alt, prices):
    L = langdata(lang)
    sh = shell(lang)
    prefix = cards.PREFIX[lang]
    url = '/%s%s/' % (prefix, kind)
    if kind == 'tours':
        L['h1'], L['lede'] = L['tours_h1'], L['tours_lede']
        L['label'] = L['nav_tours']
    elif kind == 'destination':
        L['h1'], L['lede'] = L['dest_h1'], L['dest_lede']
        L['label'] = L['nav_dest']
    else:
        L['h1'], L['lede'] = L['types_h1'], L['types_lede']
        L['label'] = L['lbl_types']
    desc = L['lede']
    if len(desc) > 158:
        desc = desc[:155].rsplit(' ', 1)[0] + '.'
    L['desc'] = desc
    L['home_href'], L['home_label'] = sh['home_href'], sh['home_label']
    title = '%s | Explore White Desert' % L['h1'].rstrip('.')

    body = ['<div class="wrap">']
    body.append('<div class="crumbs"><a href="%s">%s</a> &rsaquo; %s</div>'
                % (sh['home_href'], esc(sh['home_label']), esc(L['label'])))
    body.append('<h1>%s</h1>' % esc(L['h1']))
    body.append('<p class="lede">%s</p>' % esc(L['lede']))

    items = []
    body.append(FILTER_CSS)
    if kind == 'tours':
        dl = [(k, L['dests'][i]) for i, k in enumerate(DEST_KEYS)]
        dl[-1] = ('springs', L['springs'])
        body.append(filter_block(L, dl, len(cards.TRIPS)))
        for t in cards.TRIPS:
            items.append(card_html(lang, t, 'tours', alt, prices.get(t[1], ''), L))
        body.append('<div id="hubGrid">' + grid(items) + '</div>')
        body.append(FILTER_JS)
    elif kind == 'destination':
        for d in cards.DESTS:
            items.append(card_html(lang, d, 'destination', alt, '', L))
        body.append(grid(items))
    else:
        for t in cards.TYPES:
            items.append(card_html(lang, t, 'types', alt, '', L))
        body.append(grid(items))
        body.append('<h2 class="hub-sub">%s</h2>' % esc(L['dates_heading']))
        body.append(grid([card_html(lang, d, 'types', alt, '', L) for d in cards.DATES]))

    more = []
    if kind != 'destination':
        more.append('<a href="/%sdestination/">%s</a>' % (prefix, esc(L['nav_dest'])))
    if kind != 'tours':
        more.append('<a href="/%stours/">%s</a>' % (prefix, esc(L['nav_tours'])))
    if kind == 'tours':
        more.append('<a href="/%stour-types/">%s</a>' % (prefix, esc(L['lbl_types'])))
    body.append('<p class="hub-more">%s</p>' % ' &middot; '.join(more))
    body.append('</div>')

    listed = []
    for t in (cards.TRIPS if kind == 'tours' else cards.DESTS if kind == 'destination' else cards.TYPES):
        amap = alt.get(t[1], {})
        u = amap.get(lang) or t[1]
        listed.append((u, page_title_desc(u)[0] if (lang != 'en' and amap.get(lang)) else t[2]))
    jl = jsonld((kind, lang), L, url, listed)
    head = build_head(sh, lang, url, title, desc, jl)
    top = sh['top']
    msg = L['wa_message'] % L['h1']
    top = re.sub(r'https://wa\.me/201278220004\?text=[^"&]*&utm_source=website&utm_medium=whatsapp&utm_campaign=[^"]*',
                 wa_link(lang, url, msg), top)
    tail = re.sub(r'https://wa\.me/201278220004\?text=[^"&]*&utm_source=website&utm_medium=whatsapp&utm_campaign=[^"]*',
                  wa_link(lang, url, msg), sh['tail'])
    top = re.sub(r'<body[^>]*>', lambda m: '<body data-trip-name="%s">' % esc(L['h1']), top, count=1)
    html = head + top + '\n'.join(body) + '\n' + tail
    return url, html


def main():
    prices = {}
    for t in cards.TRIPS:
        prices[t[1]] = price_line(t[1])
    alt = {}
    for t in cards.TRIPS + cards.DESTS + cards.TYPES + cards.DATES:
        if t[1] not in alt:
            alt[t[1]] = altmap(t[1])
    manifest = []
    for lang in cards.ORDER:
        for kind in HUBS:
            url, html = build_page(lang, kind, alt, prices)
            write(url.strip('/') + '/index.html', html)
            manifest.append({'url': url, 'lang': lang, 'kind': kind})
    with io.open('/tmp/hubs_manifest.json', 'w', encoding='utf-8') as fh:
        json.dump(manifest, fh, indent=1)
    print('pages written:', len(manifest))
    print('prices found:', {k: v for k, v in prices.items() if v})


if __name__ == '__main__':
    main()
