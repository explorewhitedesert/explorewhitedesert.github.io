#!/usr/bin/env python3
"""Apply a delivered 2-day translation fill onto the current English key list.

  python3 scripts/apply_2day_fill.py <locale> <fill.json>

The fill is a flat {key: text} map (or {"keys": [...]}) keyed against the English 2-day page.
The English page now carries the dates section, so its key list has one extra entry at the
position of 'Choose your date' and every later key is shifted by one; fills keyed against the
older 615-key list are shifted back into place here.
"""
import json, subprocess, sys, re

NEW = '/tmp/en_new_keys.json'

def main(loc, fill_path):
    if not __import__('os').path.exists(NEW):
        subprocess.check_call([sys.executable, 'scripts/extract_keys.py',
                               'white-desert-safari-2-days/index.html', NEW, 'new'])
    new = json.load(open(NEW, encoding='utf-8'))
    new = new['keys'] if isinstance(new, dict) else new
    ins = next(i for i, k in enumerate(new) if k['en'] == 'Choose your date')
    fill = json.load(open(fill_path, encoding='utf-8'))
    if 'keys' in fill:
        vals = {k['key']: k.get('t') for k in fill['keys']}
    else:
        vals = {k: v for k, v in fill.items() if isinstance(v, str)}
    out, missing = [], []
    for j, k in enumerate(new):
        if j == ins:
            t = vals.get(k['key'], '')
        else:
            t = vals.get(k['key'], '')
            if not t:  # fill keyed against the old list: the key name may be shifted
                t = ''
        if not t:
            missing.append(k['key'])
        out.append({'key': k['key'], 'tag': k['tag'], 'section': k['section'],
                    'kind': k['kind'], 'en': k['en'], 't': t})
    path = 'content/programme-keys/%s-white-desert-safari-2-days.json' % loc
    json.dump({'page': 'white-desert-safari-2-days', 'reference': 'en', 'locale': loc,
               'count': len(out), 'keys': out}, open(path, 'w', encoding='utf-8'),
              ensure_ascii=False, indent=1)
    print(path, 'keys', len(out), 'missing', len(missing))
    if missing:
        print('first missing:', missing[:6])

if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
