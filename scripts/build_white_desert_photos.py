#!/usr/bin/env python3
"""Build the White Desert photo page.

One place, his own photographs, shown the way the homepage shows them: a
full-width slider you swipe on a phone and click through on a desktop, one
photo at a time, with the caption under the photo instead of over it.

Built from the White Desert page so the header, menu, footer, fonts, cookie
bar and sticky booking bar are byte-identical to the rest of the site; only
the head tags and the content between them are new. No existing page is
touched.

Photos are the originals as served elsewhere on the site - nothing cropped,
nothing colour-graded. The stage takes the shape of the photo on screen, so a
portrait photo shows whole on a phone and nothing is cut off.

Run from the repo root:  python3 scripts/build_white_desert_photos.py
"""
import html
import re

SRC = 'white-desert/index.html'
OUT = 'white-desert-photos/index.html'
URL = 'https://explorewhitedesert.com/white-desert-photos/'
TITLE = 'White Desert in photos: the chalk, the camp and the night sky'
DESC = ('Photographs from our own trips in the White Desert, Egypt: the chalk '
        'formations, the camp at dusk, the fire and the Milky Way. Every photo '
        'taken on a White Desert tour from Cairo.')

# (src, width, height, caption). Captions are the descriptions already used
# for these photographs on the rest of the site.
PHOTOS = [
    ('/img/white-desert/wd-chalk-domes-960.webp', 928, 1238,
     'White chalk domes scattered across the sand in the White Desert'),
    ('/img/white-desert/wd-formations-sky-960.webp', 960, 639,
     'The mushroom rock up close against a deep blue sky'),
    ('/img/white-desert/wd-window-rock-960.webp', 960, 1147,
     'A natural window through the rock wall, the desert and a deep blue sky beyond'),
    ('/img/k29-chalk-golden-hour-clouds.webp', 670, 446,
     'A mushroom-shaped chalk formation against a blue sky with clouds in the White Desert'),
    ('/img/couple-giant-mushroom-formation.webp', 960, 1280,
     'Two guests standing under a giant mushroom-shaped chalk formation in the White Desert'),
    ('/img/k15-white-chalk-ridge.webp', 1000, 750,
     'A white chalk ridge above the sand in the White Desert, blue sky above'),
    ('/img/white-desert/wd-dusk-wide-960.webp', 875, 1313,
     'Chalk and sand at golden hour, the formations lined up on the skyline'),
    ('/img/sunset-panorama-formations.webp', 720, 1080,
     'Sunset panorama over the chalk formations'),
    ('/img/tent-sunset.webp', 846, 1128,
     'Our white tent at sunset beside the mushroom rock in the White Desert'),
    ('/img/white-desert/wd-mushroom-sunset-960.webp', 960, 717,
     'The mushroom and chicken rocks silhouetted against the sunset'),
    ('/img/white-desert/wd-sun-silhouette-960.webp', 928, 1238,
     'The sun setting beside the mushroom rock, the whole sky orange behind it'),
    ('/img/white-desert/wd-sunrays-960.webp', 928, 1238,
     'Hazy sun behind the mushroom rock, rippled sand in the foreground'),
    ('/img/white-desert/wd-dusk-clouds-960.webp', 928, 1238,
     'Rock silhouettes under a burning orange and pink sunset sky'),
    ('/img/camp-sunrise.webp', 1080, 1350,
     'Tents at sunrise in the White Desert'),
    ('/img/hero2026/campfire-rugs-dusk-1600.webp', 1600, 900,
     'The campfire burning on the sand in front of our tents and rugs at dusk'),
    ('/img/camp-night-fire.webp', 1200, 737,
     'Guests sitting around the campfire among the tents under a starry sky in the White Desert'),
    ('/img/hero2026/dunes-tent-night-1600.webp', 1600, 900,
     'The Milky Way over the dunes with our tents in front'),
    ('/img/hero2026/guest-milkyway-1600.webp', 1600, 900,
     'A guest standing with her arms open under the Milky Way, chalk ridges behind her'),
]

