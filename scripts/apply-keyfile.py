#!/usr/bin/env python3
"""Apply a locale key file to the page it belongs to.

The key files in content/programme-keys are per locale and per English master.
Each key carries the English source (`en`) and the target (`t`). Two shapes:

  plain keys (text, label, run, alt, aria-label)
      the English appears on the page as a whole text node, so it is replaced
      only where it is a complete node - never inside a longer sentence.

  mixed keys (kind == mixed)
      the fragment carries {tag} placeholders, so it is found by its tag
      structure instead, and the tags themselves are taken from the page.

The key file's `page` field is the ENGLISH master, never the locale page. The
locale page is resolved through the url map, and the script refuses to run if
that resolves to the master: writing one locale's text into a master is the one
thing this must never do.

Usage:
    python3 scripts/apply-keyfile.py <locale> <keyfile.json> [--dry-run]
    python3 scripts/apply-keyfile.py ar content/programme-keys/ar-*.json [--dry-run]
"""
import glob
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = 'https://explorewhitedesert.com'
TOKEN = re.compile(r'\{/?[A-Za-z0-9]+\}')


def page_of_url(url):
    return url.replace(SITE, '').strip('/')


def locale_page(master, locale):
    um = json.load(open(os.path.join(ROOT, 'content', 'programme-keys', 'url-map.json'), encoding='utf-8'))['pages']
    by = um.get(master)
    if not by:
        return None
    v = by.get(locale) or {}
    if not v.get('url'):
        return None
    return page_of_url(v['url'])


def tokens(fragment):
    out, pos = [], 0
    for m in TOKEN.finditer(fragment):
        if m.start() > pos:
            out.append(('text', fragment[pos:m.start()]))
        out.append((m.group(0)[1:-1], None))
        pos = m.end()
    if pos < len(fragment):
        out.append(('text', fragment[pos:]))
    return out


def build(seq):
    parts = []
    for kind, val in seq:
        if kind == 'text':
            parts.append(re.escape(val) if val.strip() else r'\s*')
        elif kind.startswith('/'):
            parts.append(r'(</%s\s*>)' % re.escape(kind[1:]))
        else:
            parts.append(r'(<%s\b[^>]*>)' % re.escape(kind))
    if not any(k != 'text' for k, _ in seq):
        return None
    return re.compile(''.join(parts), re.S)


def build_loose(seq):
    """Same tag sequence, with each text run as a wildcard that may not cross a tag.

    This is the case the literal build cannot reach: part of the block has
    already been translated, so the English text between the tags is no longer
    there, but the tags are. [^<] keeps the match inside the block - an
    unrestricted wildcard spans other elements and swallows markup.
    """
    parts = []
    for kind, val in seq:
        if kind == 'text':
            parts.append(r'[^<]{0,400}?')
        elif kind.startswith('/'):
            parts.append(r'(</%s\s*>)' % re.escape(kind[1:]))
        else:
            parts.append(r'(<%s\b[^>]*>)' % re.escape(kind))
    if not any(k != 'text' for k, _ in seq):
        return None
    return re.compile(''.join(parts), re.S)


def render(seq, tags):
    out, i = [], 0
    for kind, val in seq:
        if kind == 'text':
            out.append(val)
        else:
            if i < len(tags):
                out.append(tags[i])
            i += 1
    return ''.join(out)


