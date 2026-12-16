#!/usr/bin/env python3
"""Render a locale page by splicing the English markup at recorded string offsets.

  python3 scripts/render_offsets.py <en-page>/index.html <locale-key-file.json> <out.html> [chrome-from-page/index.html] [locale]

Strings are replaced where they sit, by byte offset, so repeated strings cannot
drift. With a chrome source page, the locale's own header/top strip/nav/switcher
and footer replace the English ones and html gets the locale's lang and dir.
"""
import sys, json, os, re, subprocess
import html

HERE = os.path.dirname(os.path.abspath(__file__))

def keys_with_spans(path, tag):
    tmp = '/tmp/_k_%s.json' % tag
    subprocess.check_call([sys.executable, os.path.join(HERE, 'extract_keys.py'), path, tmp, tag],
                          stdout=subprocess.DEVNULL)
    return json.load(open(tmp, encoding='utf-8'))['keys']

def chrome_regions(s):
    b = s.find('<body')
    m = re.search(r'<header class="subhero|<section class="es"|<section class="hero', s)
    f = s.rfind('<footer')
    return (b, m.start(), f), s[:b], s[b:m.start()], s[m.start():f], s[f:]

def dedupe_ids(src):
    """Keep the first of any duplicated id for the block types chrome and body both carry."""
    for tag in ('style', 'script', 'form', 'div', 'section'):
        seen = set()
        out, i = [], 0
        pat = re.compile(r'<%s\b[^>]*\bid="([^"]+)"[^>]*>' % tag, re.I)
        while True:
            m = pat.search(src, i)
            if not m:
                out.append(src[i:]); break
            out.append(src[i:m.start()])
            eid = m.group(1)
            if eid in seen:
                # skip this whole element
                depth, j = 0, m.start()
                open_re = re.compile(r'<%s\b' % tag, re.I)
                close_re = re.compile(r'</%s>' % tag, re.I)
                while True:
                    o = open_re.search(src, j)
                    c = close_re.search(src, j)
                    if not c:
                        j = len(src); break
                    if o and o.start() < c.start():
                        depth += 1; j = o.end()
                    else:
                        depth -= 1; j = c.end()
                        if depth <= 0:
                            break
                i = j
            else:
                seen.add(eid)
                out.append(src[m.start():m.end()])
                i = m.end()
        src = ''.join(out)
    return src

