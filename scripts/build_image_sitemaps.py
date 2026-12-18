#!/usr/bin/env python3
"""Build the image sitemaps: one per page, every photo with its own caption.

Google Images reads a picture's caption, not the page around it. This writes an
image sitemap for the pages that are actually indexable - the same filter
build_sitemaps.py uses - listing each photo a page shows with the caption that
page already gives it in its own language, so a German page declares German
captions for the same photo instead of twenty pages fighting over one English
string.

Images are declared once per page at the size the page actually displays (the
plain src), never every srcset variant, and query-string cache tokens are
stripped so the same file is not declared five times.

Output: sitemaps/image-sitemap-N.xml (200 pages per file, matching the page
sitemaps) plus sitemap-images.xml, a sitemap index that robots.txt points at.

Run from the repo root:  python3 scripts/build_image_sitemaps.py
"""
import glob
import os
import re

BASE = 'https://explorewhitedesert.com'
MAX_PER_FILE = 200
SKIP_PREFIXES = ('/content/', '/vid/')
SKIP_FILES = {'/img/logo-96.webp', '/img/logo-192.png', '/img/logo-512.webp',
              '/favicon.ico', '/favicon-48.png', '/favicon.svg'}

IMG = re.compile(r'<img\b[^>]*>', re.I | re.S)
SRC = re.compile(r'\bsrc\s*=\s*(["\'])(.*?)\1', re.S)
DATASRC = re.compile(r'\bdata-src\s*=\s*(["\'])(.*?)\1', re.S)
ALT = re.compile(r'\balt\s*=\s*(["\'])(.*?)\1', re.S)
CANON = re.compile(r'<link rel="canonical" href="([^"]+)"')


def page_of(path):
    return BASE + '/' + path[:-len('index.html')]


def esc(s):
    return (s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
             .replace('"', '&quot;'))


def image_url(u):
    """Absolute, query-free, on this domain, or None."""
    u = u.replace('&amp;', '&').split('?')[0].split('#')[0].strip()
    if not u or u.startswith('data:'):
        return None
    if u.startswith('http'):
        if not u.startswith(BASE):
            return None
        u = u[len(BASE):]
    if not u.startswith('/'):
        return None
    if u in SKIP_FILES or any(u.startswith(p) for p in SKIP_PREFIXES):
        return None
    if not re.search(r'\.(webp|jpe?g|png|avif|gif)$', u, re.I):
        return None
    return BASE + u


def main():
    pages = []
    for f in sorted(glob.glob('**/index.html', recursive=True)):
        s = open(f, encoding='utf-8', errors='replace').read()
        if re.search(r'http-equiv="refresh"', s, re.I):
            continue
        if re.search(r'<meta[^>]+name="robots"[^>]+content="[^"]*noindex', s, re.I):
            continue
        can = CANON.search(s)
        own = page_of(f).rstrip('/')
        if can and can.group(1).rstrip('/') != own:
            continue
        url = can.group(1) if can else own + '/'
        if any(url[len(BASE):].startswith(p) for p in SKIP_PREFIXES):
            continue
        pages.append((f, url))

    blocks = []
    total_images = 0
    for f, url in pages:
        s = open(f, encoding='utf-8', errors='replace').read()
        seen = set()
        entries = []
        for tag in IMG.findall(s):
            m = SRC.search(tag) or DATASRC.search(tag)
            if not m:
                continue
            iu = image_url(m.group(2))
            if not iu or iu in seen:
                continue
            a = ALT.search(tag)
            caption = re.sub(r'\s+', ' ', a.group(2)).strip() if a else ''
            if not caption:
                continue
            seen.add(iu)
            entries.append('  <image:image>\n'
                           '   <image:loc>%s</image:loc>\n'
                           '   <image:caption>%s</image:caption>\n'
                           '  </image:image>' % (esc(iu), esc(caption)))
        if not entries:
            continue
        total_images += len(entries)
        blocks.append('<url>\n <loc>%s</loc>\n%s\n</url>' % (esc(url), '\n'.join(entries)))

    head = ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
            'xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n')
    for old in glob.glob('sitemaps/image-sitemap-*.xml'):
        os.remove(old)
    chunks = [blocks[i:i + MAX_PER_FILE] for i in range(0, len(blocks), MAX_PER_FILE)]
    index = ['<?xml version="1.0" encoding="UTF-8"?>',
             '<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for n, chunk in enumerate(chunks, 1):
        open('sitemaps/image-sitemap-%d.xml' % n, 'w', encoding='utf-8').write(
            head + '\n'.join(chunk) + '\n</urlset>\n')
        index += [' <sitemap>',
                  '  <loc>%s/sitemaps/image-sitemap-%d.xml</loc>' % (BASE, n),
                  ' </sitemap>']
    index.append('</sitemapindex>')
    open('sitemap-images.xml', 'w', encoding='utf-8').write('\n'.join(index) + '\n')
    print('pages with photos %d, photos declared %d, files %d'
          % (len(blocks), total_images, len(chunks)))


if __name__ == '__main__':
    main()
