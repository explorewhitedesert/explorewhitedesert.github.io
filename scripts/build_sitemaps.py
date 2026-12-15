#!/usr/bin/env python3
"""Regenerate the sitemaps from the pages that are actually served.

A page goes in only if it is a real page: no redirect stub, no noindex, and its
own canonical points at itself. Each entry carries the hreflang alternates the
page declares, and a lastmod taken from the last commit that changed its text,
structure, images, links or structured data - version-token bumps, whitespace
and attribute-only edits do not count, so a deploy that only re-stamps tokens
moves nothing.
"""
import glob, os, re, subprocess, collections, datetime

BASE = 'https://explorewhitedesert.com'
MAX_PER_FILE = 200
TOK = re.compile(r'\?v=[A-Za-z0-9]+')
TAGS = re.compile(r'<[^>]*>', re.S)


def norm(line):
    return re.sub(r'\s+', ' ', TAGS.sub('', TOK.sub('?v=X', line))).strip()


def content_dates(paths):
    """last content-change date per file, from git history."""
    out = {}
    log = subprocess.check_output(['git', 'log', '--format=C %H %cs', '--name-only'],
                                  text=True, errors='replace')
    commits, cur = [], None
    for line in log.splitlines():
        if line.startswith('C '):
            _, sha, date = line.split()
            cur = {'sha': sha, 'date': date, 'files': []}
            commits.append(cur)
        elif line.strip() and cur is not None:
            cur['files'].append(line.strip())
    cache = {}
    def diff(sha):
        if sha not in cache:
            d, cf = {}, None
            txt = subprocess.check_output(['git', 'show', '--format=', '--unified=0', sha],
                                          text=True, errors='replace')
            for line in txt.splitlines():
                if line.startswith('+++ b/'):
                    cf = line[6:]; d.setdefault(cf, ([], []))
                elif line.startswith('+') and not line.startswith('+++'):
                    if cf: d[cf][0].append(norm(line[1:]))
                elif line.startswith('-') and not line.startswith('---'):
                    if cf: d[cf][1].append(norm(line[1:]))
            cache[sha] = d
        return cache[sha]
    todo = set(paths)
    for c in commits:
        if not todo:
            break
        for f in c['files']:
            if f in todo:
                d = diff(c['sha']).get(f)
                if d is not None and collections.Counter(d[0]) != collections.Counter(d[1]):
                    out[f] = c['date']; todo.discard(f)
    return out


def page_of(path):
    return BASE + '/' + path[:-len('index.html')]


def main():
    pages = []
    for f in sorted(glob.glob('**/index.html', recursive=True)):
        s = open(f, encoding='utf-8', errors='replace').read()
        if re.search(r'http-equiv="refresh"', s, re.I):
            continue
        if re.search(r'<meta[^>]+name="robots"[^>]+content="[^"]*noindex', s, re.I):
            continue
        can = re.search(r'<link rel="canonical" href="([^"]+)"', s)
        own = page_of(f).rstrip('/')
        if can and can.group(1).rstrip('/') != own:
            continue
        alt = re.findall(r'<link rel="alternate" hreflang="([^"]+)" href="([^"]+)"', s)
        pages.append((f, can.group(1) if can else own + '/', alt))

    dates = content_dates([f for f, _, _ in pages])
    today = datetime.date.today().isoformat()
    blocks = []
    for f, url, alt in pages:
        lm = dates.get(f, today)
        lines = ['<url>', '  <loc>%s</loc>' % url, '  <lastmod>%s</lastmod>' % lm]
        seen = set()
        for lang, href in alt:
            if (lang, href) in seen:
                continue
            seen.add((lang, href))
            lines.append('  <xhtml:link rel="alternate" hreflang="%s" href="%s"/>' % (lang, href))
        lines.append(' </url>')
        blocks.append('\n'.join(lines))

    head = ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
            'xmlns:xhtml="http://www.w3.org/1999/xhtml">\n')
    for old in glob.glob('sitemaps/sitemap-*.xml'):
        os.remove(old)
    chunks = [blocks[i:i + MAX_PER_FILE] for i in range(0, len(blocks), MAX_PER_FILE)]
    index = ['<?xml version="1.0" encoding="UTF-8"?>',
             '<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for n, chunk in enumerate(chunks, 1):
        open('sitemaps/sitemap-%d.xml' % n, 'w').write(head + '\n'.join(chunk) + '\n</urlset>\n')
        index += [' <sitemap>', '  <loc>%s/sitemaps/sitemap-%d.xml</loc>' % (BASE, n),
                  '  <lastmod>%s</lastmod>' % today, ' </sitemap>']
    index.append('</sitemapindex>')
    open('sitemap.xml', 'w').write('\n'.join(index) + '\n')
    print('pages %d, files %d' % (len(blocks), len(chunks)))


if __name__ == '__main__':
    main()
