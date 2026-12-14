# -*- coding: utf-8 -*-
"""Tour pages: review proof beside the H1, and a photo grid instead of the single hero.

Both use only what the page already has. The photos are the ones already on that
page (its own hero plus the photos in its body), and the review line states the
rating and count the site already publishes, linking to the TripAdvisor listing.

Run from the repo root: python3 scripts/hubs/proof.py
"""
import io, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.dirname(HERE))
import build as B
import cards, msgs

ROOT = B.ROOT
TAD = ('https://www.tripadvisor.com/Attraction_Review-g303850-d32977405-'
       'Reviews-Explore_White_Desert_Bawiti-Bawiti_Giza_Governorate.html')

CSS = """<style id="tourproof-css">
.rev-proof{margin:.15em 0 .9em;font-size:.95rem;color:inherit;opacity:.95;display:flex;align-items:center;gap:8px;flex-wrap:wrap}
.rev-proof .rev-stars{color:#f2b01e;letter-spacing:.06em;font-size:1rem;text-shadow:0 1px 6px rgba(0,0,0,.25)}
.rev-proof a{color:inherit;text-decoration:underline;text-underline-offset:3px;font-weight:600}
.pgrid{position:relative;display:grid;grid-template-columns:1fr 1fr;gap:3px;width:100%}
.pgrid a.pg-t{display:block;aspect-ratio:4/3;overflow:hidden;background:#1b140d}
.pgrid a.pg-t img{width:100%;height:100%;object-fit:cover;display:block}
.pgrid a.pg-extra{display:none}
.pg-more{display:flex!important;flex-direction:column;align-items:center;justify-content:center;gap:2px;
 background:#17130f!important;color:#fbf7f0!important;text-decoration:none;font-weight:800;font-size:.92rem;text-align:center;line-height:1.25}
.pg-more b{font-size:1.5rem;font-weight:800;letter-spacing:-.02em}
.pg-more:hover{background:#241d16!important}
.subhero.photo-band .pgrid{height:min(42svh,360px);min-height:300px;grid-template-rows:1fr 1fr}
.subhero.photo-band .pgrid a.pg-t{aspect-ratio:auto;height:100%}
@media(max-width:699px){.subhero.photo-band .pgrid{height:min(34svh,300px);min-height:250px}}
@media(min-width:700px){
 .pgrid{grid-template-columns:repeat(4,1fr)}
 .subhero.photo-band .pgrid{grid-template-rows:1fr}
}
</style>"""


# photos that already belong to that trip, used only when the page itself carries
# fewer than four (the dated departures and the style pages have one hero photo)
FALLBACK = {
 'night': ['/img/campfire-night.webp', '/img/camp-night-fire.webp', '/img/k30-stars-orange-tents-4x4.webp',
           '/img/camp-tents-starry-night.webp', '/img/milky-way-dune-silhouette.webp', '/img/k1-stars-camp.webp'],
 'couple': ['/img/couple-arch.webp', '/img/couple-giant-mushroom-formation.webp',
            '/img/chalk-sunset-portrait-800.webp', '/img/cold-spring-pool-couple.webp',
            '/img/mushroom-rock-sunset-pano.webp'],
 'photo': ['/img/k28-photographer-chalk-rock.webp', '/img/golden-mushroom.webp',
           '/img/chalk-sunset-portrait-800.webp', '/img/telescope-stars.webp',
           '/img/milky-way-rock-stargazer.webp'],
 'private': ['/img/jeep-white-desert.webp', '/img/camp-rugs-fire.webp', '/img/white-chalk-field-mounds.webp',
             '/img/chalk-vista.webp', '/img/black-desert-volcano-wide.webp'],
 'trip': ['/img/mushroom-rock-sunset-pano.webp', '/img/chalk-vista.webp',
          '/img/black-desert-volcano-wide.webp', '/img/agabat-valley-panorama-tiny-people.webp'],
}
THEME = {
 '/nye/': 'night', '/christmas-new-year-white-desert/': 'night', '/orthodox-christmas/': 'night',
 '/white-desert-stargazing/': 'night', '/valentines/': 'couple', '/white-desert-honeymoon/': 'couple',
 '/white-desert-photography-tour/': 'photo', '/white-desert-private-tour/': 'private',
 '/white-desert-safari-2-days/': 'trip', '/white-desert-explorer-3-days/': 'trip',
 '/white-desert-bahariya-adventure-3-days/': 'trip', '/white-desert-safari-3-days-gara-cave/': 'trip',
}


def images_on(page_html, hero_src):
    """Distinct photos this page already uses, hero first, biggest version kept."""
    seen, order = {}, []
    for src in re.findall(r'(?:src|href)="(/img/[^"?#]+\.(?:webp|jpg|jpeg|png))', page_html):
        if re.search(r'(logo|favicon|apple-touch|badge|og-image|icon)', src, re.I):
            continue
        base = re.sub(r'-\d{3,4}(-\d{3,4})?\.(webp|jpg|jpeg|png)(\?.*)?$', r'.\2', src)
        if base in seen:
            if len(src) > len(seen[base]):
                seen[base] = src
            continue
        seen[base] = src
        order.append(base)
    out = [seen[b] for b in order]
    if hero_src:
        hero_base = re.sub(r'-\d{3,4}(-\d{3,4})?\.(webp|jpg|jpeg|png)(\?.*)?$', r'.\2', hero_src)
        out = [hero_src] + [s for s in out if re.sub(r'-\d{3,4}(-\d{3,4})?\.(webp|jpg|jpeg|png)(\?.*)?$', r'.\2', s) != hero_base]
    return out


