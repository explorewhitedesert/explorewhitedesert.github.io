#!/usr/bin/env python3
"""Apply the mixed keys a plain string replacement cannot reach.

A mixed key holds a fragment with {tag}...{/tag} placeholders, and its value is
often a fragment whose own text is already translated. Then the English source
never appears literally on the page, so apply-locale-patch.py skips it.

This finds the block by its structure instead: the tag sequence of the English
fragment, in order, with the text between tags treated as a wildcard. The tags
themselves are taken from the page, so attributes and links survive; only the
text is replaced.

Usage:
    python3 scripts/apply-mixed-structural.py <locale> <keyfile.json> [--dry-run]
"""
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

TOKEN = re.compile(r'\{/?[A-Za-z0-9]+\}')


def tokens(fragment):
    out = []
    pos = 0
    for m in TOKEN.finditer(fragment):
        if m.start() > pos:
            out.append(('text', fragment[pos:m.start()]))
        out.append((m.group(0)[1:-1], None))
        pos = m.end()
    if pos < len(fragment):
        out.append(('text', fragment[pos:]))
    return out


def build(seq):
    """Return (regex, order) for a token sequence, or None if it has no tags."""
    parts = []
    order = []
    for kind, val in seq:
        if kind == 'text':
            parts.append('(?:%s)' % re.escape(val) if val.strip() else r'\s*')
        elif kind.startswith('/'):
            name = kind[1:]
            parts.append(r'(</%s\s*>)' % re.escape(name))
            order.append(('close', name))
        else:
            parts.append(r'(<%s\b[^>]*>)' % re.escape(kind))
            order.append(('open', kind))
    if not order:
        return None
    return re.compile(''.join(parts), re.S), order


def render(seq, tags):
    """Render the target fragment, taking each tag from the page and each text from the value."""
    out = []
    i = 0
    for kind, val in seq:
        if kind == 'text':
            out.append(val)
        else:
            if i < len(tags):
                out.append(tags[i])
            i += 1
    return ''.join(out)


def page_of_url(url):
    return url.replace('https://explorewhitedesert.com', '').strip('/')


def main(argv):
    dry = '--dry-run' in argv
    args = [a for a in argv if not a.startswith('--')]
    if len(args) < 2:
        print(__doc__)
        return 2
    locale, keyfile = args[0], args[1]
    data = json.load(open(keyfile, encoding='utf-8'))
    master = data.get('page', '')
    # The key file's page is the ENGLISH master, never the locale page. Resolve the
    # locale page through the url map, and refuse to write if that resolves to the
    # master itself - writing a translation into the master is the one thing this
    # script must never do.
    um = json.load(open(os.path.join(ROOT, 'content', 'programme-keys', 'url-map.json'), encoding='utf-8'))['pages']
    page = ''
    for mkey, by in um.items():
        if mkey != master and page_of_url((by.get('en') or {}).get('url', '')) != master:
            continue
        v = by.get(locale) or {}
        if v.get('url'):
            page = page_of_url(v['url'])
            break
    if not page:
        print('no %s page maps to %s - refusing' % (locale, master))
        return 1
    if page == master:
        print('%s resolves to the master page - refusing' % locale)
        return 1
    path = os.path.join(ROOT, page, 'index.html')
    if not os.path.exists(path):
        print('no page: %s' % path)
        return 1
    html = open(path, encoding='utf-8').read()

    applied = skipped = 0
    for k in data.get('keys', []):
        key = k.get('key', '')
        en, t = k.get('en'), k.get('t')
        if not key.endswith('.mixed') or not en or not t:
            continue
        if en == t:
            continue
        if en in html:
            # the plain applier already handles this one
            skipped += 1
            continue
        en_seq = tokens(en)
        t_seq = tokens(t)
        if [x[0] for x in en_seq if x[0] != 'text'] != [x[0] for x in t_seq if x[0] != 'text']:
            print('  %-28s tag structure differs, left alone' % key)
            skipped += 1
            continue
        built = build(en_seq)
        if not built:
            skipped += 1
            continue
        rx, _order = built
        m = rx.search(html)
        if not m:
            print('  %-28s not found by structure' % key)
            skipped += 1
            continue
        tags = [g for g in m.groups() if g is not None]
        new = render(t_seq, tags)
        if not dry:
            html = html[:m.start()] + new + html[m.end():]
        applied += 1
        print('  %-28s applied' % key)

    if not dry and applied:
        open(path, 'w', encoding='utf-8').write(html)
    print('%s %s: applied %d, skipped %d%s' % (locale, page, applied, skipped,
                                               ' (dry run)' if dry else ''))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
