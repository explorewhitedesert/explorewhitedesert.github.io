# -*- coding: utf-8 -*-
"""Link the new hubs from the site's main navigation, in every language.

Two insertions, both additive:
  * one link at the start of the desktop nav link row (where a page has one),
  * the same link plus a destinations link at the top of the mobile menu panel,
    which is the menu every page already carries.

Labels come from the same per-language table the hubs use, so the menu reads in
the page's own language. Run from the repo root:

  python3 scripts/hubs/nav.py --dry-run
  python3 scripts/hubs/nav.py
"""
import glob, io, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.dirname(HERE))
import lang_a, lang_b, cards

ROOT = os.path.dirname(os.path.dirname(HERE))


def labels(lang):
    if lang == 'en':
        return cards.EN['nav_tours'], cards.EN['nav_dest']
    d = lang_a.D.get(lang) or lang_b.D.get(lang)
    return d['nav_tours'], d['nav_dest']


def lang_of(path):
    first = path.split(os.sep)[0]
    if first in cards.PREFIX and first != 'en':
        return first
    return 'en'


def main():
    dry = '--dry-run' in sys.argv
    stats = dict(files=0, navlinks=0, links=0, panel=0, already=0, nopanel=0)
    for f in sorted(glob.glob(os.path.join(ROOT, '**', 'index.html'), recursive=True)):
        rel = os.path.relpath(f, ROOT)
        if rel.startswith('preview' + os.sep):
            continue
        lang = lang_of(rel)
        prefix = cards.PREFIX[lang]
        tours = '/%stours/' % prefix
        dests = '/%sdestination/' % prefix
        lt, ld = labels(lang)
        src = io.open(f, encoding='utf-8').read()
        out = src
        # desktop nav row
        m = re.search(r'<div class="(nav-links|links)">', out)
        if m:
            if tours in out[m.start():m.start() + 900]:
                stats['already'] += 1
            else:
                ins = '<a href="%s">%s</a>' % (tours, lt)
                out = out[:m.end()] + ins + out[m.end():]
                stats['navlinks' if m.group(1) == 'nav-links' else 'links'] += 1
        # mobile menu panel
        p = re.search(r'<div class="ewd-nav-in">\s*<a class="lead"[^>]*>.*?</a>', out, re.S)
        if not p:
            stats['nopanel'] += 1
        elif tours in out[p.start():p.end() + 400]:
            stats['already'] += 1
        else:
            ins = ('<a href="%s">%s</a><a href="%s">%s</a>'
                   % (tours, lt, dests, ld))
            out = out[:p.end()] + ins + out[p.end():]
            stats['panel'] += 1
        if out != src:
            stats['files'] += 1
            if not dry:
                io.open(f, 'w', encoding='utf-8').write(out)
    print(stats)


if __name__ == '__main__':
    main()
