# -*- coding: utf-8 -*-
"""First-screen fact strip, built as a preview under /preview/first-screen-strip/, not live.

One compact line directly under the hero h1: price with the local estimate, the
trip length, pickup anywhere in Cairo, and pay after the trip. Nothing else in the
first screen is changed. Run from the repo root: python3 scripts/_preview_strip.py
"""
import io, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

L = {
 'en': dict(src='index.html', out='index.html', lang='en',
   price='from $135', small='', per=' per person',
   items=['2 days / 1 night', 'Pickup anywhere in Cairo, airport included', 'Pay after the trip, no deposit']),
 'de': dict(src='de/index.html', out='de/index.html', lang='de',
   price='Ab 135 USD', small='ca. 125 &euro;', per=' pro Person',
   items=['zwei Tage, eine Nacht', 'Abholung &uuml;berall in Kairo, auch am Flughafen', 'Zahlung nach der Reise, keine Anzahlung']),
 'ar': dict(src='ar/index.html', out='ar/index.html', lang='ar',
   price='&#1605;&#1606; 135 &#1583;&#1608;&#1604;&#1575;&#1585;&#1611;&#1575;', small='&#1606;&#1581;&#1608; 7,310 &#1580;.&#1605;', per=' &#1604;&#1604;&#1588;&#1582;&#1589;',
   items=['&#1610;&#1608;&#1605;&#1575;&#1606; &#1608;&#1604;&#1610;&#1604;&#1577;',
          '&#1606;&#1587;&#1578;&#1602;&#1576;&#1604;&#1603; &#1605;&#1606; &#1571;&#1610; &#1605;&#1603;&#1575;&#1606; &#1601;&#1610; &#1575;&#1604;&#1602;&#1575;&#1607;&#1585;&#1577;&#1548; &#1576;&#1605;&#1575; &#1601;&#1610; &#1584;&#1604;&#1603; &#1575;&#1604;&#1605;&#1591;&#1575;&#1585;',
          '&#1575;&#1604;&#1583;&#1601;&#1593; &#1576;&#1593;&#1583; &#1575;&#1604;&#1585;&#1581;&#1604;&#1577;&#1548; &#1576;&#1583;&#1608;&#1606; &#1605;&#1602;&#1583;&#1605;']),
}

CSS = """<style id="preview-strip">
.pv-facts{margin:.6em 0 .1em;max-width:36em;font-size:.87rem;line-height:1.45;font-weight:600;
  color:rgba(255,255,255,.95);text-shadow:0 1px 10px rgba(0,0,0,.62)}
.pv-facts b{font-weight:800;white-space:nowrap}
.pv-facts small{color:rgba(255,255,255,.88)!important;font-size:.86em!important;line-height:1.3!important;
  text-align:start!important;font-weight:600!important;white-space:nowrap}
.pv-facts .pv-sep{opacity:.55;margin:0 .45em}
.pv-note{position:fixed;inset-inline-start:12px;bottom:12px;z-index:9998;background:rgba(12,10,8,.86);color:#fff;
  font:700 .68rem/1 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif;letter-spacing:.08em;padding:8px 10px;border-radius:6px}
</style>"""

MEASURE = """<script>window.addEventListener('load',function(){
function r(s){var e=document.querySelector(s);if(!e)return 'none';var b=e.getBoundingClientRect();return Math.round(b.top)+'..'+Math.round(b.bottom);}
var d=document.createElement('div');d.id='pv-measure';
d.style.cssText='position:fixed;left:6px;bottom:40px;z-index:99999;background:#000;color:#0f0;font:11px/1.3 monospace;padding:6px;border-radius:4px;max-width:96vw';
d.textContent='vw='+innerWidth+'x'+innerHeight+' h1='+r('h1')+' strip='+r('.pv-facts')+' cta='+r('.hero-cta')+' promise='+r('.promise-line');
document.body.appendChild(d);});</script>"""


def build(lang, variant='a'):
    cfg = L[lang]
    s = io.open(os.path.join(ROOT, cfg['src']), encoding='utf-8').read()
    sm = ('<small> %s</small>' % cfg['small']) if cfg['small'] else ''
    parts = ['<b>%s%s%s</b>' % (cfg['price'], sm, cfg['per'])] + cfg['items']
    strip = '<p class="pv-facts">%s</p>' % '<span class="pv-sep">&middot;</span>'.join(parts)
    # right after the hero headline, before anything else in the first screen
    m = re.search(r'</h1>', s)
    assert m, 'h1 not found in ' + cfg['src']
    s = s[:m.end()] + '\n    ' + strip + s[m.end():]
    extra = ''
    if variant == 'b':
        # B: the strip replaces the existing promise line, so "pay after the trip" is said once
        extra = '<style id="preview-strip-b">.hero-kicker.hero-promise{display:none!important}</style>'
    s = s.replace('</head>', CSS + extra + '</head>', 1)
    s = s.replace('</body>', MEASURE + '<div class="pv-note">PREVIEW &middot; FIRST-SCREEN STRIP</div></body>', 1)
    s = re.sub(r'<title>.*?</title>', '<title>Preview - first screen strip</title>', s, count=1, flags=re.S)
    s = s.replace('<head>', '<head><meta name="robots" content="noindex,nofollow">', 1)
    base = 'preview/first-screen-strip' if variant == 'a' else 'preview/first-screen-strip-b'
    p = os.path.join(ROOT, base, cfg['out'])
    os.makedirs(os.path.dirname(p), exist_ok=True)
    io.open(p, 'w', encoding='utf-8').write(s)
    print('wrote ' + base + '/' + cfg['out'], len(s))


if __name__ == '__main__':
    for lang in ('en', 'de', 'ar'):
        build(lang, 'a')
    for lang in ('en', 'ar'):
        build(lang, 'b')
