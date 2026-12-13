#!/usr/bin/env python3
"""Build a new guide page from the existing guide shell so the look never changes.

Usage: build_guide.py <slug> <config.json>
The config carries the head fields and the article inner HTML (read from files).
"""
import json, re, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEMPLATE = os.path.join(ROOT, 'guides/white-desert-day-trip-vs-overnight/index.html')
DEFAULT_TPL = TEMPLATE
BASE = 'https://explorewhitedesert.com'

def img_tag(rel, alt, w, h, cls='', fetch=False):
    """Build <img> with srcset only from variants that actually exist."""
    stem, ext = os.path.splitext(rel)
    parts = []
    for suf, width in (('-480', 480), ('-780', 780)):
        p = stem + suf + ext
        if os.path.exists(os.path.join(ROOT, p.lstrip('/'))):
            parts.append('%s %dw' % (p, width))
    parts.append('%s %dw' % (rel, w))
    srcset = ', '.join(parts)
    f = ' fetchpriority="high"' if fetch else ' loading="lazy"'
    return ('<img srcset="%s" sizes="(max-width:760px) 94vw, 60vw" width="%d" height="%d" '
            'src="%s" alt="%s"%s>' % (srcset, w, h, rel, alt, f))


def build(slug, cfg, template=None):
    tpl = open(template or TEMPLATE, encoding='utf-8').read()
    html = tpl

    html = re.sub(r'<title>.*?</title>', '<title>%s</title>' % cfg['title'], html, count=1, flags=re.S)
    html = re.sub(r'(<meta name="description" content=")[^"]*(")',
                  lambda m: m.group(1) + cfg['desc'] + m.group(2), html, count=1)
    html = re.sub(r'(<meta property="og:description" content=")[^"]*(")',
                  lambda m: m.group(1) + cfg['desc'] + m.group(2), html, count=1)

    url = cfg.get('url') or (BASE + '/guides/' + slug + '/')
    html = re.sub(r'(<link rel="canonical" href=")[^"]*(")', lambda m: m.group(1) + url + m.group(2), html, count=1)

    # replace the whole hreflang run with an English-only set until translations exist
    if cfg.get('hreflang'):
        alt = '\n'.join('<link rel="alternate" hreflang="%s" href="%s">' % (l, u) for l, u in cfg['hreflang'])
    else:
        alt = ('<link rel="alternate" hreflang="en" href="%s">\n'
               '<link rel="alternate" hreflang="en-US" href="%s">\n'
               '<link rel="alternate" hreflang="en-GB" href="%s">\n'
               '<link rel="alternate" hreflang="en-AU" href="%s">\n'
               '<link rel="alternate" hreflang="x-default" href="%s">' % (url, url, url, url, url))
    html = re.sub(r'<link rel="alternate" hreflang="en".*?hreflang="x-default" href="[^"]*">', alt, html, count=1, flags=re.S)

    html = re.sub(r'(<meta property="og:title" content=")[^"]*(")', lambda m: m.group(1) + cfg['title'] + m.group(2), html, count=1)
    html = re.sub(r'(<meta property="og:url" content=")[^"]*(")', lambda m: m.group(1) + url + m.group(2), html, count=1)
    html = re.sub(r'(<meta property="og:image" content=")[^"]*(")', lambda m: m.group(1) + cfg['og_image'] + m.group(2), html, count=1)

    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "Article", "headline": cfg['ld_headline'], "description": cfg['ld_desc'],
         "inLanguage": "en", "image": cfg['og_image'],
         "author": {"@id": BASE + "/#business"}, "publisher": {"@id": BASE + "/#business"},
         "mainEntityOfPage": url, "datePublished": "2026-12-13", "dateModified": "2026-12-13",
         "about": {"@type": "TouristAttraction", "name": "White Desert", "alternateName": "Sahara el Beyda",
                   "sameAs": "https://en.wikipedia.org/wiki/White_Desert_National_Park"}},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": BASE + "/"},
            {"@type": "ListItem", "position": 2, "name": "Guides", "item": BASE + "/guides/"},
            {"@type": "ListItem", "position": 3, "name": cfg['ld_headline'], "item": url}]},
        {"@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
            for q, a in cfg['faq']]}]}
    html = re.sub(r'<script type="application/ld\+json">.*?</script>',
                  lambda m: '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + '</script>',
                  html, count=1, flags=re.S)

    body = cfg['body']
    body = body.replace('{{CITE}}', cfg['cite'])
    html = re.sub(r'<article>.*?</article>', lambda m: '<article>' + body + '</article>', html, count=1, flags=re.S)

    out = os.path.join(ROOT, slug, 'index.html') if os.sep in slug or '/' in slug else os.path.join(ROOT, 'guides', slug, 'index.html')
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, 'w', encoding='utf-8').write(html)
    opens, closes = html.count('<div'), html.count('</div>')
    print('%s written: %d bytes, div %d/%d' % (out, len(html), opens, closes))


if __name__ == '__main__':
    slug = sys.argv[1]
    cfg = json.load(open(sys.argv[2], encoding='utf-8'))
    for k in ('body', 'cite'):
        if cfg[k].startswith('@'):
            cfg[k] = open(cfg[k][1:], encoding='utf-8').read()
    tpl = sys.argv[3] if len(sys.argv) > 3 else None
    build(slug, cfg, tpl)