def alt_for(html, src):
    m = re.search(r'<img[^>]*src="%s"[^>]*alt="([^"]*)"' % re.escape(src), html)
    if not m:
        m = re.search(r'alt="([^"]*)"[^>]*src="%s"' % re.escape(src), html)
    return (m.group(1) if m else '').replace('"', '&quot;')


def process(path, lang, en_path):
    src = io.open(os.path.join(ROOT, path), encoding='utf-8').read()
    if 'id="tourproof-css"' in src:
        return 'already'
    # 1. review proof beside the H1
    i = src.find('</h1>')
    if i < 0:
        return 'no h1'
    rev = ('<p class="rev-proof"><span class="rev-stars" aria-hidden="true">&#9733;&#9733;&#9733;&#9733;&#9733;</span>'
           ' <a href="%s" rel="noopener" target="_blank">%s</a></p>'
           % (TAD, B.esc(msgs.REVIEW[lang])))
    src = src[:i + 5] + rev + src[i + 5:]
    # 2. photo grid instead of the single hero image
    hero = re.search(r'<(header|div|section)[^>]*class="[^"]*(subhero|bhero|hero)[^"]*"[^>]*>', src)
    if not hero:
        return 'no hero'
    seg_end = min([x for x in (src.find('</header>', hero.end()), src.find('</div>', hero.end()),
                               src.find('</section>', hero.end())) if x > 0] or [len(src)])
    seg = src[hero.end():seg_end]
    pic = re.search(r'<picture\b.*?</picture>', seg, re.S)
    img = re.search(r'<img\b[^>]*>', seg, re.S)
    if pic:
        hero_img = pic.group(0)
        hero_src_m = re.search(r'src="(/img/[^"]+)"', hero_img)
    elif img:
        hero_img = img.group(0)
        hero_src_m = re.search(r'src="(/img/[^"]+)"', hero_img)
    else:
        return 'no hero image'
    hero_src = hero_src_m.group(1) if hero_src_m else ''
    imgs = images_on(src, hero_src)
    if len(imgs) < 4:
        extra = FALLBACK[THEME.get(en_path, 'trip')]
        have = set(re.sub(r'-\d{3,4}(-\d{3,4})?\.(webp|jpg|jpeg|png)$', r'.\2', x) for x in imgs)
        for x in extra:
            if re.sub(r'-\d{3,4}(-\d{3,4})?\.(webp|jpg|jpeg|png)$', r'.\2', x) not in have:
                imgs.append(x)
                have.add(re.sub(r'-\d{3,4}(-\d{3,4})?\.(webp|jpg|jpeg|png)$', r'.\2', x))
    if len(imgs) < 4:
        return 'only %d photos' % len(imgs)
    tiles = []
    for n, s in enumerate(imgs[:3]):
        tiles.append('<a class="pg-t" href="%s"><img src="%s" alt="%s" loading="%s" decoding="async"></a>'
                     % (s, s, alt_for(src, s), 'eager' if n == 0 else 'lazy'))
    extras = ''.join('<a class="pg-extra" href="%s"><img src="%s" alt="%s" loading="lazy"></a>'
                     % (s, s, alt_for(src, s)) for s in imgs[4:10])
    more = ('<a class="pg-t pg-more" href="%s"><span>%s<br><b>%d</b></span></a>'
            % (imgs[0], B.esc(msgs.ALL_PHOTOS[lang]), len(imgs[:10])))
    grid = '<div class="pgrid gal-grid">%s%s%s</div>' % (''.join(tiles), more, extras)
    src = src[:hero.end()] + seg.replace(hero_img, grid, 1) + src[seg_end:]
    # 3. styles + the site's own lightbox
    add = CSS
    if 'js/lightbox.js' not in src:
        add += '<script src="/js/lightbox.js?v=20261214a" defer></script>'
    src = src.replace('</body>', add + '</body>', 1)
    io.open(os.path.join(ROOT, path), 'w', encoding='utf-8').write(src)
    return 'ok'


def main():
    tour_en = [t[1] for t in cards.TRIPS] + ['/white-desert-honeymoon/', '/white-desert-photography-tour/',
                                             '/white-desert-stargazing/', '/white-desert-private-tour/']
    targets = set()
    en_map = {}
    for p in tour_en:
        targets.add(p.strip('/') + '/index.html')
        for u in B.altmap(p).values():
            targets.add(u.strip('/') + '/index.html')
            en_map[u.strip('/') + '/index.html'] = p
    stats = {}
    for p in sorted(targets):
        if not os.path.exists(os.path.join(ROOT, p)):
            continue
        lang = p.split('/')[0] if len(p.split('/')[0]) == 2 else 'en'
        if lang not in msgs.REVIEW:
            lang = 'en'
        en_path = None
        for k, v in en_map.items():
            if p == v:
                en_path = k
                break
        r = process(p, lang, en_path or '/white-desert-safari-2-days/')
        stats[r] = stats.get(r, 0) + 1
        if r not in ('ok', 'already'):
            print('  %-70s %s' % (p, r))
    print(stats)


if __name__ == '__main__':
    main()
