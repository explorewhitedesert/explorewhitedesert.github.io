# -*- coding: utf-8 -*-
"""Two first-screen variants for Kareem to choose between, at /preview/, not published.

Variant A: one serif headline, mixed case, with a small facts kicker above it.
Variant B: the same kicker and one serif headline in two short lines, smaller than today.

Both keep the review proof, the price strip, the header pill and the hero photo.
Run from the repo root: python3 scripts/_preview_hero.py
"""
import io, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

V = {
 'a': {
  'en': dict(kicker='2 days &middot; 1 night &middot; camping',
             h1='Two days under the desert stars', size='clamp(2.15rem,8.6vw,3.5rem)'),
  'ar': dict(kicker='يومان &middot; ليلة واحدة &middot; تخييم',
             h1='يومان تحت نجوم الصحراء', size='clamp(1.95rem,7.8vw,3.2rem)'),
 },
 'b': {
  'en': dict(kicker='2 days &middot; 1 night &middot; camping',
             h1='Two days in the<br>White Desert', size='clamp(1.75rem,6.6vw,2.6rem)'),
  'ar': dict(kicker='يومان &middot; ليلة واحدة &middot; تخييم',
             h1='يومان في<br>الصحراء البيضاء', size='clamp(1.6rem,6vw,2.4rem)'),
 },
}

CSS = """<style id="preview-hero">
.pv-kicker{margin:0 0 .55em;font-size:.8rem;font-weight:700;letter-spacing:.12em;color:rgba(255,255,255,.92);text-shadow:0 1px 10px rgba(0,0,0,.6)}
.pv-h1{font-family:var(--serif,Georgia,"Times New Roman",serif);font-weight:500;letter-spacing:-.015em;line-height:1.08;
  color:#fbf7f0;margin:0 0 .5em;text-shadow:0 2px 18px rgba(0,0,0,.55)}
.pv-rev{display:flex;align-items:center;gap:8px;flex-wrap:wrap;margin:.2em 0 .9em;font-size:.95rem;color:#fbf7f0;
  text-shadow:0 1px 10px rgba(0,0,0,.6)}
.pv-rev .pv-stars{color:#f2b01e;letter-spacing:.06em}
.pv-rev a{color:inherit;text-decoration:underline;text-underline-offset:3px;font-weight:600}
.pv-note{position:fixed;inset-inline-start:12px;bottom:12px;z-index:99;background:rgba(12,10,8,.86);color:#fff;
  font:700 .68rem/1 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif;letter-spacing:.08em;padding:8px 10px;border-radius:6px}
</style>"""


def build(variant, lang):
    src_path = 'index.html' if lang == 'en' else 'ar/index.html'
    s = io.open(os.path.join(ROOT, src_path), encoding='utf-8').read()
    cfg = V[variant][lang]
    # drop the heavy display block, keep its review line as its own row
    m = re.search(r'<p class="hero-price">.*?</p>', s, re.S)
    assert m, 'hero-price not found'
    block = m.group(0)
    rev = re.search(r'<i class="hp-l2">(.*?)</i>', block, re.S)
    rev_html = rev.group(1).strip() if rev else ''
    rev_text = re.sub(r'^[\s\u2605\u00b7]+', '', re.sub(r'<[^>]+>', '', rev_html)).strip()
    review = ('<p class="pv-rev"><span class="pv-stars" aria-hidden="true">&#9733;&#9733;&#9733;&#9733;&#9733;</span>'
              ' <a href="https://www.tripadvisor.com/Attraction_Review-g303850-d32977405-Reviews-Explore_White_Desert_Bawiti-Bawiti_Giza_Governorate.html"'
              ' rel="noopener" target="_blank">%s</a></p>' % rev_text)
    kicker = '<p class="pv-kicker">%s</p>' % cfg['kicker']
    s = s.replace(block, kicker + review, 1)
    # the headline itself
    s = re.sub(r'<h1[^>]*>.*?</h1>', '<h1 class="pv-h1" style="font-size:%s">%s</h1>' % (cfg['size'], cfg['h1']), s, count=1, flags=re.S)
    # preview styling and a marker so nobody mistakes it for the live page
    s = s.replace('</head>', CSS + '</head>', 1)
    s = re.sub(r'<title>.*?</title>', '<title>Preview - first screen variant %s</title>' % variant.upper(), s, count=1, flags=re.S)
    s = s.replace('<head>', '<head><meta name="robots" content="noindex,nofollow">', 1)
    s = s.replace('</body>', '<div class="pv-note">PREVIEW &middot; VARIANT %s</div></body>' % variant.upper(), 1)
    out = 'preview/hero-%s/%s' % (variant, 'index.html' if lang == 'en' else 'ar/index.html')
    p = os.path.join(ROOT, out)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    io.open(p, 'w', encoding='utf-8').write(s)
    print('wrote', out, len(s))


if __name__ == '__main__':
    for v in ('a', 'b'):
        for lang in ('en', 'ar'):
            build(v, lang)
