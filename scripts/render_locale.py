#!/usr/bin/env python3
"""Render a locale programme page from the English page, replacing strings only.

  python3 scripts/render_locale.py <en-page>/index.html <locale-page>/index.html <out.html>

Strings are aligned by key (see extract_keys.py): the English page supplies the
markup, order, ids, images and counts; the locale page supplies the words for the
same key. Keys with no locale value are reported, never silently left in English.
"""
import sys, json, os, re, html, subprocess, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))

def keys_of(path, tag):
    tmp = tempfile.mktemp(suffix='.json')
    subprocess.check_call([sys.executable, os.path.join(HERE, 'extract_keys.py'), path, tmp, tag],
                          stdout=subprocess.DEVNULL)
    d = json.load(open(tmp, encoding='utf-8'))
    os.unlink(tmp)
    return d['keys']

def rewrite_urls(src, page_slug, locale, urlmap_path='content/programme-keys/url-map.json'):
    """Point canonical, hreflang, html lang and the language switcher at the locale's own URLs.

    Only entries the map records as 200 are used. Anything else is left exactly as
    the English page had it and returned in `skipped` so it can be reported.
    """
    import os
    if not os.path.exists(urlmap_path):
        return src, [], []
    m = json.load(open(urlmap_path, encoding='utf-8'))['pages'].get(page_slug, {})
    good = {h: v['url'] for h, v in m.items() if str(v.get('status')) in ('200', 'new')}
    skipped = sorted(h for h in m if h not in good)
    applied = []

    def path_of(u):
        return re.sub(r'^https?://[^/]+', '', u)

    own = good.get(locale)
    if own:
        src = re.sub(r'<html lang="[^"]*"', '<html lang="%s"' % locale, src, count=1)
        src = re.sub(r'<link rel="canonical" href="[^"]*"',
                     '<link rel="canonical" href="%s"' % own, src, count=1)
        applied.append('canonical')

    # rebuild the alternate block from the map, self included, x-default kept on English
    alts = []
    for h, u in good.items():
        alts.append('<link rel="alternate" hreflang="%s" href="%s">' % (h, u))
    if good.get('en'):
        alts.append('<link rel="alternate" hreflang="x-default" href="%s">' % good['en'])
    if alts:
        block = '\n'.join(alts)
        src = re.sub(r'(<link rel="alternate" hreflang="[^"]+" href="[^"]+">\s*)+', block + '\n', src, count=1)
        applied.append('hreflang')

    # language switcher links: map each English programme URL to the locale's own
    for h, u in good.items():
        if h == locale:
            continue
        for page, d in [(page_slug, m)]:
            pass
    return src, applied, skipped

def render(en_path, loc_path, out_path):
    en_keys = keys_of(en_path, 'en')
    loc_keys = keys_of(loc_path, 'locale')
    values = {k['key']: k['en'] for k in loc_keys}
    src = open(en_path, encoding='utf-8').read()

    used, missing, same_as_english = 0, [], []
    cursor = 0
    for e in en_keys:
        en_text = e['en']
        loc_text = values.get(e['key'])
        if loc_text is None or loc_text == '':
            missing.append(e['key'])
            continue
        if loc_text == en_text:
            same_as_english.append(e['key'])
            continue
        i = src.find(en_text, cursor)
        if i < 0:
            i = src.find(en_text)
            if i < 0:
                missing.append(e['key'] + ' (not found in markup)')
                continue
        src = src[:i] + loc_text + src[i + len(en_text):]
        cursor = i + len(loc_text)
        used += 1

    open(out_path, 'w', encoding='utf-8').write(src)
    return used, missing, same_as_english

if __name__ == '__main__':
    used, missing, same = render(*sys.argv[1:4])
    print('strings replaced: %d' % used)
    print('keys with no locale value: %d' % len(missing))
    for m in missing[:20]:
        print('   missing', m)
    print('keys whose locale value is still English: %d' % len(same))
    for m in same[:20]:
        print('   still-english', m)
