#!/usr/bin/env python3
"""Apply a translation lane's patch to the locale pages it belongs to.

Usage: python3 scripts/apply-locale-patch.py <locale> <patch.json> [<patch2.json> ...] [--dry-run]

Handles the four shapes the lanes have used:
  entries[{page,key,en,value}]        value may be under value / <locale> / t / target
  pages{page:{key:value}}             build keys, resolved to English through the key inventory
  strings{en:value}                   keyed by the English source string
  sentences{en:value}                 same, under another name

Guardrails, because a wrong application is worse than English:
  * a build key that is not in the inventory for that page is skipped, never guessed
  * a value whose {tag} placeholders do not match the English ones is skipped
  * an entry whose English source is not on the page is skipped
Counts applied / skipped per locale and prints them at the end.
"""
import json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INVENTORY = os.path.join(ROOT, 'downloads-inventory.json')


def load_inventory():
    for p in (os.path.join(ROOT, 'content', 'programme-key-inventory.json'),
              '/downloads/programme-key-inventory.json'):
        if os.path.exists(p):
            return json.load(open(p, encoding='utf-8'))
    return {}


def page_of_url(url):
    return url.replace('https://explorewhitedesert.com', '').strip('/')


def locale_pages(locale):
    um = json.load(open(os.path.join(ROOT, 'content/programme-keys/url-map.json'), encoding='utf-8'))['pages']
    out = {}
    for master, by in um.items():
        v = by.get(locale)
        if not v:
            continue
        p = page_of_url(v.get('url', ''))
        if os.path.exists(os.path.join(ROOT, p, 'index.html')):
            out[p] = master
    return out


def placeholders(s):
    return re.findall(r'\{[^}]+\}', s or '')


def collect(path, inventory, pages):
    d = json.load(open(path, encoding='utf-8'))
    rows = []           # (page or None, english, value, key or None)
    for e in d.get('entries', []) or []:
        if not isinstance(e, dict):
            continue
        en = e.get('en')
        val = e.get('value') or e.get('t') or e.get('target') or e.get('to')
        if val is None:
            for k, v in e.items():
                if k not in ('page', 'key', 'en', 'kind', 'why') and isinstance(v, str):
                    val = v
                    break
        if en and val:
            rows.append((e.get('page'), en, val, e.get('key')))
    for name in ('pages',):
        for page, byk in (d.get(name) or {}).items():
            if not isinstance(byk, dict):
                continue
            master = pages.get(page_of_url(page)) or page.split('/')[0]
            for key, val in byk.items():
                if not isinstance(val, str):
                    continue
                en = None
                for k in inventory.get(master, {}).get('keys', []):
                    if k['key'] == key:
                        en = k['en']
                        break
                if en is None:
                    rows.append((page, None, val, key))     # unknown key: counted as skipped
                else:
                    rows.append((page, en, val, key))
    for name in ('strings', 'sentences'):
        for en, val in (d.get(name) or {}).items():
            if isinstance(val, str):
                rows.append((None, en, val, None))
    return rows


def main(argv):
    dry = '--dry-run' in argv
    args = [a for a in argv if not a.startswith('--')]
    if len(args) < 2:
        print(__doc__)
        return 2
    locale, patches = args[0], args[1:]
    inventory = load_inventory()
    pages = locale_pages(locale)
    rows = []
    for p in patches:
        rows += collect(p, inventory, pages)
    applied = skipped = 0
    touched = set()
    for page, en, val, key in rows:
        if en is None:
            skipped += 1
            continue
        if placeholders(en) != placeholders(val):
            skipped += 1
            continue
        targets = [page_of_url(page)] if page else list(pages)
        hit = False
        for t in targets:
            f = os.path.join(ROOT, t, 'index.html')
            if not os.path.exists(f):
                continue
            s = open(f, encoding='utf-8').read()
            if en in s and en != val:
                s = s.replace(en, val)
                if not dry:
                    open(f, 'w', encoding='utf-8').write(s)
                hit = True
                touched.add(t)
        applied += 1 if hit else 0
        skipped += 0 if hit else 1
    print('%s: applied %d, skipped %d, pages touched %d%s'
          % (locale, applied, skipped, len(touched), ' (dry run)' if dry else ''))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
