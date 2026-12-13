#!/usr/bin/env python3
"""Apply the site design system to pages.

For every page:
  1. load Fraunces (the site's heading face) if the page never loaded it;
  2. move <style> blocks that sit in the body up into <head>, keeping their
     order, so one stylesheet loaded last can settle the cascade;
  3. link /css/system.css as the last stylesheet in <head>;
  4. give every table cell a data-label taken from its column header, so the
     tables can stack as cards on phones instead of scrolling sideways.

Usage: python3 scripts/design-system.py [path ...]   (no path = every page)
"""
import glob
import re
import sys

VERSION = "20261213d"
FONT_LINK = ('<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
             '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?'
             'family=Fraunces:opsz,wght@9..144,600;9..144,700&display=swap">')
SYSTEM_LINK = f'<link rel="stylesheet" href="/css/system.css?v={VERSION}">'


def script_ranges(h):
    return [(m.start(), m.end()) for m in re.finditer(r'(?is)<script[^>]*>.*?</script>', h)]


def in_ranges(pos, ranges):
    return any(a <= pos < b for a, b in ranges)


def move_body_styles(h):
    """Move top-level <style> blocks that sit after </head> into <head>."""
    head_end = h.find('</head>')
    if head_end < 0:
        return h, 0
    scripts = script_ranges(h)
    noscript = [(m.start(), m.end()) for m in re.finditer(r'(?is)<noscript[^>]*>.*?</noscript>', h)]
    moved = []
    def take(m):
        if m.start() < head_end or in_ranges(m.start(), scripts) or in_ranges(m.start(), noscript):
            return m.group(0)
        moved.append(m.group(0))
        return ''
    body = h[head_end:]
    body = re.sub(r'(?is)<style[^>]*>.*?</style>', take, body)
    if not moved:
        return h, 0
    h = h[:head_end] + body
    head_end = h.find('</head>')
    return h[:head_end] + ''.join(moved) + h[head_end:], len(moved)


def label_tables(h):
    """Add data-label to every td using the matching thead th text."""
    tally = [0]
    def fix_table(m):
        table = m.group(0)
        heads = [re.sub(r'(?is)<[^>]+>', '', x).strip()
                 for x in re.findall(r'(?is)<th[^>]*>(.*?)</th>', table)]
        if not heads:
            return table
        rows = re.findall(r'(?is)<tr[^>]*>.*?</tr>', table)
        for row in rows:
            if '<th' in row or 'data-label' in row:
                continue
            idx = [0]
            def add_td(tm):
                i = idx[0]
                idx[0] += 1
                if i >= len(heads) or not heads[i]:
                    return tm.group(0)
                open_tag = tm.group(1)
                if 'data-label' in open_tag:
                    return tm.group(0)
                new_open = open_tag[:-1] + f' data-label="{heads[i]}">'
                tally[0] += 1
                return new_open + tm.group(2)
            new_row = re.sub(r'(?is)(<td[^>]*>)(.*?)(?=</td>)', add_td, row)
            table = table.replace(row, new_row)
        return table
    return re.sub(r'(?is)<table[^>]*>.*?</table>', fix_table, h), tally[0]


def process(path):
    h = open(path, encoding='utf-8').read()
    orig = h
    head_end = h.find('</head>')
    if head_end < 0:
        return None
    head = h[:head_end]
    if 'fonts.googleapis.com/css2?family=Fraunces' not in head:
        head = head + FONT_LINK
        h = head + h[head_end:]
    h, moved = move_body_styles(h)
    h, labels = label_tables(h)
    if '/css/system.css' not in h:
        i = h.find('</head>')
        h = h[:i] + SYSTEM_LINK + h[i:]
    else:
        h = re.sub(r'/css/system\.css(\?v=[0-9a-z]+)?', f'/css/system.css?v={VERSION}', h)
    if h == orig:
        return None
    open(path, 'w', encoding='utf-8').write(h)
    return moved, labels


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('-')]
    if args:
        files = args
    else:
        files = sorted(glob.glob('**/*.html', recursive=True))
    pages = styles = cells = 0
    for f in files:
        r = process(f)
        if r:
            pages += 1
            styles += r[0]
            cells += r[1]
    print(f"pages updated: {pages}  body styles moved into head: {styles}  table cells labelled: {cells}")


if __name__ == '__main__':
    main()
