#!/usr/bin/env python3
"""Make every programme page's hreflang set reciprocal and complete.

For each English programme page, read the url map, take every locale whose page exists in the
tree, and rewrite that page's alternate block so all of them point at each other. English keeps
x-default. Pages that are not in the tree are left out, so nothing points at a 404.
"""
import json, os, re, glob

def local(url):
    return re.sub(r'^https?://[^/]+', '', url).strip('/') + '/index.html'

def main():
    um = json.load(open('content/programme-keys/url-map.json', encoding='utf-8'))['pages']
    touched = 0
    for page, locs in um.items():
        live = {l: v['url'] for l, v in locs.items() if l != 'x-default' and os.path.exists(local(v['url']))}
        if len(live) < 2:
            continue
        block = ['<link rel="alternate" hreflang="%s" href="%s">' % (l, u) for l, u in sorted(live.items())]
        if 'en' in live:
            block.append('<link rel="alternate" hreflang="x-default" href="%s">' % live['en'])
        for l, url in live.items():
            path = local(url)
            s = open(path, encoding='utf-8').read()
            new, n = re.subn(r'(?:<link rel="alternate" hreflang="[^"]+" href="[^"]+">\s*)+',
                             '\n'.join(block) + '\n', s, count=1)
            if n and new != s:
                open(path, 'w', encoding='utf-8').write(new)
                touched += 1
    print('alternate blocks rewritten:', touched)

if __name__ == '__main__':
    main()
