# -*- coding: utf-8 -*-
"""Sitemap: add the new hubs and the two new destination pages, with the same
hreflang alternates the site already uses, and give /book/ the hreflang
treatment the tour pages have.

/book/ was already in the sitemap; what it was missing was the alternate
cluster, so this adds that rather than a second entry.

Run from the repo root: python3 scripts/hubs/sitemap.py
"""
import glob, io, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.dirname(HERE))
import build as B
import cards

ROOT = B.ROOT
BASE = B.BASE
LASTMOD = '2026-12-14'


def entry(loc, alternates):
    out = ['<url>', '  <loc>%s</loc>' % loc, '  <lastmod>%s</lastmod>' % LASTMOD]
    for lang, href in alternates:
        out.append('  <xhtml:link rel="alternate" hreflang="%s" href="%s"/>' % (lang, href))
    out.append(' </url>')
    return '\n'.join(out)


def main():
    files = sorted(glob.glob(os.path.join(ROOT, 'sitemaps', 'sitemap-*.xml')))
    text = {f: io.open(f, encoding='utf-8').read() for f in files}
    have = set()
    for f, s in text.items():
        have.update(re.findall(r'<loc>(.*?)</loc>', s))
    target = files[-1]
    add = []
    for kind in B.HUBS:
        cluster = [(l, B.hub_url(l, kind)) for l in cards.ORDER]
        cluster.append(('x-default', B.hub_url('en', kind)))
        for lang in cards.ORDER:
            url = B.hub_url(lang, kind)
            if url not in have:
                add.append(entry(url, cluster))
                have.add(url)
    for slug in ('gara-cave', 'hot-springs'):
        url = BASE + '/%s/' % slug
        if url not in have:
            cluster = [('en', url), ('en-US', url), ('en-GB', url), ('en-AU', url), ('x-default', url)]
            add.append(entry(url, cluster))
            have.add(url)
    if add:
        s = text[target]
        s = s.replace('</urlset>', '\n'.join(add) + '\n</urlset>')
        io.open(target, 'w', encoding='utf-8').write(s)
    # /book/: same cluster shape as an English tour page
    book = BASE + '/book/'
    cluster = [('en', book), ('en-US', book), ('en-GB', book), ('en-AU', book), ('x-default', book)]
    touched = 0
    for f in files:
        s = io.open(f, encoding='utf-8').read()
        m = re.search(r'<url>(?:(?!</url>).)*?<loc>%s</loc>(?:(?!</url>).)*?</url>' % re.escape(book), s, re.S)
        if not m:
            continue
        if 'xhtml:link' in m.group(0):
            continue
        s = s[:m.start()] + entry(book, cluster) + s[m.end():]
        io.open(f, 'w', encoding='utf-8').write(s)
        touched += 1
    print('entries added:', len(add), '| book entry upgraded:', touched)


if __name__ == '__main__':
    main()
