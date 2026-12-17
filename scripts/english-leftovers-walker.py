#!/usr/bin/env python3
"""Count how much English is actually left on a rendered locale page.

Every count so far has come from a different method, so none of them agreed.
This one measures the page as a reader sees it: it loads the page in the
browser, walks the rendered text blocks, and reports the blocks whose whole
text is still the English source for that key.

A block counts only on an exact match after whitespace normalisation, never on
a substring, so JSON-LD, hreflang and the language switcher cannot inflate the
number. Keys flagged leave_english are excluded, and so are keys whose target
equals the English.

Usage:
    python3 scripts/english-leftovers-walker.py <locale> [<locale> ...]
    python3 scripts/english-leftovers-walker.py ar --page white-desert-safari-3-days-gara-cave
    python3 scripts/english-leftovers-walker.py ar --json out.json
"""
import json
import os
import re
import sys
import time

import cdp

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOOSE = False
SITE = 'https://explorewhitedesert.com'

WALK_JS = r"""(function(){
  var out=[];
  var walker=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT,null,false);
  var n;
  while((n=walker.nextNode())){
    var t=(n.nodeValue||'').replace(/\s+/g,' ').trim();
    if(!t) continue;
    var p=n.parentElement;
    if(!p) continue;
    var tag=p.tagName.toLowerCase();
    if(tag==='script'||tag==='style'||tag==='noscript') continue;
    if(p.closest&&p.closest('address,.nap')) continue;
    var cs=getComputedStyle(p);
    if(cs.display==='none'||cs.visibility==='hidden') continue;
    out.push(t);
  }
  return out;
})()"""


# Names that stay in Latin script on every locale by design: brands, the phone
# number and the language codes. They are not leftovers.
BRANDS = re.compile(
    r'^(whatsapp[^a-z]*(\+?[\d ]+)?|explore white desert|instagram|facebook|tripadvisor|'
    r'brownbook|tradel|linktree|flickr|reddit|atlas obscura|worldtouroperators|storeboard|'
    r'linkcentre|web story|line|kakaotalk|wechat|\+20[\d ]+|en|de|fr|es|it|pt|nl|ar|ru|pl|'
    r'sv|da|cs|ja|ko|zh|tr)$', re.I)


# A guest's name is Latin script on every locale by design, and the review block
# carries several of them. Two or three capitalised tokens is a name, not a sentence.
NAME = re.compile(r'^[A-ZÀ-Þ][\w\'’\-]+(\s+[A-ZÀ-Þ][\w\'’\-.]*){1,2}$')


# Place names every locale writes natively in its own script; the Latin form only
# survives in schema and URLs, never in the page a guest reads. The nav label FAQ
# is the same in several locales by design.
PLACES = re.compile(
    r'^(bahariya|giza|cairo|crystal mountain|bahariya oasis|giza governorate|'
    r'bawiti|white desert|el cairo|faq)([\s,.\-].*)?$', re.I)

# Anything that is only a URL or a domain is schema or a link target, not page text.
URLISH = re.compile(r'^(https?://|www\.|/)|(@|\.[a-z]{2,4}/)', re.I)


def excluded(e, loose):
    if BRANDS.match(e):
        return True
    if loose:
        return False
    return bool(PLACES.match(e) or URLISH.search(e))


def norm(s):
    return re.sub(r'\s+', ' ', re.sub(r'\{/?[A-Za-z0-9]+\}', ' ', s or '')).strip()


def page_of_url(url):
    return url.replace(SITE, '').strip('/')


def english_for(page, locale):
    """English sources still in play for this page and locale, minus leave_english."""
    path = os.path.join(ROOT, 'content', 'programme-keys', '%s-%s.json' % (locale, page))
    if not os.path.exists(path):
        return None
    d = json.load(open(path, encoding='utf-8'))
    out = []
    for k in d.get('keys', []):
        if k.get('leave_english'):
            continue
        en, t = k.get('en'), k.get('t')
        if not en or not t or en == t:
            continue
        if k.get('kind') in ('alt', 'aria-label'):
            continue
        e = norm(en)
        if len(e) < 3:
            continue
        out.append((k.get('key', ''), e))
    return out


def main(argv):
    global LOOSE
    LOOSE = '--loose' in argv
    args = [a for a in argv if not a.startswith('--')]
    only = None
    json_out = None
    for i, a in enumerate(argv):
        if a == '--page' and i + 1 < len(argv):
            only = argv[i + 1]
        if a == '--json' and i + 1 < len(argv):
            json_out = argv[i + 1]
    locales = args or ['ar']

    um = json.load(open(os.path.join(ROOT, 'content', 'programme-keys', 'url-map.json'), encoding='utf-8'))['pages']
    targets = []
    for master, by in um.items():
        if only and master != only:
            continue
        for loc in locales:
            v = by.get(loc) or {}
            if not v.get('url'):
                continue
            p = page_of_url(v['url'])
            if os.path.exists(os.path.join(ROOT, p, 'index.html')):
                targets.append((loc, master, p))

    cdp._WS = None
    ws = cdp.start()
    ws.call('Page.enable')
    ws.call('Runtime.enable')
    ws.call('Network.enable')
    ws.call('Network.setCacheDisabled', {'cacheDisabled': True})
    ws.call('Emulation.setDeviceMetricsOverride',
            {'width': 390, 'height': 844, 'deviceScaleFactor': 1, 'mobile': True})

    report = []
    for loc, master, page in targets:
        en = english_for(master, loc)
        if en is None:
            continue
        ws.call('Page.navigate', {'url': '%s/%s/?cb=%d' % (SITE, page, int(time.time() * 1000))})
        time.sleep(2.2)
        blocks = ws.call('Runtime.evaluate', {'expression': WALK_JS, 'returnByValue': True})['result'].get('value') or []
        blockset = set(blocks)
        hits = [(k, e) for k, e in en if e in blockset and not NAME.match(e) and not excluded(e, LOOSE)]
        report.append({'locale': loc, 'page': page, 'blocks': len(blocks),
                       'english_keys': len(en), 'english_on_page': len(hits),
                       'examples': [e[:70] for _, e in hits[:6]]})
        print('%-3s %-42s blocks=%-4d english %d/%d' %
              (loc, page[:42], len(blocks), len(hits), len(en)))
        for _, e in hits[:3]:
            print('      %s' % e[:80])

    if json_out:
        json.dump(report, open(json_out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
