#!/usr/bin/env python3
"""Render and wire one locale's programme pages.

  python3 scripts/deploy_locale.py <locale> <chrome-page/index.html> <page:out> [<page:out> ...]

For each page: render from the English template with the locale chrome and keys, record the
URL in the url map (status "new"), declare alternates both ways on the English source, render
again so the canonical is written, then rebuild the sitemap. The caller checks and pushes.
"""
import sys, os, json, re, subprocess

def main(locale, chrome, pairs):
    um_path = 'content/programme-keys/url-map.json'
    um = json.load(open(um_path, encoding='utf-8'))
    for page, out in pairs:
        os.makedirs(out, exist_ok=True)
        um['pages'].setdefault(page, {})[locale] = {
            'url': 'https://explorewhitedesert.com/%s/' % out, 'status': 'new'}
    json.dump(um, open(um_path, 'w', encoding='utf-8'), indent=1)
    for page, out in pairs:
        for _ in range(2):  # second pass sees the url-map entry
            subprocess.run([sys.executable, 'scripts/render_offsets.py', page + '/index.html',
                            'content/programme-keys/%s-%s.json' % (locale, page),
                            out + '/index.html', chrome, locale], capture_output=True)
        s = open(out + '/index.html', encoding='utf-8').read()
        canon = re.search(r'<link rel="canonical" href="([^"]+)"', s)
        line = '<link rel="alternate" hreflang="%s" href="https://explorewhitedesert.com/%s/">' % (locale, out)
        en = open(page + '/index.html', encoding='utf-8').read()
        if line not in en:
            open(page + '/index.html', 'w', encoding='utf-8').write(en.replace('</head>', line + '\n</head>', 1))
        print(out, 'canonical:', canon.group(1) if canon else 'MISSING')
    subprocess.run([sys.executable, 'scripts/build_sitemaps.py'], capture_output=True)

if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2], [a.split(':') for a in sys.argv[3:]])