def apply_file(locale, keyfile, dry):
    d = json.load(open(keyfile, encoding='utf-8'))
    master = d.get('page', '')
    page = locale_page(master, locale)
    if not page:
        return None, 'no locale page maps to %s' % master
    if page == master:
        return None, '%s resolves to the master page - refusing' % locale
    path = os.path.join(ROOT, page, 'index.html')
    if not os.path.exists(path):
        return None, 'missing %s' % path
    html = open(path, encoding='utf-8').read()
    before = html
    # Only the body is translated from the key file. The header, nav, language
    # chip and footer are chrome: each locale page already carries its own, and
    # the key file's chrome keys are positional against the English master, so
    # applying them shifts every language label by one (EN->DE, DE->FR, ...).
    bstart = html.find('<body')
    m = re.search(r'<header class="subhero|<section class="es"|<section class="hero', html[bstart:])
    bend = html.rfind('<footer')
    if bend < 0:
        bend = html.rfind('</body>')
    body_from = bstart + (m.start() if m else 0)
    body_to = bend if bend > body_from else len(html)
    # Never touch script or style content: JSON-LD and inline CSS carry English
    # strings that are not page text, and rewriting them corrupts structured data.
    protected = [m.span() for m in re.finditer(r'<(script|style)\b.*?</\1>', html, re.S)]

    def free(pos):
        if not (body_from <= pos < body_to):
            return False
        return not any(a <= pos < b for a, b in protected)

    applied = already = missing = 0
    CHROME = {'nav-right', 'nav-links', 'footnav', 'footguides', 'social', 'head',
              'foot-meta', 'foot-brand', 'langs', 'sticky'}
    for k in d.get('keys', []):
        if k.get('leave_english'):
            continue
        if k.get('section') in CHROME:
            continue
        en, t = k.get('en'), k.get('t')
        if not en or not t or en == t:
            continue
        if k.get('kind') == 'mixed':
            en_seq, t_seq = tokens(en), tokens(t)
            if [x[0] for x in en_seq if x[0] != 'text'] != [x[0] for x in t_seq if x[0] != 'text']:
                missing += 1
                continue
            rx = build(t_seq)
            if not rx:
                missing += 1
                continue
            m = None
            for cand in rx.finditer(html):
                if free(cand.start()):
                    m = cand
                    break
            if not m and '--loose-mixed' in sys.argv:
                rxl = build_loose(t_seq)
                if rxl:
                    for cand in rxl.finditer(html):
                        if free(cand.start()):
                            m = cand
                            break
            if not m:
                missing += 1
                continue
            tags = [g for g in m.groups() if g is not None]
            seg = html[m.start():m.end()]
            newseg = render(t_seq, tags)
            if seg != newseg:
                applied += 1
            html = html[:m.start()] + newseg + html[m.end():]
            continue
        # plain key: whole text node only
        # the page stores & as &amp; and the key does not: match either form
        esc = '(?:&|&amp;)'.join(re.escape(part) for part in en.split('&'))
        pat = re.compile(r'(>)(\s*)' + esc + r'(\s*)(<)')
        m = None
        for cand in pat.finditer(html):
            if free(cand.start()):
                m = cand
                break
        if m:
            seg = html[m.start():m.end()]
            newseg = '>' + m.group(2) + t + m.group(3) + '<'
            if seg != newseg:
                applied += 1
            html = html[:m.start()] + newseg + html[m.end():]
        elif t in html:
            already += 1
        else:
            missing += 1

    if not dry and html != before:
        open(path, 'w', encoding='utf-8').write(html)
    return {'locale': locale, 'page': page, 'applied': applied, 'already': already,
            'missing': missing, 'changed': html != before}, None


def main(argv):
    dry = '--dry-run' in argv
    args = [a for a in argv if not a.startswith('--')]
    if len(args) < 2:
        print(__doc__)
        return 2
    locale = args[0]
    files = []
    for a in args[1:]:
        files.extend(sorted(glob.glob(a)) or [a])
    tot = {'applied': 0, 'already': 0, 'missing': 0}
    for f in files:
        r, err = apply_file(locale, f, dry)
        if err:
            print('  %-46s %s' % (os.path.basename(f), err))
            continue
        print('  %-46s applied %-3d already %-3d missing %-3d%s'
              % (os.path.basename(f), r['applied'], r['already'], r['missing'],
                 ' (dry run)' if dry else ''))
        for k in tot:
            tot[k] += r[k]
    print('%s: applied %d, already %d, missing %d%s'
          % (locale, tot['applied'], tot['already'], tot['missing'], ' (dry run)' if dry else ''))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
