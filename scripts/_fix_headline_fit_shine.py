# -*- coding: utf-8 -*-
"""Headline fit + gold shine on the seventeen homepages.

1. One line on desktop: each homepage carries the measured width of its own headline
   (--h1em, in em, with the site serif and the -.015em tracking) and the width it has
   to fit into (--h1w), so the browser works the size out from the text instead of a
   guess. On a phone the same numbers give balanced lines rather than a ragged stack.
2. A gold band travels across the headline, first letter to last, slow, with a rest
   between passes. The base of the gradient is the warm white, so at rest it reads white.
3. Arabic review line: "Tripadvisor" -> "TripAdvisor", matching the English line.

Run from the repo root: python3 scripts/_fix_headline_fit_shine.py
"""
import io, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# page -> (measured em width of its headline, width it has to fit into on desktop)
M = {
 'index.html':    (11.772, 668),
 'ar/index.html': (10.182, 668),
 'cs/index.html': (11.026, 900),
 'da/index.html': (11.867, 900),
 'de/index.html': (14.433, 900),
 'es/index.html': (13.596, 900),
 'fr/index.html': (13.066, 900),
 'it/index.html': (12.897, 900),
 'ja/index.html': (12.805, 900),
 'nl/index.html': (16.290, 900),
 'pl/index.html': (11.725, 900),
 'pt/index.html': (12.724, 900),
 'ru/index.html': (12.323, 900),
 'sv/index.html': (11.934, 900),
 'tr/index.html': (10.844, 900),
 'zh/index.html': ( 7.880, 900),
 'ko/index.html': (12.975, 900),
}

NEW = """/* 20261214: the headline fits, and a gold band crosses it. Each page carries the measured
   width of its own headline (--h1em, in em) and the width it has to fit into (--h1w), so the
   size is worked out from the text: one line on desktop, balanced lines on a phone. The fill
   is a warm-white gradient with a single gold band in it, so at rest the headline reads white
   and the band only crosses as it passes. The site paints h1 as a gradient through
   background-clip:text, so the fill is what has to be set here, not the color. */
body.home .hero.hero-home h1.hero-h1-a{
  font-family:var(--serif,Georgia,"Times New Roman",serif)!important;
  font-weight:500!important;letter-spacing:-.015em!important;line-height:1.12;
  margin:0 0 .5em;max-width:none;width:100%;filter:none!important;
  padding:.04em 0 .1em;
  font-size:clamp(2.05rem,8.2vw,3.4rem)!important;
  font-size:min(3.4rem,calc(min(var(--h1w,900)*1px,100vw - 130px)/var(--h1em,14)*.96))!important;
  text-shadow:0 2px 18px rgba(0,0,0,.58),0 1px 3px rgba(0,0,0,.42);
  color:#fffdf7!important;
  background-color:transparent!important;
  background-image:linear-gradient(100deg,#fffdf7 0%,#fffdf7 34%,#f3b62e 44%,#ffeec2 50%,#f3b62e 56%,#fffdf7 66%,#fffdf7 100%)!important;
  background-size:300% 100%!important;background-repeat:no-repeat!important;
  background-position:100% 0;
  -webkit-background-clip:text!important;background-clip:text!important;
  -webkit-text-fill-color:transparent!important;
  animation:h1shine 12s ease-in-out infinite;
}
@keyframes h1shine{
  0%,10%{background-position:100% 0}
  44%{background-position:0% 0}
  100%{background-position:0% 0}
}
@keyframes h1shineR{
  0%,10%{background-position:0% 0}
  44%{background-position:100% 0}
  100%{background-position:100% 0}
}
html[dir="rtl"] body.home .hero.hero-home h1.hero-h1-a{animation-name:h1shineR}
@media (max-width:899px){
  body.home .hero.hero-home h1.hero-h1-a{
    font-size:min(2.5rem,calc((100vw - 44px)/var(--h1em,14)*1.85))!important;
    text-wrap:balance;
  }
}
@media (prefers-reduced-motion:reduce){
  body.home .hero.hero-home h1.hero-h1-a{animation:none!important;background-image:none!important;
    -webkit-text-fill-color:#fffdf7!important;color:#fffdf7!important}
}
@supports not ((-webkit-background-clip:text) or (background-clip:text)){
  body.home .hero.hero-home h1.hero-h1-a{background-image:none!important;
    -webkit-text-fill-color:#fffdf7!important;color:#fffdf7!important}
}
@media (forced-colors:active){
  body.home .hero.hero-home h1.hero-h1-a{background-image:none!important;animation:none!important;
    -webkit-text-fill-color:CanvasText!important;color:CanvasText!important}
}"""

OLD = re.compile(r'\.hero-home h1\.hero-h1-a\{.*?\n@media \(max-width:779px\)\{\.hero-home h1\.hero-h1-a\{[^}]*\}\}', re.S)


def main():
    css_path = os.path.join(ROOT, 'css/site-home.css')
    css = io.open(css_path, encoding='utf-8').read()
    css2, n = OLD.subn(NEW, css, count=1)
    assert n == 1, 'old headline rules not found'
    io.open(css_path, 'w', encoding='utf-8').write(css2)
    print('css: headline rules replaced')

    for rel, (em, w) in sorted(M.items()):
        p = os.path.join(ROOT, rel)
        s = io.open(p, encoding='utf-8').read()
        s, k = re.subn(r'<h1 class="hero-h1-a"', '<h1 class="hero-h1-a" style="--h1em:%s;--h1w:%d"' % (em, w), s, count=1)
        assert k == 1, rel
        io.open(p, 'w', encoding='utf-8').write(s)
        print('%-18s em=%s w=%d' % (rel, em, w))

    # Arabic review line, to match the English one
    p = os.path.join(ROOT, 'ar/index.html')
    s = io.open(p, encoding='utf-8').read()
    s2 = s.replace('على Tripadvisor', 'على TripAdvisor')
    assert s2 != s, 'arabic review line not found'
    io.open(p, 'w', encoding='utf-8').write(s2)
    print('ar: review line reads TripAdvisor')

    # bust the stylesheet cache everywhere it is referenced
    bumped = 0
    for dirpath, dirnames, filenames in os.walk(ROOT):
        if '.git' in dirpath:
            continue
        for fn in filenames:
            if not fn.endswith('.html'):
                continue
            fp = os.path.join(dirpath, fn)
            s = io.open(fp, encoding='utf-8').read()
            if 'site-home.css?v=20261214h' in s:
                io.open(fp, 'w', encoding='utf-8').write(s.replace('site-home.css?v=20261214h', 'site-home.css?v=20261214i'))
                bumped += 1
    print('css version bumped on %d pages' % bumped)


if __name__ == '__main__':
    main()