def render(en_path, keyfile, out_path, chrome_from=None, locale=None):
    src = open(en_path, encoding='utf-8').read()
    src0 = src
    kf = json.load(open(keyfile, encoding='utf-8'))
    vals = {k['key']: k.get('t') for k in kf['keys'] if k.get('t')}

    if chrome_from:
        _, pre, e_head, e_body, e_foot = chrome_regions(src)
        _, _, a_head, _, a_foot = chrome_regions(open(chrome_from, encoding="utf-8").read())
        # the locale chrome brings its own scripts; keeping them alongside the English ones makes
        # two reveal/sticky-bar implementations fight over the same body

        a_src = open(chrome_from, encoding='utf-8').read()
        # the locale footer carries its own markup but not the English page's behaviour scripts,
        # so keep the English scripts or the hero carousel and the reveals never run
        en_scripts = [t for t in re.findall(r'<script\b[^>]*>.*?</script>', src, re.S) if t not in a_foot]
        # the price bar is injected by a script that sits in the header region we replace with the
        # locale's chrome, so keep every English script, header region included
        for t in re.findall(r'<script\b[^>]*>.*?</script>', e_head, re.S):
            if t not in en_scripts:
                en_scripts.append(t)
        body_with_scripts = e_body + ''.join(en_scripts)
        src = pre + a_head + body_with_scripts + a_foot
        # the English page keeps most of its page-specific styles in its own FOOTER region, which the
        # chrome footer replaces: the 2-day template alone loses nine to twelve blocks that way - the
        # hero caption rules, the reveal rules, the layout blocks - leaving the caption inline and the
        # body unstyled. Carry every English style block the chrome does not already have, and fail
        # loudly if the composed page still has fewer than its English source.
        en_style_blocks = re.findall(r'<style\b[^>]*>.*?</style>', src0, re.S)
        missing_styles = [t for t in en_style_blocks if t not in src]
        if missing_styles:
            cut = src.rfind('</body>')
            if cut == -1:
                src = src + ''.join(missing_styles)
            else:
                src = src[:cut] + ''.join(missing_styles) + src[cut:]
        if src.count('<style') < src0.count('<style'):
            raise SystemExit('composed page carries %d style blocks, its English source has %d'
                             % (src.count('<style'), src0.count('<style')))
        src = re.sub(r'<html[^>]*>', re.search(r'<html[^>]*>', a_src).group(0), src, count=1)

    # keys must be measured on the composed document, because chrome replacement moves every offset
    tmpdoc = '/tmp/_composed.html'
    open(tmpdoc, 'w', encoding='utf-8').write(src)
    keys = keys_with_spans(tmpdoc, 'composed')
    edits, used, same, missing = [], 0, [], []
    for k in keys:
        t = vals.get(k['key'])
        if not t:
            missing.append(k['key']); continue
        if t == k['en']:
            same.append(k['key']); continue
        if not k.get('span'):
            missing.append(k['key'] + ' (no span)'); continue
        a, b = k['span']
        if k.get('kind') == 'mixed':
            # a mixed block carries {tag}..{/tag} placeholders; expand them with the real inline
            # tags from the English block, in order, and refuse the block if the translation's
            # placeholders do not match the English ones - never print braces on a live page
            real_tags = re.findall(r'<(?:/)?(?:a|b|strong|em|i|span|small)\b[^>]*>|<br\s*/?>', src[a:b], re.S)
            en_tokens = re.findall(r'\{[^}]+\}', k['en'] or '')
            tr_tokens = re.findall(r'\{[^}]+\}', t)
            # the span must actually be the English block this value was written for: strip the
            # placeholders from the English value and compare it with the text inside the span
            plain_en = re.sub(r'\{[^}]+\}', '', k['en'] or '')
            plain_en = re.sub(r'\s+', ' ', html.unescape(plain_en)).strip()
            span_txt = re.sub(r'<[^>]+>', '', src[a:b])
            span_txt = re.sub(r'\s+', ' ', html.unescape(span_txt)).strip()
            if plain_en != span_txt or len(span_txt) > 3 * max(len(plain_en), 20):
                missing.append(k['key'] + ' (span does not match the English value, left in English)')
                continue
            opens = sum(1 for t in real_tags if not t.startswith('</') and not t.startswith('<br'))
            closes = sum(1 for t in real_tags if t.startswith('</'))
            # every tag inside the span must be one the placeholders account for: a span that also
            # wraps an <img>, <div> or <p> belongs to a bigger block, and splicing text over it
            # deletes that markup and unbalances the document
            all_tags = re.findall(r'<[^>]+>', src[a:b], re.S)
            if en_tokens != tr_tokens or len(real_tags) != len(en_tokens) or opens != closes or all_tags != real_tags:
                missing.append(k['key'] + ' (placeholder mismatch, left in English)')
                continue
            out, i = [], 0
            for tok in re.finditer(r'\{[^}]+\}', t):
                out.append(t[i:tok.start()])
                out.append(real_tags.pop(0))
                i = tok.end()
            out.append(t[i:])
            t = ''.join(out)
        edits.append((a, b, t))
    # a key nested inside a bigger block's span is already carried by that block's translation.
    # applying both leaves the inner edit's stale offset pointing into the outer replacement, which
    # deletes whatever sat between them - on the 2-day page that ate "</p><" and nine div closers
    kept = []
    for e in sorted(edits, key=lambda x: (x[0], -x[1])):
        if kept and e[0] >= kept[-1][0] and e[1] <= kept[-1][1]:
            continue
        kept.append(e)
    edits = kept
    for a, b, t in sorted(edits, reverse=True):
        src = src[:a] + t + src[b:]
        used += 1
    # the price bar reads three attributes on the body tag; a locale chrome that lacks them
    # falls back to the 2-day English defaults, so write them from this page's own values
    en_body = re.search(r'<body[^>]*>', open(en_path, encoding='utf-8').read())
    if en_body:
        attrs = dict(re.findall(r'(data-[a-z-]+)="([^"]*)"', en_body.group(0)))
        by_en = {k['en']: k['key'] for k in keys}
        for name in ('data-pb-price', 'data-pb-sub', 'data-trip-name'):
            if name not in attrs:
                continue
            value = attrs[name]
            key = by_en.get(value)
            if key is None and name == 'data-pb-sub':
                # the sub is "3 days · 2 nights · no deposit"; the duration alone is a key of its own
                m_dur = re.match(r'(\d+)\s*days?\s*[·/]\s*(\d+)\s*nights?', value)
                if m_dur:
                    want = re.compile(r'^\s*%s\s*days?\s*/\s*%s\s*nights?\s*$' % (m_dur.group(1), m_dur.group(2)), re.I)
                    for k in keys:
                        if want.match(k['en']):
                            key = k['key']; break
            if key and vals.get(key):
                value = vals[key]
            src = re.sub(r'<body[^>]*>',
                         lambda m: re.sub(r'%s="[^"]*"' % re.escape(name), '%s="%s"' % (name, value.replace('"', '&quot;')),
                                          m.group(0) if ('%s="' % name) in m.group(0) else m.group(0)[:-1] + ' %s="%s">' % (name, value.replace('"', '&quot;'))),
                         src, count=1)
    # the price bar is normally injected by price-bar.js; emit it in the markup instead so it
    # cannot depend on a script having run, and fill it from this page's own keys
    def val(en_text, default=None):
        k = next((x for x in keys if x['en'].strip().lower() == en_text.lower()), None)
        return vals.get(k['key'], default) if k else default
    # a page whose own copy says the price is quoted on WhatsApp must not show a figure in the
    # bar: the only number on such a page belongs to a different trip
    # only the two pages whose own copy says the trip price is quoted, not printed
    quoted_on_whatsapp = any(('quoted on whatsapp rather than printed' in (k['en'] or '').lower()
                              or 'exact price on whatsapp once we have your date' in (k['en'] or '').lower())
                             for k in keys)
    price = None
    en_body_m = re.search(r'<body[^>]*>', open(en_path, encoding='utf-8').read())
    if en_body_m and not quoted_on_whatsapp:
        m_p = re.search(r'data-pb-price="([^"]*)"', en_body_m.group(0))
        price = m_p.group(1) if m_p else None
    per = val('per person')
    sub = None
    if en_body_m:
        m_s = re.search(r'data-pb-sub="([^"]*)"', en_body_m.group(0))
        sub = m_s.group(1) if m_s else None
    if not sub:
        dur = next((k for k in keys if __import__('re').match(r'^\s*\d+\s*days?\s*/\s*\d+\s*nights?\s*$', k['en'] or '')), None)
        if dur and vals.get(dur['key']):
            sub = vals[dur['key']]
    cta_lbl = next((vals[k['key']] for k in keys if k['tag'] == 'cta' and vals.get(k['key'])), None)
    href_src = (open(chrome_from, encoding='utf-8').read() if chrome_from else src)
    m_href = re.search(r'href="(https://wa\.me/[^"]+)"', href_src)
    amt_html = ('<div class="ewd-pb-p"><span class="ewd-pb-amt">%s</span><span class="ewd-pb-per">%s</span></div>' % (price, per or '')) if price else ''
    if sub and cta_lbl and m_href and 'data-static="1"' not in src:
        bar_style = ('position:fixed;left:0;right:0;bottom:0;z-index:60;display:flex;align-items:center;'
                     'gap:12px;background:#fdfaf4;border-top:1px solid rgba(23,19,15,.10);'
                     'box-shadow:0 -6px 20px rgba(0,0,0,.12);padding:10px 14px;min-height:62px;box-sizing:border-box')
        bar = ('<style>body{padding-bottom:88px}</style>'
               '<div class="ewd-pb show" data-static="1" style="' + bar_style + '">'
               '<div class="ewd-pb-info">'
               + amt_html +
               '<div class="ewd-pb-sub">' + sub + '</div></div>'
               '<a class="ewd-pb-b" href="' + m_href.group(1) + '" rel="noopener" data-placement="price-bar">'
               '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.7 14.9L2 22l5.3-1.3A10 10 0 1 0 12 2z"/></svg>'
               '<span>' + cta_lbl + '</span></a></div>')
        src = src.replace('</body>', bar + '\n</body>', 1)
    if chrome_from:
        src = dedupe_ids(src)
    # a link he sends a client must preview that trip, not a generic photo
    hero = re.search(r'<(?:img)[^>]*data-es-src="([^"]+)"[^>]*alt="([^"]*)"', src) or \
           re.search(r'<img[^>]*src="(/img/[^"]+)"[^>]*alt="([^"]*)"', src)
    if hero:
        img, alt = hero.group(1), hero.group(2)
        absolute = 'https://explorewhitedesert.com' + img if img.startswith('/') else img
        src = re.sub(r'<meta[^>]+property="og:image"[^>]*>', '<meta property="og:image" content="%s">' % absolute, src, count=1)
        src = re.sub(r'<meta[^>]+name="twitter:image"[^>]*>', '<meta name="twitter:image" content="%s">' % absolute, src, count=1)
        src = re.sub(r'<meta[^>]+property="og:image:alt"[^>]*>', '<meta property="og:image:alt" content="%s">' % alt.replace('"', '&quot;'), src, count=1)
    if quoted_on_whatsapp:
        # also drop the attribute, so nothing else can put a figure back on the page
        src = re.sub(r'\sdata-pb-price="[^"]*"', '', src)
    if locale:
        import render_locale
        page_slug = os.path.basename(os.path.dirname(os.path.abspath(en_path)))
        src, _, _ = render_locale.rewrite_urls(src, page_slug, locale)
    # the price bar's button is static markup with an English label; use the page's own
    # WhatsApp label so the same action is worded the same way everywhere on the page
    label = next((vals[k['key']] for k in keys if k['tag'] == 'cta' and vals.get(k['key'])), None)
    if label:
        # only outside <script>: the bar's own JS must keep its literals intact
        parts = re.split(r'(<script\b[^>]*>[\s\S]*?</script>)', src)
        src = ''.join(part if part.lstrip().startswith('<script') else part.replace('Book on WhatsApp', label)
                      for part in parts)
    open(out_path, 'w', encoding='utf-8').write(src)
    return {'used': used, 'same_as_english': same, 'missing': missing, 'keys': len(keys)}

if __name__ == '__main__':
    args = sys.argv[1:]
    r = render(*args)
    print('strings spliced: %d of %d' % (r['used'], r['keys']))
    print('still English: %d' % len(r['same_as_english']))
    print('no locale value: %d' % len(r['missing']))
    for m in r['missing'][:10]:
        print('   missing', m)