CSS = """
<style>
.ph-intro{max-width:46em}
.ph-carousel{position:relative;margin:26px 0 8px;background:#0b0908;border-radius:16px;overflow:hidden}
.ph-stage{position:relative;width:100%;transition:height .35s ease}
.ph-slide{position:absolute;inset:0;margin:0;opacity:0;transition:opacity .6s ease;pointer-events:none}
.ph-slide.is-on{opacity:1;pointer-events:auto}
.ph-slide img{display:block;width:100%;height:100%;object-fit:contain;background:#0b0908}
.ph-cap{margin:0;padding:14px 18px 16px;color:#2b1c10;background:#f6f1e7;font-size:.95rem;line-height:1.45;
 border-top:1px solid rgba(43,28,16,.12)}
.ph-bar{display:flex;align-items:center;justify-content:space-between;gap:12px;padding:12px 14px;background:#0b0908}
.ph-arrow{width:40px;height:40px;border-radius:50%;border:1px solid rgba(255,255,255,.45);
 background:rgba(255,255,255,.06);color:#fff;font-size:22px;line-height:1;cursor:pointer;
 display:flex;align-items:center;justify-content:center;padding:0}
.ph-arrow:hover,.ph-arrow:focus-visible{background:rgba(255,255,255,.16)}
.ph-dots{display:flex;gap:8px;flex-wrap:wrap;justify-content:center;flex:1}
.ph-dots button{width:9px;height:9px;border-radius:50%;border:0;padding:0;background:rgba(255,255,255,.38);cursor:pointer}
.ph-dots button[aria-current="true"]{background:#fff;transform:scale(1.25)}
.ph-count{color:rgba(255,255,255,.8);font-size:.8rem;letter-spacing:.04em;min-width:3.4em;text-align:right}
@media (max-width:560px){.ph-cap{font-size:.9rem;padding:12px 14px 14px}.ph-arrow{width:36px;height:36px;font-size:19px}}
</style>
"""

JS = """
<script>(function(){
var root=document.getElementById('phCarousel'); if(!root) return;
var stage=document.getElementById('phStage');
var slides=[].slice.call(root.querySelectorAll('.ph-slide'));
var dots=[].slice.call(root.querySelectorAll('.ph-dots button'));
var count=document.getElementById('phCount');
var i=0, timer=null;
function fit(){ var im=slides[i].querySelector('img'); if(!im) return;
  var w=im.naturalWidth||im.width, h=im.naturalHeight||im.height;
  if(!w||!h) return;
  var maxH=Math.round(window.innerHeight*0.82);
  var height=Math.min(Math.round(stage.clientWidth*h/w), maxH);
  stage.style.height=height+'px'; }
var cap=document.getElementById('phCap');
function show(n){
  i=(n+slides.length)%slides.length;
  slides.forEach(function(sl,k){ sl.classList.toggle('is-on',k===i); });
  if(cap){ cap.textContent=slides[i].getAttribute('data-cap')||''; }
  dots.forEach(function(d,k){ if(k===i){ d.setAttribute('aria-current','true'); } else { d.removeAttribute('aria-current'); } });
  if(count){ count.textContent=(i+1)+' / '+slides.length; }
  fit();
}
function stop(){ if(timer){ clearInterval(timer); timer=null; } }
function start(){ stop();
  if(window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  if(window.matchMedia('(max-width:779px)').matches) return;
  timer=setInterval(function(){ show(i+1); }, 7000); }
document.getElementById('phPrev').addEventListener('click',function(){ show(i-1); start(); });
document.getElementById('phNext').addEventListener('click',function(){ show(i+1); start(); });
dots.forEach(function(d,k){ d.addEventListener('click',function(){ show(k); start(); }); });
var x0=null,y0=null;
root.addEventListener('touchstart',function(e){ stop(); var t=e.changedTouches[0]; x0=t.clientX; y0=t.clientY; },{passive:true});
root.addEventListener('touchend',function(e){ if(x0===null){ return; } var t=e.changedTouches[0];
  var dx=t.clientX-x0, dy=t.clientY-y0; x0=null;
  if(Math.abs(dx)>40 && Math.abs(dx)>Math.abs(dy)){ show(i+(dx<0?1:-1)); } start(); },{passive:true});
root.addEventListener('mouseenter',stop);
root.addEventListener('mouseleave',start);
root.addEventListener('focusin',stop);
root.addEventListener('focusout',start);
root.addEventListener('keydown',function(e){ if(e.key==='ArrowLeft'){ show(i-1); } else if(e.key==='ArrowRight'){ show(i+1); } });
window.addEventListener('resize',fit);
window.addEventListener('load',fit);
document.addEventListener('visibilitychange',function(){ if(document.hidden){ stop(); } else { start(); } });
slides.forEach(function(sl){ var im=sl.querySelector('img'); if(im&&!im.complete){ im.addEventListener('load',fit); } });
show(0); start();
})();</script>
"""


