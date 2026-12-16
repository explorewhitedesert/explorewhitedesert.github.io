#!/usr/bin/env python3
"""Refuse a locale fill whose recorded English no longer matches the English source.

  python3 scripts/check_fills.py <fill.json> <en-keys.json>

A fill that was translated before an English correction looks finished and says the
wrong thing. Every fill records the English it translated; if that English has moved,
the key is refused rather than merged, and a fill that records no English at all is
refused whole.
"""
import sys, json

def load(path):
    d = json.load(open(path, encoding='utf-8'))
    return d.get('keys', d)

def main(fill_path, en_path):
    fill = load(fill_path)
    en = {k['key']: k['en'] for k in load(en_path)}
    stale, no_english, ok = [], [], 0
    for k in fill:
        if not isinstance(k, dict) or 'key' not in k:
            continue
        recorded = k.get('en')
        if recorded is None:
            no_english.append(k['key']); continue
        current = en.get(k['key'])
        if current is not None and current.strip() != recorded.strip():
            stale.append((k['key'], recorded[:60], current[:60])); continue
        ok += 1
    print('keys checked: %d' % (ok + len(stale) + len(no_english)))
    print('match the current English: %d' % ok)
    print('stale (English changed since translation): %d' % len(stale))
    for key, was, now in stale:
        print('   STALE %s\n      fill: %r\n      now:  %r' % (key, was, now))
    print('record no English at all: %d' % len(no_english))
    for key in no_english[:10]:
        print('   NO-ENGLISH', key)
    return 1 if (stale or no_english) else 0

if __name__ == '__main__':
    sys.exit(main(sys.argv[1], sys.argv[2]))
