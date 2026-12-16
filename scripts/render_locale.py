#!/usr/bin/env python3
"""Render a locale programme page from the English page, replacing strings only.

  python3 scripts/render_locale.py <en-page>/index.html <locale-page>/index.html <out.html>

Strings are aligned by key (see extract_keys.py): the English page supplies the
markup, order, ids, images and counts; the locale page supplies the words for the
same key. Keys with no locale value are reported, never silently left in English.
"""
import sys, json, os, re, html, subprocess, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))

def keys_of(path, tag):
    tmp = tempfile.mktemp(suffix='.json')
    subprocess.check_call([sys.executable, os.path.join(HERE, 'extract_keys.py'), path, tmp, tag],
                          stdout=subprocess.DEVNULL)
    d = json.load(open(tmp, encoding='utf-8'))
    os.unlink(tmp)
    return d['keys']

def render(en_path, loc_path, out_path):
    en_keys = keys_of(en_path, 'en')
    loc_keys = keys_of(loc_path, 'locale')
    values = {k['key']: k['en'] for k in loc_keys}
    src = open(en_path, encoding='utf-8').read()

    used, missing = 0, []
    cursor = 0
    for e in en_keys:
        en_text = e['en']
        loc_text = values.get(e['key'])
        if loc_text is None or loc_text == '':
            missing.append(e['key'])
            continue
        if loc_text == en_text:
            continue
        i = src.find(en_text, cursor)
        if i < 0:
            i = src.find(en_text)
            if i < 0:
                missing.append(e['key'] + ' (not found in markup)')
                continue
        src = src[:i] + loc_text + src[i + len(en_text):]
        cursor = i + len(loc_text)
        used += 1

    open(out_path, 'w', encoding='utf-8').write(src)
    return used, missing

if __name__ == '__main__':
    used, missing = render(*sys.argv[1:4])
    print('strings replaced: %d' % used)
    print('keys with no locale value: %d' % len(missing))
    for m in missing[:20]:
        print('   missing', m)