def real_dim(path, fallback):
    """The file's true pixel size, so the img attrs and the JSON-LD are exact."""
    try:
        from PIL import Image
        return Image.open('.' + path).size
    except Exception:
        return fallback

def main():
    src = open(SRC, encoding='utf-8').read()
    cut = src.index('<div class="wrap">')
    foot = src.index('<footer>')
    head, tail = src[:cut], src[foot:]

    def sub1(pattern, repl, s, flags=re.S):
        new, n = re.subn(pattern, repl, s, count=1, flags=flags)
        assert n == 1, pattern
        return new

    head = sub1(r'<title>.*?</title>', '<title>%s</title>' % html.escape(TITLE), head)
    head = sub1(r'<meta name="description" content="[^"]*">',
                '<meta name="description" content="%s">' % html.escape(DESC, quote=True), head)
    head = sub1(r'<link rel="canonical" href="[^"]*">',
                '<link rel="canonical" href="%s">' % URL, head)
    head = re.sub(r'<link rel="alternate" hreflang="[^"]*" href="[^"]*">\s*', '', head)
    # indexable: the page is approved, so it keeps the site's normal robots tag
    head = sub1(r'<meta property="og:title" content="[^"]*">',
                '<meta property="og:title" content="%s">' % html.escape(TITLE, quote=True), head)
    head = sub1(r'<meta property="og:description" content="[^"]*">',
                '<meta property="og:description" content="%s">' % html.escape(DESC, quote=True), head)
    head = sub1(r'<meta property="og:url" content="[^"]*">',
                '<meta property="og:url" content="%s">' % URL, head)
    head = sub1(r'<meta property="og:image" content="[^"]*">',
                '<meta property="og:image" content="https://explorewhitedesert.com%s">' % PHOTOS[0][0], head)
    head = sub1(r'<meta name="twitter:title" content="[^"]*">',
                '<meta name="twitter:title" content="%s">' % html.escape(TITLE, quote=True), head)
    head = sub1(r'<meta name="twitter:description" content="[^"]*">',
                '<meta name="twitter:description" content="%s">' % html.escape(DESC, quote=True), head)
    head = sub1(r'<meta name="twitter:image" content="[^"]*">',
                '<meta name="twitter:image" content="https://explorewhitedesert.com%s">' % PHOTOS[0][0], head)
    head = sub1(r'<meta name="twitter:image:alt" content="[^"]*">',
                '<meta name="twitter:image:alt" content="%s">' % html.escape(PHOTOS[0][3], quote=True), head)
    head = re.sub(r'<script type="application/ld\+json">.*?</script>', '', head, flags=re.S)

    gallery = {
        '@context': 'https://schema.org',
        '@type': 'ImageGallery',
        'name': TITLE,
        'description': DESC,
        'url': URL,
        'inLanguage': 'en',
        'isPartOf': {'@id': 'https://explorewhitedesert.com/#business'},
        'image': [{'@type': 'ImageObject',
                   'contentUrl': 'https://explorewhitedesert.com' + p[0],
                   'caption': p[3],
                   'width': p[1], 'height': p[2]} for p in PHOTOS],
    }
    import json
    ld = '<script type="application/ld+json">%s</script>' % json.dumps(gallery, ensure_ascii=False)
    head = head.replace('</head>', ld + '\n</head>')

    slides = []
    for n, (src_, w, h, cap) in enumerate(PHOTOS):
        w, h = real_dim(src_, (w, h))
        on = ' is-on' if n == 0 else ''
        loading = 'eager' if n == 0 else 'lazy'
        slides.append(
            '<figure class="ph-slide%s" data-cap="%s"><img src="%s" width="%d" height="%d" alt="%s" loading="%s"></figure>'
            % (on, html.escape(cap, quote=True), src_, w, h, html.escape(cap, quote=True), loading))

    dots = ''.join('<button type="button" aria-label="Photo %d"%s></button>'
                   % (n + 1, ' aria-current="true"' if n == 0 else '') for n in range(len(PHOTOS)))

    wa = ('https://wa.me/201278220004?text=Hello%21%20I%20saw%20the%20photos%20of%20the%20White%20Desert'
          '%20on%20explorewhitedesert.com%20and%20I%20would%20like%20to%20ask%20about%20dates%20and%20the%20price.'
          '&utm_source=website&utm_medium=whatsapp&utm_campaign=white-desert-photos')

    body = """<div class="wrap">
<h1>The White Desert in photographs</h1>
<div class="ph-intro">
<p>These are photographs from our own trips: the chalk formations on the drive south from Bahariya, the camp going up at dusk, the fire after dinner, and the sky once the lights are out. Nothing here was staged for a brochure. It is the trip you would be on.</p>
</div>
""" + CSS + """
<div class="ph-carousel" id="phCarousel" aria-roledescription="carousel" aria-label="Photographs of the White Desert">
<div class="ph-stage" id="phStage">
""" + '\n'.join(slides) + """
</div>
<p class="ph-cap" id="phCap"></p>
<div class="ph-bar">
<button type="button" class="ph-arrow" id="phPrev" aria-label="Previous photo">&#8249;</button>
<div class="ph-dots" id="phDots">""" + dots + """</div>
<button type="button" class="ph-arrow" id="phNext" aria-label="Next photo">&#8250;</button>
<span class="ph-count" id="phCount" aria-hidden="true">1 / """ + str(len(PHOTOS)) + """</span>
</div>
</div>

<div style="max-width:780px;margin:26px auto;padding:16px 20px;background:#fff;border:1px solid rgba(43,28,16,.12);border-radius:14px;text-align:center">
<p style="margin:0 0 10px"><span style="font-weight:700">Sleep out there yourself.</span> Two days and one night in the White Desert from Cairo: 4x4, Bedouin guide, camp and all meals included. You pay after the trip, and cancelling costs nothing.</p>
<p style="margin:0"><a data-placement="in-text" href="%s" rel="noopener" style="color:#158443;font-weight:700">Ask about dates on WhatsApp</a> &middot; <a href="/white-desert-safari-2-days/">See the two-day programme</a></p>
</div>

<h2>Where these were taken</h2>
<p>The photos come from the White Desert National Park between Bahariya Oasis and Farafra: the chalk field where we camp, the mushroom and chicken rocks, and the Agabat valley on the way in. More about the place on <a href="/white-desert/">the White Desert page</a>, and about the drive on <a href="/agabat-valley/">the Agabat valley page</a>.</p>
</div>
""" % wa

    page = head + body + tail
    page = page.replace('</body>', JS + '\n</body>') if '</body>' in tail else page + JS
    import os
    os.makedirs('white-desert-photos', exist_ok=True)
    open(OUT, 'w', encoding='utf-8').write(page)
    print('wrote', OUT, len(page), 'bytes,', len(PHOTOS), 'slides')


if __name__ == '__main__':
    main()
