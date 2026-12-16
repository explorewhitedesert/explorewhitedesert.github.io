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
import json
import os
import re
import sys
from html.parser import HTMLParser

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

VOID = {'area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input', 'link', 'meta',
        'source', 'track', 'wbr'}
IMPLIED = {'p', 'li', 'dt', 'dd', 'option', 'tr', 'td', 'th'}
INLINE = {'span', 'a', 'b', 'i', 'em', 'strong', 'svg', 'path'}

class _Stack(HTMLParser):
    """Collect the open-element stack up to a character offset."""
    def __init__(self, stop):
        super().__init__(convert_charrefs=True)
        self.stop = stop
        self.stack = []
    def _done(self):
        return self.getpos()[0] and self.rawdata is not None and False
    def handle_starttag(self, tag, attrs):
        if tag in VOID:
            return
        if self.stack and self.stack[-1] in IMPLIED and tag not in INLINE:
            self.stack.pop()
        self.stack.append(tag)
    def handle_endtag(self, tag):
        if tag in VOID:
            return
        for k in range(len(self.stack) - 1, -1, -1):
            if self.stack[k] == tag:
                del self.stack[k:]
                return

def open_stack(s, stop):
    """The elements still open just before offset `stop` in `s`."""
    part = s[:stop]
    p = _Stack(stop)
    p.feed(part)
    p.close()
    return p.stack

BASELINE_FILE = os.path.join(ROOT, 'scripts', 'open_block_baseline.txt')
KNOWN_OPEN = set()
if os.path.exists(BASELINE_FILE):
    with open(BASELINE_FILE, encoding='utf-8') as fh:
        KNOWN_OPEN = {line.strip() for line in fh if line.strip() and not line.startswith('#')}

problems = collections.defaultdict(list)
known = collections.defaultdict(list)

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

    # 2b. the document closes, and nothing is left open where the footer starts.
    #     A page that stops early, or one whose article or nav is never closed,
    #     renders today and breaks the day someone adds a section - that is how
    #     /ar/safari-al-sahra-al-bayda-yawman/ went blank on 16 December 2026.
    if '</html>' not in s:
        problems['page does not close </html>'].append(page)
    else:
        foot = s.rfind('<footer')
        if foot != -1:
            st = open_stack(s, foot)
            if st != ['html', 'body']:
                bucket = known if page in KNOWN_OPEN else problems
                bucket['block left open at the footer'].append(
                    f'{page}: {" > ".join(st) or "nothing open"}')
        st = open_stack(s, s.rfind('</html>'))
        if st != ['html']:
            problems['block left open at the end'].append(f'{page}: {" > ".join(st)}')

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

# a locale page must carry every style block its English page carries: without them the carousel
# and hero rules are gone, slides stack one under another and the page looks broken in that language
def _style_blocks(s):
    return re.findall(r'<style\b[^>]*>.*?</style>', s, re.S)

_umap = os.path.join(ROOT, 'content/programme-keys/url-map.json')
if os.path.exists(_umap):
    _sig = lambda b: re.sub(r'\s+', '', b)[:60]
    for _en, _by in json.load(open(_umap, encoding='utf-8'))['pages'].items():
        _enp = os.path.join(ROOT, _en, 'index.html')
        if not os.path.exists(_enp):
            continue
        _eb = _style_blocks(open(_enp, encoding='utf-8', errors='ignore').read())
        for _loc, _v in _by.items():
            if _loc == 'en':
                continue
            _p = os.path.join(ROOT, _v.get('url', '').replace(BASE, '').strip('/'), 'index.html')
            if not os.path.exists(_p):
                continue
            _have = {_sig(b) for b in _style_blocks(open(_p, encoding='utf-8', errors='ignore').read())}
            _miss = [b for b in _eb if _sig(b) not in _have]
            if _miss:
                problems['style block missing that the English page carries'].append(
                    '%s: %d of %d blocks missing, %d bytes of CSS'
                    % (_v.get('url', '').replace(BASE, ''), len(_miss), len(_eb), sum(len(b) for b in _miss)))

total = sum(len(v) for v in problems.values())
known_total = sum(len(v) for v in known.values())
if not total:
    tail = f', {known_total} known open-block pages (scripts/open_block_baseline.txt)' if known_total else ''
    print(f'clean: {len(PAGES)} pages, {len(sitemap_urls)} sitemap urls, nothing to fix{tail}')
    sys.exit(0)

for kind in sorted(problems):
    print(f'\n{kind}: {len(problems[kind])}')
    for line in problems[kind][:25]:
        print('  ', line)
    if len(problems[kind]) > 25:
        print(f'   ... and {len(problems[kind]) - 25} more')
print(f'\n{total} problems')
sys.exit(1)
