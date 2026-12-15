#!/usr/bin/env python3
"""Pre-push checks for the site tree.

Run from the repo root: python3 scripts/check_site.py
Exits non-zero when something would be visible to a visitor or a crawler:
a dead internal link, a duplicate id, a missing canonical/title/description,
an asymmetric hreflang pair, an asset referenced with two different ?v= tokens,
or a sitemap that disagrees with the tree.
"""
import collections
import glob
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = 'https://explorewhitedesert.com'
SKIP_DIRS = {'.git', 'node_modules'}

def walk_files():
    out = []
    for dirpath, dirnames, filenames in os.walk(ROOT):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        for name in filenames:
            out.append(os.path.relpath(os.path.join(dirpath, name), ROOT))
    return set(out)

FILES = walk_files()
# Files that are not pages a visitor lands on: verification files, HTML fragments
# used to compose pages, and the sitemaps themselves.
EXEMPT = re.compile(r'^(content/|sitemaps/|sitemap\.xml$|google|googled|pinterest-|yandex_|baidu_|bing)')
PAGES = sorted(f for f in FILES if f.endswith('.html') and not EXEMPT.match(f))

def url_of(rel):
    if rel == 'index.html':
        return '/'
    if rel.endswith('/index.html'):
        return '/' + rel[:-len('index.html')]
    return '/' + rel

def file_of(url):
    u = url.split('#')[0].split('?')[0]
    if not u.startswith('/'):
        return None
    p = u.lstrip('/')
    if p == '' or p in FILES:
        return p
    if p.rstrip('/') + '/index.html' in FILES:
        return p.rstrip('/') + '/index.html'
    return None

problems = collections.defaultdict(list)

for page in PAGES:
    s = open(os.path.join(ROOT, page), encoding='utf-8', errors='ignore').read()
    url = url_of(page)

    # 1. dead internal targets
    for attr in ('href', 'src'):
        for target in re.findall(r'%s="(/[^"#?]*)"' % attr, s):
            if target.startswith('//'):
                continue  # protocol-relative external resource, not an internal target
            if file_of(target) is None:
                problems['dead internal target'].append(f'{page} -> {target}')

    # 2. duplicate ids
    ids = re.findall(r'\sid="([^"]+)"', s)
    for dup, n in collections.Counter(ids).items():
        if n > 1:
            problems['duplicate id'].append(f'{page}: id="{dup}" x{n}')

    # 3. head essentials, except the redirect stubs which are noindex by design
    if 'name="robots" content="noindex' not in s:
        if '<title>' not in s:
            problems['no title'].append(page)
        if not re.search(r'<meta name="description" content="[^"]+"', s):
            problems['no description'].append(page)
        if 'rel="canonical"' not in s:
            problems['no canonical'].append(page)

# 4. hreflang symmetry
alternates = {}
for page in PAGES:
    s = open(os.path.join(ROOT, page), encoding='utf-8', errors='ignore').read()
    alts = re.findall(r'<link rel="alternate" hreflang="([^"]+)" href="([^"]+)"', s)
    alternates[url_of(page)] = {h: u.replace(BASE, '') for h, u in alts}
for url, alts in alternates.items():
    for hreflang, target in alts.items():
        back = alternates.get(target)
        if back is None:
            problems['hreflang to a page with no alternates'].append(f'{url} [{hreflang}] -> {target}')
        elif url not in back.values():
            problems['hreflang not reciprocated'].append(f'{url} [{hreflang}] -> {target}')

# 5. one ?v= token per asset
tokens = collections.defaultdict(set)
for page in PAGES:
    s = open(os.path.join(ROOT, page), encoding='utf-8', errors='ignore').read()
    for path, token in re.findall(r'(/[^"?\s]+\.(?:css|js))\?v=([0-9a-z]+)', s):
        tokens[path].add(token)
for path, found in tokens.items():
    if len(found) > 1:
        problems['asset with two tokens'].append(f'{path}: {sorted(found)}')

# 6. sitemap versus tree
sitemap_urls = set()
for sm in glob.glob(os.path.join(ROOT, 'sitemaps', '*.xml')) + [os.path.join(ROOT, 'sitemap.xml')]:
    if not os.path.exists(sm):
        continue
    for loc in re.findall(r'<loc>([^<]+)</loc>', open(sm, encoding='utf-8').read()):
        if loc.endswith('.xml'):
            continue
        sitemap_urls.add(loc.replace(BASE, ''))
def self_canonical(page):
    s = open(os.path.join(ROOT, page), encoding='utf-8', errors='ignore').read()
    m = re.search(r'<link rel="canonical" href="([^"]+)"', s)
    return m is None or m.group(1).replace(BASE, '') in (url_of(page), url_of(page) + 'index.html')

indexable = {url_of(p) for p in PAGES
             if 'name="robots" content="noindex' not in open(os.path.join(ROOT, p), encoding='utf-8', errors='ignore').read()
             and self_canonical(p)}
for url in sorted(sitemap_urls - indexable):
    problems['in the sitemap, not in the tree'].append(url)
for url in sorted(indexable - sitemap_urls):
    problems['in the tree, not in the sitemap'].append(url)

total = sum(len(v) for v in problems.values())
if not total:
    print(f'clean: {len(PAGES)} pages, {len(sitemap_urls)} sitemap urls, nothing to fix')
    sys.exit(0)

for kind in sorted(problems):
    print(f'\n{kind}: {len(problems[kind])}')
    for line in problems[kind][:25]:
        print('  ', line)
    if len(problems[kind]) > 25:
        print(f'   ... and {len(problems[kind]) - 25} more')
print(f'\n{total} problems')
sys.exit(1)
